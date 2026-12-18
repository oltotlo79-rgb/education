//! テストで共通に使う道具。
//!
//! - テストごとに PostgreSQL の中に別の「スキーマ」（表を入れる箱）を作り、マイグレーションを適用する。
//!   テストが終わると、スキーマごと消す（ほかのテストと表がぶつからない）
//! - ルーターを組み立て、`Router::handle` でリクエストを直接処理する（ポートを開かない）
//! - Windows のログインは、テストの中で本物の SSPI を使い、今ログインしている人として行う
//! - フォームの送信・クッキーの受け渡しを短く書くための関数
//!
//! 使う PostgreSQL は、環境変数（または .env）の TEST_DATABASE_URL と TEST_DATABASE_PASSWORD で決める。

// テストファイルごとに使う関数が違うので、使っていない関数の警告を出さない
#![allow(dead_code)]

use std::net::SocketAddr;
use std::sync::atomic::{AtomicU32, Ordering};

use base64::{Engine, engine::general_purpose::STANDARD as BASE64};
use rustnote::{
    db::{self, Db},
    routes,
    state::AppState,
    views::STYLESHEET,
    windows_auth::{ClientContext, Step, WindowsAuth},
};
use topcoat::{
    asset::{AssetConfig, Manifest, ManifestEntry},
    router::{
        Body, Method, RemoteAddr, Router, StatusCode, header, request::Request, response::Response,
        to_bytes,
    },
};

/// TEST_DATABASE_URL が無いときに使う場所
const DEFAULT_TEST_URL: &str = "postgres://rustnote@localhost:5432/rustnote_test";

/// テストごとのスキーマに付ける番号
static NEXT: AtomicU32 = AtomicU32::new(1);

/// テスト用の PostgreSQL の接続設定（スキーマを決める前）
fn base_config() -> tokio_postgres::Config {
    dotenvy::dotenv().ok();
    let url = std::env::var("TEST_DATABASE_URL").unwrap_or_else(|_| DEFAULT_TEST_URL.to_string());
    let mut config: tokio_postgres::Config = url.parse().expect("TEST_DATABASE_URL を読み取れません");
    if let Ok(password) = std::env::var("TEST_DATABASE_PASSWORD") {
        config.password(password);
    }
    config
}

/// テスト用の DB（テストごとのスキーマ）。片付くときにスキーマごと消す
pub struct TestDb {
    pub db: Db,
    pub schema: String,
}

/// マイグレーション済みの空の DB を作る
pub async fn test_db() -> TestDb {
    let schema = format!("t_{}_{}", std::process::id(), NEXT.fetch_add(1, Ordering::SeqCst));
    let (client, connection) = base_config()
        .connect(tokio_postgres::NoTls)
        .await
        .expect("テスト用の PostgreSQL に接続できません（TEST_DATABASE_URL・TEST_DATABASE_PASSWORD と、PostgreSQL が動いているかを確かめてください）");
    tokio::spawn(connection);
    client
        .batch_execute(&format!("DROP SCHEMA IF EXISTS {schema} CASCADE; CREATE SCHEMA {schema};"))
        .await
        .expect("スキーマを作れません");

    // このスキーマの中だけを見るように、接続ごとに search_path を決める。
    // 接続には、スキーマと同じ名前（application_name）を付けておく（片付けで使う）
    let mut config = base_config();
    config.options(format!("-c search_path={schema}"));
    config.application_name(&schema);
    let db = Db::from_pg_config(config).expect("プールを作れません");
    db::migrate(&db).await.expect("マイグレーションに失敗");
    TestDb { db, schema }
}

impl Drop for TestDb {
    fn drop(&mut self) {
        // Drop の中では .await を使えないので、別のスレッドで小さなランタイムを動かして消す。
        // 待っている間、テストのランタイムは止まる。そのため、エラーで終わったトランザクションの
        // 取り消し（ROLLBACK）がまだ送られておらず、表の鍵を持ったままの接続が残ることがある。
        // そこで、先にこのテストの接続（application_name がスキーマの名前）を終わらせてから消す
        let schema = self.schema.clone();
        let _ = std::thread::spawn(move || {
            let runtime = tokio::runtime::Builder::new_current_thread().enable_all().build().unwrap();
            runtime.block_on(async move {
                if let Ok((client, connection)) = base_config().connect(tokio_postgres::NoTls).await {
                    tokio::spawn(connection);
                    let _ = client
                        .execute(
                            "SELECT pg_terminate_backend(pid) FROM pg_stat_activity \
                             WHERE application_name = $1 AND pid <> pg_backend_pid()",
                            &[&schema],
                        )
                        .await;
                    let _ = client.batch_execute(&format!("DROP SCHEMA IF EXISTS {schema} CASCADE")).await;
                }
            });
        })
        .join();
    }
}

