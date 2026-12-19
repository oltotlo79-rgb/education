//! 設定（Config）: 環境変数から読み込む。
//!
//! Windows のサービスとして動かすときは、実行ファイルと同じフォルダの `rustnote.env` に
//! 書いておくと、起動のときに環境変数として読み込まれる（main.rs）。
//!
//! | 環境変数 | 意味 | 既定値 |
//! |---|---|---|
//! | `DATABASE_URL` | PostgreSQL の場所（パスワードは書かない） | `postgres://rustnote@localhost:5432/rustnote` |
//! | `DATABASE_PASSWORD` | PostgreSQL のパスワード（秘密） | なし |
//! | `HOST` / `PORT` | 待ち受けるアドレスとポート | `127.0.0.1` / `3000` |
//! | `TLS_PFX_PATH` | HTTPS の証明書（.pfx ファイル）。無ければ HTTP で待ち受ける（HOST が 127.0.0.1 か ::1 のときだけ） | なし |
//! | `TLS_PFX_PASSWORD` | .pfx ファイルのパスワード（秘密） | なし |
//! | `ALLOWED_GROUP` | このアプリを使ってよい Windows のグループ（例: `CORP\RustNote-Users`） | なし（全員） |
//!
//! パスワードのような秘密の値は `Secret` 型に包む。`{:?}` で設定全体をログに出しても、
//! 中身は `Secret(********)` としか表示されない。

use std::env;
use std::fmt;
use std::net::SocketAddr;
use std::path::PathBuf;

use thiserror::Error;

/// DATABASE_URL が無いときに使う PostgreSQL の場所
pub const DEFAULT_DATABASE_URL: &str = "postgres://rustnote@localhost:5432/rustnote";

// ---------------------------------------------------------------------------
// 秘密の値を包む型
// ---------------------------------------------------------------------------

/// 秘密の値（パスワードなど）。
/// Debug は derive せずに手で書き、中身の代わりに `********` を表示する。
/// Display は実装しないので、`{}` で表示しようとするとコンパイルエラーになる。
#[derive(Clone, PartialEq, Eq)]
pub struct Secret(String);

impl Secret {
    pub fn new(value: String) -> Secret {
        Secret(value)
    }

    /// 中身が本当に必要な場所（DB に接続するとき・証明書を開くとき）だけで呼ぶ。
    /// わざと目立つ名前にして、秘密を使っている場所をすぐ見つけられるようにしている
    pub fn expose(&self) -> &str {
        &self.0
    }
}

// {:?} で表示されても中身を出さない
impl fmt::Debug for Secret {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str("Secret(********)")
    }
}

// ---------------------------------------------------------------------------
// 設定
// ---------------------------------------------------------------------------

/// HTTPS の証明書の設定
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct TlsConfig {
    /// 証明書と秘密鍵が入った .pfx ファイルの場所
    pub pfx_path: PathBuf,
    /// .pfx ファイルを開くパスワード（秘密）
    pub pfx_password: Secret,
}

/// アプリの設定
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Config {
    /// PostgreSQL の場所（例: `postgres://rustnote@localhost:5432/rustnote`）
    pub database_url: String,
    /// PostgreSQL のパスワード（秘密）。書かなければ、パスワードを送らずに接続する
    pub database_password: Option<Secret>,
    /// 待ち受けるアドレスとポート
    pub listen: SocketAddr,
    /// HTTPS の証明書。`None` なら HTTP で待ち受ける（開発用）
    pub tls: Option<TlsConfig>,
    /// このアプリを使ってよい Windows のグループ。`None` なら、Windows のログインが通った人は全員使える
    pub allowed_group: Option<String>,
}

