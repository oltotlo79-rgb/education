//! 画像を、RustNote と同じ方法で縮めて、大きさを比べる。
//!
//! 使い方: cargo run --release --example compress -- <画像のファイル> [<画像のファイル> ...]
//! 縮めた画像は、target\compress\ に .webp で保存する（ブラウザで開いて見比べられる）

use std::path::Path;
use std::time::Instant;

use rustnote::images;

fn main() -> anyhow::Result<()> {
    let files: Vec<String> = std::env::args().skip(1).collect();
    if files.is_empty() {
        anyhow::bail!("縮める画像のファイルを指定してください");
    }
    let out_dir = Path::new("target").join("compress");
    std::fs::create_dir_all(&out_dir)?;

    for file in &files {
        let bytes = std::fs::read(file)?;
        let started = Instant::now();
        let result = images::compress(&bytes);
        let elapsed = started.elapsed();
        let name = Path::new(file).file_name().unwrap_or_default().to_string_lossy();
        match result {
            Ok(c) => {
                let (w, h) = image::ImageReader::new(std::io::Cursor::new(&bytes))
                    .with_guessed_format()?
                    .into_dimensions()?;
                println!("{name}");
                println!("  元の画像    : {w}×{h}  {:>9} バイト", bytes.len());
                println!(
                    "  縮めた画像  : {}×{}  {:>9} バイト（元の {:.1}%）",
                    c.width,
                    c.height,
                    c.data.len(),
                    c.data.len() as f64 * 100.0 / bytes.len() as f64
                );
                println!("  サムネイル  :            {:>9} バイト", c.thumb.len());
                println!("  かかった時間: {:.2} 秒", elapsed.as_secs_f64());
                let stem = Path::new(file).file_stem().unwrap_or_default().to_string_lossy();
                std::fs::write(out_dir.join(format!("{stem}.webp")), &c.data)?;
                std::fs::write(out_dir.join(format!("{stem}_thumb.webp")), &c.thumb)?;
            }
            Err(e) => println!("{name}: 縮められません: {e}"),
        }
    }
    Ok(())
}
