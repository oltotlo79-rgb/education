//! GET /login : ログインの入口。「Windows のアカウントでログイン」のボタンを出す。
//!
//! この版には、パスワードの入力欄も、新規登録の画面もない。
//! 本人の確かめは Windows に任せ（login/windows.rs）、初めての人はその時に自動で登録する。

pub mod windows;

use topcoat::{
    Result,
    context::Cx,
    router::{error::see_other, href, page},
    view::{View, view},
};

use crate::auth::current_user;
use crate::flash;
use crate::views::flash_banner;

#[page]
pub async fn login_page(cx: &Cx) -> Result<impl View> {
    if current_user(cx).await?.is_some() {
        return Err(see_other(href!(crate::routes::notes::index).resolve(cx)).into());
    }
    // 「ログインしてください」「ログアウトしました」などを表示する
    let flash = flash::take(cx);
    Ok(view! {
        flash_banner(flash: flash)
        <section class="auth-form">
            <h1>"ログイン"</h1>
            <p>
                "RustNote は、今パソコンにログインしている Windows のアカウントで、そのまま使えます。"
                "パスワードを入れる必要はありません。"
            </p>
            <p class="actions">
                <a class="button" href=(href!(windows::windows_login))>
                    "Windows のアカウントでログイン"
                </a>
            </p>
            <p class="meta">
                "ユーザー名とパスワードを聞かれたときは、Windows にログインするときと同じものを入れてください。"
            </p>
        </section>
    })
}
