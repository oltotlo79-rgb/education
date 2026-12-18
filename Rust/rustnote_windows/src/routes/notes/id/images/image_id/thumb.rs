//! GET /notes/{id}/images/{image_id}/thumb : サムネイルを返す

use topcoat::{Result, context::Cx, router::route};

use super::{ImageHeaders, send_image};

#[route(GET)]
pub async fn show_thumb(cx: &Cx) -> Result<(ImageHeaders, Vec<u8>)> {
    send_image(cx, true).await
}
