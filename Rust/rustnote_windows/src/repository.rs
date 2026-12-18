//! リポジトリ（データのしまい方・取り出し方を引き受ける部品）。
//!
//! それぞれ「約束（trait）」と「PostgreSQL で実装したもの」をセットで置いている。
//! - notes.rs    … `NoteRepository` / `PgNoteRepository`
//! - users.rs    … `UserRepository` / `PgUserRepository`
//! - sessions.rs … `SessionRepository` / `PgSessionRepository`
//! - images.rs   … `ImageRepository` / `PgImageRepository`（この版で足した）
//!
//! ページの処理（routes）は trait だけを知っていて、AppState に入った
//! `Arc<dyn NoteRepository + Send + Sync>` を通して使う。
//! だから DB を libSQL から PostgreSQL に変えても、ページの処理はほとんど変わらない。
//!
//! DB の操作は待ち時間があるので、メソッドは async fn にしている。
//! 普通の async fn を持つ trait は dyn（実行時に実装を選ぶ形）で使えないため、
//! `#[async_trait]` を付けて dyn で使える形に変換している。

mod images;
mod notes;
mod sessions;
mod users;

pub use images::{ImageRepository, PgImageRepository};
pub use notes::{NoteRepository, PgNoteRepository};
pub use sessions::{PgSessionRepository, SessionRepository};
pub use users::{PgUserRepository, UserRepository};

use crate::error::RepoError;

/// DB から読んだ値の変換に失敗したら InvalidData にする
fn invalid_data(what: &str, error: impl std::fmt::Display) -> RepoError {
    RepoError::InvalidData(format!("{what}: {error}"))
}

/// 日時を日本時間の「YYYY-MM-DD HH24:MI:SS」の文字列にして読む SQL の式。
/// 例: `jst("created_at")` → `to_char(created_at AT TIME ZONE 'Asia/Tokyo', 'YYYY-MM-DD HH24:MI:SS')`
fn jst(column: &str) -> String {
    format!("to_char({column} AT TIME ZONE 'Asia/Tokyo', 'YYYY-MM-DD HH24:MI:SS')")
}
