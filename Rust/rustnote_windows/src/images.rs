//! 画像を受け取って、できるだけ小さく圧縮する（WebP の形にする）。
//!
//! 画像は DB の中にしまうので、小さいほど DB もバックアップも小さく、速くなる。
//! そこで、受け取った画像を次の順番で作り直す。
//!
//! 1. 形を確かめる（JPEG・PNG・GIF・WebP だけ受け付ける）
//! 2. 読み取る。読み取る前に「縦横の上限」と「使うメモリの上限」を決めておく
//!    （小さなファイルが、読み取ると何 GB にもふくらむ「画像の爆弾」を防ぐ）
//! 3. スマホの写真の「向き」の情報（Exif）に従って、正しい向きに回す
//! 4. 長い辺が 1600 ピクセルより大きければ縮める（画面で見るには十分な大きさ）
//! 5. WebP（写真を小さくできる、今のブラウザがみな表示できる形）で保存し直す。
//!    このとき、撮った場所（GPS）などの付属の情報は捨てられる
//! 6. 一覧に出す小さな画像（サムネイル。長い辺 320 ピクセル）も作る
//!
//! どれも CPU をたくさん使う重い仕事なので、呼ぶ側は `tokio::task::spawn_blocking` で
//! 別のスレッドに任せる（第5巻 UNIT 07）。

use std::io::Cursor;

use image::{
    DynamicImage, ImageDecoder, ImageFormat, ImageReader, Limits, imageops::FilterType,
    metadata::Orientation,
};
use thiserror::Error;

/// 受け付けるファイルの大きさの上限（10 MiB）
pub const MAX_UPLOAD_BYTES: usize = 10 * 1024 * 1024;
/// 読み取ってよい縦・横の上限（ピクセル）
pub const MAX_DECODE_SIDE: u32 = 12_000;
/// 読み取るときに使ってよいメモリの上限（256 MiB）
pub const MAX_DECODE_ALLOC: u64 = 256 * 1024 * 1024;
/// 保存する画像の長い辺の上限（ピクセル）
pub const MAX_SIDE: u32 = 1600;
/// サムネイルの長い辺（ピクセル）
pub const THUMB_SIDE: u32 = 320;
/// WebP の画質（0〜100。数が小さいほど小さくなるが、ぼやける）
pub const QUALITY: f32 = 75.0;
/// サムネイルの画質（小さく表示するので、少し下げてもわからない）
pub const THUMB_QUALITY: f32 = 60.0;
/// 保存する画像の形（ブラウザに知らせる Content-Type）
pub const CONTENT_TYPE: &str = "image/webp";

/// 画像を受け付けられなかった理由
#[derive(Debug, Clone, PartialEq, Eq, Error)]
pub enum ImageError {
    #[error("画像のファイルを選んでください")]
    Empty,
    #[error("画像のファイルが大きすぎます（{max_mb} MB まで）")]
    TooLarge { max_mb: usize },
    #[error("JPEG・PNG・GIF・WebP の画像を選んでください")]
    UnsupportedFormat,
    #[error("画像の縦か横が大きすぎます（{max} ピクセルまで）")]
    TooManyPixels { max: u32 },
    #[error("画像の画素が多すぎます（読み取るのに {max_mb} MB より多くのメモリが要ります）")]
    TooBigToDecode { max_mb: u64 },
    #[error("画像を読み取れません（ファイルが壊れているかもしれません）")]
    Broken,
    #[error("画像を WebP にできませんでした")]
    Encode,
}

impl ImageError {
    /// 大きすぎて断ったのか（413 で返す）
    pub fn is_too_large(&self) -> bool {
        matches!(
            self,
            ImageError::TooLarge { .. }
                | ImageError::TooManyPixels { .. }
                | ImageError::TooBigToDecode { .. }
        )
    }
}

/// 圧縮した結果
#[derive(Debug, Clone)]
pub struct Compressed {
    /// 長い辺 1600 ピクセルまでの WebP
    pub data: Vec<u8>,
    /// 長い辺 320 ピクセルまでの WebP
    pub thumb: Vec<u8>,
    /// data の幅と高さ（ピクセル）
    pub width: u32,
    pub height: u32,
}

