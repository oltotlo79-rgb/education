<div style="page-break-after: always; text-align: center; margin: 0; padding: 0;">
<img src="assets/cover.jpg" alt="表紙" style="width: 100%; max-height: 175mm; object-fit: cover; border-radius: 10px;">
<div style="margin-top: 14px; font-size: 11px; letter-spacing: 0.18em; color: #c2410c; font-weight: 700;">VOLUME 19 / RUST BACKEND MASTERY — WINDOWS SERVER EDITION</div>
<div style="font-size: 26px; font-weight: 800; color: #0f172a; margin-top: 6px; line-height: 1.35;">Windows 版③ RustNote を PostgreSQL につなぎ替える</div>
<div style="font-size: 13px; color: #475569; margin-top: 8px;">Turso（libSQL）で動いていた RustNote の「データの出し入れ」を、第18巻で入れた PostgreSQL 用に書き直す</div>
</div>

# 第19巻: Windows 版③ RustNote を PostgreSQL につなぎ替える

## この巻で身に付けること

第13巻までで完成した RustNote は、データを Turso（libSQL）に置いていました。第18巻では、仮想サーバーの中に PostgreSQL を入れました。この巻では、RustNote の**データを出し入れする部分**を、PostgreSQL 用に書き直します。

書き直すのは、アプリ全体のうちの一部です。第7巻 UNIT 09 で、SQL を「リポジトリ」（データのしまい方・取り出し方を引き受ける部品）に集めておいたおかげで、ページの処理（ルート）は、ほとんど変えずに済みます。

この巻で変えるのは、次の所です。

- 使う部品（クレート）: libsql → tokio-postgres と deadpool-postgres
- 設定: DB の場所とパスワードを分けて持つ
- つなぎ方: 「プール」（つなぎを作り置きして貸し出す仕組み）
- 表を作る SQL（マイグレーション）: PostgreSQL の型と書き方
- リポジトリの SQL: `?1` → `$1`、`LIKE` → `ILIKE`、日時の表し方
- 自動テスト: テストごとに、PostgreSQL の中に別の「箱」（スキーマ）を作る

### 到達目標

この巻を終えると、次のことができるようになります。

- Turso（libSQL）版と PostgreSQL 版で、何が同じで何が違うかを、表と図で説明できる
- `cargo remove`・`cargo add` で部品を入れ替え、`Cargo.toml` を読める
- DB の場所（`DATABASE_URL`）とパスワード（`DATABASE_PASSWORD`）を分けて持つ理由と、`.env` の書き方の注意（`\` を含む値）を説明できる
- deadpool-postgres の「プール」の考え方と、借りる・返す・待つ・あきらめる時間を説明できる
- PostgreSQL のマイグレーションの SQL（`BIGINT GENERATED ALWAYS AS IDENTITY`・`TIMESTAMPTZ`・`BYTEA`）を読み、トランザクションの中で表を作る利点を説明できる
- tokio-postgres の `query_one`・`query_opt`・`query`・`execute` を使い分け、`$1` で値を渡せる
- PostgreSQL を使う自動テストを、テストどうしがぶつからないように書ける。テストが止まったときに、原因を調べられる

### 学習地図

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-19-001" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="6" y="30" width="708" height="110" rx="12" fill="#eff6ff"/>
<rect x="6" y="160" width="708" height="110" rx="12" fill="#ecfdf5"/>
<text x="360" y="20" font-size="13" fill="#475569" text-anchor="middle">上の段から順に進みます（各段の中は左から右へ）</text>
<text x="60" y="80" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">つなぐ</text>
<text x="60" y="100" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">準備</text>
<text x="60" y="210" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">出し入れ</text>
<text x="60" y="230" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">と確かめ</text>
<rect x="120" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="185" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 01</text>
<text x="185" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">何が変わるか</text>
<text x="185" y="110" font-size="11" fill="#475569" text-anchor="middle">変える所・変えない所</text>
<rect x="268" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="333" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 02</text>
<text x="333" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">部品の入れ替え</text>
<text x="333" y="110" font-size="11" fill="#475569" text-anchor="middle">cargo remove / add</text>
<rect x="416" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="481" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 03</text>
<text x="481" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">設定と .env</text>
<text x="481" y="110" font-size="11" fill="#475569" text-anchor="middle">場所と鍵を分ける</text>
<rect x="564" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="629" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 04</text>
<text x="629" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">つなぎのプール</text>
<text x="629" y="110" font-size="11" fill="#475569" text-anchor="middle">借りる・返す・待つ</text>
<line x1="250" y1="85" x2="264" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-001)"/>
<line x1="398" y1="85" x2="412" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-001)"/>
<line x1="546" y1="85" x2="560" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-001)"/>
<rect x="120" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="185" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 05</text>
<text x="185" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">マイグレーション</text>
<text x="185" y="240" font-size="11" fill="#475569" text-anchor="middle">PostgreSQL の型</text>
<rect x="268" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="333" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 06</text>
<text x="333" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">リポジトリ</text>
<text x="333" y="240" font-size="11" fill="#475569" text-anchor="middle">$1・ILIKE・RETURNING</text>
<rect x="416" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="481" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 07</text>
<text x="481" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">自動テスト</text>
<text x="481" y="240" font-size="11" fill="#475569" text-anchor="middle">スキーマで分ける</text>
<rect x="564" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="629" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 08</text>
<text x="629" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">動かして確かめる</text>
<text x="629" y="240" font-size="11" fill="#475569" text-anchor="middle">起動のログと psql</text>
<line x1="250" y1="215" x2="264" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-001)"/>
<line x1="398" y1="215" x2="412" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-001)"/>
<line x1="546" y1="215" x2="560" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-001)"/>
<path d="M629,125 L629,145 L185,145 L185,171" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-001)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図19-1: この巻の学習地図</div>
</div>

| 単元 | テーマ | ひとことで言うと |
|---|---|---|
| UNIT 01 | 何が変わるか | 変えるのは「データの出し入れ」の部分だけ。ページの処理はそのまま |
| UNIT 02 | 部品の入れ替え | libsql を外し、tokio-postgres と deadpool-postgres を入れる |
| UNIT 03 | 設定と `.env` | DB の場所とパスワードを分けて持つ。`\` を含む値は `'` で囲む |
| UNIT 04 | つなぎのプール | つなぎを作り置きして、借りて、返す |
| UNIT 05 | マイグレーション | PostgreSQL の型で表を作る。失敗したら全部取り消す |
| UNIT 06 | リポジトリ | `$1` で値を渡し、`RETURNING` で結果を受け取る |
| UNIT 07 | 自動テスト | テストごとに別のスキーマ。止まったテストの原因を調べる |
| UNIT 08 | 動かして確かめる | 起動のログ・つながらないときのエラー・psql で中を見る |

### 前提知識（先に読んでおく巻）

- **第7巻（Turso・libSQL）:** SQL の基本、マイグレーション、リポジトリ、楽観的ロック。この巻は、第7巻の PostgreSQL 版です。
- **第9巻〜第13巻（RustNote）:** RustNote の全体の作り。この巻では、そのうち DB に関わる所だけを書き直します。
- **第18巻（Windows 版②）:** PostgreSQL を入れ、ロール `rustnote` と、データベース `rustnote`・`rustnote_test` を作ったこと。

> **注意:** Windows 版の RustNote は、この巻（DB）・第20巻（画像）・第21巻（Windows のログイン）の3つの巻で、まとめて書き直します。完成したコードは `Rust\rustnote_windows` フォルダにあります。この巻の説明は、その完成したコードのうち、DB に関わる部分を読みながら進めます。この巻だけを終えた時点では、DB のリポジトリのテスト（`cargo test --test repository`）が通ります。アプリ全体を動かすのは、第21巻の後です。

### 使うツールと版

| 項目 | 版・内容 |
|---|---|
| OS | Windows 11（ARM64）の開発用のパソコン。仮想サーバーは Windows Server（x64）を想定 |
| Rust | 1.100.1（`rust-toolchain.toml` で指定） |
| Topcoat | 0.12.1 |
| PostgreSQL | 19.0（第18巻で入れた物。練習のポートは 5433） |
| tokio-postgres | 0.7.19（Rust から PostgreSQL を使う部品） |
| deadpool-postgres | 0.15.0（tokio-postgres のつなぎのプール） |
| tokio | 1.54.2 |

## UNIT 01: 何が変わるか

### この単元のゴール

- Turso（libSQL）版と PostgreSQL 版の RustNote で、変わる所と変わらない所を、ファイルの単位で言える
- 変わらない所が多い理由（リポジトリと trait）を説明できる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 200" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<rect x="20" y="20" width="330" height="160" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="185" y="46" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">今まで: 遠くの貸し倉庫（Turso）</text>
<text x="185" y="96" font-size="34" text-anchor="middle">🏢🚚🌐</text>
<text x="185" y="130" font-size="12" fill="#0f172a" text-anchor="middle">配送係（リポジトリ）が、ネットの向こうへ運ぶ</text>
<text x="185" y="152" font-size="12" fill="#0f172a" text-anchor="middle">伝票の書き方は libSQL の決まり</text>
<rect x="370" y="20" width="330" height="160" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="535" y="46" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">これから: 敷地の中の自分の倉庫（PostgreSQL）</text>
<text x="535" y="96" font-size="34" text-anchor="middle">🏢🚚🏬</text>
<text x="535" y="130" font-size="12" fill="#0f172a" text-anchor="middle">配送係だけを、新しい倉庫の決まりに慣れさせる</text>
<text x="535" y="152" font-size="12" fill="#0f172a" text-anchor="middle">お店の人（ページの処理）は、今までどおり</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図19-2: たとえ話の絵。変えるのは配送係（リポジトリ）だけ</div>
</div>

お店（RustNote）は、商品（ノート）を倉庫に預けています。今までは、遠くの貸し倉庫（Turso）でした。これからは、敷地の中に建てた自分の倉庫（PostgreSQL）を使います。

お店の人（ページの処理）は、「この商品をしまって」「あの商品を出して」と**配送係**（リポジトリ）に頼むだけで、倉庫がどこにあるかを知りません。だから、倉庫を替えても、**配送係に新しい倉庫の決まり（伝票の書き方＝SQL の方言）を覚えてもらうだけ**で済みます。第7巻 UNIT 09 で、SQL をリポジトリに集めたのは、このためでした。

### 図で理解する

