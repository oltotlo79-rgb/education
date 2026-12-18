//! Windows のログインを、そのまま RustNote のログインに使う（統合 Windows 認証）。
//!
//! ブラウザと RustNote は、HTTP の 401 と 2 つのヘッダーで、次のようにやり取りする。
//!
//! 1. ブラウザ → RustNote: `GET /login/windows`（何も持たずに来る）
//! 2. RustNote → ブラウザ: `401` と `WWW-Authenticate: Negotiate`（「Windows で名乗ってください」）
//! 3. ブラウザ → RustNote: `Authorization: Negotiate <base64>`（Windows が作った「名乗り」）
//! 4. RustNote は、名乗りを Windows（SSPI）に渡して確かめてもらう。
//!    - Kerberos（会社のドメインの中）なら、ここで終わる → 5 へ
//!    - NTLM（ドメインの外など）なら、もう 1 往復要る。RustNote は 401 と
//!      `WWW-Authenticate: Negotiate <base64>`（問題）を返し、ブラウザは答えを送り直す
//! 5. 確かめが終わると、Windows が「この人は CORP\taro.yamada です」と教えてくれる。
//!    RustNote はその人のセッションを始め（いつものクッキー）、ノートの一覧へ移す
//!
//! NTLM の往復は、**同じ TCP の接続**の上で続けなければならない（接続が変わると、最初からやり直し）。
//! そこで、途中のやり取りを「相手の IP アドレスとポートの組」（接続ごとに違う）をかぎにして覚えておく。

mod sspi;

use std::collections::HashMap;
use std::net::SocketAddr;
use std::sync::{Arc, Mutex, PoisonError};
use std::time::{Duration, Instant};

use base64::{Engine, engine::general_purpose::STANDARD as BASE64};
use thiserror::Error;

pub use sspi::{ClientContext, ServerContext, ServerCredentials, Sid, SspiError, Step, lookup_sid};

use crate::domain::{AccountError, WindowsAccount};

/// 途中のやり取りを覚えておく時間（これを過ぎたら捨てる）
const PENDING_TTL: Duration = Duration::from_secs(60);
/// 途中のやり取りを覚えておく数の上限（いたずらで無限にふくらまないように）
const MAX_PENDING: usize = 1_000;

