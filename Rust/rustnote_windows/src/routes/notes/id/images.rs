//! POST /notes/{id}/images : 画像を受け取り、圧縮して DB に保存し、303 でノートの詳細へ。
//!
//! フォームは `enctype="multipart/form-data"`（ファイルを送れる形）で送られてくる。
//! Topcoat が一度に受け取る大きさの上限は、既定で 2 MiB。このページだけ 11 MiB に上げる
//! （画像の上限 10 MiB と、フォームの区切りなどの分）。

pub mod image_id;

use topcoat::{
    Error, Result,
    context::Cx,
    router::{
        BodyLimit,
        content::multipart::Multipart,
        error::{ContentTooLargeError, see_other},
        href, page,
    },
};

use super::id;
use crate::auth::require_user;
use crate::domain::{NewImage, clean_file_name};
use crate::error::AppError;
use crate::flash::{self, Flash};
use crate::images::{self, ImageError, MAX_UPLOAD_BYTES};
use crate::state::app_state;

/// このページが受け取るリクエストの本文の上限（画像 10 MiB ＋ 1 MiB の余裕）
pub const UPLOAD_BODY_LIMIT: usize = MAX_UPLOAD_BYTES + 1024 * 1024;

#[page(POST, with(BodyLimit::max(UPLOAD_BODY_LIMIT)))]
pub async fn upload(cx: &Cx, mut multipart: Multipart) -> Result<()> {
    let user = require_user(cx).await?;
    let note_id = *id(cx)?;

    // 1. フォームの欄を順番に読み、name="image" の欄（ファイル）を探す
    let mut file = None;
    while let Some(field) = multipart.next_field().await.map_err(too_large_to_image_error)? {
        if field.name() == Some("image") {
            let file_name = clean_file_name(field.file_name().unwrap_or(""));
            let bytes = field.bytes().await.map_err(too_large_to_image_error)?;
            file = Some((file_name, bytes));
            break;
        }
    }
    let Some((file_name, bytes)) = file else {
        return Err(AppError::from(ImageError::Empty).into());
    };
    let original_bytes = bytes.len();

    // 2. 圧縮は CPU を使う重い仕事なので、別のスレッドに任せる（第5巻 UNIT 07）
    let compressed = tokio::task::spawn_blocking(move || images::compress(&bytes))
        .await
        .map_err(AppError::internal)?
        .map_err(AppError::from)?;
    eprintln!(
        "[image] {file_name}: {original_bytes} バイト → {} バイト（{}x{}、サムネイル {} バイト）",
        compressed.data.len(),
        compressed.width,
        compressed.height,
        compressed.thumb.len()
    );

    // 3. DB に保存する（他人のノート・無いノートなら 404、数の上限なら 413）
    let image = NewImage {
        file_name,
        original_bytes,
        compressed,
    };
    app_state(cx)
        .images
        .insert(user.id, note_id, &image)
        .await
        .map_err(AppError::from)?;

    flash::set(cx, Flash::ImageAdded);
    Err(see_other(href!(super::show, id: note_id).resolve(cx)).into())
}

/// フォームを読んでいる途中のエラーを、利用者に見せる形に変える。
/// 本文が上限（UPLOAD_BODY_LIMIT）を超えると、Topcoat は ContentTooLargeError を返す。
/// そのままだと「content too large」という英語の文字だけの返事になるので、
/// ほかの「大きすぎる画像」と同じ、日本語の説明の入ったエラーの画面（413）にする
fn too_large_to_image_error(error: Error) -> Error {
    if error.is::<ContentTooLargeError>() {
        AppError::from(ImageError::TooLarge {
            max_mb: MAX_UPLOAD_BYTES / 1024 / 1024,
        })
        .into()
    } else {
        error
    }
}