| 部分 | Turso（libSQL）版 | PostgreSQL 版 | 変わるか |
|---|---|---|---|
| ページの処理（`src\routes\`） | リポジトリの trait を呼ぶ | 同じ | ほとんど変わらない |
| 画面（`src\views.rs`） | | 同じ | 変わらない |
| 型（`src\domain.rs`） | `NoteTitle` などの検証 | 同じ（日時の文字列が、UTC から日本時間に変わる） | 少し |
| 使う部品（`Cargo.toml`） | libsql | tokio-postgres・deadpool-postgres | **変わる**（UNIT 02） |
| 設定（`src\config.rs`） | `DATABASE_URL`・`DATABASE_AUTH_TOKEN` | `DATABASE_URL`・`DATABASE_PASSWORD` | **変わる**（UNIT 03） |
| つなぎ方（`src\db.rs`） | 1つのつなぎを共有 | プール（いくつか作り置き） | **変わる**（UNIT 04） |
| 表を作る SQL（`migrations\`） | SQLite の型 | PostgreSQL の型 | **変わる**（UNIT 05） |
| リポジトリ（`src\repository\`） | `?1`・`LIKE` | `$1`・`ILIKE`・`RETURNING` | **変わる**（UNIT 06） |
| 自動テスト（`tests\`） | 一時ファイルの DB | PostgreSQL の中の、テストごとのスキーマ | **変わる**（UNIT 07） |

- ログイン（パスワードと Argon2）は、第21巻で Windows のログインに替えます。この巻では、利用者の表（`users`）とセッションの表（`sessions`）の、PostgreSQL での形だけを扱います。

### RustNote ではここで使う

- この巻のコードは、完成したコード `Rust\rustnote_windows` の、`Cargo.toml`・`src\config.rs`・`src\db.rs`・`migrations\`・`src\repository\`・`tests\common\mod.rs`・`tests\repository.rs` です。

### 練習問題

1. DB を Turso から PostgreSQL に替えても、ページの処理（`src\routes\`）をほとんど変えずに済むのはなぜですか。
2. この巻で書き直すファイルを、3つ挙げてください。

### 解答と解説

1. ページの処理は、リポジトリの trait（「ノートを探して」「しまって」という約束）だけを知っていて、その中で SQL がどう書かれているかを知らないからです。DB の違いは、リポジトリの中に閉じ込められています。
2. 例: `Cargo.toml`・`src\config.rs`・`src\db.rs`・`migrations\` の SQL・`src\repository\` の各ファイル・`tests\common\mod.rs`（このうち3つ）。

### まとめ

- 変えるのは「データの出し入れ」の部分（部品・設定・つなぎ方・表の SQL・リポジトリ・テスト）だけ。
- ページの処理がリポジトリの trait だけを知っているので、DB を替えても、ほとんど変わらない。

## UNIT 02: 部品の入れ替え

### この単元のゴール

- `cargo remove` と `cargo add` で、使う部品（クレート）を入れ替えられる
- tokio-postgres と deadpool-postgres の役割の違いを説明できる
- `cargo add` が書いた版を、`=` で固定する理由を説明できる

### たとえ話でつかむ

配送係（リポジトリ）が使う道具を替えます。遠くの貸し倉庫へは「libsql」というトラックで運んでいました。自分の倉庫へは「tokio-postgres」という台車で運びます。台車は何台か並べて置いておき（deadpool-postgres の「プール」）、配送係は空いている台車を借りて使い、終わったら戻します。

| 部品 | 役割 |
|---|---|
| tokio-postgres | Rust から PostgreSQL に SQL を送り、結果を受け取る（台車そのもの） |
| deadpool-postgres | tokio-postgres のつなぎを、いくつか作り置きして貸し出す（台車置き場） |

### まず動かす最小コード

第13巻の RustNote（Topcoat 0.12 版）のフォルダの写しで、次のコマンドを打ちました。

```powershell
cargo remove libsql argon2
cargo add tokio-postgres@0.7.19 deadpool-postgres@0.15.0
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`tokio-postgres`**（Rust のクレート）: Rust から PostgreSQL を使う部品。tokio の上で動き、`.await` で結果を待ちます。
> - **`deadpool-postgres`**（Rust のクレート）: tokio-postgres のつなぎを作り置きして貸し出す「プール」の部品。

<!-- /first-use -->

実際の出力です（`tokio-postgres` と `deadpool-postgres` の機能の一覧は、途中を省いています）。

```text
    Removing libsql from dependencies
    Removing argon2 from dependencies
    Updating crates.io index
      Adding tokio-postgres v0.7.19 to dependencies
             Features:
             + runtime
             - array-impls
             - js
             - with-bit-vec-0_6
（中略）
             - with-uuid-1
      Adding deadpool-postgres v0.15.0 to dependencies
             Features:
             + rt_tokio_1
             - array-impls
             - js
             - rt_async-std_1
（中略）
             - with-uuid-1
    Updating crates.io index
     Locking 36 packages to highest Rust 1.99 compatible versions
      Adding base64 v0.23.1
      Adding byteorder v1.5.1
（中略）
      Adding tokio-postgres v0.7.19
（中略）
      Adding whoami v2.1.3
```

- `Removing … from dependencies` は「`Cargo.toml` から外した」、`Adding … to dependencies` は「足した」という意味です。
- `+ runtime` は、ON になった機能（feature）です。`- with-chrono-0_4` のような OFF の機能は、ほかの部品（日付の部品の chrono など）の型を、そのまま PostgreSQL とやり取りできるようにする物です。RustNote では使いません（日時は、PostgreSQL の中で日本時間の文字にしてから受け取ります。UNIT 06）。
- `Locking 36 packages to highest Rust 1.99 compatible versions` は、tokio-postgres と deadpool-postgres が使う部品まで含めて、36 個の部品の版を `Cargo.lock` に記録した、という意味です。`Rust 1.99 compatible` は、`Cargo.toml` の `rust-version = "1.99"`（このプロジェクトは Rust 1.99 以上で使える、という宣言）に合う版を選んだ、ということです。
- libsql を外したので、第1巻で入れた LLVM（clang。libsql の中の暗号の部品をビルドするのに要った）は、Windows 版では要りません。

### もう一歩: 実務に近い形

`cargo add` が書いた行は、`tokio-postgres = "0.7.19"` です。このシリーズでは、ほかの部品と同じく、版を `=` で固定します（第4巻 UNIT 07）。`"0.7.19"` のままだと、`cargo update` をしたときに 0.7.20 などに上がることがあり、「教材と同じ版で動かす」ことができなくなるからです。

Windows 版の `Cargo.toml` の `[dependencies]` は、最終的に次のようになります（第20巻の画像・第21巻の Windows のログイン・第22巻のサービスで使う部品も入っています）。

```toml
[dependencies]
# アプリの入口（main）でエラーに文脈を付けて表示する
anyhow = "=1.0.105"
# trait に async fn を書き、dyn（Arc<dyn NoteRepository + Send + Sync>）で使えるようにする
async-trait = "=0.1.92"
# Windows の認証のデータ（Authorization: Negotiate の値）を base64 で読み書きする
base64 = "=0.23.1"
# PostgreSQL のつなぎを作り置きして貸し出す「プール」
deadpool-postgres = "=0.15.0"
# .env・rustnote.env ファイルを環境変数として読み込む
dotenvy = "=0.15.7"
# 画像を読み、縮める（JPEG・PNG・GIF・WebP を読める）
image = { version = "=0.25.10", default-features = false, features = ["jpeg", "png", "gif", "webp"] }
# フォームや JSON を構造体に変換する
serde = { version = "=1.0.230", features = ["derive"] }
# エラー型を短く書く
thiserror = "=2.0.21"
# 非同期ランタイム（signal: Ctrl+C を受け取る、sync・time: 待ち合わせと時間）
tokio = { version = "=1.54.2", features = ["rt-multi-thread", "macros", "signal", "sync", "time"] }
# HTTPS（Windows の SChannel を使う TLS）
tokio-native-tls = "=0.3.1"
# PostgreSQL のクライアント
tokio-postgres = "=0.7.19"
# Web フレームワーク（multipart: ファイルを送るフォームを受け取る）
topcoat = { version = "=0.12.1", features = ["multipart"] }
# 画像を WebP の形に圧縮する（中で Google の libwebp を使う）
webp = { version = "=0.3.1", default-features = false }
# Windows サービスとして動かす
windows-service = "=0.8.1"
# Windows の関数（SSPI など）を Rust から呼ぶ
windows-sys = { version = "=0.101.0", features = ["Win32_Foundation", "Win32_Security", "Win32_Security_Authentication_Identity", "Win32_Security_Credentials", "Win32_System_Console", "Win32_System_SystemInformation"] }
```

- 第13巻の版にあった `[dev-dependencies]` の `tempfile`（テストで一時フォルダを作る部品）は、外しました。PostgreSQL 版のテストは、一時ファイルではなく、PostgreSQL の中のスキーマを使うからです（UNIT 07）。

### よくあるエラーと読み方

#### エラー1: 外した部品を、まだコードが使っている

`cargo remove libsql` の後に、`use libsql::…` が残ったまま `cargo build` すると、`error[E0432]: unresolved import` や `error[E0433]: failed to resolve: use of unresolved module or unlinked crate` が出ます（「その名前の部品が見つからない」というコンパイルエラーです）。

- **直し方:** エラーの場所のファイルを、この巻の UNIT 04〜06 のコードに書き直します。部品を入れ替えた直後は、エラーがたくさん出ますが、`src\db.rs`・`src\repository\` を直すと、ほとんどが消えます。

> **注意:** このエラーの表示は、この教材では取っていません（Windows 版は、完成したコードを先に作り、そのコードで説明しているため）。

### RustNote ではここで使う

- 完成したコード `Rust\rustnote_windows\Cargo.toml` が、この単元の最後の形です。各部品の行の上に、日本語で役割を書いてあります。

### 練習問題

1. tokio-postgres と deadpool-postgres の役割の違いを、たとえ話で説明してください。
2. `cargo add` が書いた `tokio-postgres = "0.7.19"` を、`"=0.7.19"` に書き直すのはなぜですか。

### 解答と解説

1. tokio-postgres は、SQL を送って結果を受け取る「台車」そのもの。deadpool-postgres は、台車を何台か作り置きして貸し出す「台車置き場」です。
2. `"0.7.19"` のままだと、`cargo update` で 0.7.20 などに上がることがあり、教材と同じ版で動かせなくなるからです。`=` を付けると、その版ちょうどに固定されます。

### まとめ

- `cargo remove libsql argon2` で外し、`cargo add tokio-postgres@0.7.19 deadpool-postgres@0.15.0` で足す。
- tokio-postgres は SQL を送る部品、deadpool-postgres はそのつなぎのプール。
- `cargo add` が書いた版は、`=` を付けて固定する。

## UNIT 03: 設定と `.env`

### この単元のゴール

- DB の場所（`DATABASE_URL`）とパスワード（`DATABASE_PASSWORD`）を、別々に持つ理由を説明できる
- パスワードを `Secret` 型に包み、ログに出ないようにする仕組みを読める
- `.env` に `\` を含む値（Windows のパスなど）を書くときの注意を、実際のエラーで説明できる

### たとえ話でつかむ

倉庫の住所（`DATABASE_URL`）と、倉庫の鍵（`DATABASE_PASSWORD`）を、**同じ紙に書かない**ようにします。住所は、ログや画面に出ても困りません（障害のとき「どこにつなごうとしたか」が分かると助かります）。鍵は、絶対に出してはいけません。別の紙に分けておけば、住所の紙をうっかり人に見せても、鍵は漏れません。

### まず動かす最小コード

`.env`（開発用のパソコン。本番では `rustnote.env`。第22巻）:

```text
HOST=127.0.0.1
PORT=3000
DATABASE_URL=postgres://rustnote@localhost:5433/rustnote
DATABASE_PASSWORD=ここにrustnoteのパスワード
TEST_DATABASE_URL=postgres://rustnote@localhost:5433/rustnote_test
TEST_DATABASE_PASSWORD=ここにrustnoteのパスワード
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`postgres://ロール@ホスト:ポート/データベース`**（URL の書き方）: PostgreSQL の場所を1行で書く形。第18巻 UNIT 05 の4つの情報（`-U`・`-h`・`-p`・`-d`）を、1つにまとめた物です。
> - **`DATABASE_PASSWORD`**（RustNote の設定）: PostgreSQL のパスワード。`DATABASE_URL` とは別に書きます。
> - **`TEST_DATABASE_URL`・`TEST_DATABASE_PASSWORD`**（RustNote の設定）: 自動テスト（`cargo test`）が使う PostgreSQL。本物の `rustnote` とは別のデータベース（`rustnote_test`）にします。

<!-- /first-use -->

設定を読む `src\config.rs` の、秘密を包む型です。

```rust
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
```

- これは、第7巻 UNIT 08 で Turso のトークンを包んだ `Secret` と同じ考え方です。PostgreSQL 版では、パスワードと、HTTPS の証明書のパスワード（第22巻）を包みます。

`DATABASE_URL` にパスワードを書いてしまったときは、起動のときに止めます。

