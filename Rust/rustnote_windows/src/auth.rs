//! 認証（ログイン）まわりの関数。
//!
//! Topcoat の考え方は「ミドルウェアではなく関数」。ログインが必要なページは、
//! 処理の最初で `require_user(cx)` を呼ぶ。呼び忘れが見つけやすく、順番の心配もない。
//!
//! - 本人の確かめ … この版では、パスワードを使わない。Windows にログインしている本人であることを、
//!   Windows の認証（統合 Windows 認証。windows_auth.rs と routes/login/windows.rs）で確かめる
//! - セッション … Topcoat の `session::start` がトークンを発行してクッキー
//!   （__Host-session、Secure・HttpOnly・SameSite=Lax）に入れる。アプリはトークンの
//!   ハッシュ（TokenHash）を sessions テーブルに保存して、次のリクエストで照合する

use std::time::SystemTime;

use topcoat::{
    Result,
    context::{Cx, memoize},
    router::{error::see_other, href},
    session,
};

use crate::domain::User;
use crate::error::AppError;
use crate::flash::{self, Flash};
use crate::state::app_state;

// ---------------------------------------------------------------------------
// セッション（ログイン・ログアウト）
// ---------------------------------------------------------------------------

/// ログインさせる: 新しいトークンを発行してクッキーに入れ、そのハッシュを DB に記録する
pub async fn log_in(cx: &Cx, user: &User) -> Result<(), AppError> {
    let state = app_state(cx);
    // 前のセッションのクッキーが残っていれば、その記録は先に消しておく
    if let Some(old_hash) = session::token_hash(cx).await.map_err(AppError::internal)? {
        state.sessions.delete(&old_hash).await?;
    }
    // 毎回新しいトークンを作る（セッション固定攻撃を防ぐ）
    let session = session::start(cx).await.map_err(AppError::internal)?;
    state
        .sessions
        .create(&session.token_hash, user.id, session.expires_at)
        .await?;
    // ついでに、期限切れのセッションを掃除しておく
    state.sessions.delete_expired(SystemTime::now()).await?;
    Ok(())
}

/// ログアウトさせる: クッキーを消し、DB の記録も消す
pub async fn log_out(cx: &Cx) -> Result<(), AppError> {
    if let Some(token_hash) = session::stop(cx).await.map_err(AppError::internal)? {
        app_state(cx).sessions.delete(&token_hash).await?;
    }
    Ok(())
}

// ---------------------------------------------------------------------------
// ログイン中のユーザー
// ---------------------------------------------------------------------------

/// クッキーのトークンから、ログイン中のユーザーを DB で探す。
/// `#[memoize(as_ref)]` により、1つのリクエストの中では1回しか DB に問い合わせない
/// （レイアウトとページの両方から呼ばれても、2回目は覚えておいた結果を返す）。
#[memoize(as_ref)]
async fn load_current_user(cx: &Cx) -> Result<Option<User>, AppError> {
    let Some(token_hash) = session::token_hash(cx).await.map_err(AppError::internal)? else {
        return Ok(None);
    };
    let user = app_state(cx)
        .sessions
        .find_user(&token_hash, SystemTime::now())
        .await?;
    Ok(user)
}

/// ログイン中のユーザー（いなければ None）
pub async fn current_user(cx: &Cx) -> Result<Option<&User>, AppError> {
    match load_current_user(cx).await {
        Ok(user) => Ok(user.as_ref()),
        // 覚えておいたエラーは借り物なので、文章にして新しいエラーを作る
        Err(error) => Err(AppError::internal(error.to_string())),
    }
}

/// ログインが必要なページの最初に呼ぶ。
/// ログインしていなければ「ログインしてください」を予約し、303 でログイン画面へ送る。
pub async fn require_user(cx: &Cx) -> Result<&User> {
    match current_user(cx).await? {
        Some(user) => Ok(user),
        None => {
            flash::set(cx, Flash::LoginRequired);
            let login_url = href!(crate::routes::login::login_page).resolve(cx);
            Err(see_other(login_url).into())
        }
    }
}
