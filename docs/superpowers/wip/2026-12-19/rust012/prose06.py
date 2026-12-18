"""第6巻の本文を Topcoat 0.12.1 / Rust 1.100.1 に合わせて直す（md06.md を書き換える）。

R(元, 新) は、元の文がちょうど1回（n を渡したときは n 回）現れることを確かめてから置き換える。
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MD = Path(__file__).parent / "md06.md"
t = (Path(__file__).parent / "md06.before_prose.md").read_text(encoding="utf-8")
errors = []


def R(old, new, n=1):
    global t
    c = t.count(old)
    if c != n:
        errors.append(f"{c} 回（{n} 回のはず）: {old[:80]}")
        return
    t = t.replace(old, new)


# ---------- 巻の最初 ----------
R("Web 基礎と Topcoat 0.11 完全ガイド", "Web 基礎と Topcoat 0.12 完全ガイド", 2)
R("- Topcoat 0.11 で、ページ（`#[page]`）", "- Topcoat 0.12 で、ページ（`#[page]`）")
R("- 共有の状態（`app_context`）・アセット", "- 共有の状態（`.with(…)` と `context`）・アセット")
R('<text x="347" y="99" font-size="12" fill="#475569" text-anchor="middle">Topcoat 0.11</text>',
  '<text x="347" y="99" font-size="12" fill="#475569" text-anchor="middle">Topcoat 0.12</text>')
R('<text x="494" y="209" font-size="12" fill="#475569" text-anchor="middle">app_context</text>',
  '<text x="494" y="209" font-size="12" fill="#475569" text-anchor="middle">with・context</text>')
R("| UNIT 02 | Topcoat 0.11 の最小のアプリ |", "| UNIT 02 | Topcoat 0.12 の最小のアプリ |")
R("| UNIT 07 | app_context・memoize |", "| UNIT 07 | 共有の値（with・context）・memoize |")
R("| Rust | **1.99 以上**（本書シリーズの基準。Topcoat 0.11 が 1.99 以上を求めます）。動作確認は rustc 1.99.1 / cargo 1.99.1（`aarch64-pc-windows-msvc`） |",
  "| Rust | **1.99 以上**（本書シリーズの基準。Topcoat 0.12 が 1.99 以上を求めます）。動作確認は rustc 1.100.1 / cargo 1.100.1（`aarch64-pc-windows-msvc`） |")
R("| curl | 8.21.0（Windows に入っている", "| curl | 8.23.0（Windows に入っている")
R("| topcoat | 0.11.0（2026-10-24 に出た版。UNIT 02 から使います。UNIT 01 では使いません） |",
  "| topcoat | 0.12.1（2026-11-10 に出た版。UNIT 02 から使います。UNIT 01 では使いません） |")
R("# このフォルダでは Rust 1.99.1 を使う（第13巻 UNIT 01）\nSet-Content rust-toolchain.toml \"[toolchain]`nchannel = `\"1.99.1`\"\"",
  "# このフォルダでは Rust 1.100.1 を使う（第13巻 UNIT 01）\nSet-Content rust-toolchain.toml \"[toolchain]`nchannel = `\"1.100.1`\"\"")

# ---------- UNIT 01 ----------
R('font-family="Consolas, monospace">User-Agent: curl/8.21.0</text>', 'font-family="Consolas, monospace">User-Agent: curl/8.23.0</text>')
R("- **何が起きたか:** 「127.0.0.1 の 3000 番に、約2秒試しても接続できませんでした」というエラーです。",
  "- **何が起きたか:** 「127.0.0.1 の 3000 番に接続できませんでした」というエラーです。`after 1 ms` は、試し始めてから 1 ミリ秒で、すぐに断られたという意味です（同じ PC でも、前に試したときは `after 2029 ms`（約2秒）でした。待ち受けていないポートへの接続を、Windows が何度か試し直すことがあるためです）。")

# ---------- UNIT 02 ----------
R("## UNIT 02: Topcoat 0.11 の最小のアプリ", "## UNIT 02: Topcoat 0.12 の最小のアプリ")
R("- `cargo add` で Topcoat 0.11.0 と Tokio を足し", "- `cargo add` で Topcoat 0.12.1 と Tokio を足し")
R("たとえ話の絵（Topcoat 0.11 の最小のアプリ）", "たとえ話の絵（Topcoat 0.12 の最小のアプリ）")
R("新しいプロジェクトを作り、Rust の版を 1.99.1 に固定してから、`cargo add` で Topcoat（版を 0.11.0 に固定）と Tokio",
  "新しいプロジェクトを作り、Rust の版を 1.100.1 に固定してから、`cargo add` で Topcoat（版を 0.12.1 に固定）と Tokio")
R("cargo new web_lab\ncd web_lab\nSet-Content rust-toolchain.toml \"[toolchain]`nchannel = `\"1.99.1`\"\"\ncargo add topcoat@=0.11.0\ncargo add tokio@=1.54.1 --features rt-multi-thread,macros",
  "cargo new web_lab\ncd web_lab\nSet-Content rust-toolchain.toml \"[toolchain]`nchannel = `\"1.100.1`\"\"\ncargo add topcoat@=0.12.1\ncargo add tokio@=1.54.2 --features rt-multi-thread,macros")
R("**▼ 実行結果**（`cargo add topcoat@=0.11.0` の表示）", "**▼ 実行結果**（`cargo add topcoat@=0.12.1` の表示）")
R("- `+` の付いた features（`asset`・`router`・`view` など）が、既定で有効になる機能です。そのほかの機能（`tailwind`・`websocket`・`l10n` など）は既定では無効で、数が多いので、`22 deactivated features`（無効の機能が 22 個）とだけ表示されます。一覧は `cargo info -v topcoat@0.11.0` で見られます。必要なときに、自分で足します。",
  "- `+` の付いた features（`asset`・`router`・`view` など）が、既定で有効になる機能です。0.12 では、ページの題名などをまとめて出す `metadata` も、既定で有効になりました。そのほかの機能（`tailwind`・`websocket`・`l10n` など）は既定では無効で、数が多いので、`23 deactivated features`（無効の機能が 23 個）とだけ表示されます。一覧は `cargo info -v topcoat@0.12.1` で見られます。必要なときに、自分で足します。")
R("- `Locking 220 packages to highest Rust 1.99.1 compatible versions` は、「Rust 1.99.1 で使える範囲で、いちばん新しい版を選んで、220 個のクレートの版を `Cargo.lock` に書きました」という意味です。",
  "- `Locking 205 packages to highest Rust 1.100.1 compatible versions` は、「Rust 1.100.1 で使える範囲で、いちばん新しい版を選んで、205 個のクレートの版を `Cargo.lock` に書きました」という意味です。")
R("- `@=0.11.0` の `=` を付けているので、Topcoat に新しい版が出ても、勝手には上がりません（第13巻 UNIT 01）。Topcoat は、版が上がると書き方が変わることがあるので、版を上げるときは、自分で決めて、まとめて直します。この本も、0.10.0 から 0.11.0 に上げたときに、すべての巻のコードを動かし直しました。",
  "- `@=0.12.1` の `=` を付けているので、Topcoat に新しい版が出ても、勝手には上がりません（第13巻 UNIT 01）。Topcoat は、版が上がると書き方が変わることがあるので、版を上げるときは、自分で決めて、まとめて直します。この本も、0.11.0 から 0.12.1 に上げたときに、すべての巻のコードを直して、動かし直しました（0.12 で変わった書き方は、この巻の最後の「付録: Topcoat 0.11 からの書き換え」にまとめています）。")
R('tokio = { version = "=1.54.1", features = ["rt-multi-thread", "macros", "net"] }\ntopcoat = "=0.11.0"',
  'tokio = { version = "=1.54.2", features = ["rt-multi-thread", "macros", "net"] }\ntopcoat = "=0.12.1"')
R("//! Topcoat 0.11 の、いちばん小さな Web アプリ。GET / に HTML を返す。", "//! Topcoat 0.12 の、いちばん小さな Web アプリ。GET / に HTML を返す。")
R("（この PC では、`Compiling` の行が 164 行出て、約 22 秒でした）", "（この PC では、`Compiling` の行が 165 行出て、約 21 秒でした）")
R("`topcoat::start` の中身（Topcoat 0.11.0 の `serve.rs`）も、", "`topcoat::start` の中身（Topcoat 0.12.1 の `serve.rs`）も、")
R("cargo add tokio@=1.54.1 --features rt-multi-thread,macros,net", "cargo add tokio@=1.54.2 --features rt-multi-thread,macros,net")
R("- `cargo add topcoat@=0.11.0` と Tokio を足し、", "- `cargo add topcoat@=0.12.1` と Tokio を足し、")

# ---------- UNIT 03 ----------
R("30 行目の `module_router!().build()` が、名簿を作るときに見つけて止めました。", "31 行目の `module_router!().build()` が、名簿を作るときに見つけて止めました。")

# ---------- UNIT 04 ----------
R("- `/notes/7` の `7` のような**パスの部品**を、`module_param!` と `path_param::<Id>(cx)` で、型の付いた値として読める",
  "- `/notes/7` の `7` のような**パスの部品**を、`module_param!` と、それが作る関数 `id(cx)` で、型の付いた値として読める")
R("- 読めなかったときの返事を `error = not_found`（404）・`error = bad_request`（400）で選び、",
  "- 読めなかったときの返事を、パスは `else not_found`（404）・`else bad_request`（400）、クエリは `error = bad_request`（400）で選び、")
R("| 「7番地」を数として読む | `path_param::<Id>(cx)`（`u64` や `NoteId` に変える） |\n| 「そんな番地はありません」 | `error = not_found`（読めなければ 404） |",
  "| 「7番地」を数として読む | `id(cx)`（`module_param!` が作る関数。`u64` や `NoteId` に変える） |\n| 「そんな番地はありません」 | `else not_found`（読めなければ 404） |")
R('font-family="Consolas, monospace">  module_param!(id: u64,</text>', 'font-family="Consolas, monospace">  module_param!(id: u64</text>')
R('font-family="Consolas, monospace">    error = not_found);</text>', 'font-family="Consolas, monospace">    else not_found);</text>')
R('font-family="Consolas, monospace">path_param::&lt;Id&gt;(cx)?</text>', 'font-family="Consolas, monospace">id(cx)?</text>')
R("図6-9: URL の部品の読み方。パスの区切りは module_param! で型を決めて path_param で、? より後ろは #[query_params] の構造体と query_params で読む",
  "図6-9: URL の部品の読み方。パスの区切りは module_param! で型を決めて、同じ名前の関数（id(cx)）で、? より後ろは #[query_params] の構造体と query_params で読む")
R('text-anchor="middle">error = not_found → 404</text>', 'text-anchor="middle">else not_found → 404</text>')
R("図6-10: 読んだ結果と返事。読めなかったときは、宣言に書いた error = … の返事になり、",
  "図6-10: 読んだ結果と返事。読めなかったときは、宣言に書いた else …（パス）・error = …（クエリ）の返事になり、")
R("> - **`module_param!`**（Topcoat）: Topcoat のマクロ。モジュールの区切りを「URL の変わる部品」にします。`mod id` の中に `module_param!(id: u64, error = not_found);` と書くと、URL が `/notes/{id}` になり、数として読めない時は 404 になります（第6巻 UNIT 04）。",
  "> - **`module_param!`**（Topcoat）: Topcoat のマクロ。モジュールの区切りを「URL の変わる部品」にします。`mod id` の中に `module_param!(id: u64 else not_found);` と書くと、URL が `/notes/{id}` になり、数として読めない時は 404 になります。同じ名前の関数 `id` も作られ、`id(cx)` で部品を読めます（第6巻 UNIT 04）。\n> - **`else not_found`**（Topcoat）: `module_param!` の型の後ろに書く、「読めなかった時の返事」の指定です。`else not_found` なら 404、`else bad_request` なら 400 を返します（Topcoat 0.11 では `error = not_found` と書いていました）。")
R("> - **`Name`**（Topcoat）: `module_param!(name: String)` で作られる、URL の部品の型（名前の頭を大文字にした形）。`path_param::<Name>(cx)` で、その部品の値を読みます。",
  "> - **`name(cx)`**（Topcoat）: `module_param!(name)` で作られる、URL の部品を読む関数（`module_param!` に書いた名前が、そのまま関数の名前になります）。`name(cx)` で、その部品の値を読みます（Topcoat 0.11 では `path_param::<Name>(cx)` と書いていました）。")
R("- `mod notes` の中の `mod id` に `module_param!(id: u64, error = not_found)` と書きました。",
  "- `mod notes` の中の `mod id` に `module_param!(id: u64 else not_found)` と書きました。")
R("- `module_param!` は、`id` から `Id` という型も作ります（名前の頭を大文字にした形）。`path_param::<Id>(cx)` と書くと、「`Id` の部品を読んで」という意味になり、`u64` に変えた値（`&u64`）が返ります。\n- `error = not_found` があるので、読めなかったとき、`path_param::<Id>(cx)?` の `?` で、404 の返事になります（例4-1の次の「読めなかったとき」で確かめます）。",
  "- `module_param!` は、`id` という名前の**関数**も作ります（`module_param!` に書いた名前と同じ名前）。`id(cx)` と書くと、「`{id}` の部品を読んで」という意味になり、`u64` に変えた値（`&u64`）が返ります。\n- `else not_found` があるので、読めなかったとき、`id(cx)?` の `?` で、404 の返事になります（例4-1の次の「読めなかったとき」で確かめます）。")
R("（`error = …` も書けません）", "（`else …` も書けません）")
R("`abc` は `u64` に変えられないので、`error = not_found` の返事になりました。", "`abc` は `u64` に変えられないので、`else not_found` の返事になりました。")
R("`module_param!(id: NoteId, error = not_found)` で、URL の `{id}` を `NoteId` として読みます。", "`module_param!(id: NoteId else not_found)` で、URL の `{id}` を `NoteId` として読みます。")
R("#### エラー2: path_param の結果を、そのまま u64 として受け取った（E0308）\n\n`error = …` を書かない `module_param!(id: u64)` で、",
  "#### エラー2: id(cx) の結果を、そのまま u64 として受け取った（E0308）\n\n`else …` を書かない `module_param!(id: u64)` で、")
R("        module_param!(id: u64); // error = ... を書いていない", "        module_param!(id: u64); // else ... を書いていない")
R("`u64` のはずが、`Result<&u64, &ParseIntError>` です」というエラーです。`path_param` は、**読めなかったかもしれない**ので、",
  "`u64` のはずが、`Result<&u64, &ParseIntError>` です」というエラーです。`id(cx)` は、**読めなかったかもしれない**ので、")
R("- **直し方:** 読めなかったときの返事を宣言で決める（`module_param!(id: u64, error = not_found)` にして `path_param::<Id>(cx)?`）か、呼んだ所で決めます（`path_param::<Id>(cx).ok_or_not_found()?`。`RouterErrorExt` を `use` します）。値が `u64` で欲しいときは、`*` を付けて `let id: u64 = *path_param::<Id>(cx)?;` と書きます（RustNote の `show` も `*` を付けています）。",
  "- **直し方:** 読めなかったときの返事を宣言で決める（`module_param!(id: u64 else not_found)` にして `id(cx)?`）か、呼んだ所で決めます（`id(cx).ok_or_not_found()?`。`RouterErrorExt` を `use` します）。値が `u64` で欲しいときは、`*` を付けて `let id: u64 = *id(cx)?;` と書きます（RustNote の `show` も `*` を付けています）。")
R("// URL の {id} を NoteId に変換する。`Id` という型ができ、id(cx) で読める。", "// URL の {id} を NoteId に変換する。同じ名前の関数 `id` ができ、id(cx) で読める。")
R("**問3:** 例4-2の `module_param!` の `error = not_found` を `error = bad_request` に変えると、", "**問3:** 例4-2の `module_param!` の `else not_found` を `else bad_request` に変えると、")
R("`src/bin/u04_q3.rs` として、`error = bad_request` に変えたものを保存しました。", "`src/bin/u04_q3.rs` として、`else bad_request` に変えたものを保存しました。")
R("- パスの部品は `module_param!(id: 型, error = …)` で区切りを `{id}` にして、`path_param::<Id>(cx)?` で読む。",
  "- パスの部品は `module_param!(id: 型 else …)` で区切りを `{id}` にして、同じ名前の関数 `id(cx)?` で読む。")
R("- ☐ `module_param!(id: u64, error = not_found)` で区切りを `{id}` にし、`path_param::<Id>(cx)?` で読める",
  "- ☐ `module_param!(id: u64 else not_found)` で区切りを `{id}` にし、`id(cx)?` で読める")
R("| `module_param!` | モジュールの区切りを `{id}` にし、読むための型（`Id`）を作るマクロ |\n| `path_param::<Id>(cx)` | パスパラメーターを読む関数。型を付けたときは `Result` を返す |",
  "| `module_param!` | モジュールの区切りを `{id}` にし、読むための関数（`id`）を作るマクロ |\n| `id(cx)` | `module_param!(id …)` が作る、パスパラメーターを読む関数。型を付けたときは `Result` を返す |")
R("| `error = not_found` / `error = bad_request` | 読めなかったときに、404 / 400 の返事にする指定 |",
  "| `else not_found` / `else bad_request` | `module_param!` で、読めなかったときに 404 / 400 の返事にする指定 |\n| `error = bad_request` | `#[query_params]` で、クエリを読めなかったときに 400 の返事にする指定 |")

# ---------- UNIT 02: cx: &Cx の初出 ----------
R("> - **`RouterBuilderDiscoverExt`**（Topcoat）: `.discover()`（`#[page]` の付いた関数を自動で集める）を使えるようにする機能（トレイト）。`use` しておく必要があります。\n\n<!-- /first-use -->",
  "> - **`RouterBuilderDiscoverExt`**（Topcoat）: `.discover()`（`#[page]` の付いた関数を自動で集める）を使えるようにする機能（トレイト）。`use` しておく必要があります。\n> - **`cx: &Cx`**（Topcoat）: ページの関数の最初の引数。`Cx`（コンテキスト：今の要求の中身と、アプリで共有する値をまとめて持っている入れ物）を借りて受け取ります。Topcoat 0.12 では、`#[page]` などの付いた関数は、中で使わないときも、最初の引数を必ず `cx: &Cx` にする決まりです。関数を呼ぶのは Topcoat なので、自分で渡す必要はありません（中身の読み方は UNIT 04）。\n> - **`context::Cx`**（Topcoat）: `use topcoat::{ context::Cx, … }` の形で、`Cx` という型の名前を使えるようにする書き方です。`context` は、Topcoat の中の「文脈」をまとめた場所（モジュール）の名前です。\n\n<!-- /first-use -->", 1)
R("- 関数の名前（`home`）は、URL には関係ありません。URL を決めるのは、`#[page(...)]` の中の文字列です。",
  "- 関数の名前（`home`）は、URL には関係ありません。URL を決めるのは、`#[page(...)]` の中の文字列です。\n- `async fn home(cx: &Cx)` の `cx` は、「今の要求の中身」（文脈）を受け取る引数です。このページでは使っていませんが、Topcoat 0.12 では、`#[page]` の付いた関数の最初の引数は、必ず `cx: &Cx` にする決まりです。書き忘れると、``expected `cx: &Cx` as the first parameter``（最初の引数は `cx: &Cx` のはずです）というエラーになります。")

# ---------- UNIT 03: RustNote の build_router ----------
R("        // クッキーを読み書きできるようにする（セッションとフラッシュメッセージで使う）\n        .layer(CookieLayer::new())\n        // セッション（ログイン）。トークンは __Host-session クッキーで運ばれる\n        // CSS を /_topcoat/assets/... で配信する\n        .assets(assets)\n        // どのページからも app_state(cx) で借りられるようにする\n        .with(state)",
  "        // クッキーを読み書きできるようにする（セッションとフラッシュメッセージで使う）。\n        // セッション（ログイン）のトークンも、既定では __Host-session クッキーで運ばれる\n        .layer(CookieLayer::new())\n        // CSS を /_topcoat/assets/... で配信する\n        .assets(assets)\n        // どのページからも app_state(cx) で借りられるようにする（全部の要求で共有する値）\n        .with(state)")
R("> - **`.cookies()`**（Topcoat）: ルーターに、クッキーを使う仕組みを登録するメソッド（`module_router!().cookies()`）。セッションを使う時も、先にこれを登録します。\n> - **`.sessions()`**（Topcoat）: ルーターに、セッション（ログインの状態を覚える仕組み）を登録するメソッド。`.sessions(SessionConfig::default())`。先に `.cookies()` も登録します（第8巻）。\n> - **`.app_context()`**（Topcoat）: アプリ全体で共有する物（データベースの接続など）をルーターに登録するメソッド。ページの関数からは、`cx` を通して取り出せます（第6巻 UNIT 07）。\n> - **`SessionConfig::default()`**（Topcoat）: Topcoat のセッション（ログインの状態などを覚える仕組み）を、おすすめの設定で用意する書き方。`.sessions(SessionConfig::default())` でルーターに登録します（第6巻 UNIT 10）。\n",
  "> - **`.layer(…)`**（Topcoat）: ルーターに「層」（レイヤー：すべての要求の前と後ろで動く処理）を足すメソッド。`.layer(CookieLayer::new())` のように、足したい層を渡します。\n> - **`CookieLayer::new()`**（Topcoat）: クッキー（ブラウザに覚えてもらう小さな値）を読み書きできるようにする層を作る書き方。セッション（ログインの状態を覚える仕組み）も、トークンをクッキーで運ぶので、これが要ります（第6巻 UNIT 10）。セッションそのものは、登録しなくても使えます（既定は 30 日・`__Host-session` という名前のクッキー）。\n> - **`.with(値)`**（Topcoat）: アプリ全体で共有する物（データベースの接続など）をルーターに登録するメソッド。ページの関数からは、`context::<型>(cx)` で取り出せます（第6巻 UNIT 07）。\n")
R("> - **`SessionConfig`**（Topcoat）: Topcoat のセッションの設定（クッキーの名前・期限など）の型。\n", "")
R("`.cookies()`・`.sessions(…)`・`.assets(…)`・`.app_context(…)` は、ページから使う道具を、ルーターに登録しています（UNIT 07・08・10）。",
  "`.layer(CookieLayer::new())`・`.assets(…)`・`.with(…)` は、ページから使う道具を、ルーターに登録しています（UNIT 07・08・10）。")

# ---------- UNIT 05: コンポーネントの cx と、view! の文脈 ----------
R("#[component] async fn panel(title: &amp;str, #[default] child: Child&lt;'_&gt;)</text>",
  "#[component] async fn panel(cx: &amp;Cx, title: &amp;str, #[default] child: Child&lt;'_&gt;)</text>")
R("> - **`#[component]`**（Topcoat）: Topcoat の印（属性）。画面の一部を作る、何度も使える部品（コンポーネント）にします。`view!` の中で `panel(title: \"一覧\", …)` のように、名前付きの引数で呼べます（第6巻 UNIT 05）。",
  "> - **`#[component]`**（Topcoat）: Topcoat の印（属性）。画面の一部を作る、何度も使える部品（コンポーネント）にします。最初の引数は、ページと同じく `cx: &Cx` です。`view!` の中で `panel(title: \"一覧\", …)` のように、`cx` を書かずに、名前付きの引数で呼べます（第6巻 UNIT 05）。")
R("- `note_card(title: note.title, done: note.done, tag: note.tag)` のように、**引数の名前を書いて**呼びます。順番を間違えても、名前で合うので安心です。",
  "- `note_card(title: note.title, done: note.done, tag: note.tag)` のように、**引数の名前を書いて**呼びます。順番を間違えても、名前で合うので安心です。\n- コンポーネントの最初の引数 `cx: &Cx` は、呼ぶ側では書きません。`view!` が、まわりにある変数 `cx`（ここでは `home` の引数）を、自動で渡します。")
R("エラーの画面を作る `error_page` は、コンポーネントではない、ふつうの関数です。そのため、`view!` の最初に `cx =>` と書いて、文脈（`Cx`）を渡しています（抜き出しています）。",
  "エラーの画面を作る `error_page` は、コンポーネントではない、ふつうの関数です。それでも、引数の名前を `cx` にしてあるので、`view!` は、その `cx` を文脈として使えます（抜き出しています）。")
R("    // 普通の関数の中で view! を使うときは、先頭に `cx =>` を書いて文脈を渡す",
  "    // view! は、まわりの変数 `cx` を文脈として使う（普通の関数でも、引数を cx という名前にしておく）")
R("- コンポーネント（`#[component]`）や `#[page]` の中では、`cx` は自動で渡ります。ふつうの関数の中では、`cx =>` を書かないと、`view!` が文脈を見つけられずに、``cannot find value `__cx` in this scope``（`__cx` という値が見つかりません）というエラーになります。",
  "- `view!` は、同じ場所にある `cx` という名前の変数を、文脈として使います。`#[page]` や `#[component]` の関数でも、ふつうの関数でも同じです。引数の名前を `cx` 以外（`context` など）にすると、`view!` が文脈を見つけられずに、``cannot find value `cx` in this scope``（`cx` という値が見つかりません）というエラーになります（この PC で確かめました）。Topcoat 0.11 では、ふつうの関数の中では `view!` の最初に `cx =>` と書いていましたが、0.12 では要りません。")
R("ふつうの関数の中の `view!` には `cx =>` が要る。", "`view!` は、まわりの変数 `cx` を文脈として使う（ふつうの関数でも、引数の名前を `cx` にしておく）。")
R("| コンポーネント | 何度も使える画面の部品。`#[component]` を付けた async 関数で、名前付きの引数で呼ぶ |",
  "| コンポーネント | 何度も使える画面の部品。`#[component]` を付けた async 関数（最初の引数は `cx: &Cx`）で、名前付きの引数で呼ぶ |")

# ---------- UNIT 06 ----------
R("cargo add serde@=1.0.229 --features derive", "cargo add serde@=1.0.230 --features derive")
R("- **何が起きたか:** 「ページの関数は、本文の引数を2つ以上受け取れません」というエラーです。",
  "- **何が起きたか:** 「処理の関数（ハンドラー：`#[page]` や `#[route]` を付けた、要求を処理する関数）は、本文の引数を2つ以上受け取れません」というエラーです。")

# ---------- UNIT 07 ----------
import sys as _sys
_sys.path.insert(0, str(Path(__file__).parent))
import port12 as _p12
_old_twice = _p12.port((Path(__file__).parent / "errs06/e07_twice.rs").read_text(encoding="utf-8")).rstrip("\n")
_new_twice = (Path(__file__).parent / "errs12/e07_twice.rs").read_text(encoding="utf-8").rstrip("\n")
R(_old_twice, _new_twice)
R("- 設定や DB のように**アプリ全体で1つ**の値を、`.app_context(値)` でルーターに登録し、`app_context::<T>(cx)` でどのページからも借りられる",
  "- 設定や DB のように**アプリ全体で1つ**の値を、`.with(値)` でルーターに登録し、`context::<T>(cx)` でどのページからも借りられる")
R("- 登録し忘れ・同じ型を2つ登録・スレッドをまたげない値（`Rc`）のエラーを読める",
  "- 登録し忘れ・同じ型を2つ登録（エラーが出ない間違い）・スレッドをまたげない値（`Rc`）のエラーを読める")
R("たとえ話の絵（app_context・memoize）", "たとえ話の絵（共有の値・memoize）")
R("置く場所には「コピー機」「住所録」と、**種類ごとに1つ**ずつ札が付いています。",
  "置く場所には「コピー機」「住所録」と、**種類ごとに**札が付いています。同じ種類の物をもう1つ置くと、新しい方が手前に来て、借りに来た人は手前の物を持っていきます。")
R("| 全員で使う道具を、決まった場所に1つ | `.app_context(値)`（ルーターに登録。型ごとに1つ） |\n| 道具を借りに行く | `app_context::<T>(cx)` |",
  "| 全員で使う道具を、決まった場所に置く | `.with(値)`（ルーターに登録。値は型で見分ける） |\n| 道具を借りに行く | `context::<T>(cx)` |")
R("> **用語:** アプリのコンテキスト（app context：アプリ全体で共有する値の置き場。DB や設定を入れる。値は型で見分ける）",
  "> **用語:** コンテキスト（context：要求の中身や、アプリ全体で共有する値をまとめて持つ置き場。DB や設定は `.with(値)` で入れ、`context::<型>(cx)` で取り出す。値は型で見分ける）")
R('<text x="40" y="170" font-size="12" fill="#0f172a">app_context で借りる（全部の要求で同じもの）</text>',
  '<text x="40" y="170" font-size="12" fill="#0f172a">context で借りる（全部の要求で同じもの）</text>')
R("図6-15: app_context と memoize。app_context の値はアプリ全体で1つで、どの要求からも同じものを借りる。",
  "図6-15: 共有の値と memoize。.with で登録した値はアプリ全体で1つで、どの要求からも context で同じものを借りる。")
R("サイトの名前を持つ `AppConfig` と、表示の回数を数える `Visits` の2つを、ルーターに `.app_context(…)` で登録します。",
  "サイトの名前を持つ `AppConfig` と、表示の回数を数える `Visits` の2つを、ルーターに `.with(…)` で登録します。")
R("//! 第6巻 UNIT 07: アプリ全体で共有する値（設定・数え上げ）を、app_context でどのページからも借りる。",
  "//! 第6巻 UNIT 07: アプリ全体で共有する値（設定・数え上げ）を、.with で登録し、context でどのページからも借りる。")
R("- `main` で `.app_context(AppConfig { … })` と `.app_context(Visits(…))` を書きました。",
  "- `main` で `.with(AppConfig { … })` と `.with(Visits(…))` を書きました。")
R("- どのページからでも `app_context::<AppConfig>(cx)` で借りられます。", "- どのページからでも `context::<AppConfig>(cx)` で借りられます。")
R("- 値は**型で**見分けます。`AppConfig` を借りたいときは `app_context::<AppConfig>(cx)` です。同じ型の値を2つは登録できません（エラー2）。",
  "- 値は**型で**見分けます。`AppConfig` を借りたいときは `context::<AppConfig>(cx)` です。同じ型の値を2つ登録すると、後から登録した方だけが使われます（エラー2）。")
R("- `config(cx)` と `count_visit(cx)` は、`app_context` を包んだ小さな関数です。ページの中に `app_context::<AppConfig>(cx)` と何度も書かずに済み、",
  "- `config(cx)` と `count_visit(cx)` は、`context` を包んだ小さな関数です。ページの中に `context::<AppConfig>(cx)` と何度も書かずに済み、")
R("//! app_context で借りる型を、ルーターに登録し忘れた", "//! context で借りる型を、ルーターに登録し忘れた")
R("- **何が起きたか:** 「`AppConfig` 型のアプリのコンテキストを借りようとしましたが、この型は登録されていません」という panic です。`app_context::<T>` は、無い型を借りようとすると panic します。",
  "- **何が起きたか:** 「`AppConfig` 型のコンテキストを借りようとしましたが、この型は登録されていません」という panic です。`context::<T>` は、無い型を借りようとすると panic します。")
R("- **直し方:** `main` で `.app_context(AppConfig { … })` を登録します。無くてもよい値なら、`try_app_context::<T>(cx)`（無ければ `None`）で借ります（問2）。",
  "- **直し方:** `main` で `.with(AppConfig { … })` を登録します。無くてもよい値なら、`try_context::<T>(cx)`（無ければ `None`）で借ります（問2）。")
R("#### エラー2: 同じ型の値を、2つ登録しようとした\n\n本番の DB と、控えの DB の2つを、同じ `Database` 型で登録しようとした場合です（`errs/e07_twice.rs`）。",
  "#### エラー2（エラーが出ない間違い）: 同じ型の値を、2つ登録した\n\n本番の DB と、控えの DB の2つを、同じ `Database` 型で登録した場合です（`errs/e07_twice.rs`）。トップページに、借りた `Database` の場所（`url`）を表示します。")
R("- **何が起きたか:** 「`Database` 型のコンテキストが二重です」という panic で、起動した途端に止まりました。値は型で見分けるので、同じ型が2つあると、`app_context::<Database>(cx)` でどちらを返せばよいか決められないからです。\n- **直し方:** 型を分けます。",
  "- **何が起きたか:** エラーも panic も出ずに起動し、ページには `file:replica.db`（後から登録した控えの DB）と表示されました。Topcoat 0.12 では、同じ型の値をもう1つ登録すると、**後から登録した値が、前の値を隠します**（前の値は消えずに奥に残りますが、`context::<Database>(cx)` は、いちばん手前の値を返します）。本番の DB に書いたつもりが、控えの DB に書いていた、という事故になります。\n- **学べること:** Topcoat 0.11 では、同じ型を2つ登録すると、起動した途端に panic（`duplicate context entry`）で止まりました。0.12 では、後の値が前の値を隠すようになり、間違えても止まりません。\n- **直し方:** 型を分けます。")
R("//! スレッドをまたいで共有できない Rc を、app_context に入れようとした", "//! スレッドをまたいで共有できない Rc を、共有の値（.with）に入れようとした")
R("最後の `note:` が、`app_context` の決まり `T: Any + Send + Sync` を指しています。", "最後の `note:` が、`.with` の決まり `T: Any + Send + Sync` を指しています。")
R("- `routes.rs` の `build_router` で `.app_context(state)` と登録し（UNIT 03）、", "- `routes.rs` の `build_router` で `.with(state)` と登録し（UNIT 03）、")
R("**問3:** UNIT 06 の例6-1は、メモを `static MEMOS: Mutex<Vec<String>>` に覚えていました。これを `app_context` で共有する形に直してください。",
  "**問3:** UNIT 06 の例6-1は、メモを `static MEMOS: Mutex<Vec<String>>` に覚えていました。これを `.with(…)` と `context` で共有する形に直してください。")
R("`try_app_context::<Banner>(cx)` で借ります。", "`try_context::<Banner>(cx)` で借ります。")
R("`Memos(Mutex<Vec<String>>)` という型を作り、`.app_context(Memos(…))` で登録して、", "`Memos(Mutex<Vec<String>>)` という型を作り、`.with(Memos(…))` で登録して、")
R("- `app_context` なら、テストごとに新しい `Memos`", "- `.with(…)` なら、テストごとに新しい `Memos`")
R("- アプリ全体で1つの値（設定・DB）は `.app_context(値)` で登録し、`app_context::<T>(cx)` で借りる。値は型で見分け、同じ型は1つだけ。",
  "- アプリ全体で1つの値（設定・DB）は `.with(値)` で登録し、`context::<T>(cx)` で借りる。値は型で見分け、同じ型を2つ登録すると後の値が前の値を隠す（型を分けて登録する）。")
R("無くてもよい値は `try_app_context` で借りる。", "無くてもよい値は `try_context` で借りる。")
R("- 時間は約 0.25 秒で、`#[memoize]` があったとき（約 0.11 秒）の倍ほどです。", "- 時間は約 0.24 秒で、`#[memoize]` があったとき（約 0.12 秒）の倍ほどです。")
R("- かかった時間は約 0.11 秒でした。", "- かかった時間は約 0.12 秒でした。")
R("## UNIT 07: app_context・memoize", "## UNIT 07: 共有の値（with・context）・memoize")

# ---------- UNIT 08 ----------
R("- **何が起きたか:** コンパイルは通りますが、`topcoat asset bundle` が「`assets\\sitee.css` のファイルが見つかりません」で失敗しました。`asset!` は、ファイルがあるかをコンパイルのときには確かめず、**束を作るとき**に確かめます。",
  "- **何が起きたか:** `topcoat asset bundle` は、束を作る前に、プログラムをビルドします。そのビルドが「`...\\web_lab\\assets\\sitee.css` というファイルが見つかりません」で失敗しました（`build failed` は「ビルドに失敗しました」）。Topcoat 0.12 の `asset!` は、ファイルがあるかを**コンパイルのとき**に確かめます。`cargo build` や `cargo run` でも同じエラーになるので、打ち間違いに早く気づけます（Topcoat 0.11 では、コンパイルは通り、束を作るときに初めて分かりました）。")
R("**▼ topcoat dev の窓の表示（最後に止めるまで）**",
  "> **注意:** 例8-2の3つの表示（topcoat dev の窓・ページ・色を変えたあと）は、Topcoat 0.11 のときに、この PC で取った物です。0.12.1 に上げた 2026年12月には、この PC で `topcoat dev` が動かなかったため（下の「エラー4」）、取り直せていません。\n\n**▼ topcoat dev の窓の表示（最後に止めるまで）**")
_netsh = (Path(__file__).parent / "out06c/netsh.txt").read_text(encoding="utf-8").rstrip("\n")
_dev = (Path(__file__).parent / "out06c/77.txt").read_text(encoding="utf-8").strip("\n")
R("- **直し方:** 束を作り直します（`topcoat asset bundle --bin …`）。`asset!` を足した・変えたら、**必ず束を作り直す**と覚えておきます。`topcoat dev` なら、自動で作り直されます。\n\n### RustNote ではここで使う",
  "- **直し方:** 束を作り直します（`topcoat asset bundle --bin …`）。`asset!` を足した・変えたら、**必ず束を作り直す**と覚えておきます。`topcoat dev` なら、自動で作り直されます。\n\n"
  "#### エラー4: topcoat dev が、開発用のポートを押さえられなかった\n\n"
  "`topcoat dev --bin u08_dev` を実行したら、すぐに止まった場合です（2026年12月に、この PC で実際に起きました）。\n\n"
  "```text\n" + _dev + "\n```\n\n"
  "- **何が起きたか:** 「開発サーバーのポート（59039〜59139 番）を押さえられませんでした」という panic です。`topcoat dev` は、ブラウザに「読み直して」と知らせるための小さなサーバーを、59039 番から順に、空いている番号で立てます。その 101 個の番号が、全部使えませんでした。\n"
  "- **確かめ方:** Windows が予約している（ほかのプログラムに使わせない）ポートの範囲は、次のコマンドで見られます。見るだけで、何も変えません。\n\n"
  "```powershell\nnetsh interface ipv4 show excludedportrange protocol=tcp\n```\n\n"
  "<!-- first-use -->\n\n> **▶ ここで初めて出てくるコード**\n>\n"
  "> - **`netsh interface ipv4 show excludedportrange protocol=tcp`**（Windows のコマンド）: `netsh` は、Windows のネットワークの設定を見たり変えたりするコマンドです。この形は、「TCP のポートのうち、Windows が予約していて、ほかのプログラムが使えない範囲」（除外範囲）を表示します。\n\n<!-- /first-use -->\n\n"
  "```text\n" + _netsh + "\n```\n\n"
  "- `59015`〜`59114` と `59115`〜`59214` の2つの範囲が、59039〜59139 番を全部ふさいでいます。この予約は、Hyper-V・WSL・Docker Desktop など、Windows の中で別のパソコンを動かす仕組みが、自動で決めるものです。\n\n"
  "> **用語:** Hyper-V（ハイパーブイ：Windows の中で、別のパソコン（仮想マシン）を動かす仕組み。WSL や Docker Desktop も、中でこれを使う）\n\n"
  "- **直し方:** パソコンを再起動すると、予約の範囲が決め直されるので、使えるようになることがあります。それでも直らないときは、管理者に相談します（予約を作り直すコマンドもありますが、管理者の権限が要り、ほかのアプリに影響することがあるので、この本では扱いません）。`topcoat dev` が使えない間も、`topcoat asset bundle --bin …` と `cargo run --bin …` を順に動かせば、同じページを確かめられます（例8-1の流れ）。\n\n"
  "### RustNote ではここで使う")

# ---------- UNIT 09 ----------
R("> - **`.runtime()`**（Topcoat）: ルーターに、ブラウザーの中で画面を変える仕組み（runtime）を登録するメソッド（第6巻 UNIT 09）。",
  "> - **`.layer(RuntimeLayer::new())`**（Topcoat）: ルーターに、ブラウザーの中で画面を変える仕組み（runtime）の層を足す書き方（第6巻 UNIT 09）。Topcoat 0.11 では `.runtime()` と書いていました。")
R("> - **`RouterBuilderRuntimeExt`**（Topcoat）: ルーターに `.runtime()`（ブラウザーの中で画面を変える仕組み）を登録できるようにする機能（トレイト）。",
  "> - **`RuntimeLayer`**（Topcoat）: runtime（ブラウザーの中で画面を変える仕組み）の層の型。`RuntimeLayer::new()` で作り、`.layer(…)` でルーターに足します。")
R("まず、確かめない版を試します（`noargs.json` は `[]`、引数なしの意味です）。",
  "まず、確かめない版を試します（`noargs.json` は `[]`、引数なしの意味です）。`/admin` の HTML は、`<p>` の部分だけを載せています（実際には、その前に runtime のスクリプトの `<head>`、後ろに「全部消す」のボタンも入っています）。")
R("- **直し方:** 構造体に `#[record]` を付けます（`use topcoat::runtime::record;`）。`#[record]` と `#[derive(Clone)]` を付けた `Cart` で、ビルドが通ることを確かめました。",
  "- **直し方:** 構造体に `#[record]` を付けます（`use topcoat::runtime::record;`）。`#[record]` だけを付けた `Cart` で、ビルドが通ることを確かめました。`#[record]` は `Clone` も自動で付けるので、`#[derive(Clone)]` を一緒に書くと、``conflicting implementations of trait `Clone` ``（`Clone` の実装が二重です）のエラーになります（これも確かめました）。")
R("使うには `topcoat::runtime::script()`・`.runtime()`・アセットの束が要る。Topcoat 0.11 でも「とても実験的」な機能。",
  "使うには `topcoat::runtime::script()`・`.layer(RuntimeLayer::new())`・アセットの束が要る。Topcoat 0.12 でも「とても実験的」な機能。")
R("- ☐ `topcoat::runtime::script()`・`.runtime()`・アセットの束で runtime を有効にし、",
  "- ☐ `topcoat::runtime::script()`・`.layer(RuntimeLayer::new())`・アセットの束で runtime を有効にし、")

# ---------- UNIT 10 ----------
R("ルーターには、`.cookies()`・`.sessions(…)`・記録の置き場（`Sessions`）を登録します。",
  "ルーターには、クッキーの層（`.layer(CookieLayer::new())`）と、記録の置き場（`Sessions`）を登録します。セッションの仕組みそのものは、登録しなくても使えます。")
R("> - **`RouterBuilderCookieExt`**（Topcoat）: ルーターに `.cookies()`（クッキーを使う仕組み）を登録できるようにする機能（トレイト）。\n> - **`RouterBuilderSessionExt`**（Topcoat）: ルーターに `.sessions(…)`（セッションの仕組み）を登録できるようにする機能（トレイト）。セッションはクッキーを使うので、先に `.cookies()` も登録します。\n",
  "> - **`CookieLayer`**（Topcoat）: クッキーを読み書きする層の型。`.layer(CookieLayer::new())` でルーターに足します。セッションもクッキーでトークンを運ぶので、これが要ります。セッションの仕組みそのものは、登録しなくても使えます（既定は 30 日・`__Host-session` という名前のクッキー）。\n")
R("#### エラー1: .cookies() を書き忘れた\n\n`.sessions(…)` だけ書いて、`.cookies()` を書き忘れた場合です（`errs/e10_nocookies.rs`）。",
  "#### エラー1: クッキーの層（CookieLayer）を書き忘れた\n\n`.layer(CookieLayer::new())` を書き忘れた場合です（`errs/e10_nocookies.rs`）。セッションは使っていますが、クッキーの層がありません。")
R("- **何が起きたか:** 「`CookieJarCell` 型の、要求のコンテキストを使おうとしましたが、登録されていません」という panic で、500 になりました。クッキーの入れ物（jar）は、`.cookies()` が要求ごとに用意します。セッションもクッキーでトークンを運ぶので、`.cookies()` が要ります（UNIT 07 のエラー1と同じ形の panic です）。\n- **直し方:** `module_router!().cookies().sessions(SessionConfig::default())` と、両方を登録します。RustNote の `build_router` も、この順に書いています（UNIT 03）。",
  "- **何が起きたか:** 「クッキーを使おうとしましたが、クッキーの層が入っていません。ルーターを作るときに `.layer(CookieLayer::new())` で入れてください」という panic で、500 になりました。クッキーの入れ物（jar）は、クッキーの層が要求ごとに用意します。セッションもクッキーでトークンを運ぶので、この層が要ります。panic の文が、直し方まで教えてくれています。\n- **直し方:** `module_router!().layer(CookieLayer::new())` と、クッキーの層を足します。RustNote の `build_router` も、最初にこの層を足しています（UNIT 03）。")
R("鍵（`Key`）を `.app_context(Key::generate())` で登録し、", "鍵（`Key`）を `.with(Key::generate())` で登録し、")

# ---------- まとめ・チェックリスト・用語ミニ辞典 ----------
R("フレームワーク **Topcoat 0.11** の使い方を、1つずつ学びます。", "フレームワーク **Topcoat 0.12** の使い方を、1つずつ学びます。")
R("（Topcoat 0.11 の `topcoat-view` の `escape.rs` に書いてある決まりです）", "（Topcoat 0.12.1 の `topcoat-view` の `html/escape.rs` に書いてある決まりです）")
R("**UNIT 02: Topcoat 0.11 の最小のアプリ**", "**UNIT 02: Topcoat 0.12 の最小のアプリ**")
R("- ☐ `cargo add topcoat@=0.11.0` と Tokio で、", "- ☐ `cargo add topcoat@=0.12.1` と Tokio で、")
R("- ☐ `#[page(\"/\")]`・`Router::builder().discover().build()`・`topcoat::start(router).await` の役割を説明できる",
  "- ☐ `#[page(\"/\")]`・最初の引数 `cx: &Cx`・`Router::builder().discover().build()`・`topcoat::start(router).await` の役割を説明できる")
R("**UNIT 07: app_context・memoize**", "**UNIT 07: 共有の値（with・context）・memoize**")
R("- ☐ 設定や DB のようにアプリ全体で1つの値を `.app_context(値)` で登録し、`app_context::<T>(cx)` で借りられる\n- ☐ 値は型で見分け、同じ型は1つだけ登録できることと、2つ要るときは包む型（newtype）に分ける方法を言える",
  "- ☐ 設定や DB のようにアプリ全体で1つの値を `.with(値)` で登録し、`context::<T>(cx)` で借りられる\n- ☐ 値は型で見分け、同じ型を2つ登録すると後の値が前の値を隠すことと、2つ要るときは包む型（newtype）に分ける方法を言える")
R("- ☐ 無くてもよい値を `try_app_context` で借り、`static` ではなく `app_context` を使うとテストで困らない理由を説明できる",
  "- ☐ 無くてもよい値を `try_context` で借り、`static` ではなく `.with(…)` を使うとテストで困らない理由を説明できる")
R("| アプリのコンテキスト | アプリ全体で共有する値の置き場。`.app_context(値)` で登録し、型で見分ける |\n| `app_context::<T>(cx)` | 登録した値を借りる関数。登録していない型だと panic する |\n| `try_app_context::<T>(cx)` | 登録した値を借りる関数。登録していなければ `None` |",
  "| コンテキスト（共有の値） | アプリ全体で共有する値の置き場。`.with(値)` で登録し、型で見分ける。同じ型をもう1つ登録すると、後の値が前の値を隠す |\n| `context::<T>(cx)` | 登録した値を借りる関数。登録していない型だと panic する |\n| `try_context::<T>(cx)` | 登録した値を借りる関数。登録していなければ `None` |")
R("| runtime | Topcoat がページに入れる、ブラウザの中で動くプログラム。`$( … )` の式をブラウザでも動かす（0.11 でも実験的） |",
  "| runtime | Topcoat がページに入れる、ブラウザの中で動くプログラム。`$( … )` の式をブラウザでも動かす（0.12 でも実験的）。`.layer(RuntimeLayer::new())` で有効にする |")
R("| `topcoat dev` | ファイルの変更を見張り、ビルド・束・起動を自動でやり直す開発用のサーバー |",
  "| `topcoat dev` | ファイルの変更を見張り、ビルド・束・起動を自動でやり直す開発用のサーバー。59039〜59139 番のポートを使う |\n| ポートの除外範囲 | Windows が予約していて、ほかのプログラムが使えないポートの範囲。`netsh interface ipv4 show excludedportrange protocol=tcp` で見る |")
R("| `Cx` | 今の要求の中身と、アプリで共有する値を持つ入れ物。`cx: &Cx` で受け取る |",
  "| `Cx` | 今の要求の中身と、アプリで共有する値を持つ入れ物。`#[page]` などの関数は、最初の引数を必ず `cx: &Cx` にする |")

# ---------- 付録: 0.11 からの書き換え ----------
t_end = """