/// テスト用のアセット設定。
/// 本物は `topcoat asset bundle` が作る束を読むが、テストでは CSS の URL が決まれば十分なので、
/// STYLESHEET の ID と仮のファイル名だけを書いた目録（Manifest）を渡す。
pub fn test_assets() -> AssetConfig {
    let manifest = Manifest {
        version: 1,
        assets: vec![ManifestEntry {
            id: STYLESHEET.id(),
            file: "style.css".to_string(),
            hash: String::new(),
            content_type: "text/css".to_string(),
        }],
    };
    AssetConfig::hosted_at("/test-assets", manifest)
}

/// テスト用のアプリ（ルーターと DB）
pub struct TestApp {
    pub router: Router,
    pub db: TestDb,
    /// 共有の状態（テストから直接 DB に書きたいときに使う）
    pub state: AppState,
}

pub async fn test_app() -> TestApp {
    test_app_with_group(None).await
}

/// 使ってよいグループを決めたテスト用のアプリ
pub async fn test_app_with_group(group: Option<&str>) -> TestApp {
    let db = test_db().await;
    let windows_auth = WindowsAuth::new(group.map(str::to_string)).expect("SSPI を準備できません");
    let state = AppState::new(db.db.clone(), windows_auth);
    let router = routes::build_router(state.clone(), test_assets());
    TestApp { router, db, state }
}

impl TestApp {
    /// GET リクエスト（cookie があれば付ける）
    pub async fn get(&self, uri: &str, cookie: Option<&str>) -> Response {
        let mut builder = Request::builder()
            .method(Method::GET)
            .uri(uri)
            .extension(RemoteAddr(peer()));
        if let Some(cookie) = cookie {
            builder = builder.header(header::COOKIE, cookie);
        }
        self.router
            .handle(builder.body(Body::empty()).unwrap())
            .await
    }

    /// フォームの POST（application/x-www-form-urlencoded）
    pub async fn post_form(&self, uri: &str, form: &str, cookie: Option<&str>) -> Response {
        let mut builder = Request::builder()
            .method(Method::POST)
            .uri(uri)
            .extension(RemoteAddr(peer()))
            .header(header::CONTENT_TYPE, "application/x-www-form-urlencoded");
        if let Some(cookie) = cookie {
            builder = builder.header(header::COOKIE, cookie);
        }
        self.router
            .handle(builder.body(Body::from(form.to_string())).unwrap())
            .await
    }

    /// GET に Authorization ヘッダーを付けて送る
    pub async fn get_with_auth(&self, uri: &str, authorization: &str, peer: SocketAddr) -> Response {
        let request = Request::builder()
            .method(Method::GET)
            .uri(uri)
            .extension(RemoteAddr(peer))
            .header(header::AUTHORIZATION, authorization)
            .body(Body::empty())
            .unwrap();
        self.router.handle(request).await
    }

    /// multipart/form-data で、name="image" のファイルを 1 つ送る
    pub async fn post_image(&self, uri: &str, file_name: &str, bytes: &[u8], cookie: &str) -> Response {
        let boundary = "----rustnote-test-boundary";
        let mut body = Vec::new();
        body.extend_from_slice(format!("--{boundary}\r\n").as_bytes());
        body.extend_from_slice(
            format!("Content-Disposition: form-data; name=\"image\"; filename=\"{file_name}\"\r\n").as_bytes(),
        );
        body.extend_from_slice(b"Content-Type: application/octet-stream\r\n\r\n");
        body.extend_from_slice(bytes);
        body.extend_from_slice(format!("\r\n--{boundary}--\r\n").as_bytes());
        let request = Request::builder()
            .method(Method::POST)
            .uri(uri)
            .extension(RemoteAddr(peer()))
            .header(header::CONTENT_TYPE, format!("multipart/form-data; boundary={boundary}"))
            .header(header::COOKIE, cookie)
            .body(Body::from(body))
            .unwrap();
        self.router.handle(request).await
    }

