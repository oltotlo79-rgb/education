//! サービスのログ（logfile.rs）の動きを、サービスにしないで試す。
//!
//! 使い方: `cargo run --example logfile_demo -- <ログのフォルダ>`
//!
//! 標準エラー出力を `<ログのフォルダ>\rustnote.log` につなぎかえてから、3 行を書く。
//! 画面には何も出ず、ファイルに日時付きで残る。ファイルが 10 MiB を超えていたら、
//! 先に rustnote.1.log へ名前が変わる。

use std::path::PathBuf;
use std::time::Duration;

fn main() -> std::io::Result<()> {
    let dir = std::env::args()
        .nth(1)
        .map(PathBuf::from)
        .expect("ログのフォルダを指定してください");
    println!("ここから先の eprintln! は、{}\\rustnote.log に書かれます", dir.display());
    rustnote::logfile::redirect_stderr(&dir)?;
    eprintln!("[demo] 1 行目");
    eprintln!("[demo] 2 行目（複数行のエラーは、行ごとに日時が付きます）\n  続きの行");
    // ログのスレッドが書き終わるのを、少しだけ待つ
    std::thread::sleep(Duration::from_millis(300));
    println!("書き終わりました");
    Ok(())
}
