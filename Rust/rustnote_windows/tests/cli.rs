//! rustnote.exe を、引数を付けて動かすテスト（サーバーは起動しない）

use std::process::Command;

/// `rustnote.exe service` を手で打ったときは、画面（標準エラー出力）に理由が出る。
/// （ログのファイルにだけ書いて、画面には何も出ない、ということがない）
#[test]
fn service_command_by_hand_explains_on_console() {
    let output = Command::new(env!("CARGO_BIN_EXE_rustnote"))
        .arg("service")
        .output()
        .expect("rustnote.exe を起動できません");
    assert!(!output.status.success(), "手で打ったのに、成功で終わりました");
    let stderr = String::from_utf8_lossy(&output.stderr);
    assert!(stderr.contains("サービスとして起動できません"), "画面に出た文: {stderr:?}");
}

/// 知らないコマンドは、使えるコマンドを示して止まる
#[test]
fn unknown_command_is_rejected() {
    let output = Command::new(env!("CARGO_BIN_EXE_rustnote"))
        .arg("serve")
        .output()
        .expect("rustnote.exe を起動できません");
    assert!(!output.status.success());
    let stderr = String::from_utf8_lossy(&output.stderr);
    assert!(stderr.contains("知らないコマンドです: serve"), "画面に出た文: {stderr:?}");
}