    /// 今 Windows にログインしている人として、統合 Windows 認証でログインする。
    /// ブラウザがすることを、ClientContext（SSPI の利用者の側）で行う。
    /// 戻り値は、最後の返事（303 のはず）
    pub async fn windows_login(&self) -> Response {
        // 往復の間は同じ「接続」として扱われるよう、相手のアドレスを決めておく
        let peer: SocketAddr = format!("127.0.0.1:{}", 40_000 + NEXT.fetch_add(1, Ordering::SeqCst) % 20_000)
            .parse()
            .unwrap();
        let mut client = ClientContext::new("HTTP/localhost").expect("SSPI の利用者の側を準備できません");
        let mut from_server = Vec::new();
        for _ in 0..4 {
            let to_server = match client.initialize(&from_server).expect("InitializeSecurityContextW") {
                Step::Continue(token) | Step::Done(token) => token,
            };
            let authorization = format!("Negotiate {}", BASE64.encode(to_server));
            let response = self.get_with_auth("/login/windows", &authorization, peer).await;
            if response.status() != StatusCode::UNAUTHORIZED {
                return response;
            }
            // 401: WWW-Authenticate: Negotiate <値> の <値> を、次の往復に使う
            let challenge = response
                .headers()
                .get(header::WWW_AUTHENTICATE)
                .and_then(|v| v.to_str().ok())
                .and_then(|v| v.strip_prefix("Negotiate "))
                .expect("401 に WWW-Authenticate: Negotiate <値> がありません")
                .to_string();
            from_server = BASE64.decode(challenge).unwrap();
        }
        panic!("4 往復しても終わりませんでした");
    }

    /// ログインして、セッションのクッキー（"__Host-session=..."）を返す
    pub async fn log_in(&self) -> String {
        let response = self.windows_login().await;
        assert_eq!(response.status(), StatusCode::SEE_OTHER, "ログインに失敗");
        session_cookie(&response).expect("セッションのクッキーがありません")
    }

    /// ノートを作成し、詳細ページの URL（/notes/1 など）を返す
    pub async fn create_note(&self, cookie: &str, title: &str, body: &str) -> String {
        let form = format!("title={}&body={}", encode(title), encode(body));
        let response = self.post_form("/notes", &form, Some(cookie)).await;
        assert_eq!(response.status(), StatusCode::SEE_OTHER, "作成に失敗");
        location(&response).to_string()
    }
}

/// テストのリクエストの「接続の相手」（Windows のログイン以外では使わない）
fn peer() -> SocketAddr {
    "127.0.0.1:39999".parse().unwrap()
}

/// レスポンスの本文をバイト列で読む
pub async fn body_bytes(response: Response) -> Vec<u8> {
    to_bytes(response.into_body(), usize::MAX)
        .await
        .expect("本文を読めません")
        .to_vec()
}

/// レスポンスの本文を文字列で読む
pub async fn body_text(response: Response) -> String {
    let bytes = to_bytes(response.into_body(), usize::MAX)
        .await
        .expect("本文を読めません");
    String::from_utf8(bytes.to_vec()).expect("UTF-8 ではありません")
}

/// リダイレクト先（Location ヘッダー）
pub fn location(response: &Response) -> &str {
    response
        .headers()
        .get(header::LOCATION)
        .expect("Location がありません")
        .to_str()
        .unwrap()
}

/// Set-Cookie からセッションのクッキー（"__Host-session=値"）を取り出す
pub fn session_cookie(response: &Response) -> Option<String> {
    response
        .headers()
        .get_all(header::SET_COOKIE)
        .iter()
        .filter_map(|value| value.to_str().ok())
        .find(|value| value.starts_with("__Host-session=") && !value.contains("Max-Age=0"))
        .and_then(|value| value.split(';').next())
        .map(str::to_string)
}

/// フォームの値を URL エンコードする（テストで使う文字だけを扱う簡易版）
pub fn encode(value: &str) -> String {
    let mut encoded = String::new();
    for byte in value.bytes() {
        match byte {
            b'A'..=b'Z' | b'a'..=b'z' | b'0'..=b'9' | b'-' | b'.' | b'_' | b'~' => {
                encoded.push(byte as char)
            }
            b' ' => encoded.push('+'),
            _ => encoded.push_str(&format!("%{byte:02X}")),
        }
    }
    encoded
}