```rust
/// `postgres://ユーザー:パスワード@…` のように、URL にパスワードが入っているか
fn url_has_password(url: &str) -> bool {
    let rest = url.split_once("://").map_or(url, |(_, rest)| rest);
    // 「@」より前（ユーザーの部分）に「:」があれば、パスワードが書かれている
    match rest.split_once('@') {
        Some((user_part, _)) => user_part.contains(':'),
        None => false,
    }
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`split_once`**（Rust の標準ライブラリ）: 文字列を、最初に見つかった区切りの所で2つに分けます。見つからなければ `None` です。
> - **`map_or(初めの値, |…| …)`**（Rust の標準ライブラリ）: `Option` が `Some` なら中身を関数で変え、`None` なら初めの値を使います。

<!-- /first-use -->

実際に、`DATABASE_URL=postgres://rustnote:himitsu@localhost:5433/rustnote` で起動したときの表示です。

```text
設定ファイル: Some(".env")
Error: 設定を読み込めませんでした

Caused by:
    DATABASE_URL にパスワードを書かないでください。パスワードは DATABASE_PASSWORD に書きます
```

- `Caused by:` の下が、止まった理由です（anyhow が、エラーの「原因のつながり」を表示しています。第4巻 UNIT 05）。

### もう一歩: 実務に近い形

#### `.env` の中の `\` に注意

`.env` を読む部品（dotenvy）は、囲んでいない値と、`"` で囲んだ値の中の `\` を、**特別な文字の始まり**として読みます。Windows のパス（`D:\RustNote\cert\rustnote.pfx`）や、グループの名前（`CORP\RustNote-Users`）をそのまま書くと、読めなかったり、書いたのと違う値になったりします（`\\` と2つ書くと、`\` 1つとして読まれます。第21巻 UNIT 06 で、4つの書き方を試しています）。

この教材を作るときに、実際に `TLS_PFX_PATH=D:\claude-tmp\rnwin\rustnote.pfx`（練習の場所）と書いてしまいました。初めの RustNote は、読めなかった行より後を黙って捨てていたため、HTTPS の設定が効かないまま起動してしまい、原因を探すのに時間がかかりました。そこで、読めない行があったら、起動のときに止めるように直しました（`src\app.rs` の `load_env_file`）。直した後の表示です。

```text
Error: 設定ファイル .env の中の「D:\claude-tmp\rnwin\rustnote.pfx」を読めません（Windows のパスは ' で囲んでください）
```

- **直し方:** `\` を含む値は、`'` で囲みます。`'` で囲んだ中の `\` は、ただの文字として読まれます。

```text
TLS_PFX_PATH='D:\RustNote\cert\rustnote.pfx'
ALLOWED_GROUP='CORP\RustNote-Users'
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`'…'`（.env の値）**（設定ファイルの書き方）: `.env` で、値を `'` で囲むと、中の文字（`\` など）を、そのままの文字として読みます。

<!-- /first-use -->

> **ヒント:** 設定の読み方の間違いは、「エラーにならずに、違う値で動いてしまう」のがいちばん怖いことです。読めない時は、黙って続けずに止める。これは、設定を読むプログラムを書くときの大切な考え方です。

### よくあるエラーと読み方

- 上の「パスワードを URL に書いた」と「`\` を囲んでいない」の2つが、この単元のよくあるエラーです。PostgreSQL につながらないときのエラーは、UNIT 08 で扱います。

### RustNote ではここで使う

- `Rust\rustnote_windows\.env.example` に、設定の見本があります。コピーして `.env` を作り、パスワードを書き込みます。`.env` は Git に入れません（`.gitignore` に書いてあります）。

### 練習問題

1. `DATABASE_URL` にパスワードを書かず、`DATABASE_PASSWORD` に分けるのはなぜですか。
2. `.env` に `ALLOWED_GROUP=CORP\RustNote-Users` と書くと、何が起きる心配がありますか。どう書けばよいですか。

### 解答と解説

1. 場所（URL）は、つながらないときのエラーなどでログに出したいが、パスワードはログに出してはいけないからです。分けておけば、URL を表示しても、パスワードは漏れません。
2. `'` で囲んでいない値の `\` は、特別な文字の始まりとして読まれるので、読めなかったり、`\` が消えた別の値になったりする心配があります。`ALLOWED_GROUP='CORP\RustNote-Users'` と `'` で囲みます。

### まとめ

- DB の場所（`DATABASE_URL`）とパスワード（`DATABASE_PASSWORD`）は分けて書く。URL にパスワードを書いたら、起動のときに止める。
- パスワードは `Secret` 型に包み、`{:?}` でも中身が出ないようにする。
- `.env` の中の `\` を含む値は `'` で囲む。読めない行があったら、黙って続けずに止める。

## UNIT 04: つなぎのプール

### この単元のゴール

- PostgreSQL への「つなぎ」を作り置きする理由（プール）を説明できる
- `Db::open` が何をするかを、1行ずつ説明できる
- 全部貸し出し中のとき、何秒待って、どうなるかを説明できる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 200" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-19-0401" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="30" width="200" height="140" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="120" y="56" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">ページの処理</text>
<text x="120" y="100" font-size="30" text-anchor="middle">🧑‍💼🧑‍💼🧑‍💼</text>
<text x="120" y="140" font-size="11" fill="#0f172a" text-anchor="middle">db.client().await で借りる</text>
<rect x="260" y="30" width="200" height="140" rx="12" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="360" y="56" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">台車置き場（プール）</text>
<text x="360" y="100" font-size="30" text-anchor="middle">🛒🛒🛒</text>
<text x="360" y="140" font-size="11" fill="#0f172a" text-anchor="middle">最大 16 台。空きが無ければ 5 秒待つ</text>
<rect x="500" y="30" width="200" height="140" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="600" y="56" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">PostgreSQL</text>
<text x="600" y="100" font-size="30" text-anchor="middle">🏬</text>
<text x="600" y="140" font-size="11" fill="#0f172a" text-anchor="middle">つなぎ1本ごとに、受付係が1人</text>
<line x1="220" y1="100" x2="256" y2="100" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-0401)"/>
<line x1="460" y1="100" x2="496" y2="100" stroke="#475569" stroke-width="2" marker-end="url(#ar-19-0401)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図19-3: たとえ話の絵。台車（つなぎ）を作り置きして、借りて、返す</div>
</div>

PostgreSQL へのつなぎを1本作るには、時間がかかります（第18巻で見た、パスワードの確かめ（scram-sha-256）の往復などがあるため）。リクエストが来るたびに作って捨てていては、遅くなります。

そこで、つなぎを**何本か作り置き**して、台車置き場（プール）に並べておきます。ページの処理は、空いている台車を借りて使い、終わったら返します。全部貸し出し中なら、返ってくるまで少し待ちます。

> **用語:** プール（pool：何かを作り置きして、貸し出したり返してもらったりする仕組み。「つなぎのプール」は、DB へのつなぎを作り置きする仕組み）

### まず動かす最小コード

`src\db.rs` の、プールを作る所です。

```rust
/// 一度に貸し出す接続の数の上限。
/// PostgreSQL の既定の上限（max_connections = 100）よりずっと少なくしておく
pub const POOL_SIZE: usize = 16;

/// DB への入口。中身は接続のプールで、clone しても同じプールを指す（安く複製できる）
#[derive(Clone)]
pub struct Db {
    pool: Pool,
}

impl Db {
    /// 設定に従ってプールを作る。この時点ではまだ接続しない（最初に借りたときにつなぐ）
    pub fn open(config: &Config) -> Result<Db, OpenError> {
        let mut pg: tokio_postgres::Config = config.database_url.parse().map_err(OpenError::BadUrl)?;
        // 秘密のパスワードは、接続の設定を作るこの場所でだけ取り出す
        if let Some(password) = &config.database_password {
            pg.password(password.expose());
        }
        // pg_stat_activity（今の接続の一覧）に出る名前。だれの接続か見分けやすくなる
        pg.application_name("rustnote");
        // つながらないときに、いつまでも待たない
        pg.connect_timeout(Duration::from_secs(5));
        Db::from_pg_config(pg).map_err(OpenError::Pool)
    }

    /// tokio_postgres の接続設定から作る（テストでも使う）
    pub fn from_pg_config(pg: tokio_postgres::Config) -> Result<Db, deadpool_postgres::BuildError> {
        let manager = Manager::from_config(
            pg,
            // 同じサーバーの中の PostgreSQL につなぐので、通信の暗号化（TLS）は使わない
            NoTls,
            ManagerConfig {
                // 返ってきた接続は、次に貸す前に「切れていないか」だけを確かめる
                recycling_method: RecyclingMethod::Fast,
            },
        );
        let pool = Pool::builder(manager)
            .max_size(POOL_SIZE)
            // 全部貸し出し中のとき、返ってくるのを最大 5 秒待つ
            .wait_timeout(Some(Duration::from_secs(5)))
            .create_timeout(Some(Duration::from_secs(5)))
            .recycle_timeout(Some(Duration::from_secs(5)))
            // 待ち時間を数えるのに tokio を使う
            .runtime(Runtime::Tokio1)
            .build()?;
        Ok(Db { pool })
    }

    /// 接続を1つ借りる
    pub async fn client(&self) -> Result<Client, RepoError> {
        Ok(self.pool.get().await?)
    }

    /// DB に問い合わせができるか確かめる（GET /health で使う）
    pub async fn ping(&self) -> Result<(), RepoError> {
        let client = self.client().await?;
        client.simple_query("SELECT 1").await?;
        Ok(())
    }
}
```

> **▼ このコードがやること（日本語で）:** `DATABASE_URL` を読んで、つなぎの設定を作ります。パスワードはここで初めて `Secret` から取り出して渡します。つなぎに `rustnote` という名前を付け、5 秒でつながらなければあきらめる、と決めます。それから、最大 16 本までつなぎを作り置きするプールを作ります。ページの処理は `db.client().await?` で1本借ります。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`tokio_postgres::Config`**（tokio-postgres）: PostgreSQL へのつなぎの設定（ホスト・ポート・ロール・データベース・パスワードなど）。`"postgres://…".parse()` で URL から作れます。
> - **`.password(…)`・`.application_name(…)`・`.connect_timeout(…)`**（tokio-postgres）: 設定に、パスワード・つなぎの名前・つながるまで待つ時間を足します。
> - **`Duration::from_secs(5)`**（Rust の標準ライブラリ）: 5 秒という長さの時間を表す値です。
> - **`NoTls`**（tokio-postgres）: 通信を暗号化しない、という指定。同じコンピューターの中の PostgreSQL につなぐので、暗号化は要りません（第18巻 UNIT 07 の名簿で、自分自身からだけつなげるようにしています）。
> - **`Manager::from_config`**（deadpool-postgres）: 「つなぎの作り方」を決めた物（マネージャー）を作ります。
> - **`RecyclingMethod::Fast`**（deadpool-postgres）: 返ってきたつなぎを、次に貸す前に「切れていないか」だけを確かめる、という指定。
> - **`Pool::builder(…).max_size(…).wait_timeout(…).build()`**（deadpool-postgres）: プールを作ります。`max_size` が作り置きの最大の数、`wait_timeout` が「全部貸し出し中のとき、何秒待つか」です。
> - **`Runtime::Tokio1`**（deadpool-postgres）: 待ち時間を数えるのに tokio を使う、という指定。
> - **`pool.get().await`**（deadpool-postgres）: プールから、つなぎを1本借ります。借りた物（`Client`）が片付く（変数のスコープが終わる）と、自動でプールに返ります。
> - **`simple_query("SELECT 1")`**（tokio-postgres）: 値を渡さない、簡単な SQL を送ります。`SELECT 1` は「1 を返して」というだけの SQL で、DB が答えられるかを確かめるのに使います。

<!-- /first-use -->

### もう一歩: 実務に近い形

#### 16 本と 5 秒の決め方

