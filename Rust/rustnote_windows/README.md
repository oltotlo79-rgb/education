# RustNote（Windows 仮想サーバー版）

Rust の Web フレームワーク **Topcoat 0.12** と **PostgreSQL** で作った、メモアプリです。
会社の **Windows のアカウントで、そのままログイン**でき、ノートに**画像**を付けられます（画像は圧縮して PostgreSQL の中に保存します）。
教材「Rust バックエンド」シリーズの Windows 版（第17巻〜第23巻）で、作りながら学ぶサンプルの完成形です。

本番は「Windows が入っただけの仮想サーバー」1台の中で、RustNote（Windows サービス）と PostgreSQL（Windows サービス）を動かします。

## できること

- **Windows のアカウントでログイン**（統合 Windows 認証。Kerberos / NTLM。パスワードを RustNote に入力しない）
  - 初めてログインした人は、自動で利用者として登録される
  - `ALLOWED_GROUP` を決めると、その Windows のグループに入っている人だけが使える（ほかの人は 403）
- ログインした人だけが、**自分のノート**を一覧・作成・詳細表示・編集・完了の切り替え・削除できる
- 一覧は **キーワード検索**（`?q=`）と **ページ送り**（1ページ 20 件、`?page=`）に対応
- 編集は **楽観的ロック**（`version`）付き。ほかの画面で先に保存されていたら上書きせずに 409 で知らせる
- ノートに **画像**を付けられる（1つのノートに 10 枚まで、1枚 10 MiB まで。JPEG・PNG・GIF・WebP）
  - 長い辺 1600 ピクセルまで縮め、WebP（品質 75）にして保存する。一覧用のサムネイル（長い辺 320 ピクセル）も作る
  - 例: Windows の壁紙 `C:\Windows\Web\Screen\img100.jpg`（3840×2160、1,033,330 バイト）→ 1600×900、23,048 バイト
- フォームの送信が成功したら **303 で GET の画面へ移動**（PRG）し、「保存しました」などを一度だけ表示する
- 他人のノート・画像は「見つからない」（404）として扱う
- `GET /health` でヘルスチェック（DB に問い合わせて確認）
- **Windows サービス**として動かせる（`rustnote.exe service`。sc.exe で登録したときだけ使える。手で打つと、理由を画面に出して止まる）。ログは `logs\rustnote.log` に書く（10 MiB で `rustnote.1.log` に回す）

## 使っている技術と版

| 項目 | 版 |
|---|---|
| Rust | 1.99 以上（動作確認は 1.100.1。`rust-toolchain.toml` で 1.100.1 を指定） |
| Topcoat（Web フレームワーク） | 0.12.1（`multipart` の機能つき。`topcoat-cli` も 0.12.1） |
| PostgreSQL | 19.0（EDB の zip 版。第18巻） |
| tokio-postgres / deadpool-postgres | 0.7.19 / 0.15.0 |
| image / webp | 0.25.10 / 0.3.1 |
| windows-sys / windows-service | 0.101.0 / 0.8.1 |
| tokio-native-tls（HTTPS） | 0.3.1 |
| tokio / thiserror / anyhow / async-trait / serde / dotenvy / base64 | `Cargo.toml` を参照（版は `=` で固定） |

## 準備（開発用のパソコン）

1. **Rust**（rustup）を入れる。このフォルダで `cargo` を実行すると、`rust-toolchain.toml` により Rust 1.100.1 が自動で使われます。
2. **topcoat CLI** を入れる（アセットの束を作るのに使います）。

   ```powershell
   cargo install topcoat-cli --version 0.12.1 --locked
   ```

3. **PostgreSQL** を入れ、ロール `rustnote` と、データベース `rustnote`・`rustnote_test` を作る（第18巻）。
4. 設定ファイルを用意する。

   ```powershell
   Copy-Item .env.example .env
   notepad .env   # DATABASE_PASSWORD・TEST_DATABASE_PASSWORD などを書く
   ```

## 動かす（開発）

```powershell
topcoat asset bundle --bin rustnote   # CSS を target\debug\assets に置く（最初と、CSS を変えたとき）
cargo run                              # http://127.0.0.1:3000
```