/// 設定を読めなかった理由
#[derive(Debug, Error, PartialEq, Eq)]
pub enum ConfigError {
    #[error("環境変数 {0} の値が UTF-8 の文字列として読めません")]
    NotUnicode(&'static str),
    #[error("DATABASE_URL は postgres:// で始めてください（今の値: {0}）")]
    NotPostgres(String),
    #[error("DATABASE_URL にパスワードを書かないでください。パスワードは DATABASE_PASSWORD に書きます")]
    PasswordInUrl,
    #[error("HOST と PORT から待ち受けるアドレスを作れません（{0}）")]
    BadListen(String),
    #[error("TLS_PFX_PATH があるのに TLS_PFX_PASSWORD がありません")]
    MissingPfxPassword,
    #[error("ほかのパソコンから使う（HOST が {0}）ときは HTTPS が要ります。TLS_PFX_PATH と TLS_PFX_PASSWORD を決めてください（ブラウザは、ログインのクッキーを http:// では保存しないため）")]
    HttpsRequired(String),
}

impl Config {
    /// 環境変数から設定を作る
    pub fn from_env() -> Result<Config, ConfigError> {
        let database_url =
            read_var("DATABASE_URL")?.unwrap_or_else(|| DEFAULT_DATABASE_URL.to_string());
        // 空文字は「設定されていない」と同じに扱う。読んだらすぐ Secret に包む
        let database_password = read_var("DATABASE_PASSWORD")?
            .filter(|v| !v.is_empty())
            .map(Secret::new);
        let host = read_var("HOST")?.unwrap_or_else(|| "127.0.0.1".to_string());
        let port = read_var("PORT")?.unwrap_or_else(|| "3000".to_string());
        let pfx_path = read_var("TLS_PFX_PATH")?.filter(|v| !v.is_empty());
        let pfx_password = read_var("TLS_PFX_PASSWORD")?
            .filter(|v| !v.is_empty())
            .map(Secret::new);
        let allowed_group = read_var("ALLOWED_GROUP")?.filter(|v| !v.trim().is_empty());

        let listen = parse_listen(&host, &port)?;
        let tls = match (pfx_path, pfx_password) {
            (Some(path), Some(password)) => Some(TlsConfig {
                pfx_path: PathBuf::from(path),
                pfx_password: password,
            }),
            (Some(_), None) => return Err(ConfigError::MissingPfxPassword),
            (None, _) => None,
        };
        Config::new(database_url, database_password, listen, tls, allowed_group)
    }

    /// 値を直接指定して設定を作る（テストでも使う）
    pub fn new(
        database_url: String,
        database_password: Option<Secret>,
        listen: SocketAddr,
        tls: Option<TlsConfig>,
        allowed_group: Option<String>,
    ) -> Result<Config, ConfigError> {
        if !(database_url.starts_with("postgres://") || database_url.starts_with("postgresql://")) {
            return Err(ConfigError::NotPostgres(database_url));
        }
        if url_has_password(&database_url) {
            return Err(ConfigError::PasswordInUrl);
        }
        // ログインのクッキー（__Host-session）には Secure の印が付く。ブラウザは Secure のクッキーを
        // ほかのパソコンの http:// では保存しない（このパソコン自身の http://localhost で保存するかは、
        // ブラウザによって違う）。だから、ほかのパソコンから使うのに HTTP のままだと、
        // ログインしても次の画面で忘れられてしまう。HTTP で動かせるのは、このパソコンの中での試しだけ
        if tls.is_none() && !listen.ip().is_loopback() {
            return Err(ConfigError::HttpsRequired(listen.ip().to_string()));
        }
        Ok(Config {
            database_url,
            database_password,
            listen,
            tls,
            allowed_group: allowed_group.map(|g| g.trim().to_string()),
        })
    }