/// 受け取ったファイルのバイト列を、WebP の画像とサムネイルにする
pub fn compress(bytes: &[u8]) -> Result<Compressed, ImageError> {
    if bytes.is_empty() {
        return Err(ImageError::Empty);
    }
    if bytes.len() > MAX_UPLOAD_BYTES {
        return Err(ImageError::TooLarge {
            max_mb: MAX_UPLOAD_BYTES / 1024 / 1024,
        });
    }

    // 1. ファイルの先頭のバイトを見て、何の形の画像かを当てる（拡張子は信じない）
    let mut reader = ImageReader::new(Cursor::new(bytes))
        .with_guessed_format()
        .map_err(|_| ImageError::Broken)?;
    match reader.format() {
        Some(ImageFormat::Jpeg | ImageFormat::Png | ImageFormat::Gif | ImageFormat::WebP) => {}
        _ => return Err(ImageError::UnsupportedFormat),
    }

    // 2. 読み取る前に、縦横とメモリの上限を決めておく
    let mut limits = Limits::default();
    limits.max_image_width = Some(MAX_DECODE_SIDE);
    limits.max_image_height = Some(MAX_DECODE_SIDE);
    limits.max_alloc = Some(MAX_DECODE_ALLOC);
    reader.limits(limits);

    let mut decoder = reader.into_decoder().map_err(decode_error)?;
    // into_decoder は「縦と横の上限」しか確かめない（ImageReader::decode なら、読み取りに要る
    // メモリも確かめるが、向きの情報を先に読むために into_decoder を使っている）。
    // そこで、読み取りに要るメモリ（縦 × 横 × 1 画素のバイト数）を、読み取る前にここで確かめる
    if decoder.total_bytes() > MAX_DECODE_ALLOC {
        return Err(ImageError::TooBigToDecode {
            max_mb: MAX_DECODE_ALLOC / 1024 / 1024,
        });
    }
    // 3. 写真の向きの情報を先に読んでおく（読めなければ、回さない）
    let orientation = decoder.orientation().unwrap_or(Orientation::NoTransforms);
    let mut image = DynamicImage::from_decoder(decoder).map_err(decode_error)?;
    image.apply_orientation(orientation);

    // 4. 大きすぎる画像は縮める。サムネイルは、縮めた後の画像から作る（そのほうが速い）
    let main = shrink(image, MAX_SIDE);
    let thumb = shrink(main.clone(), THUMB_SIDE);

    // 5・6. WebP にする
    Ok(Compressed {
        data: encode_webp(&main, QUALITY)?,
        thumb: encode_webp(&thumb, THUMB_QUALITY)?,
        width: main.width(),
        height: main.height(),
    })
}

/// 読み取りの失敗を、利用者に見せる理由に変える
fn decode_error(error: image::ImageError) -> ImageError {
    match error {
        // 上限を超えた（大きすぎる画像・爆弾）
        image::ImageError::Limits(_) => ImageError::TooManyPixels {
            max: MAX_DECODE_SIDE,
        },
        _ => ImageError::Broken,
    }
}

/// 長い辺が side より大きければ、縦横の比を保ったまま縮める
fn shrink(image: DynamicImage, side: u32) -> DynamicImage {
    if image.width() <= side && image.height() <= side {
        return image;
    }
    // CatmullRom は、きれいさと速さの釣り合いがよい縮め方
    image.resize(side, side, FilterType::CatmullRom)
}

/// WebP にする。透明な部分がある画像は RGBA（色＋透明さ）、無い画像は RGB で渡す
fn encode_webp(image: &DynamicImage, quality: f32) -> Result<Vec<u8>, ImageError> {
    let mut config = webp::WebPConfig::new().map_err(|()| ImageError::Encode)?;
    config.quality = quality;
    // method は 0（速い）〜6（遅いが小さい）。保存は 1 回だけなので、いちばん小さくなる 6 にする
    config.method = 6;
    let (width, height) = (image.width(), image.height());
    let memory = if image.color().has_alpha() {
        let rgba = image.to_rgba8();
        webp::Encoder::from_rgba(&rgba, width, height).encode_advanced(&config)
    } else {
        let rgb = image.to_rgb8();
        webp::Encoder::from_rgb(&rgb, width, height).encode_advanced(&config)
    };
    memory.map(|m| m.to_vec()).map_err(|_| ImageError::Encode)
}

#[cfg(test)]
mod tests {
    use super::*;
    use image::{ImageBuffer, Rgb, Rgba};

    /// 試し用の画像を PNG のバイト列で作る（色が少しずつ変わる模様）
    fn png(width: u32, height: u32, alpha: bool) -> Vec<u8> {
        let mut out = Cursor::new(Vec::new());
        if alpha {
            let img = ImageBuffer::from_fn(width, height, |x, y| {
                Rgba([(x % 256) as u8, (y % 256) as u8, 128, if x < width / 2 { 255 } else { 0 }])
            });
            img.write_to(&mut out, ImageFormat::Png).unwrap();
        } else {
            let img = ImageBuffer::from_fn(width, height, |x, y| {
                Rgb([(x % 256) as u8, (y % 256) as u8, ((x + y) % 256) as u8])
            });
            img.write_to(&mut out, ImageFormat::Png).unwrap();
        }
        out.into_inner()
    }