## 付録: Topcoat 0.11 からの書き換え

この巻は、Topcoat 0.11.0 で書いたあと、0.12.1 に合わせて書き直しました。0.12 では、書き方がいくつも変わっています（Topcoat の版は「0.x」なので、「中」の数が上がると、書き方が変わることがあります。第4巻 UNIT 07）。インターネットや古い資料で、0.11 の書き方を見かけたら、次の表で読み替えます。

| 0.11 の書き方 | 0.12 の書き方 | この巻の場所 |
|---|---|---|
| `async fn home() -> Result<impl View>`（`#[page]` の関数に引数なし） | `async fn home(cx: &Cx) -> Result<impl View>`（最初の引数は、使わなくても必ず `cx: &Cx`） | UNIT 02 |
| `#[component] async fn panel(title: &str, …)` | `#[component] async fn panel(cx: &Cx, title: &str, …)`（呼ぶときは `cx` を書かない） | UNIT 05 |
| ふつうの関数の中の `view! { cx => … }` | `view! { … }`（まわりの変数 `cx` を文脈として使う） | UNIT 05 |
| `module_param!(id: u64, error = not_found)` | `module_param!(id: u64 else not_found)` | UNIT 04 |
| `path_param::<Id>(cx)` | `id(cx)`（`module_param!` が、同じ名前の関数を作る） | UNIT 04 |
| `href!(show, Id(7))` | `href!(show, id: 7)`（名前付きの引数） | UNIT 05（RustNote の一覧） |
| `.app_context(値)` | `.with(値)` | UNIT 07 |
| `app_context::<T>(cx)`・`try_app_context::<T>(cx)` | `context::<T>(cx)`・`try_context::<T>(cx)` | UNIT 07 |
| 同じ型を2回登録すると、起動したときに panic | 後から登録した値が、前の値を隠す（止まらない） | UNIT 07 |
| `.cookies()` | `.layer(CookieLayer::new())` | UNIT 03・UNIT 10 |
| `.sessions(SessionConfig::default())` | 書かない（既定で使える。30 日・`__Host-session` のクッキー） | UNIT 10 |
| `.runtime()` | `.layer(RuntimeLayer::new())` | UNIT 09 |
| `cookie! { "flash" = 値; Path = "/"; … }` | `Cookie::build(("flash", 値)).path("/")…` | 第8巻・第10巻（RustNote の `flash.rs`） |
| `asset!` のパスの打ち間違いは、束を作るときに分かる | コンパイルのときに分かる | UNIT 08 |
| `#[record]` と `#[derive(Clone)]` を一緒に付ける | `#[record]` だけ（`Clone` も自動で付く） | UNIT 09 |

- 表の「0.12 の書き方」は、どれも、この巻のコードを 0.12.1 で実際にコンパイルして確かめたものです。
- 0.12 では、`topcoat fmt`（Topcoat のマクロの中も整える整形のコマンド）も増えました。RustNote の整え方は、第13巻 UNIT 01 で扱います。
"""
t = t.rstrip("\n") + t_end

R("この単元では、Topcoat 0.11.0 で実際に動かした範囲を扱います。", "この単元では、Topcoat 0.12.1 で実際に動かした範囲を扱います。")

if __name__ == "__main__":
    MD.write_text(t, encoding="utf-8", newline="\n")
    print("\n".join(errors) if errors else "ok")
