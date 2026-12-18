//! POST /notes/{id}/images/{image_id}/delete : 画像を消し、303 でノートの詳細へ。
//! 他人の画像・無い画像は 404。

use topcoat::{
    Result,
    context::Cx,
    router::{error::see_other, href, page},
};

use super::image_id;
use crate::auth::require_user;
use crate::error::AppError;
use crate::flash::{self, Flash};
use crate::routes::notes::id::id;
use crate::state::app_state;

#[page(POST)]
pub async fn delete_image(cx: &Cx) -> Result<()> {
    let user = require_user(cx).await?;
    let note_id = *id(cx)?;
    let image_id = *image_id(cx)?;
    app_state(cx)
        .images
        .delete(user.id, note_id, image_id)
        .await
        .map_err(AppError::from)?;
    flash::set(cx, Flash::ImageDeleted);
    Err(see_other(href!(crate::routes::notes::id::show, id: note_id).resolve(cx)).into())
}
