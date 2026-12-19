//! Windows のサービスとして動かす。
//!
//! サービスは、だれもログインしていなくても、Windows の起動と一緒に動き始めるプログラム。
//! Windows の「サービス コントロール マネージャー」（SCM）が、起動・停止を指示してくる。
//!
//! `rustnote.exe service` と引数を付けて起動されたとき（サービスとして登録したとき）にだけ、
//! ここの `run` が使われる。手で `rustnote.exe` と打ったとき（コンソール）は使われない。

use std::ffi::OsString;
use std::sync::Mutex;
use std::time::Duration;

use anyhow::Context;
use tokio::sync::oneshot;
use windows_service::{
    define_windows_service,
    service::{
        ServiceControl, ServiceControlAccept, ServiceExitCode, ServiceState, ServiceStatus,
        ServiceType,
    },
    service_control_handler::{self, ServiceControlHandlerResult},
    service_dispatcher,
};

/// サービスの名前（sc.exe create で登録するときの名前と同じにする）
pub const SERVICE_NAME: &str = "RustNote";

/// SCM に「このプロセスはサービスです」と伝え、SCM からの指示を待つ。
/// サービスが止まるまで戻らない
pub fn run() -> windows_service::Result<()> {
    service_dispatcher::start(SERVICE_NAME, ffi_service_main)
}

// SCM から呼ばれる入口（C の形の関数）を作り、service_main につなぐ
define_windows_service!(ffi_service_main, service_main);

fn service_main(_arguments: Vec<OsString>) {
    if let Err(error) = run_service() {
        eprintln!("[service] サービスが失敗で止まりました: {error:#}");
    }
}

fn run_service() -> anyhow::Result<()> {
    // SCM の「止めて」を、tokio の世界に知らせるための 1 回だけの channel
    let (stop_tx, stop_rx) = oneshot::channel::<()>();
    let stop_tx = Mutex::new(Some(stop_tx));

    let status_handle = service_control_handler::register(SERVICE_NAME, move |control| {
        match control {
            // 「止めて」「Windows を終わります」が来たら、止める合図を送る
            ServiceControl::Stop | ServiceControl::Shutdown => {
                if let Some(tx) = stop_tx.lock().unwrap_or_else(|e| e.into_inner()).take() {
                    let _ = tx.send(());
                }
                ServiceControlHandlerResult::NoError
            }
            // 「生きてる？」の問い合わせ
            ServiceControl::Interrogate => ServiceControlHandlerResult::NoError,
            _ => ServiceControlHandlerResult::NotImplemented,
        }
    })?;

    let set_state = |state: ServiceState, accept: ServiceControlAccept, wait: Duration| {
        status_handle.set_service_status(ServiceStatus {
            service_type: ServiceType::OWN_PROCESS,
            current_state: state,
            controls_accepted: accept,
            exit_code: ServiceExitCode::Win32(0),
            checkpoint: 0,
            wait_hint: wait,
            process_id: None,
        })
    };

    // 「動いています。止めて・終わりますの指示を受け付けます」と SCM に伝える
    set_state(
        ServiceState::Running,
        ServiceControlAccept::STOP | ServiceControlAccept::SHUTDOWN,
        Duration::ZERO,
    )?;

    // ログの準備と設定の読み込みに失敗しても、下で「止まりました」を SCM に伝えてから終わる
    let result = prepare().and_then(|()| {
        let runtime = tokio::runtime::Builder::new_multi_thread().enable_all().build()?;
        runtime.block_on(crate::app::run(async {
            let _ = stop_rx.await;
            eprintln!("[service] Windows から「止めて」の指示が来ました");
        }))
    });

    // 「止まりました」と SCM に伝える（伝えないと、SCM は止まるのを待ち続ける）
    let exit_code = if result.is_ok() { 0 } else { 1 };
    status_handle.set_service_status(ServiceStatus {
        service_type: ServiceType::OWN_PROCESS,
        current_state: ServiceState::Stopped,
        controls_accepted: ServiceControlAccept::empty(),
        exit_code: ServiceExitCode::Win32(exit_code),
        checkpoint: 0,
        wait_hint: Duration::ZERO,
        process_id: None,
    })?;
    result
}

/// サービスとして起動されたときの準備: 実行ファイルのフォルダに移り、ログをファイルに書くようにし、
/// 設定ファイル（rustnote.env）を読む
fn prepare() -> anyhow::Result<()> {
    // サービスは C:\Windows\System32 で起動されるので、実行ファイルのフォルダに移る
    let dir = crate::app::exe_dir().context("実行ファイルの場所が分かりません")?;
    std::env::set_current_dir(&dir).context("実行ファイルのフォルダに移れません")?;
    crate::logfile::redirect_stderr(&dir.join("logs")).context("ログのファイルを開けません")?;
    let env_file = crate::app::load_env_file()?;
    eprintln!("[service] 起動します（設定ファイル: {env_file:?}）");
    Ok(())
}