- PostgreSQL は、既定で同時に 100 本までのつなぎを受け付けます（第18巻 UNIT 03 の `max_connections`）。つなぎ1本ごとに、PostgreSQL の中で受付係のプログラムが1つ動き、メモリを使います。RustNote は社内の数十人で使う物なので、16 本あれば足ります。
- 全部貸し出し中で 5 秒待っても空かなければ、エラー（500）にします。いつまでも待つと、利用者の画面が固まったままになり、それを見た人がもう一度ボタンを押して、さらに混む、ということが起きるからです。

#### 借りたつなぎは、早く返す

`let client = db.client().await?;` で借りたつなぎは、`client` の変数が片付くまで返りません。だから、リポジトリのメソッドの中で借りて、メソッドが終わるときに返すようにしています。ページの処理の中で、長い間借りっぱなしにしないようにします。

### よくあるエラーと読み方

- つながらないとき（パスワード・ポートの間違い）のエラーは、UNIT 08 で、実際の表示で読みます。

### RustNote ではここで使う

- `src\db.rs` の `Db` を、`src\state.rs` の `AppState` に入れて、各リポジトリに渡しています。`Db` は clone しても同じプールを指すので、いくつのリポジトリに渡しても、プールは1つです。

### 練習問題

1. つなぎをリクエストのたびに作らずに、プールで作り置きするのはなぜですか。
2. 16 本全部が貸し出し中のとき、17 人目のリクエストはどうなりますか。

### 解答と解説

1. つなぎを1本作るには、パスワードの確かめなどの往復があって時間がかかるからです。作り置きすれば、その時間がかかりません。
2. 返ってくるのを最大 5 秒待ちます（`wait_timeout`）。5 秒のうちに返ってくれば、それを借りて続けます。返ってこなければ、エラー（500）になります。

### まとめ

- つなぎを作るのは時間がかかるので、プール（deadpool-postgres）で作り置きして貸し出す。
- `Db::open` は、URL を読み、パスワードを渡し、名前と待つ時間を決めて、最大 16 本のプールを作る。
- 全部貸し出し中なら 5 秒待ち、それでも空かなければエラーにする。借りたつなぎは早く返す。

## UNIT 05: マイグレーション

### この単元のゴール

- SQLite（Turso）の表の作り方と、PostgreSQL の表の作り方の違いを、型の表で説明できる
- マイグレーションを1つずつトランザクションの中で適用すると、失敗したときに何も残らないことを、実際の表示で説明できる
- アドバイザリロックで、マイグレーションが二重に走らないようにする仕組みを説明できる

### たとえ話でつかむ

新しい倉庫に、棚（表）を組み立てます。組み立ての説明書（マイグレーションの SQL）は、遠くの貸し倉庫用に書いた物を、新しい倉庫の部品（型）に合わせて書き直します。

組み立ての途中で部品が合わなかったら、**途中まで組んだ棚も全部ばらして、元の更地に戻します**（トランザクション）。中途半端な棚が残ると、次に組み立てるとき「どこまでできているか」が分からなくなるからです。

また、2人の作業員（アプリが2つ同時に起動したとき）が、同じ棚を同時に組み立て始めないように、「組み立て中」の札（アドバイザリロック）を1枚だけ用意して、札を持っている人だけが作業します。

### まず動かす最小コード

ノートの表（`migrations\0002_notes.sql`）を、Turso 版と比べます。

Turso（SQLite）版:

```sql
CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title TEXT NOT NULL CHECK (length(title) BETWEEN 1 AND 80),
    body TEXT NOT NULL DEFAULT '',
    done INTEGER NOT NULL DEFAULT 0 CHECK (done IN (0, 1)),
    version INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);
```

PostgreSQL 版:

```sql
-- 0002: ノートのテーブル
-- title は 1〜80 文字（char_length() は文字数を数える。Rust 側の chars().count() と同じ）。
-- done は true（完了）か false（未完了）。
-- version は楽観的ロック用の番号。更新のたびに 1 増える。
-- 日時は TIMESTAMPTZ（時差の情報つきの日時）。表示するときに日本時間に直す。
CREATE TABLE notes (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title TEXT NOT NULL CHECK (char_length(title) BETWEEN 1 AND 80),
    body TEXT NOT NULL DEFAULT '',
    done BOOLEAN NOT NULL DEFAULT false,
    version BIGINT NOT NULL DEFAULT 1,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 「自分のノートを新しい順に」を速くするための索引
CREATE INDEX idx_notes_user_updated ON notes (user_id, updated_at DESC, id DESC);
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`BIGINT`**（PostgreSQL の型）: 大きな整数（Rust の `i64` と同じ範囲）。
> - **`GENERATED ALWAYS AS IDENTITY`**（PostgreSQL の SQL）: 行を足すたびに、PostgreSQL が 1, 2, 3, … と番号を振る列にします。SQLite の `AUTOINCREMENT` に当たります。`ALWAYS` は「アプリが番号を指定するのを許さない」という意味です。
> - **`BOOLEAN`**（PostgreSQL の型）: `true` か `false` だけを入れる型。Rust の `bool` と同じです。
> - **`TIMESTAMPTZ`**（PostgreSQL の型）: 時差の情報つきの日時（timestamp with time zone の短い書き方）。PostgreSQL の中では世界の基準の時刻（UTC）でしまい、取り出すときに好きな地域の時刻に直せます。
> - **`now()`**（PostgreSQL の関数）: 今の日時（トランザクションが始まった時刻）。
> - **`char_length(…)`**（PostgreSQL の関数）: 文字列の文字数を数えます（バイト数ではありません）。

<!-- /first-use -->

違いを表にまとめます。

| 何を | Turso（SQLite）版 | PostgreSQL 版 | 理由 |
|---|---|---|---|
| 番号の列 | `INTEGER PRIMARY KEY AUTOINCREMENT` | `BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY` | PostgreSQL の決まった書き方 |
| ほかの表の番号 | `INTEGER` | `BIGINT` | 番号の列と型をそろえる |
| 文字数 | `length(…)` | `char_length(…)` | PostgreSQL の `length` も文字数だが、名前で意味がはっきり分かる方にした |
| 完了か | `INTEGER`（0 か 1）＋ `CHECK` | `BOOLEAN` | 本物の真偽の型がある |
| 日時 | `TEXT`（`datetime('now')` の文字列） | `TIMESTAMPTZ`（`now()`） | 日時の型がある。時差も扱える |
| バイトの並び | `BLOB` | `BYTEA` | PostgreSQL の名前 |

- Windows 版の `users` の表は、メールアドレスとパスワードの代わりに、Windows のアカウントの名前（`account_key`・`account_name`）を持ちます（第21巻）。
- 画像の表 `note_images`（`0004_note_images.sql`）は、第20巻で読みます。

実際に、できた表を psql の `\d notes` で見た結果です。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`\d 表の名前`**（psql のコマンド）: 表の形（列・型・索引・制約）を見せます。`d` は describe（説明する）の頭文字です。

<!-- /first-use -->


```text
                                     テーブル"public.notes"
     列     |          タイプ          | 照合順序 | Null 値を許容 |          デフォルト          
------------+--------------------------+----------+---------------+------------------------------
 id         | bigint                   |          | not null      | generated always as identity
 user_id    | bigint                   |          | not null      | 
 title      | text                     |          | not null      | 
 body       | text                     |          | not null      | ''::text
 done       | boolean                  |          | not null      | false
 version    | bigint                   |          | not null      | 1
 created_at | timestamp with time zone |          | not null      | now()
 updated_at | timestamp with time zone |          | not null      | now()
インデックス:
    "notes_pkey" PRIMARY KEY, btree (id)
    "idx_notes_user_updated" btree (user_id, updated_at DESC, id DESC)
Check 制約:
    "notes_title_check" CHECK (char_length(title) >= 1 AND char_length(title) <= 80)
外部キー制約:
    "notes_user_id_fkey" FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
参照元:
    TABLE "note_images" CONSTRAINT "note_images_note_id_fkey" FOREIGN KEY (note_id) REFERENCES notes(id) ON DELETE CASCADE
```

- `timestamp with time zone` が `TIMESTAMPTZ` の正式な名前です。
- `BETWEEN 1 AND 80` は、PostgreSQL の中で `>= 1 AND <= 80` に書き換えて覚えられています（意味は同じです）。
- `参照元:` は、「この表を指している、ほかの表」です。画像の表（`note_images`）が、ノートを指しています。

### もう一歩: 実務に近い形

#### 失敗したら、何も残らない

マイグレーションを適用する `src\db.rs` の `migrate_locked` です。

```rust
    let mut newly_applied = Vec::new();
    for migration in MIGRATIONS {
        if applied.iter().any(|v| v == migration.version) {
            continue;
        }
        let apply_error = |source| MigrateError::Apply {
            version: migration.version,
            source,
        };
        let tx = client.transaction().await.map_err(apply_error)?;
        // 途中で失敗したら、tx が片付くときに、その版の変更がすべて取り消される
        apply(&tx, migration).await.map_err(apply_error)?;
        tx.commit().await.map_err(apply_error)?;
        newly_applied.push(migration.version);
    }
    Ok(newly_applied)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`client.transaction().await`**（tokio-postgres・deadpool-postgres）: トランザクションを始めます（第7巻 UNIT 05）。返ってくる `Transaction` を `commit()` せずに片付けると、そのトランザクションの変更はすべて取り消されます（ROLLBACK）。
> - **`batch_execute(…)`**（tokio-postgres）: `;` で区切った、いくつもの SQL を続けて実行します。マイグレーションのファイルには `CREATE TABLE` と `CREATE INDEX` などが並んでいるので、これを使います。

<!-- /first-use -->

- Turso 版では、失敗したときに `tx.rollback()` を自分で呼んでいました。tokio-postgres では、`commit()` せずに `tx` が片付くと、自動で取り消されます。`?` でエラーを返すと `tx` が片付くので、`rollback()` を書かなくても取り消されます。

PostgreSQL では、`CREATE TABLE` もトランザクションの中で取り消せます。実際に psql で確かめました。2つ目の表に、SQLite の書き方（`DATETIME`）をうっかり残した、という想定です。

```sql
\encoding UTF8
BEGIN;
CREATE TABLE demo_a (id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE demo_b (id BIGINT PRIMARY KEY, created DATETIME NOT NULL);
INSERT INTO demo_a (name) VALUES ('test');
COMMIT;
SELECT to_regclass('demo_a') AS demo_a, to_regclass('demo_b') AS demo_b;
```

これを `demo.sql` として保存し、`psql -h localhost -p 5433 -U rustnote -d rustnote_test -f demo.sql` で流した結果です。

