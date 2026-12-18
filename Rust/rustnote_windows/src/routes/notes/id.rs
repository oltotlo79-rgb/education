//! GET /notes/{id} : ノートの詳細（付けた画像の一覧と、画像を足すフォームも出す）。
//!
//! `module_param!` でこのモジュールの URL の区切りを `{id}` にし、
//! 文字列を `NoteId`（1 以上の数）に変換する。数字でない・0 以下なら 404。
//! 他人のノートも 404（「ある」こと自体を知らせないため、403 にはしない）。

pub mod delete;
pub mod edit;
pub mod images;
pub mod toggle;

use topcoat::{
    Result,
    context::Cx,
    router::{href, module_param, page},
    view::{View, view},
};

use crate::auth::require_user;
use crate::domain::{MAX_IMAGES_PER_NOTE, Note, NoteId, NoteImage, UserId};
use crate::error::AppError;
use crate::flash;
use crate::state::app_state;
use crate::views::flash_banner;

// URL の {id} を NoteId に変換する。同じ名前の関数 `id` ができ、id(cx) で読める。
// 変換に失敗したら NotFoundError（404）になる。
module_param!(pub id: NoteId else not_found);

/// 自分のノートを探す。無い・他人のノートなら AppError::NotFound（404）
pub async fn find_own_note(cx: &Cx, owner: UserId, id: NoteId) -> Result<Note, AppError> {
    app_state(cx)
        .notes
        .find(owner, id)
        .await?
        .ok_or(AppError::NotFound)
}

#[page]
pub async fn show(cx: &Cx) -> Result<impl View> {
    let user = require_user(cx).await?;
    let id = *id(cx)?;
    let note = find_own_note(cx, user.id, id).await?;
    let images = app_state(cx)
        .images
        .list(user.id, id)
        .await
        .map_err(AppError::from)?;
    let can_add = (images.len() as i64) < MAX_IMAGES_PER_NOTE;
    let flash = flash::take(cx);

    Ok(view! {
        flash_banner(flash: flash)
        <article class=(if note.done { "note done" } else { "note" })>
            <h1>(note.title)</h1>
            <p class="meta">
                if note.done {
                    <span class="badge">"完了"</span>
                }
                "作成: "
                (note.created_at)
                " ／ 更新: "
                (note.updated_at)
            </p>
            // 本文は自動でエスケープされる。改行は CSS（white-space: pre-wrap）で表示する
            <div class="note-body">(note.body)</div>
        </article>

        <section class="note-images">
            <h2>"画像"</h2>
            if images.is_empty() {
                <p class="meta">"まだ画像はありません。"</p>
            } else {
                <ul class="image-grid">
                    #[key(image.id.get())]
                    for image in images.clone() {
                        <li>
                            <a href=(href!(images::image_id::show_image, id: id, images::image_id: image.id))>
                                <img
                                    src=(href!(images::image_id::thumb::show_thumb, id: id, images::image_id: image.id))
                                    alt=(image.file_name.clone())
                                    loading="lazy"
                                >
                            </a>
                            <p class="meta">(image_caption(&image))</p>
                            <form
                                method="post"
                                action=(href!(images::image_id::delete::delete_image, id: id, images::image_id: image.id))
                            >
                                <button type="submit" class="danger">"画像を削除"</button>
                            </form>
                        </li>
                    }
                </ul>
            }
            if can_add {
                <form
                    method="post"
                    action=(href!(images::upload, id: id))
                    enctype="multipart/form-data"
                    class="upload-form"
                >
                    <label for="image">"画像を追加（JPEG・PNG・GIF・WebP、10 MB まで）"</label>
                    <input
                        id="image"
                        name="image"
                        type="file"
                        accept="image/jpeg,image/png,image/gif,image/webp"
                        required=""
                    >
                    <button type="submit">"追加"</button>
                </form>
            } else {
                <p class="meta">"1つのノートに付けられる画像は 10 枚までです。"</p>
            }
        </section>

        <div class="note-actions">
            <a class="button" href=(href!(edit::edit_page, id: id))>"編集"</a>
            <form method="post" action=(href!(toggle::toggle, id: id))>
                <button type="submit" class="secondary">
                    if note.done {
                        "未完了に戻す"
                    } else {
                        "完了にする"
                    }
                </button>
            </form>
            <form method="post" action=(href!(delete::delete, id: id))>
                <button type="submit" class="danger">"削除"</button>
            </form>
        </div>

        <p><a href=(href!(super::index))>"← 一覧に戻る"</a></p>
    })
}

/// 画像の下に出す説明（例: 「cat.jpg 1600×1200 ／ 2.4 MB → 180 KB」）
fn image_caption(image: &NoteImage) -> String {
    format!(
        "{} {}×{} ／ {} → {}",
        image.file_name,
        image.width,
        image.height,
        human_size(i64::from(image.original_bytes)),
        human_size(image.stored_bytes)
    )
}

/// バイト数を、人が読みやすい形（KB・MB）にする
fn human_size(bytes: i64) -> String {
    if bytes >= 1024 * 1024 {
        format!("{:.1} MB", bytes as f64 / 1024.0 / 1024.0)
    } else if bytes >= 1024 {
        format!("{} KB", bytes / 1024)
    } else {
        format!("{bytes} バイト")
    }
}

#[cfg(test)]
mod tests {
    use super::human_size;

    #[test]
    fn sizes_are_human_readable() {
        assert_eq!(human_size(500), "500 バイト");
        assert_eq!(human_size(180 * 1024), "180 KB");
        assert_eq!(human_size(2_516_582), "2.4 MB");
    }
}
