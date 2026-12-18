//! GET /login/windows : 統合 Windows 認証（Negotiate）で、Windows のアカウントのままログインする。
//!
//! ブラウザとのやり取り（くわしくは windows_auth.rs）:
//! - `Authorization` ヘッダーが無い → 401 と `WWW-Authenticate: Negotiate`（名乗ってください）
//! - `Authorization: Negotiate <値>` → Windows に確かめてもらう
//!   - 続きがある（NTLM）→ 401 と `WWW-Authenticate: Negotiate <値>`
//!   - 確かめが終わった → ユーザーを探す（いなければ作る）、セッションを始め、303 でノート一覧へ
//!   - 使ってよいグループに入っていない → 403
//!
//! 401 の画面の文章は、ブラウザが Windows のログインを使えなかったときにだけ、利用者の目に入る。

use topcoat::{
    Result,
    context::Cx,
    router::{
        StatusCode,
        error::see_other,
        header::{self, HeaderValue},
        href, page,
        request::{headers, remote_addr},
        response::response_headers,
    },
    view::{View, view},
};

use crate::auth::log_in;
use crate::error::AppError;
use crate::flash::{self, Flash};
use crate::state::app_state;
use crate::windows_auth::{AuthError, Outcome, negotiate_token};

/// `WWW-Authenticate: Negotiate [値]` を、返事に足しておく
fn ask_negotiate(cx: &Cx, token: Option<&str>) -> Result<(), AppError> {
    let value = match token {
        Some(token) => format!("Negotiate {token}"),
        None => "Negotiate".to_string(),
    };
    let value = HeaderValue::from_str(&value).map_err(AppError::internal)?;
    response_headers(cx).append(header::WWW_AUTHENTICATE, value);
    Ok(())
}

#[page]
pub async fn windows_login(cx: &Cx) -> Result<impl View> {
    let state = app_state(cx);
    // Authorization: Negotiate <値> の <値> を取り出す
    let token = headers(cx)
        .get(header::AUTHORIZATION)
        .and_then(|value| value.to_str().ok())
        .and_then(negotiate_token)
        .map(str::to_string);

    let message = match token {
        // 1 回目: まだ何も名乗っていない
        None => {
            ask_negotiate(cx, None)?;
            "このページは、Windows のログインを使います。社内のパソコンの Edge か Chrome で開いてください。"
        }
        Some(token) => {
            // 同じ接続かどうかを見分ける目印（相手の IP アドレスとポート）
            let peer = remote_addr(cx)
                .ok_or_else(|| AppError::internal("接続の相手のアドレスが分かりません"))?;
            match state.windows_auth.step(peer, &token).await {
                // NTLM の途中: もう 1 往復
                Ok(Outcome::Continue(next)) => {
                    ask_negotiate(cx, Some(&next))?;
                    "Windows のログインの途中です。"
                }
                Ok(Outcome::Authenticated {
                    account,
                    final_token,
                }) => {
                    // Kerberos では、サーバーからの最後の返事を付けて返す
                    if let Some(final_token) = final_token {
                        ask_negotiate(cx, Some(&final_token))?;
                    }
                    let user = state.users.upsert_by_account(&account).await?;
                    log_in(cx, &user).await?;
                    eprintln!("[login] Windows のアカウント {account} でログインしました（user_id={}）", user.id);
                    flash::set(cx, Flash::LoggedIn);
                    return Err(see_other(href!(crate::routes::notes::index).resolve(cx)).into());
                }
                Ok(Outcome::NotAllowed { account }) => {
                    eprintln!(
                        "[login] {account} は、グループ {} に入っていないので断りました",
                        state.windows_auth.allowed_group().unwrap_or("")
                    );
                    return Err(AppError::Forbidden.into());
                }
                // 壊れた値・Windows が「違う」と言った: もう一度名乗ってもらうことはせず、理由を出す
                Err(error @ (AuthError::BadHeader | AuthError::Sspi(_) | AuthError::BadAccount { .. })) => {
                    eprintln!("[login] Windows のログインに失敗しました: {error}");
                    "Windows のログインに失敗しました。ユーザー名とパスワードを確かめて、もう一度お試しください。"
                }
                Err(error) => return Err(AppError::internal(error).into()),
            }
        }
    };

    Ok(view! {
        (StatusCode::UNAUTHORIZED)
        <section class="auth-form">
            <h1>"Windows のアカウントでログイン"</h1>
            <p>(message)</p>
            <p><a href=(href!(super::login_page))>"← ログインの画面に戻る"</a></p>
        </section>
    })
}
