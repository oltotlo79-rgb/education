//! サーバーを動かす: 待ち受け（HTTP か HTTPS）と、止める合図。
//!
//! - 設定に証明書（TLS_PFX_PATH）が無ければ HTTP で待ち受ける（自分の PC での開発用）
//! - 証明書があれば HTTPS で待ち受ける（本番の仮想サーバー）
//!
//! HTTPS の証明書は、会社の情報システムの担当から .pfx ファイル（証明書と秘密鍵を
//! パスワードで包んだもの）でもらうことが多い。そこで、Windows に入っている暗号の部品
//! （SChannel）を native-tls 経由で使い、.pfx をそのまま読み込む。

use std::future::Future;
use std::io;
use std::net::SocketAddr;
use std::time::Duration;

use anyhow::Context;
use tokio::net::{TcpListener, TcpStream};
use tokio::sync::mpsc;
use tokio_native_tls::{TlsAcceptor, TlsStream};
use topcoat::router::{Listener, Router};

use crate::config::{Config, TlsConfig};

/// 暗号の握手（TLS のハンドシェイク）を待つ時間の上限
const HANDSHAKE_TIMEOUT: Duration = Duration::from_secs(10);

/// 設定に従って待ち受け、`shutdown` が終わるまで動かす
pub async fn run(
    config: &Config,
    router: Router,
    shutdown: impl Future<Output = ()>,
) -> anyhow::Result<()> {
    // 証明書は、待ち受けを始める前に読む（読めないのに「起動しました」と出さないため）
    let acceptor = config.tls.as_ref().map(load_tls).transpose()?;
    let tcp = TcpListener::bind(config.listen)
        .await
        .with_context(|| format!("{} で待ち受けられません（ほかのプログラムが使っていないか、確かめてください）", config.listen))?;
    eprintln!("RustNote を起動しました: {}", config.listen_url());
    match acceptor {
        None => topcoat::serve_until(tcp, router, shutdown).await?,
        Some(acceptor) => topcoat::serve_until(TlsListener::new(tcp, acceptor), router, shutdown).await?,
    }
    eprintln!("RustNote を止めました");
    Ok(())
}

/// .pfx ファイルを読み、HTTPS の受け付け役を作る
pub fn load_tls(tls: &TlsConfig) -> anyhow::Result<TlsAcceptor> {
    let der = std::fs::read(&tls.pfx_path)
        .with_context(|| format!("証明書のファイル {} を読めません", tls.pfx_path.display()))?;
    let identity = tokio_native_tls::native_tls::Identity::from_pkcs12(&der, tls.pfx_password.expose())
        .context("証明書を開けません（TLS_PFX_PASSWORD が正しいか、確かめてください）")?;
    let acceptor = tokio_native_tls::native_tls::TlsAcceptor::builder(identity)
        // 古くて弱い TLS 1.0・1.1 は受け付けない
        .min_protocol_version(Some(tokio_native_tls::native_tls::Protocol::Tlsv12))
        .build()
        .context("HTTPS の受け付け役を作れません")?;
    Ok(TlsAcceptor::from(acceptor))
}

/// HTTPS の待ち受け。
///
/// TCP の接続を受け付けたら、暗号の握手を**別のタスク**で行い、終わった接続だけを
/// channel で Topcoat に渡す。握手を待っている間も、ほかの人の接続を受け付けられる
/// （握手が遅い・失敗する相手が 1 人いても、全体が止まらない）。
pub struct TlsListener {
    ready: mpsc::Receiver<(TlsStream<TcpStream>, SocketAddr)>,
    local: SocketAddr,
}

impl TlsListener {
    pub fn new(tcp: TcpListener, acceptor: TlsAcceptor) -> TlsListener {
        let local = tcp.local_addr().unwrap_or_else(|_| SocketAddr::from(([0, 0, 0, 0], 0)));
        let (tx, ready) = mpsc::channel(64);
        tokio::spawn(async move {
            loop {
                let accepted = tokio::select! {
                    accepted = tcp.accept() => accepted,
                    // Topcoat が止まって受け取り口（ready）が片付いたら、待ち受けをやめる。
                    // ここで tcp が片付き、ポートが空く
                    () = tx.closed() => break,
                };
                let (stream, peer) = match accepted {
                    Ok(pair) => pair,
                    Err(error) => {
                        eprintln!("[tls] 接続を受け付けられません: {error}");
                        tokio::time::sleep(Duration::from_millis(100)).await;
                        continue;
                    }
                };
                let acceptor = acceptor.clone();
                let tx = tx.clone();
                tokio::spawn(async move {
                    match tokio::time::timeout(HANDSHAKE_TIMEOUT, acceptor.accept(stream)).await {
                        Ok(Ok(tls)) => {
                            // 受け取り口が無ければ（止める途中）、そのまま捨てる
                            let _ = tx.send((tls, peer)).await;
                        }
                        Ok(Err(error)) => eprintln!("[tls] {peer} との暗号の握手に失敗しました: {error}"),
                        Err(_) => eprintln!("[tls] {peer} との暗号の握手が {HANDSHAKE_TIMEOUT:?} で終わりませんでした"),
                    }
                });
            }
        });
        TlsListener { ready, local }
    }
}

impl Listener for TlsListener {
    type Io = TlsStream<TcpStream>;

    async fn accept(&mut self) -> io::Result<(Self::Io, Option<SocketAddr>)> {
        match self.ready.recv().await {
            Some((stream, peer)) => Ok((stream, Some(peer))),
            None => Err(io::Error::other("HTTPS の待ち受けが止まりました")),
        }
    }

    fn tcp_addr(&self) -> Option<SocketAddr> {
        Some(self.local)
    }
}

/// Ctrl+C を押されたら終わる Future（コンソールで動かすとき）
pub async fn ctrl_c() {
    if let Err(error) = tokio::signal::ctrl_c().await {
        eprintln!("Ctrl+C を待てません: {error}");
        std::future::pending::<()>().await;
    }
}
