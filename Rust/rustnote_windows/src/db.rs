//! DB（PostgreSQL）への接続と、マイグレーション（テーブルの作成・変更）。
//!
//! PostgreSQL への接続は、作るのに時間がかかる（パスワードの確かめなどの往復がある）。
//! そこで、接続をいくつか作り置きして貸し出す「プール」（deadpool-postgres）を使う。
//! ページの処理は `db.client().await?` で接続を借り、使い終わると（変数が片付くと）自動で返す。

use std::time::Duration;

use deadpool_postgres::{
    Client, Manager, ManagerConfig, Pool, RecyclingMethod, Runtime, Transaction,
};
use thiserror::Error;
use tokio_postgres::NoTls;

use crate::config::Config;
use crate::error::RepoError;

/// 一度に貸し出す接続の数の上限。
/// PostgreSQL の既定の上限（max_connections = 100）よりずっと少なくしておく
pub const POOL_SIZE: usize = 16;

/// DB を開けなかった理由
#[derive(Debug, Error)]
pub enum OpenError {
    #[error("DATABASE_URL を読み取れません")]
    BadUrl(#[source] tokio_postgres::Error),
    #[error("接続のプールを作れません")]
    Pool(#[source] deadpool_postgres::BuildError),
}

/// DB への入口。中身は接続のプールで、clone しても同じプールを指す（安く複製できる）
#[derive(Clone)]
pub struct Db {
    pool: Pool,
}

impl Db {
    /// 設定に従ってプールを作る。この時点ではまだ接続しない（最初に借りたときにつなぐ）
    pub fn open(config: &Config) -> Result<Db, OpenError> {
        let mut pg: tokio_postgres::Config = config.database_url.parse().map_err(OpenError::BadUrl)?;
        // 秘密のパスワードは、接続の設定を作るこの場所でだけ取り出す
        if let Some(password) = &config.database_password {
            pg.password(password.expose());
        }
        // pg_stat_activity（今の接続の一覧）に出る名前。だれの接続か見分けやすくなる
        pg.application_name("rustnote");
        // つながらないときに、いつまでも待たない
        pg.connect_timeout(Duration::from_secs(5));
        Db::from_pg_config(pg).map_err(OpenError::Pool)
    }

    /// tokio_postgres の接続設定から作る（テストでも使う）
    pub fn from_pg_config(pg: tokio_postgres::Config) -> Result<Db, deadpool_postgres::BuildError> {
        let manager = Manager::from_config(
            pg,
            // 同じサーバーの中の PostgreSQL につなぐので、通信の暗号化（TLS）は使わない
            NoTls,
            ManagerConfig {
                // 返ってきた接続は、次に貸す前に「切れていないか」だけを確かめる
                recycling_method: RecyclingMethod::Fast,
            },
        );
        let pool = Pool::builder(manager)
            .max_size(POOL_SIZE)
            // 全部貸し出し中のとき、返ってくるのを最大 5 秒待つ
            .wait_timeout(Some(Duration::from_secs(5)))
            .create_timeout(Some(Duration::from_secs(5)))
            .recycle_timeout(Some(Duration::from_secs(5)))
            // 待ち時間を数えるのに tokio を使う
            .runtime(Runtime::Tokio1)
            .build()?;
        Ok(Db { pool })
    }

    /// 接続を1つ借りる
    pub async fn client(&self) -> Result<Client, RepoError> {
        Ok(self.pool.get().await?)
    }

    /// DB に問い合わせができるか確かめる（GET /health で使う）
    pub async fn ping(&self) -> Result<(), RepoError> {
        let client = self.client().await?;
        client.simple_query("SELECT 1").await?;
        Ok(())
    }

    /// プールの今の様子（作った接続の数・空いている数）。GET /health でログに出す
    pub fn pool_status(&self) -> (usize, usize) {
        let status = self.pool.status();
        (status.size, status.available)
    }
}

// ---------------------------------------------------------------------------
// マイグレーション
// ---------------------------------------------------------------------------

/// 1つのマイグレーション（版の名前と SQL）
pub struct Migration {
    pub version: &'static str,
    pub sql: &'static str,
}

/// アプリが持つマイグレーションの一覧（古い順）。
/// SQL ファイルは include_str! でコンパイル時に実行ファイルへ埋め込む。
pub const MIGRATIONS: &[Migration] = &[
    Migration {
        version: "0001_users",
        sql: include_str!("../migrations/0001_users.sql"),
    },
    Migration {
        version: "0002_notes",
        sql: include_str!("../migrations/0002_notes.sql"),
    },
    Migration {
        version: "0003_sessions",
        sql: include_str!("../migrations/0003_sessions.sql"),
    },
    Migration {
        version: "0004_note_images",
        sql: include_str!("../migrations/0004_note_images.sql"),
    },
];

#[derive(Debug, Error)]
pub enum MigrateError {
    #[error("schema_migrations を準備できません")]
    Prepare(#[source] RepoError),
    #[error("マイグレーション {version} に失敗しました")]
    Apply {
        version: &'static str,
        #[source]
        source: tokio_postgres::Error,
    },
}

/// まだ適用していないマイグレーションだけを、1つずつトランザクションの中で適用する。
/// 戻り値は、今回新しく適用した版の名前の一覧。
///
/// PostgreSQL は CREATE TABLE などもトランザクションの中で取り消せる。
/// だから「途中まで表ができて止まる」ことが無い。
pub async fn migrate(db: &Db) -> Result<Vec<&'static str>, MigrateError> {
    let mut client = db.client().await.map_err(MigrateError::Prepare)?;

    // 2つのアプリが同時に起動しても、マイグレーションが二重に走らないように、
    // 「アドバイザリロック」（番号で決める、アプリどうしの約束の鍵）を取る。
    // 番号は何でもよいが、ほかの用途と重ならないものにする。
    client
        .execute("SELECT pg_advisory_lock(7241001)", &[])
        .await
        .map_err(|e| MigrateError::Prepare(e.into()))?;
    let result = migrate_locked(&mut client).await;
    // 成功しても失敗しても、鍵は返す
    let unlock = client.execute("SELECT pg_advisory_unlock(7241001)", &[]).await;
    let applied = result?;
    unlock.map_err(|e| MigrateError::Prepare(e.into()))?;
    Ok(applied)
}

async fn migrate_locked(client: &mut Client) -> Result<Vec<&'static str>, MigrateError> {
    // 適用済みの版を記録する表（無ければ作る）
    client
        .batch_execute(
            "CREATE TABLE IF NOT EXISTS schema_migrations (
                version TEXT PRIMARY KEY,
                applied_at TIMESTAMPTZ NOT NULL DEFAULT now()
            )",
        )
        .await
        .map_err(|e| MigrateError::Prepare(e.into()))?;

    let rows = client
        .query("SELECT version FROM schema_migrations ORDER BY version", &[])
        .await
        .map_err(|e| MigrateError::Prepare(e.into()))?;
    let applied: Vec<String> = rows.iter().map(|row| row.get(0)).collect();

    let mut newly_applied = Vec::new();
    for migration in MIGRATIONS {
        if applied.iter().any(|v| v == migration.version) {
            continue;
        }
        let apply_error = |source| MigrateError::Apply {
            version: migration.version,
            source,
        };
        let tx = client.transaction().await.map_err(apply_error)?;
        // 途中で失敗したら、tx が片付くときに、その版の変更がすべて取り消される
        apply(&tx, migration).await.map_err(apply_error)?;
        tx.commit().await.map_err(apply_error)?;
        newly_applied.push(migration.version);
    }
    Ok(newly_applied)
}

/// 1つのマイグレーションの SQL を実行し、適用済みとして記録する
async fn apply(tx: &Transaction<'_>, migration: &Migration) -> Result<(), tokio_postgres::Error> {
    tx.batch_execute(migration.sql).await?;
    tx.execute(
        "INSERT INTO schema_migrations (version) VALUES ($1)",
        &[&migration.version],
    )
    .await?;
    Ok(())
}