```text
BEGIN
CREATE TABLE
psql:demo.sql:4: ERROR:  type "datetime" does not exist
行 1: ...EATE TABLE demo_b (id BIGINT PRIMARY KEY, created DATETIME N...
                                                           ^
psql:demo.sql:5: ERROR:  current transaction is aborted, commands ignored until end of transaction block
ROLLBACK
 demo_a | demo_b 
--------+--------
        | 
(1 行)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`to_regclass('表の名前')`**（PostgreSQL の関数）: その名前の表があれば名前を、無ければ空（NULL）を返します。表があるかを確かめるのに使います。
> - **`psql -f ファイル`**（psql のオプション）: ファイルに書いた SQL を、上から順に流します。

<!-- /first-use -->

1行ずつ読みます。

- `CREATE TABLE` … 1つ目の表 `demo_a` は、いったんできました。
- `ERROR:  type "datetime" does not exist` … 「datetime という型はありません」。`DATETIME` は SQLite や MySQL の書き方で、PostgreSQL にはありません。`^` の印が、間違いの場所を指しています。
- `ERROR:  current transaction is aborted, commands ignored until end of transaction block` … 「今のトランザクションは失敗したので、終わるまでの命令は無視します」。エラーの後の `INSERT` は実行されませんでした。
- `ROLLBACK` … `COMMIT` と書いたのに、`ROLLBACK`（取り消し）と表示されています。失敗したトランザクションは、確定できないからです。
- 最後の表で、`demo_a` も `demo_b` も空です。**1つ目の表も、残っていません。**

> **ヒント:** エラーが英語なのは、第18巻 UNIT 08 で、サーバーのメッセージを英語（`lc_messages = 'C'`）にしたからです。英語のエラーは、そのままインターネットで調べられます。

#### アドバイザリロック

```rust
    // 2つのアプリが同時に起動しても、マイグレーションが二重に走らないように、
    // 「アドバイザリロック」（番号で決める、アプリどうしの約束の鍵）を取る。
    // 番号は何でもよいが、ほかの用途と重ならないものにする。
    client
        .execute("SELECT pg_advisory_lock(7241001)", &[])
        .await
        .map_err(|e| MigrateError::Prepare(e.into()))?;
    let result = migrate_locked(&mut client).await;
    // 成功しても失敗しても、鍵は返す
    let unlock = client.execute("SELECT pg_advisory_unlock(7241001)", &[]).await;
    let applied = result?;
    unlock.map_err(|e| MigrateError::Prepare(e.into()))?;
    Ok(applied)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_advisory_lock(番号)`**（PostgreSQL の関数）: その番号の「鍵」を取ります。ほかのつなぎが同じ番号の鍵を持っていれば、返されるまで待ちます。表やデータには何もせず、アプリどうしの約束にだけ使う鍵です（advisory は「助言の」という意味）。
> - **`pg_advisory_unlock(番号)`**（PostgreSQL の関数）: その番号の鍵を返します。

<!-- /first-use -->

- 本番で、サービスの再起動と、手で起動したアプリ（selftest など）が重なっても、マイグレーションは片方ずつ走ります。後から鍵を取った方は、`schema_migrations` を見て「もう適用済み」と分かり、何もしません。
- `migrate_locked` が失敗しても、`?` で抜ける前に、鍵を返しています（`result?` を、鍵を返した後に書いている）。

> **注意:** 2つのアプリを同時に起動して、片方が鍵を待つ様子は、この教材では試していません。

#### 適用済みの記録

起動した後に、`schema_migrations` の表を psql で見た結果です。

```text
     version      |          applied_at           
------------------+-------------------------------
 0001_users       | 2026-12-19 08:25:15.029232+09
 0002_notes       | 2026-12-19 08:25:15.107086+09
 0003_sessions    | 2026-12-19 08:25:15.226565+09
 0004_note_images | 2026-12-19 08:25:15.307743+09
(4 行)
```

- `+09` は「日本の時刻（世界の基準の時刻より 9 時間進んでいる）」という意味です。`TIMESTAMPTZ` の列を psql で見ると、psql の時刻の設定（このパソコンでは日本）に直して表示されます。

### よくあるエラーと読み方

#### エラー1: SQLite の書き方が残っている

上の `type "datetime" does not exist` がその例です。ほかにも、`AUTOINCREMENT` を残すと、PostgreSQL は `syntax error at or near "AUTOINCREMENT"`（その近くの書き方がおかしい）と言います（この表示は取っていません）。

- **直し方:** UNIT 05 の型の表を見て、PostgreSQL の書き方に直します。

#### エラー2: 適用済みのマイグレーションのファイルを書き換えた

一度適用したマイグレーションのファイルを後から書き換えても、`schema_migrations` に版の名前があるので、もう一度は流れません（第7巻 UNIT 06 と同じです）。

- **直し方:** 表を変えたいときは、新しい番号のファイル（`0005_…sql`）を足します。

### RustNote ではここで使う

- `migrations\` の4つのファイル（`0001_users.sql`〜`0004_note_images.sql`）を、`src\db.rs` の `MIGRATIONS` が `include_str!` で実行ファイルに埋め込んでいます。本番の仮想サーバーには、SQL のファイルを置かなくても、`rustnote.exe` だけでマイグレーションができます。

### 練習問題

1. SQLite の `done INTEGER NOT NULL DEFAULT 0 CHECK (done IN (0, 1))` は、PostgreSQL ではどう書きますか。
2. マイグレーションの途中で失敗したとき、その版で作りかけた表はどうなりますか。
3. アドバイザリロックは、何を防ぐために取っていますか。

### 解答と解説

1. `done BOOLEAN NOT NULL DEFAULT false` です。PostgreSQL には本物の真偽の型（`BOOLEAN`）があるので、`CHECK` は要りません。
2. トランザクションの中で流しているので、全部取り消されて、残りません（psql の例で、1つ目の表 `demo_a` も残らなかったのと同じです）。
3. 2つのアプリ（サービスと、手で動かしたアプリなど）が同時に起動したときに、同じマイグレーションが二重に流れることを防ぎます。

### まとめ

- 型は PostgreSQL の物に書き直す（`BIGINT GENERATED ALWAYS AS IDENTITY`・`BOOLEAN`・`TIMESTAMPTZ`・`BYTEA`）。
- マイグレーションは1つずつトランザクションの中で流す。失敗したら、その版で作りかけた表も残らない。
- アドバイザリロックで、マイグレーションが同時に二重に走らないようにする。

## UNIT 06: リポジトリ

### この単元のゴール

- tokio-postgres で、SQL の中の値の場所を `$1`・`$2` と書き、値を渡せる
- `query_one`・`query_opt`・`query`・`execute` を、返ってくる行の数で使い分けられる
- `RETURNING`・`ILIKE`・`ON CONFLICT` を読める
- Rust の型と PostgreSQL の型の対応を説明でき、型が合わないときのエラーを読める

### たとえ話でつかむ

配送係（リポジトリ）が、新しい倉庫の伝票（SQL）を書きます。伝票の決まりが少し違います。

- 品物の欄は「`?1`」ではなく「`$1`」と書く
- 「しまった後の品物の札（番号・日時）を、そのまま返して」と頼める（`RETURNING`）
- 伝票に書く数の大きさ（型）を、倉庫の棚の大きさ（列の型）とぴったり合わせる。合わないと、倉庫の人が受け取らない

### まず動かす最小コード

ノートを追加する `src\repository\notes.rs` の `insert` です。

```rust
    async fn insert(&self, owner: UserId, note: &NewNote) -> Result<Note, RepoError> {
        let client = self.db.client().await?;
        // PostgreSQL では、SQL の中の値の場所を $1, $2, … と書く
        let sql = format!(
            "INSERT INTO notes (user_id, title, body) VALUES ($1, $2, $3) RETURNING {}",
            note_columns()
        );
        // query_one: 行がちょうど 1 つ返ってくるはずの SQL に使う
        let row = client
            .query_one(&sql, &[&owner.get(), &note.title.as_str(), &note.body.as_str()])
            .await?;
        row_to_note(&row)
    }
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`$1`・`$2`・`$3`**（PostgreSQL の SQL）: SQL の中の「値を後から入れる場所」。libSQL の `?1` に当たります。値は SQL の文字とは別に送られるので、利用者が入力した文字が SQL として動いてしまうこと（SQL インジェクション。第7巻 UNIT 07）は起きません。
> - **`&[&値1, &値2, …]`**（tokio-postgres の値の渡し方）: `$1`・`$2` に入れる値を、順番に並べて渡します。どの値も `&` を付けて渡します。
> - **`RETURNING 列, …`**（PostgreSQL の SQL）: `INSERT`・`UPDATE`・`DELETE` した行の、その後の値を返してもらいます。PostgreSQL が振った番号（`id`）や、`now()` で入った日時を、もう一度 `SELECT` しなくても受け取れます。
> - **`query_one`**（tokio-postgres）: 行がちょうど1つ返ってくる SQL に使います。0 行や 2 行以上ならエラーです。

<!-- /first-use -->

返ってくる行の数で、4つのメソッドを使い分けます。

| メソッド | 返ってくる物 | RustNote で使う所 |
|---|---|---|
| `query_one` | 1行（`Row`）。0行や2行以上はエラー | 追加（`INSERT … RETURNING`）・件数（`COUNT(*)`） |
| `query_opt` | 0行か1行（`Option<Row>`） | 1件を探す・更新（`UPDATE … RETURNING`。持ち主が違えば 0 行） |
| `query` | 何行でも（`Vec<Row>`） | 一覧・検索 |
| `execute` | 変わった行の数（`u64`） | 削除（`DELETE`）。0 なら「見つからない」 |

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`query_opt`**（tokio-postgres）: 行が 0 か 1 つ返ってくる SQL に使います。0 行なら `None` です。
> - **`query`**（tokio-postgres）: 何行でも返ってくる SQL に使います。結果は `Vec<Row>`（行の並び）です。
> - **`execute`**（tokio-postgres）: 行を返さない SQL（`DELETE` など）に使い、変わった行の数を返します。
> - **`row.try_get::<_, 型>(列の番号)`**（tokio-postgres）: 行の、その番号の列を、指定した Rust の型で読みます。型が合わなければ `Err` になります。番号は 0 から数えます。

<!-- /first-use -->

### もう一歩: 実務に近い形

#### Rust の型と PostgreSQL の型

tokio-postgres は、Rust の型と PostgreSQL の型が**ぴったり合うとき**だけ、値をやり取りします。

| PostgreSQL の型 | Rust の型 | RustNote の例 |
|---|---|---|
| `BIGINT`（int8） | `i64` | `id`・`user_id`・`version`・`COUNT(*)` |
| `INTEGER`（int4） | `i32` | 画像の `width`・`height`（第20巻） |
| `TEXT` | `String`（読む）・`&str`（渡す） | `title`・`body` |
| `BOOLEAN` | `bool` | `done` |
| `BYTEA` | `Vec<u8>`（読む）・`&[u8]`（渡す） | セッションの `token_hash`・画像 |
| `TIMESTAMPTZ` | `std::time::SystemTime` | セッションの `expires_at` |

- `COUNT(*)` は、PostgreSQL では `BIGINT` を返します。だから `i64` で読みます。
- `SystemTime` は、Rust の標準ライブラリの「ある瞬間の時刻」の型です。tokio-postgres は、`SystemTime` と `TIMESTAMPTZ` を、そのままやり取りできます。セッションの有効期限（`expires_at`）は、これで渡しています。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`std::time::SystemTime`**（Rust の標準ライブラリ）: パソコンの時計で見た「ある瞬間」を表す型。`SystemTime::now()` で今の瞬間が取れます。

<!-- /first-use -->

#### 画面に出す日時は、PostgreSQL の中で日本時間の文字にする

ノートの作成日時・更新日時は、画面に「2026-12-19 08:30:12」のように出すだけです。そこで、PostgreSQL の中で日本時間の文字列に直してから受け取ります（`src\repository.rs`）。