- 起動のときに、PostgreSQL の表を作ります（マイグレーション。`migrations\`）。
- 開発のときは `HOST=127.0.0.1` の HTTP で動かせます。**ほかのパソコンから使うときは HTTPS が必須**です（`TLS_PFX_PATH`・`TLS_PFX_PASSWORD`）。ログインのクッキーに Secure の印が付き、ブラウザは `http://` ではそれを保存しないためです。HTTPS の設定が無く、`HOST` が `127.0.0.1`・`::1` 以外だと、起動のときにエラーで止まります。
- `.env`・`rustnote.env` の中の Windows のパスやグループの名前（`\` を含む物）は、`'D:\RustNote\cert\rustnote.pfx'` のように `'` で囲みます。

## テスト

```powershell
cargo test
```

- `TEST_DATABASE_URL`・`TEST_DATABASE_PASSWORD` の PostgreSQL に、テストごとに別のスキーマ（表を入れる箱）を作り、終わったら消します。
- Windows のログインのテストは、本物の SSPI を使い、**今ログインしている Windows のユーザー**として名乗ります（ドメインに入っていないパソコンでも、NTLM で通ります）。
- Windows の認証のしくみが、このパソコンで使えるかは、次のコマンドでも確かめられます。

  ```powershell
  cargo run -- selftest
  ```

## 本番（仮想サーバー）向けのビルド

仮想サーバーは x64 の Windows Server を想定しています。開発用のパソコンが ARM64 の場合も、x64 用の実行ファイルを作れます（Visual Studio Build Tools の x64 用の C/C++ コンパイラーと、Rust の `x86_64-pc-windows-msvc` が要ります）。

```powershell
rustup target add x86_64-pc-windows-msvc   # このフォルダの中で実行する（rust-toolchain.toml の 1.100.1 に足される）
cargo build --release --target x86_64-pc-windows-msvc --bin rustnote
topcoat asset bundle --release --bin rustnote --out target\x86_64-pc-windows-msvc\release\assets
```

仮想サーバーには、次の物を同じフォルダ（例: `D:\RustNote`）に置きます（第22巻）。

```text
D:\RustNote\
  rustnote.exe
  assets\            … topcoat asset bundle が作った CSS など
  rustnote.env       … 設定（パスワードを含む。フォルダの権限を絞る）
  cert\rustnote.pfx  … HTTPS の証明書
  logs\              … サービスのログ（自動で作られる）
  tools\             … 見張りのスクリプト（check-rustnote.ps1・size-report.ps1。第22巻）
```

## フォルダの中身

| 場所 | 役割 |
|---|---|
| `src\main.rs` | 入口。引数なし＝コンソールで起動、`service`＝Windows サービス、`selftest`＝Windows の認証の確かめ |
| `src\app.rs` | 起動の手順（設定 → アセット → DB → マイグレーション → Windows の認証 → ルーター → サーバー） |
| `src\config.rs` | 環境変数から設定を読む。秘密は `Secret` 型に包む |
| `src\db.rs` | PostgreSQL のつなぎの「プール」とマイグレーション |
| `src\repository\` | SQL を集めた所（利用者・ノート・セッション・画像） |
| `src\images.rs` | 画像の確かめ・縮小・WebP への変換 |
| `src\windows_auth.rs`・`src\windows_auth\sspi.rs` | 統合 Windows 認証（SSPI を Rust から使う） |
| `src\auth.rs` | セッション（ログインの状態）の読み書き |
| `src\routes\` | URL ごとの処理（ファイルの並び＝URL の並び） |
| `src\server.rs` | HTTP・HTTPS で待ち受ける。止める合図で、作業中の要求を終えてから止まる |
| `src\service.rs`・`src\logfile.rs` | Windows サービスとして動かす部分と、ログのファイル |
| `migrations\` | 表を作る SQL（起動のときに、まだの物だけ適用する） |
| `tests\` | HTTP・DB・コマンド（`cli.rs`）の自動テスト |
| `examples\compress.rs` | 画像を RustNote と同じ方法で縮めて、大きさと時間を比べる道具 |
| `tools\check-rustnote.ps1`・`tools\size-report.ps1` | 5 分ごとの /health の確かめと、月に一度の DB の大きさの記録（タスク スケジューラで動かす。第22巻） |
| `examples\logfile_demo.rs` | サービスのログ（日時付き・10 MiB で回す）の動きを、サービスにしないで試す道具 |
