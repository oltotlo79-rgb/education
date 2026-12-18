//! アプリ全体で共有する状態（AppState）。
//!
//! ルーターに `.with(state)` で登録しておくと、どのページの処理からでも
//! `app_state(cx)` で借りられる。保存先は `Arc<dyn ... + Send + Sync>` で持つので、
//! テストで別の実装に差し替えることもできる。

use std::sync::Arc;

use topcoat::context::{Cx, context};

use crate::db::Db;
use crate::repository::{
    ImageRepository, NoteRepository, PgImageRepository, PgNoteRepository, PgSessionRepository,
    PgUserRepository, SessionRepository, UserRepository,
};
use crate::windows_auth::WindowsAuth;

/// アプリ全体で共有する状態。clone は Arc の参照を増やすだけなので安い
#[derive(Clone)]
pub struct AppState {
    /// DB そのもの（GET /health の確認に使う）
    pub db: Db,
    pub users: Arc<dyn UserRepository + Send + Sync>,
    pub notes: Arc<dyn NoteRepository + Send + Sync>,
    pub sessions: Arc<dyn SessionRepository + Send + Sync>,
    pub images: Arc<dyn ImageRepository + Send + Sync>,
    /// 統合 Windows 認証の受け付け役
    pub windows_auth: WindowsAuth,
}

impl AppState {
    /// PostgreSQL 版のリポジトリを使う状態を作る（本番・開発・テストで共通）
    pub fn new(db: Db, windows_auth: WindowsAuth) -> AppState {
        AppState {
            users: Arc::new(PgUserRepository::new(db.clone())),
            notes: Arc::new(PgNoteRepository::new(db.clone())),
            sessions: Arc::new(PgSessionRepository::new(db.clone())),
            images: Arc::new(PgImageRepository::new(db.clone())),
            windows_auth,
            db,
        }
    }
}

/// リクエストの処理の中から AppState を借りる
pub fn app_state(cx: &Cx) -> &AppState {
    context::<AppState>(cx)
}