```rust
/// 日時を日本時間の「YYYY-MM-DD HH24:MI:SS」の文字列にして読む SQL の式。
/// 例: `jst("created_at")` → `to_char(created_at AT TIME ZONE 'Asia/Tokyo', 'YYYY-MM-DD HH24:MI:SS')`
fn jst(column: &str) -> String {
    format!("to_char({column} AT TIME ZONE 'Asia/Tokyo', 'YYYY-MM-DD HH24:MI:SS')")
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`日時 AT TIME ZONE 'Asia/Tokyo'`**（PostgreSQL の SQL）: `TIMESTAMPTZ` の日時を、日本の時刻に直します。`Asia/Tokyo` は、日本の時刻の決まった名前です。
> - **`to_char(日時, '書式')`**（PostgreSQL の関数）: 日時を、決めた書式の文字列にします。`YYYY` は西暦4桁、`MM` は月、`DD` は日、`HH24` は 0〜23 時、`MI` は分、`SS` は秒です。

<!-- /first-use -->

- Turso 版は、日時を UTC（世界の基準の時刻）の文字列でしまい、その文字をそのまま画面に出していました（日本の時刻より 9 時間遅れて見えていました）。PostgreSQL 版は、日時の型（`TIMESTAMPTZ`）でしまい、読むときに日本時間の文字にします。`'Asia/Tokyo'` と決めて直しているので、仮想サーバーの Windows の時刻の設定が日本でなくても、表示は日本時間になります。

#### キーワード検索: `ILIKE` と `ESCAPE`

```rust
        // キーワードが無いときは「%」（何にでも一致する）で検索する
        let pattern = match &query.keyword {
            Some(keyword) => format!("%{}%", escape_like(keyword)),
            None => "%".to_string(),
        };
        // LIKE の中の \ を「次の文字をそのまま扱う」という意味にする（ESCAPE '\'）
        // ILIKE は、大文字と小文字を区別しない LIKE（PostgreSQL の機能）
        let condition = "user_id = $1 AND (title ILIKE $2 ESCAPE '\\' OR body ILIKE $2 ESCAPE '\\')";
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`ILIKE`**（PostgreSQL の SQL）: 大文字と小文字を区別しない `LIKE`（第7巻 UNIT 02）。`rust` で `Rust` も見つかります。SQLite の `LIKE` は、英字の大文字・小文字を、もともと区別しませんでした。PostgreSQL の `LIKE` は区別するので、Turso 版と同じ動きにするために `ILIKE` を使います。
> - **`ESCAPE '\'`**（SQL）: `LIKE`・`ILIKE` の中で、`\` を「次の文字を、特別な意味ではなく、ただの文字として扱う」印にします。`100%` で検索したときの `%` が「何にでも一致する」にならないように、`escape_like` で `100\%` にしてから渡します。

<!-- /first-use -->

- Rust の文字列 `"…ESCAPE '\\'…"` の `\\` は、Rust の書き方で「`\` 1文字」です。PostgreSQL に届く SQL は `ESCAPE '\'` です。

#### 楽観的ロック: `UPDATE … WHERE version = $5 RETURNING …`

```rust
        // version が一致したときだけ更新し、version を 1 増やす
        let sql = format!(
            "UPDATE notes
                SET title = $1, body = $2, version = version + 1, updated_at = now()
              WHERE id = $3 AND user_id = $4 AND version = $5
              RETURNING {}",
            note_columns()
        );
        let row = client
            .query_opt(
                &sql,
                &[
                    &note.title.as_str(),
                    &note.body.as_str(),
                    &id.get(),
                    &owner.get(),
                    &expected_version,
                ],
            )
            .await?;
        if let Some(row) = row {
            return row_to_note(&row);
        }
        // 1行も更新されなかった: ノートが無いのか、version が違うのかを見分ける
        match self.find(owner, id).await? {
            Some(_) => Err(RepoError::VersionMismatch),
            None => Err(RepoError::NotFound),
        }
```

- 考え方は第7巻 UNIT 05 の楽観的ロックと同じです。`RETURNING` があるので、更新できたときは、更新後のノートを、その場で受け取れます。

#### 「無ければ追加、あれば更新」を1つの SQL で: `ON CONFLICT`

Windows のログインが通ったとき、その人の行が `users` に無ければ作り、あれば最後にログインした日時を更新します（`src\repository\users.rs`）。

```rust
        // ON CONFLICT … DO UPDATE: 同じ account_key の行が既にあれば、追加の代わりに更新する。
        // 「探して、無ければ追加」を 1 つの SQL で行うので、同じ人が同時にログインしても二重にならない
        let row = client
            .query_one(
                "INSERT INTO users (account_key, account_name) VALUES ($1, $2)
                 ON CONFLICT (account_key)
                 DO UPDATE SET account_name = EXCLUDED.account_name, last_login_at = now()
                 RETURNING id, account_name",
                &[&account.key(), &account.as_str()],
            )
            .await?;
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`ON CONFLICT (列) DO UPDATE SET …`**（PostgreSQL の SQL）: `INSERT` しようとした行が、その列の `UNIQUE`（重なってはいけない）に引っかかったら、追加の代わりに、既にある行を更新します。「追加か更新か」を1つの SQL で行うので、upsert（update と insert を合わせた言葉）と呼ばれます。
> - **`EXCLUDED.列`**（PostgreSQL の SQL）: `ON CONFLICT` の中で、「追加しようとして、はじかれた方の値」を指します。

<!-- /first-use -->

### よくあるエラーと読み方

#### エラー1: 型が合わない（渡すとき・読むとき）

いちばんよくある間違いです。わざと間違えた小さなプログラムで、実際の表示を取りました。1) は、`BIGINT` の列（`notes.id`）に `i32` の値を渡したとき、2) は、`COUNT(*)`（`BIGINT`）を `i32` で読んだときです。

```text
1) error serializing parameter 0
   原因: cannot convert between the Rust type `i32` and the Postgres type `int8`
2) error deserializing column 0
   原因: cannot convert between the Rust type `i32` and the Postgres type `int8`
3) i64 として読むと 1
```

- `error serializing parameter 0` … 「0 番目の値（`$1`）を、送る形にできません」。
- `error deserializing column 0` … 「0 番目の列を、Rust の値にできません」。
- `cannot convert between the Rust type `i32` and the Postgres type `int8`` … 「Rust の `i32` と、PostgreSQL の `int8` の間で変換できません」。`int8` は `BIGINT` の別名です（8 バイトの整数）。
- **直し方:** 上の型の表を見て、`BIGINT` には `i64` を使います。3) のように `i64` で読めば成功します。
- このエラーは、コンパイルのときではなく、**動かしたときに**出ます。だから、リポジトリのメソッドは、自動テスト（UNIT 07）で一度は動かしておきます。

> **注意:** このエラーは、表示を見るためだけの一時的なプログラム（`DATABASE_URL` の DB につないで、上の 3 つを試すだけの物）で取りました。そのプログラムは、完成したコードには入れていません。

#### エラー2: `$` の番号と、渡した値の数が合わない

`$1`〜`$3` を書いたのに、値を2つしか渡さないと、エラーになります（この表示は取っていません）。

- **直し方:** SQL の `$` の数と、`&[…]` に並べた値の数・順番を、見比べます。

### RustNote ではここで使う

- `src\repository\notes.rs`（ノート）・`users.rs`（利用者）・`sessions.rs`（ログイン中の印）・`images.rs`（画像。第20巻）の4つのファイルが、この単元の書き方で書かれています。

### 練習問題

1. 「自分のノートを1件探す」SQL には、`query_one`・`query_opt`・`query` のどれを使いますか。理由も答えてください。
2. `SELECT COUNT(*) FROM notes` の結果を、`row.try_get::<_, i32>(0)` で読むと、どうなりますか。
3. 検索に `LIKE` ではなく `ILIKE` を使うのはなぜですか。

### 解答と解説

1. `query_opt` です。見つかれば1行、見つからない（無い・他人のノート）なら 0 行なので、`Option<Row>` で受け取ります。`query_one` だと、0 行のときにエラーになります。
2. 動かしたときに `error deserializing column 0`（原因: `cannot convert between the Rust type `i32` and the Postgres type `int8``）のエラーになります。`COUNT(*)` は `BIGINT` を返すので、`i64` で読みます。
3. PostgreSQL の `LIKE` は大文字と小文字を区別するので、`rust` で `Rust` が見つかりません。Turso 版（SQLite の `LIKE`）と同じように、区別せずに探すために `ILIKE` を使います。

### まとめ

- 値の場所は `$1`・`$2`。値は `&[&値, …]` で順番に渡す。
- 返ってくる行の数で `query_one`・`query_opt`・`query`・`execute` を使い分ける。
- `RETURNING` で、追加・更新した後の値をその場で受け取る。`ON CONFLICT` で「無ければ追加、あれば更新」。
- Rust の型と PostgreSQL の型は、ぴったり合わせる（`BIGINT` は `i64`）。合わないと、動かしたときにエラーになる。

## UNIT 07: 自動テスト

### この単元のゴール

- PostgreSQL を使う自動テストを、テストどうしがぶつからないように、スキーマで分けて書ける
- `cargo test --test repository` の結果を読める
- テストが終わらなくなったときに、`pg_stat_activity`・`pg_locks` で原因を調べられる

### たとえ話でつかむ

Turso 版のテストは、テストごとに**使い捨てのノート**（一時フォルダの中の DB のファイル）を新しく1冊用意していました。

PostgreSQL 版では、倉庫（PostgreSQL）は1つだけです。そこで、テストごとに、倉庫の中に**名前の付いた別々の箱**（スキーマ）を用意して、その箱の中にだけ棚（表）を組み立てます。テストが終わったら、箱ごと捨てます。テストは同時にいくつも動きますが、箱が別々なので、ぶつかりません。

> **用語:** スキーマ（schema：1つのデータベースの中の、表を入れる「箱」。同じ名前の表でも、箱が違えば別の表になる。普段使っている表は `public` という箱に入っている）

### まず動かす最小コード

テストで使う道具（`tests\common\mod.rs`）の、DB を用意する所です。

```rust
/// テストごとのスキーマに付ける番号
static NEXT: AtomicU32 = AtomicU32::new(1);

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
```

> **▼ このコードがやること（日本語で）:** 「t_プロセスの番号_通し番号」という、ほかのテストと重ならない名前を作ります。テスト用の PostgreSQL に1本つないで、その名前のスキーマ（箱）を作ります。それから、「表を探すときは、この箱の中だけを見る」と決めたプールを作り、マイグレーションを流して、空の表をそろえます。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`static NEXT: AtomicU32`**（Rust の標準ライブラリ）: プログラム全体で1つだけある、いくつものスレッドから同時に増やしても数がずれない整数（atomic は「分けられない」という意味）。
> - **`fetch_add(1, Ordering::SeqCst)`**（Rust の標準ライブラリ）: 今の値を返し、同時に 1 増やします。`Ordering::SeqCst` は「いちばん厳しい順番の守り方」の指定で、迷ったらこれを使います。
> - **`std::process::id()`**（Rust の標準ライブラリ）: 今動いているプログラム（プロセス）の番号。テストの実行ファイルが違えば番号も違うので、名前が重なりません。
> - **`config.connect(NoTls).await`**（tokio-postgres）: プールを通さずに、1本だけつなぎます。返ってくる2つのうち、`client` は SQL を送る物、`connection` は実際に通信をする係です。
> - **`tokio::spawn(connection)`**（tokio-postgres の決まった書き方）: 通信をする係（`connection`）を、別の仕事として動かし続けます。これを忘れると、`client` で SQL を送っても、返事が来ずに止まったままになります。
> - **`CREATE SCHEMA 名前`・`DROP SCHEMA IF EXISTS 名前 CASCADE`**（PostgreSQL の SQL）: スキーマ（箱）を作る・消す。`CASCADE` は「中の表なども全部まとめて消す」という意味です。
> - **`search_path`**（PostgreSQL の設定）: 表の名前だけを書いたとき（`notes` など）、どのスキーマから探すかの順番。テストでは、そのテストの箱だけにします。
> - **`config.options("-c 設定=値")`**（tokio-postgres）: つないだときに、そのつなぎだけで使う PostgreSQL の設定を決めます。

<!-- /first-use -->

#### テスト用のデータベースを決める

テストは、`.env` の `TEST_DATABASE_URL`・`TEST_DATABASE_PASSWORD` で決めた PostgreSQL を使います（UNIT 03）。本物のデータ（`rustnote`）とは別のデータベース（`rustnote_test`）にします。テストは表を作ったり消したりするので、間違えて本物のデータベースを指すと危険です。

> **注意:** `rustnote_test` は、第18巻 UNIT 06 で、`rustnote` ロールを持ち主にして作りました。スキーマを作るには、そのデータベースで `CREATE` の権限が要ります。持ち主なら持っています。

#### 実際に動かす

```powershell
cargo test --test repository
```

実際の出力です。

```text
    Finished `test` profile [unoptimized + debuginfo] target(s) in 2.43s
     Running tests\repository.rs (target\debug\build\rustnote/b6341a4f4ba5c0e4\out\repository-b6341a4f4ba5c0e4.exe)

