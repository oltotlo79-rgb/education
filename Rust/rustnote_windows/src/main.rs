//! RustNote（Windows 仮想サーバー版）の入口。
//!
//! 使い方:
//! - `rustnote.exe`          … コンソールで動かす（Ctrl+C で止まる）。開発と、動作の確かめに使う
//! - `rustnote.exe service`  … Windows のサービスとして動かす（sc.exe create で登録したときの形）
//! - `rustnote.exe selftest` … Windows の認証（SSPI）が、このパソコンで使えるかを確かめる

use anyhow::Context;
use rustnote::{app, server, service, windows_auth};

fn main() -> anyhow::Result<()> {
    let command = std::env::args().nth(1).unwrap_or_default();
    match command.as_str() {
        "service" => {
            // まず、Windows のサービスの仕組み（SCM）につなぐ。ログのファイルの準備は、
            // SCM から本当に起動されたときだけ、service.rs の中で行う。
            // 手で `rustnote.exe service` と打ったときは、ここですぐ失敗し、理由がこの画面に出る
            service::run().context(
                "サービスとして起動できません（sc.exe から起動されたときだけ使えます。手で動かすときは、引数なしの rustnote.exe を使います）",
            )?;
            Ok(())
        }
        "selftest" => selftest(),
        "" => {
            let env_file = app::load_env_file()?;
            eprintln!("設定ファイル: {env_file:?}");
            let runtime = tokio::runtime::Builder::new_multi_thread().enable_all().build()?;
            runtime.block_on(app::run(server::ctrl_c()))
        }
        other => anyhow::bail!("知らないコマンドです: {other}（service か selftest を指定できます）"),
    }
}

/// 自分自身に、今ログインしている Windows のアカウントで名乗ってみる
fn selftest() -> anyhow::Result<()> {
    use windows_auth::{ClientContext, ServerContext, ServerCredentials, Step};

    let target = std::env::args().nth(2).unwrap_or_else(|| "HTTP/localhost".to_string());
    println!("サーバーの名前（SPN）: {target}");
    let server_credentials = ServerCredentials::acquire()?;
    let mut server = ServerContext::default();
    let mut client = ClientContext::new(&target)?;
    let mut from_server = Vec::new();
    for round in 1..=4 {
        let to_server = match client.initialize(&from_server)? {
            Step::Continue(token) | Step::Done(token) => token,
        };
        println!("{round} 往復目: ブラウザ役 → サーバー役 {} バイト", to_server.len());
        match server.accept(&server_credentials, &to_server)? {
            Step::Continue(token) => {
                println!("{round} 往復目: サーバー役 → ブラウザ役 {} バイト（続きがあります）", token.len());
                from_server = token;
            }
            Step::Done(token) => {
                println!("{round} 往復目: 認証できました（最後の返事 {} バイト）", token.len());
                println!("Windows が教えてくれた名前: {}", server.user_name()?);
                return Ok(());
            }
        }
    }
    anyhow::bail!("4 往復しても終わりませんでした")
}