    /// 画面やログに出す、待ち受けの URL（例: `https://0.0.0.0:443`）
    pub fn listen_url(&self) -> String {
        let scheme = if self.tls.is_some() { "https" } else { "http" };
        format!("{scheme}://{}", self.listen)
    }
}

/// `postgres://ユーザー:パスワード@…` のように、URL にパスワードが入っているか
fn url_has_password(url: &str) -> bool {
    let rest = url.split_once("://").map_or(url, |(_, rest)| rest);
    // 「@」より前（ユーザーの部分）に「:」があれば、パスワードが書かれている
    match rest.split_once('@') {
        Some((user_part, _)) => user_part.contains(':'),
        None => false,
    }
}

/// HOST と PORT から、待ち受けるアドレスを作る
fn parse_listen(host: &str, port: &str) -> Result<SocketAddr, ConfigError> {
    let text = if host.contains(':') {
        // IPv6（例: ::1）は [ ] で囲む
        format!("[{host}]:{port}")
    } else {
        format!("{host}:{port}")
    };
    text.parse().map_err(|_| ConfigError::BadListen(text))
}

/// 環境変数を1つ読む。無ければ `Ok(None)`
fn read_var(name: &'static str) -> Result<Option<String>, ConfigError> {
    match env::var(name) {
        Ok(value) => Ok(Some(value)),
        Err(env::VarError::NotPresent) => Ok(None),
        Err(env::VarError::NotUnicode(_)) => Err(ConfigError::NotUnicode(name)),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn local() -> SocketAddr {
        "127.0.0.1:3000".parse().unwrap()
    }

    #[test]
    fn default_url_is_accepted() {
        let config = Config::new(DEFAULT_DATABASE_URL.to_string(), None, local(), None, None).unwrap();
        assert_eq!(config.listen_url(), "http://127.0.0.1:3000");
    }

    #[test]
    fn password_in_url_is_rejected() {
        let error = Config::new(
            "postgres://rustnote:himitsu@localhost/rustnote".to_string(),
            None,
            local(),
            None,
            None,
        )
        .unwrap_err();
        assert_eq!(error, ConfigError::PasswordInUrl);
    }

    #[test]
    fn http_is_only_for_this_computer() {
        let everyone: SocketAddr = "0.0.0.0:3000".parse().unwrap();
        let error = Config::new(DEFAULT_DATABASE_URL.to_string(), None, everyone, None, None).unwrap_err();
        assert_eq!(error, ConfigError::HttpsRequired("0.0.0.0".to_string()));
        let tls = TlsConfig {
            pfx_path: PathBuf::from("C:\\RustNote\\server.pfx"),
            pfx_password: Secret::new("x".to_string()),
        };
        assert!(Config::new(DEFAULT_DATABASE_URL.to_string(), None, everyone, Some(tls), None).is_ok());
    }

    #[test]
    fn only_postgres_urls_are_accepted() {
        let error = Config::new("rustnote.db".to_string(), None, local(), None, None).unwrap_err();
        assert_eq!(error, ConfigError::NotPostgres("rustnote.db".to_string()));
    }

    #[test]
    fn listen_address_accepts_ipv4_and_ipv6() {
        assert_eq!(parse_listen("0.0.0.0", "443").unwrap().to_string(), "0.0.0.0:443");
        assert_eq!(parse_listen("::1", "3000").unwrap().to_string(), "[::1]:3000");
        assert!(parse_listen("localhost", "3000").is_err());
    }

    #[test]
    fn secrets_are_hidden_in_debug() {
        let tls = TlsConfig {
            pfx_path: PathBuf::from("C:\\RustNote\\server.pfx"),
            pfx_password: Secret::new("pfx-himitsu".to_string()),
        };
        let config = Config::new(
            DEFAULT_DATABASE_URL.to_string(),
            Some(Secret::new("db-himitsu".to_string())),
            local(),
            Some(tls),
            Some(" CORP\\RustNote-Users ".to_string()),
        )
        .unwrap();
        let shown = format!("{config:?}");
        assert!(!shown.contains("himitsu"));
        assert!(shown.contains("Secret(********)"));
        assert_eq!(config.allowed_group.as_deref(), Some("CORP\\RustNote-Users"));
        assert_eq!(config.listen_url(), "https://127.0.0.1:3000");
    }
}
