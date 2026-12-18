//! サービスで動かすときに、ログ（eprintln! で書いた文）をファイルに残す。
//!
//! サービスには、文字を表示する画面（コンソール）が無い。そのままでは eprintln! の文は
//! どこにも残らない。そこで「標準エラー出力」（eprintln! の書き先）を、パイプ（管）に
//! つなぎかえる。パイプの反対側は別のスレッドが読み、1 行ずつ日時を付けてファイルに書く。
//!
//! ```text
//! eprintln!("…") ──▶ 標準エラー出力 ══パイプ══▶ ログのスレッド ──▶ logs\rustnote.log
//!                                                  （行の先頭に日時を付ける）
//! ```

use std::fs::{self, OpenOptions};
use std::io::{self, BufRead, BufReader, Write};
use std::os::windows::io::AsRawHandle;
use std::path::Path;

use windows_sys::Win32::System::Console::{STD_ERROR_HANDLE, SetStdHandle};
use windows_sys::Win32::System::SystemInformation::GetLocalTime;

/// ログのファイルがこれより大きくなったら、起動のときに古いほうへ回す（10 MiB）
const ROTATE_BYTES: u64 = 10 * 1024 * 1024;

/// 標準エラー出力を、`dir\rustnote.log` に書くようにつなぎかえる
pub fn redirect_stderr(dir: &Path) -> io::Result<()> {
    fs::create_dir_all(dir)?;
    let path = dir.join("rustnote.log");
    // 大きくなりすぎたら rustnote.1.log に名前を変える（前の rustnote.1.log は消える）
    if fs::metadata(&path).map(|m| m.len() > ROTATE_BYTES).unwrap_or(false) {
        fs::rename(&path, dir.join("rustnote.1.log"))?;
    }
    let mut file = OpenOptions::new().create(true).append(true).open(&path)?;

    let (reader, writer) = io::pipe()?;
    // SAFETY: writer はこのプロセスが終わるまで開いたままにする（下の forget）ので、
    // 標準エラー出力の行き先として渡してよい
    let ok = unsafe { SetStdHandle(STD_ERROR_HANDLE, writer.as_raw_handle()) };
    if ok == 0 {
        return Err(io::Error::last_os_error());
    }
    // writer を片付けると、パイプの書き込み口が閉じてしまうので、わざと片付けない
    std::mem::forget(writer);

    std::thread::Builder::new()
        .name("log-writer".to_string())
        .spawn(move || {
            for line in BufReader::new(reader).lines() {
                let line = line.unwrap_or_else(|e| format!("（ログの行を読めません: {e}）"));
                let _ = writeln!(file, "{} {line}", now_local());
            }
        })?;
    Ok(())
}

/// 今の日時（Windows の設定の時刻。日本なら日本時間）を「2026-12-19 10:15:30.123」の形で
pub fn now_local() -> String {
    // SAFETY: GetLocalTime は、渡した入れ物に今の日時を書くだけ
    let t = unsafe {
        let mut t = std::mem::zeroed();
        GetLocalTime(&mut t);
        t
    };
    format!(
        "{:04}-{:02}-{:02} {:02}:{:02}:{:02}.{:03}",
        t.wYear, t.wMonth, t.wDay, t.wHour, t.wMinute, t.wSecond, t.wMilliseconds
    )
}
