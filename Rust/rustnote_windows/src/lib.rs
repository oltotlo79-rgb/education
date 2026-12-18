//! RustNote（Windows 仮想サーバー版）のライブラリ部分（アプリ本体）。
//!
//! 実行ファイル（src/main.rs）とテスト（tests/）の両方から使えるように、
//! アプリの中身はすべてライブラリとして書き、ここで部品（モジュール）を公開する。
//!
//! 部品の役割（★ はこの版で足した・大きく変えた部品）:
//! - app          … ★ 起動の手順（設定 → DB → 認証の準備 → サーバー）
//! - config       … ★ 環境変数から設定（Config）を読む（PostgreSQL・HTTPS・使ってよいグループ）
//! - domain       … 検証済みの型（UserId・NoteId・WindowsAccount・NoteTitle など）
//! - error        … エラーの分類（RepoError・AppError）と HTTP ステータスへの対応
//! - db           … ★ PostgreSQL への接続（プール）とマイグレーション
//! - repository   … ★ DB の読み書き（NoteRepository などの trait と PostgreSQL 版の実装）
//! - images       … ★ 画像を縮めて WebP にする
//! - windows_auth … ★ 統合 Windows 認証（Windows のログインをそのまま使う）
//! - state        … アプリ全体で共有する状態（AppState）
//! - auth         … ログイン・ログアウト・ログイン中のユーザー
//! - flash        … 「保存しました」などの一度だけ出すメッセージ
//! - views        … 画面の部品（コンポーネント）とエラー画面
//! - routes       … URL ごとの処理（ページ・フォームの受け取り）とルーター
//! - server       … ★ HTTP / HTTPS で待ち受ける
//! - service      … ★ Windows のサービスとして動かす
//! - logfile      … ★ サービスのログをファイルに残す

pub mod app;
pub mod auth;
pub mod config;
pub mod db;
pub mod domain;
pub mod error;
pub mod flash;
pub mod images;
pub mod logfile;
pub mod repository;
pub mod routes;
pub mod server;
pub mod service;
pub mod state;
pub mod views;
pub mod windows_auth;
