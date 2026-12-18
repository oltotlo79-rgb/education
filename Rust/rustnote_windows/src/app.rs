//! 起動の手順（コンソールで動かすときも、サービスで動かすときも同じ）。

use std::future::Future;
use std::path::PathBuf;

use anyhow::Context;
use topcoat::asset::AssetBundle;

use crate::config::Config;
use crate::db::{self, Db};
use crate::routes;
use crate::server;
use crate::state::AppState;
use crate::windows_auth::WindowsAuth;

/// 設定を読み、DB を準備し、`shutdown` が終わるまでサーバーを動かす
pub async fn run(shutdown: impl Future<Output = ()>) -> anyhow::Result<()> {
    let config = Config::from_env().context("設定を読み込めませんでした")?;

    // CSS などのアセットの束は、実行ファイルと同じフォルダの assets\ から読む
    let assets = AssetBundle::load().context(
        "アセットの束（実行ファイルの隣の assets\\）がありません。`topcoat asset bundle --release` で作り、実行ファイルと一緒に置いてください",
    )?;

    let db = Db::open(&config).context("DB の設定を読み取れませんでした")?;
    db.ping()
        .await
        .with_context(|| format!("PostgreSQL（{}）に接続できませんでした", config.database_url))?;
    let applied = db::migrate(&db)
        .await
        .context("マイグレーションに失敗しました")?;
    for version in &applied {
        eprintln!("マイグレーションを適用しました: {version}");
    }

    let windows_auth = WindowsAuth::new(config.allowed_group.clone())?;
    match &config.allowed_group {
        Some(group) => eprintln!("使ってよいグループ: {group}"),
        None => eprintln!("使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）"),
    }

    let router = routes::build_router(AppState::new(db, windows_auth), assets);
    server::run(&config, router, shutdown).await
}

/// 実行ファイルがあるフォルダ
pub fn exe_dir() -> std::io::Result<PathBuf> {
    let exe = std::env::current_exe()?;
    Ok(exe.parent().map(PathBuf::from).unwrap_or_default())
}

/// 設定ファイルを読み、中身を環境変数にする。読んだファイルの場所を返す（無ければ None）。
/// 1. 実行ファイルと同じフォルダの rustnote.env（本番・サービス）
/// 2. 今いるフォルダの .env（開発）
///
/// ファイルはあるのに書き方が違う行があると、エラーにして止める（黙って途中までしか読まないと、
/// 「設定したはずの値が使われない」原因を探しにくいため）。
/// 例: `TLS_PFX_PATH=C:\RustNote\server.pfx` は、`\` が「特別な文字の始まり」と読まれて失敗する。
/// Windows のパスは `'C:\RustNote\server.pfx'` のように ' で囲むか、`C:/RustNote/server.pfx` と書く
pub fn load_env_file() -> anyhow::Result<Option<PathBuf>> {
    let mut candidates = Vec::new();
    if let Ok(dir) = exe_dir() {
        candidates.push(dir.join("rustnote.env"));
    }
    candidates.push(PathBuf::from(".env"));
    for path in candidates {
        match dotenvy::from_path(&path) {
            Ok(()) => return Ok(Some(path)),
            Err(dotenvy::Error::Io(error)) if error.kind() == std::io::ErrorKind::NotFound => continue,
            Err(dotenvy::Error::LineParse(line, _)) => anyhow::bail!(
                "設定ファイル {} の中の「{line}」を読めません（Windows のパスは ' で囲んでください）",
                path.display()
            ),
            Err(error) => {
                return Err(anyhow::Error::new(error)
                    .context(format!("設定ファイル {} を読めません", path.display())));
            }
        }
    }
    Ok(None)
}