    #[test]
    fn big_image_is_shrunk_and_becomes_webp() {
        let compressed = compress(&png(3200, 2400, false)).unwrap();
        // 長い辺が 1600 に縮み、縦横の比（4:3）は保たれる
        assert_eq!((compressed.width, compressed.height), (1600, 1200));
        // WebP のファイルは「RIFF」で始まり、8 バイト目から「WEBP」が続く
        assert_eq!(&compressed.data[0..4], b"RIFF");
        assert_eq!(&compressed.data[8..12], b"WEBP");
        assert!(compressed.thumb.len() < compressed.data.len());
    }

    #[test]
    fn small_image_keeps_its_size() {
        let compressed = compress(&png(200, 100, true)).unwrap();
        assert_eq!((compressed.width, compressed.height), (200, 100));
    }

    #[test]
    fn empty_and_unknown_files_are_rejected() {
        assert_eq!(compress(&[]).unwrap_err(), ImageError::Empty);
        assert_eq!(
            compress(b"hello, this is not an image").unwrap_err(),
            ImageError::UnsupportedFormat
        );
    }

    /// 縦横だけを決めた PNG の「頭の部分」を作る（画素のデータは入っていない）。
    /// 読み取る前に断られるかを試すのに使う（本物の画像を作ると、何百 MB も要るため）
    fn png_header_only(width: u32, height: u32) -> Vec<u8> {
        // PNG の各部分（チャンク）の終わりに付ける、壊れていないかの確かめの数（CRC-32）
        fn crc32(bytes: &[u8]) -> u32 {
            let mut crc = 0xFFFF_FFFF_u32;
            for &byte in bytes {
                crc ^= u32::from(byte);
                for _ in 0..8 {
                    crc = if crc & 1 == 1 { (crc >> 1) ^ 0xEDB8_8320 } else { crc >> 1 };
                }
            }
            !crc
        }
        // チャンク = 長さ（4 バイト）＋ 種類（4 文字）＋ 中身 ＋ CRC（4 バイト）
        fn chunk(out: &mut Vec<u8>, kind: &[u8; 4], data: &[u8]) {
            out.extend_from_slice(&u32::try_from(data.len()).unwrap().to_be_bytes());
            let mut body = kind.to_vec();
            body.extend_from_slice(data);
            out.extend_from_slice(&body);
            out.extend_from_slice(&crc32(&body).to_be_bytes());
        }
        let mut out = b"\x89PNG\r\n\x1a\n".to_vec();
        let mut ihdr = Vec::new();
        ihdr.extend_from_slice(&width.to_be_bytes());
        ihdr.extend_from_slice(&height.to_be_bytes());
        // 1 色 8 ビット・RGB（2）・圧縮の方法 0・フィルターの方法 0・飛び越し走査なし
        ihdr.extend_from_slice(&[8, 2, 0, 0, 0]);
        chunk(&mut out, b"IHDR", &ihdr);
        // 空のデータを zlib で包んだ物（画素は 1 つも入っていない）
        chunk(&mut out, b"IDAT", &[0x78, 0x9c, 0x03, 0x00, 0x00, 0x00, 0x00, 0x01]);
        chunk(&mut out, b"IEND", &[]);
        out
    }

    #[test]
    fn memory_limit_is_checked_before_decoding() {
        // 12000 x 12000 の RGB は、縦も横も上限（12000）の中だが、
        // 読み取ると 12000 x 12000 x 3 = 432,000,000 バイト（約 412 MiB）になる
        let error = compress(&png_header_only(12_000, 12_000)).unwrap_err();
        assert!(error.is_too_large(), "大きすぎる画像として断られませんでした: {error:?}");
        assert_eq!(error, ImageError::TooBigToDecode { max_mb: 256 });
    }

    #[test]
    fn too_many_pixels_are_rejected_before_decoding() {
        // 13000 x 10 の画像は、ファイルは小さくても、縦横の上限（12000）を超える
        let error = compress(&png(13_000, 10, false)).unwrap_err();
        assert_eq!(error, ImageError::TooManyPixels { max: MAX_DECODE_SIDE });
        assert!(error.is_too_large());
    }
}
