//! ユーザーの保存と検索。
//!
//! ユーザーは、Windows のログインが通ったときに初めて作られる（申し込みの画面は無い）。

use async_trait::async_trait;
use tokio_postgres::Row;

use super::invalid_data;
use crate::db::Db;
use crate::domain::{User, UserId, WindowsAccount};
use crate::error::RepoError;

/// ユーザーの保存先に求める約束
#[async_trait]
pub trait UserRepository {
    /// Windows のアカウントのユーザーを探し、いなければ作る。最後にログインした日時も更新する
    async fn upsert_by_account(&self, account: &WindowsAccount) -> Result<User, RepoError>;

    /// Windows のアカウントでユーザーを探す（いなければ None）
    async fn find_by_account(&self, account: &WindowsAccount) -> Result<Option<User>, RepoError>;
}

/// PostgreSQL に保存する実装
pub struct PgUserRepository {
    db: Db,
}

impl PgUserRepository {
    pub fn new(db: Db) -> Self {
        Self { db }
    }
}

#[async_trait]
impl UserRepository for PgUserRepository {
    async fn upsert_by_account(&self, account: &WindowsAccount) -> Result<User, RepoError> {
        let client = self.db.client().await?;
        // ON CONFLICT … DO UPDATE: 同じ account_key の行が既にあれば、追加の代わりに更新する。
        // 「探して、無ければ追加」を 1 つの SQL で行うので、同じ人が同時にログインしても二重にならない
        let row = client
            .query_one(
                "INSERT INTO users (account_key, account_name) VALUES ($1, $2)
                 ON CONFLICT (account_key)
                 DO UPDATE SET account_name = EXCLUDED.account_name, last_login_at = now()
                 RETURNING id, account_name",
                &[&account.key(), &account.as_str()],
            )
            .await?;
        row_to_user(&row)
    }

    async fn find_by_account(&self, account: &WindowsAccount) -> Result<Option<User>, RepoError> {
        let client = self.db.client().await?;
        let row = client
            .query_opt(
                "SELECT id, account_name FROM users WHERE account_key = $1",
                &[&account.key()],
            )
            .await?;
        row.as_ref().map(row_to_user).transpose()
    }
}

/// 行（id, account_name）を User に変える。sessions.rs からも使う
pub(super) fn row_to_user(row: &Row) -> Result<User, RepoError> {
    let id = UserId::new(row.try_get::<_, i64>(0)?).map_err(|e| invalid_data("users.id", e))?;
    let account = WindowsAccount::parse(&row.try_get::<_, String>(1)?)
        .map_err(|e| invalid_data("users.account_name", e))?;
    Ok(User { id, account })
}