running 13 tests
test search_filters_by_keyword_and_paginates ... ok
test sessions_expire ... ok
test toggle_and_delete ... ok
test notes_are_isolated_per_owner ... ok
test images_belong_to_the_owner_of_the_note ... ok
test too_many_images_are_refused ... ok
test deleting_a_session_logs_out ... ok
test same_account_in_different_case_is_one_user ... ok
test note_dates_are_japan_time_strings ... ok
test image_columns_are_not_compressed_again ... ok
test deleting_a_note_deletes_its_images ... ok
test migrations_are_applied_only_once ... ok
test update_uses_optimistic_locking ... ok

test result: ok. 13 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 10.99s
```

- `--test repository` は、`tests\repository.rs` のテストだけを動かす、という指定です（第8巻 UNIT 01）。
- 13 個のテストが、同時に動いています（終わった順に表示されるので、順番は毎回変わります）。スキーマが別々なので、ぶつかりません。
- 実行ファイルの場所（`target\debug\build\rustnote/…\out\…`）は、Rust 1.100 からの場所です（第4巻 UNIT 10）。

テストの例を1つ読みます（楽観的ロック）。

```rust
#[tokio::test]
async fn update_uses_optimistic_locking() {
    let test = common::test_db().await;
    let users = PgUserRepository::new(test.db.clone());
    let notes = PgNoteRepository::new(test.db.clone());
    let alice = create_user(&users, "TEST\\alice").await;
    let note = notes.insert(alice.id, &new_note("初版", "")).await.unwrap();

    // version 1 で更新 → 成功して version 2 になる
    let updated = notes
        .update(alice.id, note.id, &new_note("第2版", "本文"), 1)
        .await
        .unwrap();
    assert_eq!(updated.title, "第2版");
    assert_eq!(updated.version, 2);

    // 古い version 1 のまま更新しようとすると VersionMismatch
    let stale = notes
        .update(alice.id, note.id, &new_note("古い画面から", ""), 1)
        .await;
    assert!(matches!(stale, Err(RepoError::VersionMismatch)));

    // 中身は第2版のまま
    let current = notes.find(alice.id, note.id).await.unwrap().unwrap();
    assert_eq!(current.title, "第2版");
}
```

- `TEST\alice` は、テストのための、Windows のアカウントの名前の形をした文字です（本物のアカウントではありません）。Rust の文字列の中では `\` を `\\` と書きます。

### もう一歩: 実務に近い形

#### テストが終わらなくなった話

この教材を作るときに、`cargo test --test repository` が、いつまでも終わらなくなりました。調べた手順と、直し方を残しておきます。テストが止まったときは、同じ手順で調べられます。

**1. PostgreSQL の中で、何が起きているかを見る。** テストが止まっている間に、別の PowerShell から、管理者のロール（postgres）で次の2つの SQL を流しました。

```sql
SELECT pid, datname, state, wait_event_type, wait_event, left(query, 70) AS q
  FROM pg_stat_activity WHERE datname = 'rustnote_test' ORDER BY pid;
SELECT l.pid, l.locktype, l.mode, l.granted, c.relname
  FROM pg_locks l LEFT JOIN pg_class c ON c.oid = l.relation WHERE NOT l.granted;
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_stat_activity`**（PostgreSQL の見るための表）: 今つながっている、つなぎの一覧。`pid`（PostgreSQL の中の受付係の番号）・`state`（状態）・`wait_event_type`（何を待っているか）・`query`（今か最後に動かした SQL）などが見られます。
> - **`pg_locks`**（PostgreSQL の見るための表）: 今かかっている鍵（ロック）と、鍵を待っている物の一覧。`granted` が `f`（false）なら「まだ鍵をもらえずに待っている」です。
> - **`pg_class`**（PostgreSQL の見るための表）: 表や索引の一覧。`relname` が名前です。
> - **`left(文字, 数)`**（PostgreSQL の関数）: 文字の左から、その数の文字だけを取り出します。長い SQL を短く表示するのに使いました。

<!-- /first-use -->

**2. 結果を読む。** 実際の結果です（直す前）。

```text
  pid  |    datname    |        state        | wait_event_type | wait_event |                          q                          
-------+---------------+---------------------+-----------------+------------+-----------------------------------------------------
 28316 | rustnote_test | active              | Lock            | relation   | DROP SCHEMA IF EXISTS t_25136_12 CASCADE
 35916 | rustnote_test | idle in transaction | Client          | ClientRead | SELECT COUNT(*) FROM note_images WHERE note_id = $1
(2 行)

  pid  | locktype |        mode         | granted | relname 
-------+----------+---------------------+---------+---------
 28316 | relation | AccessExclusiveLock | f       | 
(1 行)
```

- 1つ目のつなぎ（28316）は、テストの片付けで `DROP SCHEMA`（箱ごと消す）をしようとして、**鍵を待っています**（`wait_event_type` が `Lock`）。
- 2つ目のつなぎ（35916）は、`idle in transaction`、つまり「**トランザクションの途中のまま、何もしていない**」状態です。最後の SQL は、画像の枚数を数える `SELECT COUNT(*) FROM note_images …` です。
- 下の表で、28316 が `AccessExclusiveLock`（表を消すための、いちばん強い鍵）を、`granted = f`（もらえずに待っている）です。35916 がトランザクションの途中で `note_images` の表を読んだので、その表に弱い鍵を持ったままになっていて、表を消す強い鍵が渡せないのです。

**3. なぜ、トランザクションの途中のまま残ったか。** 画像の枚数が上限を超えたことを確かめるテスト（`too_many_images_are_refused`）が原因でした。

- 画像を足すメソッドは、トランザクションの中で枚数を数え、上限を超えていたらエラーを返します。このとき、`commit()` していない `tx` が片付くので、tokio-postgres は「取り消し（ROLLBACK）」を送る予約をします（UNIT 05）。
- ところが、予約した取り消しを実際に送るのは、通信をする係（`connection`）で、それはテストのランタイム（tokio）の上で動いています。
- テストが終わると、`TestDb` の片付け（`Drop`）が動きます。片付けは、別のスレッドで `DROP SCHEMA` を送り、**それが終わるまで、テストのランタイムを止めて待ちます**。
- ランタイムが止まっているので、取り消しが送られません。取り消しが送られないので、鍵が返りません。鍵が返らないので、`DROP SCHEMA` が終わりません。お互いに待ち合って、止まったままになりました。

**4. 直し方。** 片付けのとき、`DROP SCHEMA` の前に、そのテストのつなぎを、PostgreSQL の側から終わらせるようにしました。テストのつなぎには、スキーマと同じ名前（`application_name`）を付けてあるので、見分けられます。

```rust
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
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_terminate_backend(pid)`**（PostgreSQL の関数）: その番号のつなぎを、PostgreSQL の側から終わらせます。終わったつなぎのトランザクションは取り消され、持っていた鍵も返ります。自分と同じロールのつなぎなら、管理者でなくても終わらせられます。
> - **`pg_backend_pid()`**（PostgreSQL の関数）: 今この SQL を送っている、自分のつなぎの番号。`pid <> pg_backend_pid()` で「自分以外」にしています。
> - **`std::thread::spawn(move || …).join()`**（Rust の標準ライブラリ）: 新しいスレッドで仕事をさせ、`join()` でその終わりを待ちます。
> - **`tokio::runtime::Builder::new_current_thread().enable_all().build()`**（tokio）: 1つのスレッドだけで動く、小さな tokio のランタイムを作ります。`enable_all()` は、時間や通信の機能を全部使えるようにする指定です。
> - **`runtime.block_on(async { … })`**（tokio）: そのランタイムで `async` の処理を動かし、終わるまで待ちます。

<!-- /first-use -->

- 直した後は、上の「実際に動かす」のとおり、13 個のテストが 11 秒ほどで終わります。
- 止まったときに残ってしまったスキーマ（`t_25136_12` など）は、psql で `DROP SCHEMA t_25136_12 CASCADE;` を流して消しました。

> **ヒント:** 「止まったまま終わらない」ときは、まず `pg_stat_activity` を見ます。`idle in transaction` のつなぎが長く残っていたら、どこかでトランザクションを確定も取り消しもしないまま放っている、という合図です。本番でも同じ見方が使えます。

### よくあるエラーと読み方

#### エラー1: テスト用の PostgreSQL につながらない

PostgreSQL が止まっている、`TEST_DATABASE_URL` のポートが違う、などのときは、`test_db()` の `expect` の文が表示されて、テストが失敗します（`テスト用の PostgreSQL に接続できません（TEST_DATABASE_URL・TEST_DATABASE_PASSWORD と、PostgreSQL が動いているかを確かめてください）`）。この表示は、この教材では取っていません。

- **直し方:** 第18巻 UNIT 04 の `pg_ctl status` で動いているかを確かめ、`.env` の `TEST_DATABASE_URL` のポート（練習では 5433）とパスワードを確かめます。

### RustNote ではここで使う

- `tests\repository.rs`（リポジトリのテスト 13 個）と `tests\http.rs`（ページのテスト。第21巻）が、`tests\common\mod.rs` の `test_db()` を使っています。

### 練習問題

1. テストごとに別のスキーマを作るのはなぜですか。
2. テストが終わらなくなったとき、PostgreSQL の何を見ますか。どんな状態のつなぎが怪しいですか。

### 解答と解説

1. テストは同時にいくつも動くので、同じ表を使うと、ほかのテストが入れたデータで結果が変わってしまうからです。スキーマ（箱）が別なら、表もデータも別々になります。
2. `pg_stat_activity`（今のつなぎの一覧）と `pg_locks`（鍵の一覧）を見ます。`idle in transaction`（トランザクションの途中のまま何もしていない）のつなぎが長く残っていたら怪しいです。`pg_locks` の `granted` が `f` の物は、鍵を待っています。

### まとめ

- テストごとに、PostgreSQL の中に別のスキーマ（箱）を作り、`search_path` でその箱だけを見る。終わったら箱ごと消す。
- テストは、本物とは別のデータベース（`rustnote_test`）を使う。
- 止まったら `pg_stat_activity` と `pg_locks` を見る。`idle in transaction` と、`granted = f` の鍵が手がかりになる。

## UNIT 08: 動かして確かめる

### この単元のゴール

- 空のデータベースにつないで初めて起動したときの表示を読み、表ができたことを確かめられる
- PostgreSQL につながらないときのエラー（パスワード・ポート）を読んで直せる
- `GET /health` と `pg_stat_activity` で、アプリと DB が正しくつながっているかを確かめられる

### たとえ話でつかむ

新しい倉庫で、お店を開けてみます。開店のとき、配送係は、まず倉庫に棚がそろっているかを見て、足りなければ組み立てます（マイグレーション）。開店した後は、見回りの人（`/health`）が、ときどき「倉庫と話ができるか」を確かめます。倉庫が閉まっていたら、見回りの人は「今は使えません」と札を出します。

### まず動かす最小コード

アプリは、開発用のパソコンで、次のように動かします（HTTPS と Windows のログインは第21巻で扱うので、ここでは、このパソコンの中だけで使う `http://127.0.0.1:3000` で動かします）。

```powershell
cargo run
```

空のデータベースにつないで、初めて起動したときの表示です（この教材では、表が1つも無い状態の `rustnote_test` の `public` スキーマにつないで取り、取った後に表を消しました）。

```text
設定ファイル: Some(".env")
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
マイグレーションを適用しました: 0004_note_images
使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）
RustNote を起動しました: http://127.0.0.1:3000
```

- `設定ファイル: Some(".env")` … `.env` を読みました（UNIT 03）。本番では `Some("…\rustnote.env")` になります（第22巻）。
- `マイグレーションを適用しました: …` … 4つの表を作りました（UNIT 05）。2回目からの起動では、もう適用済みなので、この行は出ません。
- `使ってよいグループ: …` … 第21巻で扱います。

#### 見回り: `GET /health`

