//! GET  /notes/{id}/images/{image_id}        : 画像（長い辺 1600 ピクセルまで）を返す
//! GET  /notes/{id}/images/{image_id}/thumb  : サムネイル（長い辺 320 ピクセルまで）を返す（thumb.rs）
//! POST /notes/{id}/images/{image_id}/delete : 画像を消す（delete.rs）
//!
//! 画像の中身は、一度保存したら変わらない（変えたいときは、消して足し直す）。
//! そこでブラウザに「1 年間、手元に取っておいてよい」と伝え、同じ画像を何度も DB から読まないようにする。
//! `private` は「この人のブラウザだけ（途中の共有のキャッシュには置かない）」という意味。

pub mod delete;
pub mod thumb;

use topcoat::{
    Result,
    context::Cx,
    router::{
        error::not_found,
        header::{self, HeaderName, HeaderValue},
        module_param, route,
    },
};

use super::super::id;
use crate::auth::require_user;
use crate::domain::ImageId;
use crate::error::AppError;
use crate::state::app_state;

// URL の {image_id} を ImageId に変換する。image_id(cx) で読める
module_param!(pub image_id: ImageId else not_found);

/// 画像を返すときに付けるヘッダー
pub type ImageHeaders = [(HeaderName, HeaderValue); 3];

/// 画像の中身を読んで、ヘッダーと一緒に返す（本体とサムネイルで共通）
pub async fn send_image(cx: &Cx, thumb: bool) -> Result<(ImageHeaders, Vec<u8>)> {
    let user = require_user(cx).await?;
    let note_id = *id(cx)?;
    let image_id = *image_id(cx)?;
    let image = app_state(cx)
        .images
        .bytes(user.id, note_id, image_id, thumb)
        .await
        .map_err(AppError::from)?
        // 画像はページ（#[page]）ではなく #[route] なので、レイアウトのエラー画面を通らない。
        // Topcoat の not_found()（404 の印）で返す。AppError::NotFound のままだと 500 になる
        .ok_or_else(not_found)?;
    let content_type = HeaderValue::from_str(&image.content_type).map_err(AppError::internal)?;
    Ok((
        [
            (header::CONTENT_TYPE, content_type),
            (
                header::CACHE_CONTROL,
                HeaderValue::from_static("private, max-age=31536000, immutable"),
            ),
            // ブラウザに「中身から形を推測しないで、Content-Type のとおりに扱って」と伝える
            (
                header::X_CONTENT_TYPE_OPTIONS,
                HeaderValue::from_static("nosniff"),
            ),
        ],
        image.bytes,
    ))
}

#[route(GET)]
pub async fn show_image(cx: &Cx) -> Result<(ImageHeaders, Vec<u8>)> {
    send_image(cx, false).await
}