/// 起動のときの準備で起きた失敗
#[derive(Debug, Error)]
pub enum SetupError {
    #[error("Windows の認証（SSPI）を準備できませんでした")]
    Credentials(#[source] SspiError),
    #[error("使ってよいグループ「{group}」が見つかりません。ALLOWED_GROUP の書き方（ドメイン\\グループ名）を確かめてください")]
    GroupNotFound {
        group: String,
        #[source]
        source: SspiError,
    },
}

/// 使ってよいグループ（名前と、起動のときに調べた SID）
#[derive(Debug)]
struct AllowedGroup {
    name: String,
    sid: Sid,
}

/// 認証で起きた失敗
#[derive(Debug, Error)]
pub enum AuthError {
    #[error("Authorization ヘッダーの base64 を読み取れません")]
    BadHeader,
    #[error("Windows の認証に失敗しました: {0}")]
    Sspi(#[from] SspiError),
    #[error("Windows が教えてくれた名前（{name}）を読み取れません: {source}")]
    BadAccount {
        name: String,
        #[source]
        source: AccountError,
    },
    #[error("認証の途中で、別のスレッドの仕事が止まりました")]
    Join(#[from] tokio::task::JoinError),
    #[error("同時に進んでいる認証が多すぎます")]
    Busy,
}

/// 1 往復の結果
#[derive(Debug)]
pub enum Outcome {
    /// もう 1 往復要る。値を `WWW-Authenticate: Negotiate <値>` にして 401 で返す
    Continue(String),
    /// 認証できた。値があれば、最後に `WWW-Authenticate: Negotiate <値>` で返す（Kerberos の返事）
    Authenticated {
        account: WindowsAccount,
        final_token: Option<String>,
    },
    /// 認証はできたが、使ってよいグループに入っていない
    NotAllowed { account: WindowsAccount },
}

struct Pending {
    context: ServerContext,
    started: Instant,
}

/// 統合 Windows 認証の受け付け役。AppState に 1 つだけ置き、全部のリクエストで共有する
#[derive(Clone)]
pub struct WindowsAuth {
    credentials: Arc<ServerCredentials>,
    pending: Arc<Mutex<HashMap<SocketAddr, Pending>>>,
    allowed_group: Option<Arc<AllowedGroup>>,
}

impl WindowsAuth {
    /// 起動のときに 1 回だけ作る。`allowed_group` を決めると、そのグループの人だけが使える。
    /// グループの名前は、ここで 1 回だけ SID に変える（書き間違いは、起動の時点で分かる）
    pub fn new(allowed_group: Option<String>) -> Result<WindowsAuth, SetupError> {
        let credentials = ServerCredentials::acquire().map_err(SetupError::Credentials)?;
        let allowed_group = match allowed_group {
            Some(name) => match lookup_sid(&name) {
                Ok(sid) => Some(Arc::new(AllowedGroup { name, sid })),
                Err(source) => return Err(SetupError::GroupNotFound { group: name, source }),
            },
            None => None,
        };
        Ok(WindowsAuth {
            credentials: Arc::new(credentials),
            pending: Arc::new(Mutex::new(HashMap::new())),
            allowed_group,
        })
    }

    /// 使ってよいグループの名前（無ければ None）
    pub fn allowed_group(&self) -> Option<&str> {
        self.allowed_group.as_ref().map(|group| group.name.as_str())
    }

    /// `Authorization: Negotiate <base64>` の `<base64>` を受け取り、1 往復進める。
    /// `peer` は相手の IP アドレスとポート（同じ接続かどうかの目印）
    pub async fn step(&self, peer: SocketAddr, header_token: &str) -> Result<Outcome, AuthError> {
        let input = BASE64.decode(header_token.trim()).map_err(|_| AuthError::BadHeader)?;
        // 続きのやり取りがあれば取り出す（無ければ新しく始める）
        let context = self.take_pending(peer).unwrap_or_default();
        let credentials = Arc::clone(&self.credentials);
        let group = self.allowed_group.clone();

        // SSPI の関数は、ドメインコントローラーに問い合わせて待つことがある。
        // 非同期のスレッドを止めないよう、spawn_blocking で別のスレッドに任せる
        let (context, result) = tokio::task::spawn_blocking(move || {
            let mut context = context;
            let result = advance(&mut context, &credentials, &input, group.as_ref().map(|g| &g.sid));
            (context, result)
        })
        .await?;

        match result? {
            Advance::Continue(token) => {
                self.put_pending(peer, context)?;
                Ok(Outcome::Continue(BASE64.encode(token)))
            }
            Advance::Done { name, final_token, allowed } => {
                // ここで context は片付けられ、Windows の中のやり取りも消える
                drop(context);
                let account = WindowsAccount::parse(&name)
                    .map_err(|source| AuthError::BadAccount { name, source })?;
                if !allowed {
                    return Ok(Outcome::NotAllowed { account });
                }
                let final_token = (!final_token.is_empty()).then(|| BASE64.encode(final_token));
                Ok(Outcome::Authenticated { account, final_token })
            }
        }
    }

    /// 今覚えている途中のやり取りの数（テストと /health で使う）
    pub fn pending_count(&self) -> usize {
        self.lock().len()
    }

    fn take_pending(&self, peer: SocketAddr) -> Option<ServerContext> {
        let mut pending = self.lock();
        // ついでに、古くなったやり取りを捨てる
        pending.retain(|_, p| p.started.elapsed() < PENDING_TTL);
        pending.remove(&peer).map(|p| p.context)
    }

    fn put_pending(&self, peer: SocketAddr, context: ServerContext) -> Result<(), AuthError> {
        let mut pending = self.lock();
        if pending.len() >= MAX_PENDING {
            return Err(AuthError::Busy);
        }
        pending.insert(
            peer,
            Pending {
                context,
                started: Instant::now(),
            },
        );
        Ok(())
    }

    fn lock(&self) -> std::sync::MutexGuard<'_, HashMap<SocketAddr, Pending>> {
        // ほかのスレッドが panic して鍵が「毒入り」になっても、中身はそのまま使う
        self.pending.lock().unwrap_or_else(PoisonError::into_inner)
    }
}

enum Advance {
    Continue(Vec<u8>),
    Done {
        name: String,
        final_token: Vec<u8>,
        allowed: bool,
    },
}

/// SSPI で 1 往復進め、終わったら名前とグループを調べる（別のスレッドで動く）
fn advance(
    context: &mut ServerContext,
    credentials: &ServerCredentials,
    input: &[u8],
    group: Option<&Sid>,
) -> Result<Advance, SspiError> {
    match context.accept(credentials, input)? {
        Step::Continue(token) => Ok(Advance::Continue(token)),
        Step::Done(final_token) => {
            let name = context.user_name()?;
            let allowed = match group {
                Some(sid) => context.is_member_of(sid)?,
                None => true,
            };
            Ok(Advance::Done {
                name,
                final_token,
                allowed,
            })
        }
    }
}

/// `Authorization` ヘッダーの値から、`Negotiate ` の後ろを取り出す（無ければ None）
pub fn negotiate_token(header_value: &str) -> Option<&str> {
    let (scheme, rest) = header_value.split_once(' ')?;
    // 方式の名前は、大文字と小文字を区別しない決まり
    scheme.eq_ignore_ascii_case("Negotiate").then(|| rest.trim())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn negotiate_token_is_found_case_insensitively() {
        assert_eq!(negotiate_token("Negotiate YIIB"), Some("YIIB"));
        assert_eq!(negotiate_token("negotiate  YIIB "), Some("YIIB"));
        assert_eq!(negotiate_token("Basic dGFybzpwYXNz"), None);
        assert_eq!(negotiate_token("Negotiate"), None);
    }

    /// 今 Windows にログインしている人として、自分自身（このプロセス）に名乗ってみる。
    /// ブラウザの代わりに ClientContext を使う。ドメインの外の PC でも NTLM で通る
    #[tokio::test]
    async fn loopback_login_finds_current_windows_user() {
        let auth = WindowsAuth::new(None).unwrap();
        let mut client = ClientContext::new("HTTP/localhost").unwrap();
        let peer: SocketAddr = "127.0.0.1:50001".parse().unwrap();
        let mut from_server = Vec::new();
        let mut rounds = 0;
        let account = loop {
            rounds += 1;
            assert!(rounds <= 4, "往復が多すぎます");
            let to_server = match client.initialize(&from_server).unwrap() {
                Step::Continue(token) | Step::Done(token) => token,
            };
            match auth.step(peer, &BASE64.encode(&to_server)).await.unwrap() {
                Outcome::Continue(token) => from_server = BASE64.decode(token).unwrap(),
                Outcome::Authenticated { account, .. } => break account,
                Outcome::NotAllowed { .. } => panic!("グループを決めていないのに断られました"),
            }
        };
        // Windows が教えてくれる名前は「ドメイン（または PC の名前）\ユーザー名」。
        // Microsoft アカウントでサインインしている PC では「MicrosoftAccount\メールアドレス」になる
        let (domain, user) = account.as_str().split_once('\\').unwrap();
        let expected_user = std::env::var("USERNAME").unwrap();
        assert!(
            user.eq_ignore_ascii_case(&expected_user) || domain.eq_ignore_ascii_case("MicrosoftAccount"),
            "今ログインしている Windows のユーザーと違う名前でした"
        );
        // 終わったら、途中のやり取りは残っていない
        assert_eq!(auth.pending_count(), 0);
    }

    #[test]
    fn unknown_group_is_found_at_startup() {
        let result = WindowsAuth::new(Some("BUILTIN\\RustNote-No-Such-Group".to_string()));
        let Err(error) = result else {
            panic!("無いグループなのに、起動できてしまいました");
        };
        let SetupError::GroupNotFound { source, .. } = &error else {
            panic!("GroupNotFound ではありませんでした");
        };
        assert!(source.to_string().contains("ERROR_NONE_MAPPED"));
    }

    #[tokio::test]
    async fn broken_token_is_rejected() {
        let auth = WindowsAuth::new(None).unwrap();
        let peer: SocketAddr = "127.0.0.1:50002".parse().unwrap();
        assert!(matches!(auth.step(peer, "%%%").await, Err(AuthError::BadHeader)));
        // base64 としては読めるが、Negotiate の値ではない
        let error = auth.step(peer, &BASE64.encode(b"hello")).await.unwrap_err();
        assert!(matches!(error, AuthError::Sspi(_)), "{error:?}");
    }
}