`src\routes\health.rs` は、DB に `SELECT 1` を問い合わせ（UNIT 04 の `ping`）、答えが返れば 200、返らなければ 503 を返します。

実際に、アプリを動かしたまま、PostgreSQL を止めたり動かしたりして、`curl.exe -s http://127.0.0.1:3000/health` を打った結果です（`-w` で状態コードも表示させています）。

| PostgreSQL | 返ってきた物 |
|---|---|
| 動いている | `{"status":"ok"}  HTTP 200` |
| `pg_ctl -D D:\PostgreSQL\data stop -m fast` で止めた後 | `{"status":"unavailable"}  HTTP 503` |
| `pg_ctl -D D:\PostgreSQL\data -l D:\claude-tmp\pgctl.log start` で動かした後 | `{"status":"ok"}  HTTP 200` |

PostgreSQL を止めている間、アプリのログには次の1行が出ました。

```text
[error] ヘルスチェックで DB に接続できません: DB への接続を借りられません
```

- 止めている間は、プールがつなぎを貸せないので、503 になります。
- PostgreSQL を動かし直すと、**アプリを再起動しなくても** 200 に戻りました。プールは、切れたつなぎを捨てて、新しくつなぎ直すからです（UNIT 04 の `RecyclingMethod::Fast`。返ってきたつなぎが切れていないかを確かめています）。
- `-l D:\claude-tmp\pgctl.log` は、起動の途中の表示を書くファイルです（練習の場所）。第18巻 UNIT 04 のとおり、本番の PostgreSQL は Windows のサービスとして動かすので、`pg_ctl start` は使いません。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_ctl stop -m fast`**（PostgreSQL のコマンド）: PostgreSQL を止めます。`-m fast` は、つながっているつなぎを待たずに切って、すぐ止める指定です（トランザクションの途中の物は取り消されます）。
> - **`curl.exe -w "…%{http_code}"`**（curl のオプション）: 返事の後に、決めた書式で情報を表示します。`%{http_code}` は状態コード（200 など）です。

<!-- /first-use -->

### もう一歩: 実務に近い形

#### PostgreSQL の側から、アプリのつなぎを見る

アプリを動かしたまま、管理者のロールで、`pg_stat_activity` を見た結果です。

```sql
SELECT pid, usename, datname, application_name, state FROM pg_stat_activity WHERE datname = 'rustnote' ORDER BY pid;
```

```text
 pid  | usename  | datname  | application_name | state 
------+----------+----------+------------------+-------
 1876 | rustnote | rustnote | rustnote         | idle
(1 行)
```

- `application_name` が `rustnote` です。UNIT 04 の `pg.application_name("rustnote")` で付けた名前です。
- `state` が `idle` は「プールの中で、貸し出されるのを待っている」状態です。つなぎは 1 本だけです。プールは、最初から 16 本作るのではなく、要るときに要る数だけ作ります（このときは、起動のときのマイグレーションの確かめと、`/health` を1回打っただけなので、1本で足りていました）。
- `usename` は `rustnote` です。アプリは、管理者（postgres）ではなく、アプリ専用のロールでつないでいます（第18巻 UNIT 06）。

#### 保存したノートを psql で見る

第21巻のやり方でログインして、ノートを1件作り、画像を2枚付けた後に、psql で中身を見た結果です。

```text
 id | user_id |    title     | done | version |          created_at           
----+---------+--------------+------+---------+-------------------------------
  1 |       1 | 社内の勉強会 | f    |       3 | 2026-12-19 08:30:12.068582+09
(1 行)
```

- `done` の `f` は `false`（未完了）です。
- `version` が 3 なのは、作った後に画像を2枚付けたからです（作ったとき 1。画像を付けると、ノートの中身が変わったとみなして 1 増やします。第20巻）。

### よくあるエラーと読み方

#### エラー1: パスワードが違う

`.env` の `DATABASE_PASSWORD` を間違えて起動したときの、実際の表示です。

```text
設定ファイル: Some(".env")
Error: PostgreSQL（postgres://rustnote@localhost:5433/rustnote）に接続できませんでした

Caused by:
    0: DB への接続を借りられません
    1: Error occurred while creating a new object: db error
    2: db error
    3: FATAL: password authentication failed for user "rustnote"
```

- 1行目の `Error:` で、つなごうとした場所（URL）が分かります。パスワードは URL に入れていないので、ログに出ません（UNIT 03）。
- `Caused by:` の下は、原因を 0 → 3 の順に、だんだん細かく並べた物です。いちばん下の `3:` が、PostgreSQL からの答えです。
- `FATAL: password authentication failed for user "rustnote"` … 「rustnote のパスワードの確かめに失敗しました」。
- **直し方:** `.env`（本番は `rustnote.env`）の `DATABASE_PASSWORD` を確かめます。第18巻 UNIT 06 で決めたパスワードです。

#### エラー2: ポートが違う（PostgreSQL が動いていない）

`DATABASE_URL` のポートを、動いていない 5499 にしたときの、実際の表示です。

```text
設定ファイル: Some(".env")
Error: PostgreSQL（postgres://rustnote@localhost:5499/rustnote）に接続できませんでした

Caused by:
    0: DB への接続を借りられません
    1: Error occurred while creating a new object: error connecting to server
    2: error connecting to server
    3: 対象のコンピューターによって拒否されたため、接続できませんでした。 (os error 10061)
```

- `error connecting to server` … 「サーバーにつなげません」。
- `対象のコンピューターによって拒否されたため、接続できませんでした。 (os error 10061)` … そのポートで待ち受けているプログラムが無い、という Windows の答えです。
- **直し方:** `DATABASE_URL` のポートと、PostgreSQL のポート（`postgresql.conf` の `port`）が同じかを確かめます。同じなら、PostgreSQL が動いているかを、`pg_ctl status`（本番はサービスの状態）で確かめます。

> **ヒント:** 起動のときに DB につながらないと、アプリは止まります（上の2つ）。起動した後に DB が止まったときは、アプリは止まらずに、`/health` が 503 になります。DB が戻れば、アプリを再起動しなくても元に戻ります（上の「見回り」で確かめました）。DB が止まっている間に、ノートの画面などを開いたときの表示は、この教材では試していません。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`os error 10061`**（Windows のエラーの番号）: 「接続が拒否された」（WSAECONNREFUSED）。相手のコンピューターに届いたが、そのポートで待っているプログラムが無いときに出ます。

<!-- /first-use -->

### RustNote ではここで使う

- 本番では、仮想サーバーの見張り（第22巻）が、`/health` を定期的に打って、503 が続いたら知らせるようにします。

### 練習問題

1. 起動した後に PostgreSQL を止めると、`/health` は何を返しますか。PostgreSQL を動かし直すと、どうなりますか。
2. 起動のときの `Caused by:` の、いちばん下の `3: FATAL: password authentication failed for user "rustnote"` は、何を直せばよいという意味ですか。

### 解答と解説

1. `{"status":"unavailable"}`（503）を返します。動かし直すと、アプリを再起動しなくても `{"status":"ok"}`（200）に戻ります。プールが、切れたつなぎを捨てて、つなぎ直すからです。
2. rustnote のパスワードが違う、という PostgreSQL の答えです。`.env`（本番は `rustnote.env`）の `DATABASE_PASSWORD` を、第18巻で決めたパスワードに直します。

### まとめ

- 初めて起動すると、マイグレーションで表がそろう。2回目からは何もしない。
- `/health` は DB と話せれば 200、話せなければ 503。DB が戻れば、アプリを再起動しなくても元に戻る。
- `pg_stat_activity` の `application_name` で、アプリのつなぎを見分けられる。
- つながらないときは、`Caused by:` のいちばん下（PostgreSQL や Windows の答え）を読む。

## この巻のまとめ

この巻では、Turso（libSQL）で動いていた RustNote の「データの出し入れ」の部分を、PostgreSQL 用に書き直しました。次のチェックリストで、できるようになったことを確かめてください。自信がない項目は、括弧の中の単元に戻りましょう。

**つなぐ準備**

- ☐ Turso 版と PostgreSQL 版で、変わるファイルと変わらないファイルを言え、変わらない理由（リポジトリの trait）を説明できる（UNIT 01）
- ☐ `cargo remove`・`cargo add` で部品を入れ替え、版を `=` で固定できる（UNIT 02）
- ☐ `DATABASE_URL` と `DATABASE_PASSWORD` を分けて書き、`.env` の `\` を含む値を `'` で囲める（UNIT 03）
- ☐ deadpool-postgres のプールの、最大の数（16）・待つ時間（5 秒）・借りる（`db.client().await?`）・返す（変数が片付く）を説明できる（UNIT 04）

**出し入れと確かめ**

- ☐ マイグレーションを PostgreSQL の型（`BIGINT GENERATED ALWAYS AS IDENTITY`・`BOOLEAN`・`TIMESTAMPTZ`・`BYTEA`）で書き、失敗したら何も残らないことを説明できる（UNIT 05）
- ☐ `$1` で値を渡し、`query_one`・`query_opt`・`query`・`execute` を使い分け、`RETURNING`・`ILIKE`・`ON CONFLICT` を読める（UNIT 06）
- ☐ Rust の型と PostgreSQL の型を合わせ、合わないときの `error serializing parameter`・`error deserializing column` を読める（UNIT 06）
- ☐ テストごとにスキーマを分けて、`cargo test --test repository` を動かせる。止まったら `pg_stat_activity`・`pg_locks` を見られる（UNIT 07）
- ☐ 初めての起動でマイグレーションが流れること、`/health` が DB の状態で 200 と 503 を返すこと、つながらないときの `Caused by:` の読み方を説明できる（UNIT 08）

次の第20巻では、ノートに画像を付けて、圧縮してから PostgreSQL の中にしまう仕組みを作ります。

## 用語ミニ辞典

この巻で出てきた主な用語です。コマンドやコードの意味は、各単元の「ここで初めて出てくるコード」の箱と、第23巻の一覧にまとめています。

| 用語 | 読み・意味 | 出てくる単元 |
|---|---|---|
| リポジトリ | データのしまい方・取り出し方を引き受ける部品。ページの処理は、この部品の約束（trait）だけを知っている | UNIT 01・06 |
| クレート | Rust の部品（ライブラリ）。`Cargo.toml` の `[dependencies]` に書いて使う | UNIT 02 |
| tokio-postgres | Rust から PostgreSQL に SQL を送る部品 | UNIT 02・06 |
| deadpool-postgres | tokio-postgres のつなぎを作り置きして貸し出す部品 | UNIT 02・04 |
| 秘密の値（Secret） | パスワードなど、ログや画面に出してはいけない値。`Secret` 型に包んで、表示されないようにする | UNIT 03 |
| プール | つなぎを作り置きして、借りて、返す仕組み | UNIT 04 |
| タイムアウト | 決めた時間を過ぎたら、待つのをやめること | UNIT 04 |
| マイグレーション | 表を作ったり変えたりする SQL を、番号の順に1回ずつ流す仕組み | UNIT 05 |
| トランザクション | いくつかの変更を「全部するか、全部しないか」にまとめる仕組み | UNIT 05・07 |
| アドバイザリロック | 番号で決める、アプリどうしの約束の鍵。表やデータには何もしない | UNIT 05 |
| UTC | 世界の基準の時刻。日本の時刻は UTC より 9 時間進んでいる（`+09`） | UNIT 05・06 |
| upsert | 「無ければ追加、あれば更新」を1回で行うこと（update と insert を合わせた言葉） | UNIT 06 |
| スキーマ | 1つのデータベースの中の、表を入れる箱。普段の表は `public` の箱に入っている | UNIT 07 |
| idle in transaction | トランザクションの途中のまま、何もしていないつなぎの状態。長く続くと、ほかの処理を待たせる | UNIT 07 |
| ヘルスチェック | アプリが動いているか、DB と話せるかを、外から確かめること（RustNote では `GET /health`） | UNIT 08 |
