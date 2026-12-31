<div style="page-break-after: always; text-align: center; margin: 0; padding: 0;">
<img src="assets/cover.jpg" alt="表紙" style="width: 100%; max-height: 175mm; object-fit: cover; border-radius: 10px;">
<div style="margin-top: 14px; font-size: 11px; letter-spacing: 0.18em; color: #c2410c; font-weight: 700;">VOLUME 12 / RUST BACKEND MASTERY</div>
<div style="font-size: 26px; font-weight: 800; color: #0f172a; margin-top: 6px; line-height: 1.35;">Fly.io 公開 — Docker・CI・運用・復旧</div>
<div style="font-size: 13px; color: #475569; margin-top: 8px;">本番用の実行ファイルを作るところから、公開・見守り・元に戻すところまでを、手を動かして確かめる</div>
</div>

# 第12巻: Fly.io 公開 — Docker・CI・運用・復旧

## この巻で身に付けること

第11巻までで、RustNote は自分の PC の中で、正しく動くようになりました。この巻では、それを**インターネットに公開し、公開したあとも安全に動かし続ける**方法を学びます。

自分の PC で動くことと、公開して動き続けることの間には、思っているより大きな差があります。公開してから、次のような事故が起きることがよくあります。

- 自分の PC では速かったのに、公開したらログインに何秒もかかる（試し用の作り方のまま公開していた）
- 公開した画面の CSS が読み込まれず、文字だけの画面になる（実行ファイルだけを置いて、見た目のファイルを置き忘れた）
- 「どの版のコードが動いているのか」が、誰にも分からない
- 秘密のトークンを、設定ファイルに書いたまま共有してしまう
- 新しい版を出したら起動しなくなり、前の版に戻す方法が分からない
- DB のデータが消えたのに、元に戻す手順を一度も試していなかった

この巻のテーマは、こうした事故を、**作る手順・置く場所・確かめる方法・戻す方法**を先に決めておくことで防ぐことです。

### 到達目標

この巻を終えると、次のことができるようになります。

- 本番用の実行ファイル（release ビルド）と、試し用（debug ビルド）の違いを、速さ・大きさ・動きの違いで説明できる。どのコミットと、どの Rust から作った実行ファイルかを記録できる
- multi-stage の Dockerfile で、作る場所と動かす場所を分けた小さなコンテナイメージを作れる
- Fly.io の設定（`fly.toml`）と、アプリが待ち受けるアドレス・ポートをそろえ、秘密の値を `fly secrets` で渡せる
- ヘルスチェックと起動の順番、migration を出す順番を決め、公開したあとにログと動作確認で「本当に動いているか」を確かめられる
- 台数・地域・費用の決め方と、前の版に戻す・DB を元に戻すといった障害のときの手順を、あらかじめ試しておける

### 学習地図

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 400" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-001" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="6" y="30" width="708" height="90" rx="12" fill="#eff6ff"/>
<rect x="6" y="140" width="708" height="90" rx="12" fill="#fff7ed"/>
<rect x="6" y="250" width="708" height="90" rx="12" fill="#ecfdf5"/>
<text x="360" y="20" font-size="13" fill="#475569" text-anchor="middle">上の段から順に進みます（各段の中は左から右へ）</text>
<text x="65" y="70" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">作って</text>
<text x="65" y="90" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">包む</text>
<text x="65" y="180" font-size="14" font-weight="700" fill="#c2410c" text-anchor="middle">公開の</text>
<text x="65" y="200" font-size="14" font-weight="700" fill="#c2410c" text-anchor="middle">設定</text>
<text x="65" y="290" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">出して</text>
<text x="65" y="310" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">守る</text>
<rect x="135" y="40" width="130" height="70" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="200" y="60" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 01</text>
<text x="200" y="80" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">release ビルド</text>
<text x="200" y="99" font-size="12" fill="#475569" text-anchor="middle">速さと再現性</text>
<rect x="282" y="40" width="130" height="70" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="347" y="60" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 02</text>
<text x="347" y="80" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">Dockerfile</text>
<text x="347" y="99" font-size="12" fill="#475569" text-anchor="middle">作る場所と動かす場所</text>
<rect x="429" y="40" width="130" height="70" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="494" y="60" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 03</text>
<text x="494" y="80" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">アセットの束</text>
<text x="494" y="99" font-size="12" fill="#475569" text-anchor="middle">CSS を一緒に置く</text>
<rect x="576" y="40" width="130" height="70" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="641" y="60" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 04</text>
<text x="641" y="80" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">fly.toml</text>
<text x="641" y="99" font-size="12" fill="#475569" text-anchor="middle">アドレスとポート</text>
<line x1="265" y1="75" x2="280" y2="75" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<line x1="412" y1="75" x2="427" y2="75" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<line x1="559" y1="75" x2="574" y2="75" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<path d="M641,110 V130 H200 V146" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<rect x="135" y="150" width="130" height="70" rx="8" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="200" y="170" font-size="12" font-weight="700" fill="#f97316" text-anchor="middle">UNIT 05</text>
<text x="200" y="190" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">secrets</text>
<text x="200" y="209" font-size="12" fill="#475569" text-anchor="middle">秘密の渡し方</text>
<rect x="282" y="150" width="130" height="70" rx="8" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="347" y="170" font-size="12" font-weight="700" fill="#f97316" text-anchor="middle">UNIT 06</text>
<text x="347" y="190" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">health check</text>
<text x="347" y="209" font-size="12" fill="#475569" text-anchor="middle">起動の順番</text>
<rect x="429" y="150" width="130" height="70" rx="8" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="494" y="170" font-size="12" font-weight="700" fill="#f97316" text-anchor="middle">UNIT 07</text>
<text x="494" y="190" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">migration</text>
<text x="494" y="209" font-size="12" fill="#475569" text-anchor="middle">出す順番</text>
<rect x="576" y="150" width="130" height="70" rx="8" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="641" y="170" font-size="12" font-weight="700" fill="#f97316" text-anchor="middle">UNIT 08</text>
<text x="641" y="190" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">deploy・ログ</text>
<text x="641" y="209" font-size="12" fill="#475569" text-anchor="middle">動作の確かめ</text>
<line x1="265" y1="185" x2="280" y2="185" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<line x1="412" y1="185" x2="427" y2="185" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<line x1="559" y1="185" x2="574" y2="185" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<path d="M641,220 V240 H200 V256" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<rect x="135" y="260" width="130" height="70" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="200" y="280" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 09</text>
<text x="200" y="300" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">台数・地域・費用</text>
<text x="200" y="319" font-size="12" fill="#475569" text-anchor="middle">Turso との距離</text>
<rect x="282" y="260" width="130" height="70" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="347" y="280" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 10</text>
<text x="347" y="300" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">元に戻す</text>
<text x="347" y="319" font-size="12" fill="#475569" text-anchor="middle">rollback・backup</text>
<line x1="265" y1="295" x2="280" y2="295" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-001)"/>
<rect x="429" y="260" width="277" height="70" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-dasharray="5 4"/>
<text x="567" y="284" font-size="12" fill="#475569" text-anchor="middle">RustNote では</text>
<text x="567" y="304" font-size="12" fill="#475569" text-anchor="middle">Dockerfile・fly.toml・ci.yml・GET /health</text>
<text x="360" y="372" font-size="13" fill="#475569" text-anchor="middle">各単元の流れ: たとえ話 → 図 → 最小の手順 → 実務の形 → よくあるエラー → 練習問題</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図12-1: 第12巻の学習地図。本番用の実行ファイルを作って包み、公開の設定を決め、出したあとに見守って、困ったら元に戻す</div>
</div>

| 単元 | テーマ | ひとことで言うと |
|---|---|---|
| UNIT 01 | release ビルドと再現性 | 本番用の実行ファイルを作り、同じソースから同じ物ができるかを確かめる |
| UNIT 02 | multi-stage の Dockerfile | 作る場所と動かす場所を分け、小さく安全なイメージにする |
| UNIT 03 | アセットの束を本番用に作る | `topcoat asset bundle --release` と、`assets/` の置き場所 |
| UNIT 04 | fly launch・fly.toml・ポート | `0.0.0.0:8080` と `internal_port` をそろえる |
| UNIT 05 | secrets・設定・入れ替え | トークンを、イメージにも `fly.toml` にも書かない |
| UNIT 06 | health check と起動の順番 | 「動いている」と「受け付けてよい」を外から確かめる |
| UNIT 07 | migration を出す順番と release command | 新しい表と古いコードがぶつからないようにする |
| UNIT 08 | deploy・ログ・動作の確かめ・独自ドメイン | 出したあとに、本当に動いているかを確かめる |
| UNIT 09 | 台数・地域・費用・Turso との距離 | 速さと費用の釣り合いを、数で決める |
| UNIT 10 | rollback・backup・障害からの復旧・更新 | 前の版と前のデータに戻す手順を、先に試しておく |

### 前提知識（先に読んでおく巻）

- **第1巻（環境構築）:** PowerShell・Git・Rust が使えること。この巻の後半では、Docker・flyctl（Fly.io のコマンド）・Turso CLI も使います（それぞれの単元で、入れ方から説明します）。
- **第5巻（async）:** `spawn_blocking` で重い計算を別のスレッドに任せること（第5巻 UNIT 07）。UNIT 01 で、パスワードのハッシュの速さを測ります。
- **第9巻（RustNote 設計）:** RustNote のフォルダ構成と、設定・起動の順番。
- **第13巻（完全コード）UNIT 01:** `Cargo.toml`・`Cargo.lock`・`rust-toolchain.toml` と `--locked`。この巻の UNIT 01 は、その続きとして読めます。

> **注意:** この巻の本文は、教材のフォルダの `Rust/rustnote/` のコードと、この巻で実際に動かした結果だけをもとに書いています。RustNote の改善点（第11巻・第13巻で見つけたもの）は、教材のコードでは直さずにそのまま使い、関係する所で、その都度ふれます。

### この巻の進め方

公開の作業は、一度うまくいくと、手順を忘れてしまいがちです。各単元では、次の順番で進めてください。

1. **予想する:** コマンドを実行する前に、何ができあがり、何が表示されるかを予想します。
2. **そのまま動かす:** 教材のコマンドをそのまま実行し、結果を比べます。
3. **記録する:** 何を、どの版で、いつ作ったかをメモします（UNIT 01 の問3で、記録の作り方を練習します）。
4. **元に戻す:** 試しに変えた設定は、元に戻してから次へ進みます。公開した物を元に戻す方法は、UNIT 10 で学びます。

> **ヒント:** この巻の実行結果には、かかった時間（`1m 25s` や `20.25ms` など）や、ファイルの指紋（SHA-256 の長い英数字）が出てきます。時間は PC の速さで、指紋は作った PC と時刻で変わります。何がなぜ変わるのかは、UNIT 01 で確かめます。

> **お知らせ（2026-12）:** この巻は、Topcoat 0.12.1・Rust 1.100.1 に合わせて書き直しました。UNIT 01〜10 の実行結果は、2026-12 に 0.12.1 で動かして取り直したものです（Docker の中のビルドは `rust:1.100.1-trixie`、sqld は 2026-12 の時点の新しいイメージです）。結果が前の版（Topcoat 0.11.0・Rust 1.99.1）と変わった所（UNIT 03 のエラー1・UNIT 07 の例7-1・UNIT 09 の `POST /login` の測り方・UNIT 10 の例10-4）は、説明も今の結果に合わせて書き直しました。Fly.io・Turso のアカウントが要る手順（`fly deploy`・`turso db create` など）は、前の版と同じく、この巻では実行していません。

### 使うツールと版

この巻のコードは、すべて次の環境で実際にビルド・実行し、実行結果とエラーメッセージは実際の出力をそのまま載せています（パソコンのユーザー名などを含む部分は `...` に置き換えています）。

| 項目 | 版・内容 |
|---|---|
| OS | Windows 11（ARM64）。コマンドは PowerShell を主に、WSL / macOS / Linux は補足で示します |
| Rust | **1.99 以上**（Topcoat 0.12 の必要条件）。動作確認は rustc 1.100.1 / cargo 1.100.1（`aarch64-pc-windows-msvc`） |
| RustNote | 教材の `Rust/rustnote/`（`rustnote` 0.1.0）。この巻では `src/` を変えずに使う |
| topcoat-cli | 0.12.1（`topcoat asset bundle` で CSS の束を作る。RustNote の topcoat と同じ版） |
| Docker | 29.3.1（Docker Desktop。中は linux/arm64。UNIT 02 から使います。イメージは `rust:1.100.1-trixie` と `debian:trixie-slim`） |
| flyctl | v0.5.1（Fly.io のコマンド。Windows 用の公式の配布は x86_64 版だけで、この PC（ARM64）でも `windows/amd64` 版が動きます。UNIT 04 から使います。アカウントへのログインはしません） |

### 練習用のフォルダを用意する

第9巻・第13巻と同じように、教材の `Rust/rustnote/` を**作業用のフォルダにコピー**して使います。この巻では、確かめ用の小さなプログラムを `examples/` に足していきます。RustNote の `src/` は変えません。

```powershell
# 教材の rustnote フォルダを、中身ごと（-Recurse）作業用のフォルダへコピーする
Copy-Item -Recurse "教材のフォルダ\Rust\rustnote" .\rustnote
cd rustnote
# このフォルダで使われる Rust の版を確かめる（1.100.1 になる）
rustup show active-toolchain
```

topcoat CLI がまだ入っていなければ、ここで入れておきます。RustNote の `Dockerfile` と同じ版・同じ書き方です（ダウンロードとコンパイルをするので、数分かかることがあります）。

```powershell
cargo install topcoat-cli --version 0.12.1 --locked
topcoat --version
```

```text
topcoat 0.12.1
```

## UNIT 01: release ビルドと再現性

### この単元のゴール

- debug ビルド（試し用）と release ビルド（本番用）の違いを、速さ・大きさ・整数があふれたときの動きの3つで、実際の数を使って説明できる
- 本番用の実行ファイルを作る手順（`cargo build --release --locked` → `topcoat asset bundle --release`）を説明し、手元で起動して `GET /health` を確かめられる
- 同じソースから2回作った実行ファイルが同じ中身になるか（再現性）を確かめ、違いの原因（リンクした時刻・フォルダの場所）を説明できる
- どのコミット・どの Rust・どの `Cargo.lock` から作った実行ファイルかを、記録として残せる

### たとえ話でつかむ

<img src="images/R12-01_analogy.webp" alt="たとえ話の絵（release ビルドと再現性）: パン屋さんが、新しいパンを売り出すまでを考えます。" style="width: 100%;">

パン屋さんが、新しいパンを売り出すまでを考えます。

- **試作**では、生地をこねるたびに手を止めて、温度や重さを確かめます。焼き上がるまで時間がかかりますが、何かおかしければ、すぐにその場で気づけます。
- **本番の仕込み**では、確かめの手順を減らして、速くたくさん焼きます。そのかわり、試作のときなら止まって気づけた小さな間違いが、そのまま店に並ぶことがあります。
- 焼いたパンだけでは、売れません。**値札と袋**（見た目）を、パンと一緒に棚に並べる必要があります。
- 袋には、**製造記録**（いつ・どのレシピで・どの小麦粉の袋から作ったか）を残します。お客さんから「昨日のパンがおかしい」と言われたとき、どの材料で作ったかをたどれるようにするためです。
- 同じレシピ・同じ材料で焼けば、同じパンになります。ただし、袋に押す**日付の印**だけは、毎回違います。

RustNote の公開の準備も、同じ形をしています。

| パン屋さん | RustNote |
|---|---|
| 試作（確かめながら、ゆっくり） | **debug ビルド**（`cargo build`。あふれの確かめ付き・最適化なし） |
| 本番の仕込み（速く、たくさん） | **release ビルド**（`cargo build --release`。最適化あり・あふれの確かめなし） |
| 値札と袋 | **アセットの束**（`topcoat asset bundle --release` が作る `assets/`） |
| 製造記録 | **ビルドの記録**（コミット・Rust の版・`Cargo.lock` と実行ファイルの指紋） |
| 袋の日付の印 | 実行ファイルに入る**リンクした時刻** |

> **用語:** debug ビルド（デバッグビルド：`cargo build` で作る、試し用の実行ファイル。コンパイルが速く、間違いに気づきやすいが、動きは遅い。`target\debug` にできる）

<!-- -->

> **用語:** release ビルド（リリースビルド：`cargo build --release` で作る、本番用の実行ファイル。コンパイルに時間をかけて最適化し、速く動く。`target\release` にできる）

<!-- -->

> **用語:** 再現性（さいげんせい：同じソース・同じ道具・同じ部品から作れば、いつ誰が作っても同じ物ができること。英語では reproducibility）

### 図で理解する

同じ RustNote のソースから作った2つの実行ファイルを、この PC で比べると、次のようになりました（数は、この単元の例で実際に測ったものです）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<rect x="20" y="20" width="160" height="40" rx="6" fill="#f8fafc"/>
<text x="100" y="45" font-size="13" font-weight="700" fill="#475569" text-anchor="middle">比べたこと</text>
<rect x="190" y="20" width="250" height="40" rx="6" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="315" y="45" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">debug（cargo build）</text>
<rect x="450" y="20" width="250" height="40" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="575" y="45" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">release（cargo build --release）</text>
<text x="30" y="96" font-size="12" font-weight="700" fill="#0f172a">実行ファイルの大きさ</text>
<rect x="200" y="82" width="230" height="20" rx="4" fill="#fed7aa"/>
<text x="315" y="120" font-size="12" fill="#0f172a" text-anchor="middle">22,122,496 バイト（約 22.1 MB）</text>
<rect x="460" y="82" width="123" height="20" rx="4" fill="#a7f3d0"/>
<text x="575" y="120" font-size="12" fill="#0f172a" text-anchor="middle">11,794,944 バイト（約 11.8 MB）</text>
<text x="30" y="166" font-size="12" font-weight="700" fill="#0f172a">パスワードの</text>
<text x="30" y="184" font-size="12" font-weight="700" fill="#0f172a">ハッシュ化 1回</text>
<rect x="200" y="152" width="230" height="20" rx="4" fill="#fed7aa"/>
<text x="315" y="190" font-size="12" fill="#0f172a" text-anchor="middle">約 740 ms</text>
<rect x="460" y="152" width="11" height="20" rx="4" fill="#a7f3d0"/>
<text x="575" y="190" font-size="12" fill="#0f172a" text-anchor="middle">約 35 ms（約 20 倍速い）</text>
<text x="30" y="236" font-size="12" font-weight="700" fill="#0f172a">255u8 + 1</text>
<text x="30" y="254" font-size="11" fill="#475569">（整数があふれる）</text>
<text x="315" y="242" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">panic で止まる</text>
<text x="315" y="262" font-size="11" fill="#475569" text-anchor="middle">attempt to add with overflow</text>
<text x="575" y="242" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">0 になって動き続ける</text>
<text x="575" y="262" font-size="11" fill="#475569" text-anchor="middle">（折り返す。気づけない）</text>
<line x1="20" y1="136" x2="700" y2="136" stroke="#e2e8f0" stroke-width="1"/>
<line x1="20" y1="208" x2="700" y2="208" stroke="#e2e8f0" stroke-width="1"/>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-2: 同じソースから作った debug と release の違い。release は小さく速いが、整数のあふれを確かめない。どの数も、この PC（Windows ARM64）で実際に測ったもの</div>
</div>

- **大きさ:** release は、debug の約半分でした。最適化で、使われない部分や、確かめのためのコードが減るからです。
- **速さ:** パスワードのハッシュ化（Argon2id）は、release のほうが約 20 倍速くなりました。ログインのたびに行う計算なので、この差は、利用者が待つ時間にそのまま出ます。
- **あふれ:** debug では、整数があふれると panic で止まります。release では、何も言わずに折り返して（`255 + 1` が `0` になって）動き続けます。release のほうが、間違いに気づきにくいのです（エラー3）。

本番用の実行ファイルは、次の順番で作ります。RustNote の `Dockerfile` も、同じ順番で作っています（UNIT 02）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 260" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0101" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="30" width="150" height="100" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="95" y="56" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">材料</text>
<text x="95" y="80" font-size="11" fill="#0f172a" text-anchor="middle">src/・assets/style.css</text>
<text x="95" y="100" font-size="11" fill="#0f172a" text-anchor="middle">Cargo.lock</text>
<text x="95" y="120" font-size="11" fill="#0f172a" text-anchor="middle">rust-toolchain.toml</text>
<rect x="215" y="30" width="180" height="44" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="305" y="50" font-size="12" font-weight="700" fill="#1e40af" text-anchor="middle">① cargo build</text>
<text x="305" y="66" font-size="11" fill="#1e40af" text-anchor="middle">--release --locked</text>
<rect x="215" y="96" width="180" height="44" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="305" y="116" font-size="12" font-weight="700" fill="#1e40af" text-anchor="middle">② topcoat asset</text>
<text x="305" y="132" font-size="11" fill="#1e40af" text-anchor="middle">bundle --release</text>
<rect x="440" y="20" width="260" height="130" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="570" y="44" font-size="13" font-weight="700" fill="#047857" text-anchor="middle" font-family="Consolas, monospace">target\release\</text>
<text x="460" y="70" font-size="12" fill="#0f172a">rustnote.exe（実行ファイル）</text>
<text x="460" y="94" font-size="12" fill="#0f172a" font-family="Consolas, monospace">assets\</text>
<text x="480" y="114" font-size="11" fill="#0f172a">manifest.toml（目録）</text>
<text x="480" y="134" font-size="11" fill="#0f172a">style-ce2f1f09a578ef1e.css</text>
<line x1="170" y1="62" x2="211" y2="55" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0101)"/>
<line x1="170" y1="104" x2="211" y2="114" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0101)"/>
<line x1="395" y1="52" x2="436" y2="66" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0101)"/>
<line x1="395" y1="118" x2="436" y2="104" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0101)"/>
<line x1="305" y1="74" x2="305" y2="92" stroke="#475569" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#ar-12-0101)"/>
<text x="250" y="88" font-size="11" fill="#475569" text-anchor="middle">先に①</text>
<rect x="440" y="180" width="260" height="60" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2" stroke-dasharray="6 4"/>
<text x="570" y="206" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">③ 2つを一緒に置いて動かす</text>
<text x="570" y="226" font-size="11" fill="#475569" text-anchor="middle">手元: そのまま ／ 本番: Docker のイメージへ</text>
<line x1="570" y1="150" x2="570" y2="176" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0101)"/>
<text x="210" y="200" font-size="12" fill="#0f172a" text-anchor="middle" font-family="Consolas, monospace">rustnote.exe は「自分の隣の assets\」を探す</text>
<text x="210" y="222" font-size="12" fill="#0f172a" text-anchor="middle">→ 片方だけ置くと起動しない（エラー1）</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-3: 本番用の実行ファイルができるまで。① release ビルドの後に ② アセットの束を作り、2つを必ず一緒に置く</div>
</div>

- **① release ビルド**で、`target\release\rustnote.exe` ができます。`--locked` で、`Cargo.lock` のとおりの版を使います（第13巻 UNIT 01）。
- **② アセットの束**は、`topcoat asset bundle --release` で作ります。topcoat CLI は、中で `cargo build --release` を動かして実行ファイルを用意し（①で作ってあれば、そのまま使います）、その中から `asset!("assets/style.css")` の印を探して、CSS を `style-ce2f1f09a578ef1e.css` のような名前（中身から計算した指紋付き）にして、実行ファイルの隣の `assets\` に置きます。指紋は、ファイルの中身（改行の形も含む）から計算するので、同じ CSS でも、改行が CRLF の写し（Windows の Git が `core.autocrlf` で改行を変えたもの）では `ce2f1f09a578ef1e`、LF のままの写しでは `e9b983efabcfc6c3` になります（この巻の結果は、CRLF の写しで取りました。2026-12-27 に両方を確かめました）。topcoat CLI の中の `cargo build` には `--locked` が付かないので、先に①で、`Cargo.lock` のとおりの版で作っておきます（くわしくは UNIT 03）。
- **③** 実行ファイルは、起動するとき「**自分の隣の** `assets\`」を読みます。片方だけをコピーすると、起動しません。

### まず動かす最小コード

#### 例1-1: release ビルドを作り、起動して確かめる

> **▼ このコマンドがやること（先に日本語で）:** `Cargo.lock` のとおりの版で release ビルドを作り、CSS の束を作ってから、できた実行ファイルを起動します。別の PowerShell の窓から `GET /health` を送り、`{"status":"ok"}` が返ることを確かめます。

```powershell
# ① 本番用にビルドする（Cargo.lock を書き換えない）
cargo build --release --locked
# ② 実行ファイルの隣に、CSS の束を作る
topcoat asset bundle --release
# ③ 起動する（止めるときは Ctrl+C）
.\target\release\rustnote.exe
```

**▼ 実行結果**（`cargo build` は `Compiling` の行が 291 行続くので、最後の2行だけを載せています。クレートをまだダウンロードしていない PC では、その表示も加わります）

```text
   Compiling rustnote v0.1.0 (...\rustnote)
    Finished `release` profile [optimized] target(s) in 1m 46s
```

```text
bundled assets into target\release\assets
```

```text
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
RustNote を起動しました: http://127.0.0.1:3000
```

起動したまま、もう1つの PowerShell の窓で、ヘルスチェックの URL を開きます。`curl.exe` の `-i` は、本文の前に、返事の見出し（ヘッダー）も表示する指定です。

```powershell
curl.exe -i http://127.0.0.1:3000/health
```

```text
HTTP/1.1 200 OK
content-type: application/json
content-length: 15
date: Thu, 24 Dec 2026 21:47:45 GMT

{"status":"ok"}
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: release は `target\release` にできる

- `Finished release profile [optimized]` の `optimized` は「最適化した」という意味です。debug ビルドのときは `Finished dev profile [unoptimized + debuginfo]`（最適化なし・デバッグ用の情報付き）と表示されます。
- debug ビルドは `target\debug\`、release ビルドは `target\release\` と、別のフォルダにできます。2つは混ざりません。この PC では、何もない状態からの release ビルドに 1 分 46 秒かかりました。debug ビルドは 1 分 34 秒でした。release は、最適化に時間を使うぶん遅くなります。

##### 解説2: bundle は「実行ファイルの隣」に作る

- `bundled assets into target\release\assets` は、「`target\release\assets` に束を作りました」です。`--release` を付けたので、release の実行ファイルの隣にできました。付け忘れると `target\debug\assets` にできてしまいます（エラー1）。
- 実際の表示では、`target` の前に、フォルダの場所が付きます。

##### 解説3: 起動の表示とヘルスチェック

- 新しい DB ファイル（`rustnote.db`）だったので、起動のときに3つのマイグレーションが適用されました。2回目からは、この3行は出ません。DB ファイルは、コマンドを実行したフォルダ（今いるフォルダ）にできます。`.env` が無いときの `DATABASE_URL` の既定値が `rustnote.db` だからです（第13巻 UNIT 01）。
- `GET /health` は 200 で `{"status":"ok"}` を返しました。RustNote の `/health` は、DB に `SELECT 1` を送って、答えが返れば `ok` です。Fly.io も、公開したあと、この URL で「動いているか」を確かめます（UNIT 06）。

#### 例1-2: debug と release の速さを比べる

> **▼ このコードがやること（先に日本語で）:** RustNote の `auth::hash_password`（パスワードを Argon2id でハッシュ化する）と `auth::verify_password`（照合する）を3回ずつ呼び、それぞれにかかった時間を表示します。同じプログラムを、debug と release の2通りで動かして比べます。

```rust
//! RustNote のパスワードのハッシュ化と照合（Argon2id）にかかる時間を、3回ずつ測る。
//! debug と release で比べる:
//!   cargo run -q --example u01_hash_speed
//!   cargo run -q --release --example u01_hash_speed

use std::time::Instant;

use rustnote::auth::{hash_password, verify_password};
use rustnote::domain::Password;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    // debug ビルドでは debug_assertions が有効、release ビルドでは無効になる
    let profile = if cfg!(debug_assertions) {
        "debug"
    } else {
        "release"
    };
    println!("ビルドの種類: {profile}");

    let password = Password::parse("correct horse battery")?;
    for n in 1..=3 {
        let started = Instant::now();
        let phc = hash_password(&password).await?;
        let hashed = started.elapsed();

        let started = Instant::now();
        let matches = verify_password("correct horse battery", &phc).await?;
        let verified = started.elapsed();

        println!("{n}回目: ハッシュ化 {hashed:.2?}・照合 {verified:.2?}（一致: {matches}）");
    }
    Ok(())
}
```

`examples/u01_hash_speed.rs` として保存し、`--release` を付けずに1回、付けて1回実行します。

```powershell
cargo run -q --example u01_hash_speed
cargo run -q --release --example u01_hash_speed
```

**▼ 実行結果**

```text
ビルドの種類: debug
1回目: ハッシュ化 746.98ms・照合 737.89ms（一致: true）
2回目: ハッシュ化 727.90ms・照合 696.64ms（一致: true）
3回目: ハッシュ化 741.35ms・照合 743.17ms（一致: true）
```

```text
ビルドの種類: release
1回目: ハッシュ化 40.86ms・照合 37.67ms（一致: true）
2回目: ハッシュ化 30.75ms・照合 34.65ms（一致: true）
3回目: ハッシュ化 34.41ms・照合 34.58ms（一致: true）
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: cfg!(debug_assertions) で、どちらのビルドかが分かる

- `cfg!(debug_assertions)` は、debug ビルドでは `true`、release ビルドでは `false` になります。`debug_assert!`（debug のときだけ確かめる `assert!`）は、この設定で有効・無効が切り替わります。整数のあふれの確かめも、既定では debug で有効・release で無効です（エラー3）。

##### 解説2: 約 20 倍の差は、ログインの待ち時間の差

- ハッシュ化は、debug で約 740 ms、release で約 35 ms でした（どちらも3回の平均。約 21 倍）。Argon2id は、わざと計算を重くして、パスワードを総当たりで試されにくくする仕組みです（第8巻）。重い計算なので、最適化の効き目がとても大きく出ます。
- debug のままの実行ファイルを公開すると、ログインと登録のたびに、利用者を 0.7 秒近く余計に待たせることになります。しかも、そのあいだ CPU を使い続けるので、同時にログインする人が増えると、もっと遅くなります。**公開するのは release ビルド**です。

##### 解説3: 1回目だけ少し遅いことがある

- release の1回目のハッシュ化（40.86 ms）は、2回目以降（31〜34 ms ほど）より少し遅くなりました。最初の1回は、計算に使うメモリを用意したり、`spawn_blocking` 用のスレッドを作ったりする分が加わることがあるからだと考えられます。ただし、debug のほうは、1回目と2回目以降でほとんど差がありませんでした。同じ PC でも、測るたびに数ミリ秒〜数十ミリ秒はぶれます。前に Topcoat 0.11.0・Rust 1.99.1 で測ったときは、debug が約 400 ms、release が約 20 ms で、今回はどちらも約 2 倍かかりました（なぜ遅くなったのかは、確かめていません）。それでも、debug と release の**割合**は、どちらのときも約 20 倍でした。速さを比べるときは、1回だけで決めず、同じときに何回か測って、比べる2つの割合を見ます。

### もう一歩: 実務に近い形

公開した実行ファイルについて、「これは、どのソースから作った物か」を後から確かめられることが大切です。同じソースから作れば、いつでも同じ実行ファイルになるのでしょうか。確かめるための小さな道具を作ります。

#### 例1-3: 実行ファイルを調べる道具を作る

> **▼ このコードがやること（先に日本語で）:** 渡された実行ファイル（.exe）を読み、大きさ、リンクした時刻（実行ファイルの見出しに書かれている）、ユーザーフォルダの場所（`C:\Users\あなたの名前` の部分）が中に何か所入っているかを表示します。2つ渡すと、中身が何バイト違うかも数えます。外のクレートは使わず、標準ライブラリだけで書きます。

**▶ 書く所と動かし方:** コピーした `rustnote` フォルダの `examples` フォルダに、`u01_exe_report.rs` という名前の**新しいファイル**を作り、下のコードを貼り付けて保存します。`rustnote` のフォルダで `cargo run -q --example u01_exe_report -- 1つ目.exe [2つ目.exe]` を実行します。

```rust
//! Windows の実行ファイル（.exe）を調べて、大きさ・リンクした時刻・ユーザーフォルダの
//! 場所が何か所入っているかを表示する。2つ渡すと、違うバイトの数も数える。
//! 実行: cargo run -q --example u01_exe_report -- 1つ目.exe [2つ目.exe]

use std::env;
use std::fs;

/// PE 形式（Windows の実行ファイルの形式）の見出しから、リンクした時刻を読む。
/// 時刻は「1970-01-01 からの秒数」（UNIX 時刻）で入っている
fn link_time(bytes: &[u8]) -> Option<u32> {
    // 先頭から 0x3C の位置に、PE の見出しがどこから始まるかが書いてある
    let header: [u8; 4] = bytes.get(0x3C..0x40)?.try_into().ok()?;
    let pe = usize::try_from(u32::from_le_bytes(header)).ok()?;
    // 見出しは "PE\0\0" で始まり、その 8 バイト後ろに時刻がある
    if bytes.get(pe..pe + 4)? != b"PE\0\0" {
        return None;
    }
    let time: [u8; 4] = bytes.get(pe + 8..pe + 12)?.try_into().ok()?;
    Some(u32::from_le_bytes(time))
}

/// `needle` が何か所に入っているかを数える
fn count(haystack: &[u8], needle: &[u8]) -> usize {
    haystack
        .windows(needle.len())
        .filter(|window| *window == needle)
        .count()
}

fn main() -> std::io::Result<()> {
    let paths: Vec<String> = env::args().skip(1).collect();
    // ユーザーフォルダの場所（例: C:\Users\taro）。場所そのものは表示しない
    let profile = env::var("USERPROFILE").unwrap_or_default();

    let mut files = Vec::new();
    for path in &paths {
        let bytes = fs::read(path)?;
        println!("[{path}]");
        println!("    大きさ: {} バイト", bytes.len());
        match link_time(&bytes) {
            Some(time) => println!("    リンクした時刻（UNIX 秒）: {time}"),
            None => println!("    リンクした時刻: 読めません（PE 形式ではない）"),
        }
        if !profile.is_empty() {
            let found = count(&bytes, profile.as_bytes());
            println!("    ユーザーフォルダの場所が入っている数: {found} か所");
        }
        files.push(bytes);
    }

    if let [first, second] = files.as_slice() {
        let same_length = first.len() == second.len();
        let differ = first.iter().zip(second).filter(|(a, b)| a != b).count();
        println!("--- 2つを比べる");
        println!("    大きさが同じ: {same_length}");
        println!("    違うバイトの数: {differ}");
    }
    Ok(())
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`u32::from_le_bytes()`**（数）: 4 つのバイト（小さい桁から順）から、`u32` の数を作る関数。実行ファイルの中の決まった場所の数を読む時に使います。

<!-- /first-use -->

同じソースから、release ビルドを2回作って比べます。2回目は、RustNote の部分だけを消してから作り直します（依存クレートは作り直さないので、1回目より速く終わります）。

```powershell
# 1回目の実行ファイルを、builds フォルダに取っておく
New-Item -ItemType Directory builds
Copy-Item target\release\rustnote.exe builds\build1.exe
# RustNote の部分だけを消して、作り直す
cargo clean --release -p rustnote
cargo build --release --locked
Copy-Item target\release\rustnote.exe builds\build2.exe
# 2つを比べる
cargo run -q --example u01_exe_report -- builds/build1.exe builds/build2.exe
```

**▼ 実行結果**

```text
[builds/build1.exe]
    大きさ: 11794944 バイト
    リンクした時刻（UNIX 秒）: 1798148843
    ユーザーフォルダの場所が入っている数: 1803 か所
[builds/build2.exe]
    大きさ: 11794944 バイト
    リンクした時刻（UNIX 秒）: 1798149036
    ユーザーフォルダの場所が入っている数: 1803 か所
--- 2つを比べる
    大きさが同じ: true
    違うバイトの数: 23
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`cargo clean`**（cargo のコマンド）: 翻訳でできたファイル（`target` フォルダの中）を消すコマンド。`--release -p rustnote` で、release の RustNote の分だけを消します。次の翻訳は時間がかかります。
> - **`cargo clean --release`**（cargo のコマンド）: `cargo clean --release` は、`target\release`（本番用に作った物）だけを消します。
> - **`cargo clean -p`**（cargo のコマンド）: `cargo clean -p rustnote` は、指定したパッケージの、翻訳した物だけを消します。部品（依存クレート）の分は残るので、作り直しが速く済みます。

<!-- /first-use -->

#### ▼ コードを1つずつ分解して解説

##### 解説1: 同じソースなのに、23 バイト違った

- 2つの実行ファイルは、大きさは同じですが、中身が 23 バイト違いました。SHA-256 の指紋（`Get-FileHash` で表示できる）も、まったく別の値になります。
- 違いは、**リンクした時刻**でした。1798148843 と 1798149036 の差は 193 秒で、この PC で2回のビルドの間にたった時間です。Windows の実行ファイル（PE 形式）の見出しには、作った時刻が入ります。違う 23 バイトの場所を1つずつ調べると、見出しの時刻（2 バイト）、デバッグ情報の目次に入っている同じ時刻（2 バイトずつ3か所）、デバッグ情報のファイル（`rustnote.pdb`）と組み合わせるための識別番号（16 バイトのうち 15 バイト。残りの 1 バイトは、たまたま同じ値でした）でした。プログラムの命令の部分は、1 バイトも違いませんでした。
- つまり、**コードは同じでも、作るたびに指紋が変わる**ということです。これでは、「公開した実行ファイルが、本当にこのソースから作った物か」を、もう一度作って指紋を比べる方法で確かめられません。

##### 解説2: /Brepro を付けると、同じ中身になる

- Windows のリンカー（`link.exe`）には、時刻の代わりに中身から計算した値を使う `/Brepro` という指定があります。Rust から渡すには、環境変数 `RUSTFLAGS` を使います。`RUSTFLAGS` を変えると、全部のクレートが作り直しになるので、別の `--target-dir` で試します。

```powershell
$env:RUSTFLAGS = "-C link-arg=/Brepro"
cargo build --release --locked --target-dir target\brepro
Copy-Item target\brepro\release\rustnote.exe builds\brepro1.exe
cargo clean --release -p rustnote --target-dir target\brepro
cargo build --release --locked --target-dir target\brepro
Copy-Item target\brepro\release\rustnote.exe builds\brepro2.exe
# 試し終わったら、環境変数を消す
Remove-Item Env:RUSTFLAGS
cargo run -q --example u01_exe_report -- builds/brepro1.exe builds/brepro2.exe
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`cargo build --target-dir`**（cargo のコマンド）: `--target-dir target\brepro` は、翻訳した物を置くフォルダを、いつもの `target` から変える指定です。ほかの組み立てと混ざらないように、分けて試す時に使います。
> - **`cargo clean --target-dir`**（cargo のコマンド）: `--target-dir` は、消す対象のフォルダ（`--target-dir` で作った物を置いたフォルダ）を指定します。

<!-- /first-use -->

```text
[builds/brepro1.exe]
    大きさ: 11794944 バイト
    リンクした時刻（UNIX 秒）: 473951628
    ユーザーフォルダの場所が入っている数: 1803 か所
[builds/brepro2.exe]
    大きさ: 11794944 バイト
    リンクした時刻（UNIX 秒）: 473951628
    ユーザーフォルダの場所が入っている数: 1803 か所
--- 2つを比べる
    大きさが同じ: true
    違うバイトの数: 0
```

- 違うバイトの数が 0 になりました。「リンクした時刻」は、本当の時刻ではなく、中身から計算した値（473951628。日付にすると 1985 年になる、ありえない値）になっています。これで、同じソースから作れば同じ指紋になりました。

##### 解説3: 実行ファイルに、自分のフォルダの場所が残っている

- 「ユーザーフォルダの場所が入っている数」は、この PC では 1,803 か所でした。panic のメッセージに使う、ソースファイルの場所（`C:\Users\あなたの名前\.cargo\registry\...` など）が、実行ファイルの中に文字として残っているのです。この実行ファイルを人に渡すと、あなたのユーザー名も一緒に渡ることになります。
- `--remap-path-prefix` を使うと、実行ファイルに入れる場所の文字を、別の文字に置き換えられます。

```powershell
$env:RUSTFLAGS = "-C link-arg=/Brepro --remap-path-prefix=$env:USERPROFILE=~"
cargo build --release --locked --target-dir target\remap
Copy-Item target\remap\release\rustnote.exe builds\remap.exe
Remove-Item Env:RUSTFLAGS
cargo run -q --example u01_exe_report -- builds/remap.exe
```

```text
[builds/remap.exe]
    大きさ: 11771392 バイト
    リンクした時刻（UNIX 秒）: 3226348566
    ユーザーフォルダの場所が入っている数: 1 か所
```

- 1,803 か所が 1 か所に減りました。残った1か所は、CSS のファイル（RustNote のフォルダの `assets\style.css`）の場所です。Topcoat の `asset!` マクロは、あとで topcoat CLI が CSS を見つけられるように、**ファイルの場所**を、`TOPCOAT_ASSET` という目印と一緒に、実行ファイルに書き込みます（Topcoat 0.12.1 でできた実行ファイルの中を調べて確かめました）。これは、アセットの束を作るために必要な情報です。
- この単元の実験で分かったのは、**作る場所（フォルダの場所・ユーザー名・時刻）が、実行ファイルの中身に入り込む**ということです。そこで、本番用の実行ファイルは、自分の PC ではなく、**いつも同じ場所・同じ道具で作る**ようにします。RustNote の `Dockerfile` が、`rust:1.100.1-trixie` のイメージの中の `/app` フォルダでビルドしているのは、このためです（UNIT 02）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 230" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0102" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="20" width="200" height="190" rx="8" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="120" y="46" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">ふつうの release</text>
<text x="120" y="76" font-size="12" fill="#0f172a" text-anchor="middle">2回作ると 23 バイト違う</text>
<text x="120" y="98" font-size="11" fill="#475569" text-anchor="middle">（リンクした時刻など）</text>
<text x="120" y="136" font-size="12" fill="#0f172a" text-anchor="middle">ユーザーフォルダの場所</text>
<text x="120" y="158" font-size="20" font-weight="800" fill="#c2410c" text-anchor="middle">1,803 か所</text>
<rect x="260" y="20" width="200" height="190" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="360" y="46" font-size="13" font-weight="700" fill="#1e40af" text-anchor="middle">/Brepro と</text>
<text x="360" y="64" font-size="13" font-weight="700" fill="#1e40af" text-anchor="middle">--remap-path-prefix</text>
<text x="360" y="96" font-size="12" fill="#0f172a" text-anchor="middle">2回作っても 0 バイト違い</text>
<text x="360" y="136" font-size="12" fill="#0f172a" text-anchor="middle">ユーザーフォルダの場所</text>
<text x="360" y="158" font-size="20" font-weight="800" fill="#1e40af" text-anchor="middle">1 か所</text>
<text x="360" y="184" font-size="11" fill="#475569" text-anchor="middle">（asset! のクレートの場所）</text>
<rect x="500" y="20" width="200" height="190" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="600" y="46" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">Docker の中で作る</text>
<text x="600" y="64" font-size="11" fill="#475569" text-anchor="middle">（UNIT 02）</text>
<text x="600" y="100" font-size="12" fill="#0f172a" text-anchor="middle">いつも同じイメージ</text>
<text x="600" y="122" font-size="12" fill="#0f172a" text-anchor="middle">いつも同じ /app</text>
<text x="600" y="144" font-size="12" fill="#0f172a" text-anchor="middle">自分の名前が入らない</text>
<line x1="220" y1="115" x2="256" y2="115" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0102)"/>
<line x1="460" y1="115" x2="496" y2="115" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0102)"/>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-4: 作る場所が実行ファイルに入り込む様子。リンカーとコンパイラーの指定で減らせるが、本番用はいつも同じ場所（Docker の中）で作るのが確実</div>
</div>

### よくあるエラーと読み方

#### エラー1: アセットの束がない（no asset bundle at ...）

release ビルドを作った直後に、`topcoat asset bundle --release` をせずに起動した場合です。`--release` を付けずに `topcoat asset bundle` だけを実行した場合も、同じエラーになります（束が `target\debug\assets` にできて、release の実行ファイルの隣には無いからです）。

```powershell
topcoat asset bundle
.\target\release\rustnote.exe
```

```text
bundled assets into target\debug\assets
```

```text
Error: アセットの束（assets/）がありません。先に `topcoat asset bundle` を実行するか、`topcoat dev` で起動してください

Caused by:
    no asset bundle at target\release\assets
（終了コード: 1）
（このあとのフォルダの中: ）
```

- **何が起きたか:** `Error:` の行は、RustNote の `main.rs` が `anyhow` の `context` で付けた説明です。`Caused by:` の下の `no asset bundle at target\release\assets` が、Topcoat の `AssetBundle::load()` が返した、もとの原因です。実行ファイルの隣（`target\release\assets`）に束がありませんでした。
- **DB には触っていない:** RustNote の `main.rs` は、アセットを読み込んでから DB を開きます。だから、このエラーのときは、`rustnote.db` も作られていません。準備に失敗するものを、先に確かめているのです（第9巻 UNIT 06）。
- **直し方:** `topcoat asset bundle --release` を実行してから、もう一度起動します。
- **RustNote の改善点:** エラーの文は「先に `topcoat asset bundle` を実行するか」と案内していますが、release の実行ファイルのときは `--release` も必要です。「release のときは `--release` を付ける」まで書いておくと、迷う人が減ります（RustNote のコードは変えていません）。

#### エラー2: ポートがもう使われている（os error 10048）

RustNote が動いているのに、別の窓から、もう1つ起動した場合です。

```powershell
.\target\release\rustnote.exe
```

```text
RustNote を起動しました: http://127.0.0.1:3000
Error: サーバーを起動できませんでした（HOST / PORT を確認してください）

Caused by:
    通常、各ソケット アドレスに対してプロトコル、ネットワーク アドレス、またはポートのどれか 1 つのみを使用できます。 (os error 10048)
（終了コード: 1）
```

- **何が起きたか:** `通常、各ソケット アドレスに対して…1 つのみを使用できます。(os error 10048)` は、Windows の「そのアドレスとポート（127.0.0.1:3000）は、もうほかのプログラムが使っています」というエラーです。Linux では `Address already in use (os error 98)` のような文になります。
- **直し方:** 先に動いている RustNote を Ctrl+C で止めるか、`$env:PORT = "3001"` のように、別のポートを指定してから起動します（`topcoat::start` は `HOST` と `PORT` の環境変数を読みます）。
- **気をつけたい点:** 1行目に `RustNote を起動しました: http://127.0.0.1:3000` と出ています。ところが、このプログラムは起動できずに止まりました。RustNote の `main.rs` は、ポートを押さえる（`topcoat::start`）**前に**「起動しました」を表示しているからです。ログを見る人が「起動した」と勘違いしないよう、ポートを押さえたあとに表示するのが本来の形です。これも、RustNote に残っている改善点です（教材のコードは変えていません。直し方は、第13巻の総合演習2で確かめています）。

#### エラー3（エラーが出ない違い）: 整数のあふれが、release では折り返す

`u8`（0〜255 の整数）の 255 に 1 を足す、小さなプログラムです（`examples/u01_overflow.rs`）。

```rust
//! 整数のあふれ（オーバーフロー）が、debug と release でどう違うかを確かめる。
//!   cargo run -q --example u01_overflow
//!   cargo run -q --release --example u01_overflow

use std::hint::black_box;

fn main() {
    // black_box は、コンパイラに値を先に計算させないための箱（実行してから値が決まる、という扱いにする）
    let count: u8 = black_box(255);
    println!("count = {count}");
    let next = count + 1;
    println!("count + 1 = {next}");
}
```

```powershell
cargo run -q --example u01_overflow
cargo run -q --release --example u01_overflow
```

```text
count = 255

thread 'main' (14456) panicked at examples\u01_overflow.rs:11:16:
attempt to add with overflow
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

```text
count = 255
count + 1 = 0
```

- **何が起きたか:** debug では `attempt to add with overflow`（足し算であふれようとしました）の panic で止まりました。release では、何も言わずに `0` になりました。`u8` の 256 は表せないので、0 に折り返したのです。
- `black_box` を使っているのは、`255 + 1` のように、コンパイルのときに答えが分かる式だと、コンパイラーが先にエラーにしてしまうからです。実際のプログラムでは、値はフォームや DB から来るので、コンパイラーは気づけません。
- **これが怖い理由:** テスト（debug）では panic で気づけたのに、本番（release）では、まちがった数のまま動き続けます。お金や件数の計算で起きると、静かにデータが壊れます。
- **直し方は2通り:** 1つは、あふれる可能性のある計算を、`checked_add`（あふれたら `None`）や、大きい型（`u64`）で計算することです（問2）。もう1つは、`Cargo.toml` に次の設定を書いて、release でもあふれを確かめるようにすることです。少し遅くなるかわりに、debug と同じく panic で止まります。

```toml
[profile.release]
overflow-checks = true
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`[profile.release]`**（設定ファイル（TOML））: `[profile.release]` は、`--release` を付けて作る時（本番用）の、作り方の設定です。
> - **`overflow-checks =`**（設定ファイル（TOML））: `overflow-checks = true` は、本番用でも、数があふれた時（`u8` に 256 を入れた時など）に止まって知らせる設定です。ふだん本番用では、確かめずに、あふれた数がそのまま回り込みます。

<!-- /first-use -->

この設定は、`Cargo.toml` を書き換えずに、環境変数 `CARGO_PROFILE_RELEASE_OVERFLOW_CHECKS=true` で試すこともできます。試すと、release でも debug と同じ panic になりました。

```text
count = 255

thread 'main' (26788) panicked at examples\u01_overflow.rs:11:16:
attempt to add with overflow
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

### RustNote ではここで使う

RustNote の `Dockerfile` の「1. builder」の部分は、この単元の手順を、そのまま並べた形です（抜き出しています）。

```dockerfile
# builder と実行用は、同じ Debian 13（trixie）にそろえる（実行ファイルが使う glibc の版を合わせるため）
FROM rust:1.100.1-trixie AS builder
WORKDIR /app

# アセットの束を作る topcoat CLI（アプリの Topcoat と同じ 0.12.1）
RUN cargo install topcoat-cli --version 0.12.1 --locked

# ソースをコピーしてビルドする（Cargo.lock の版をそのまま使う）
COPY . .
RUN cargo build --release --locked

# 実行ファイルの隣（target/release/assets/）に CSS の束を作る
RUN topcoat asset bundle --release
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`#`**（Docker）: Dockerfile では、`#` で始まる行がコメントです。
> - **`FROM`**（Docker）: `FROM rust:1.100.1-trixie` は、「どのイメージ（ひな形）から作り始めるか」です。Dockerfile は、いつも `FROM` から始めます。
> - **`FROM … AS 名前`**（Docker）: `FROM … AS builder` の `AS builder` は、その段に名前を付ける書き方です。1 つの Dockerfile に段をいくつも書き（multi-stage）、後の段で `COPY --from=builder` と書いて、前の段で作った物だけを持ってこられます。作るための道具を、最後のイメージに入れずに済みます。
> - **`WORKDIR`**（Docker）: `WORKDIR /app` は、イメージの中の「今いるフォルダ」を決めます（無ければ作ります）。後の `COPY`・`RUN` は、このフォルダで動きます。
> - **`RUN`**（Docker）: `RUN コマンド` は、イメージを作る途中で、そのコマンドを動かします（部品を入れる・翻訳する、など）。結果は、イメージの 1 つの層として残ります。
> - **`COPY`**（Docker）: `COPY . .` は、パソコンのファイル（左。`.` は Dockerfile のあるフォルダ）を、イメージの中（右。`.` は `WORKDIR`）にコピーします。

<!-- /first-use -->

- Rust の版（1.100.1）と、作るフォルダ（`/app`）が、いつも同じです。例1-3で見た「作る場所が中身に入り込む」問題が、毎回同じ形になります。
- `cargo build --release --locked` → `topcoat asset bundle --release` の順番も、例1-1と同じです。

整数のあふれについても、RustNote は気をつけて書いてあります。`src/domain.rs` の `NoteQuery` です（抜き出しています）。

```rust
            page: page.unwrap_or(1).max(1),
```

```rust
    pub fn offset(&self) -> u64 {
        u64::from(self.page - 1) * u64::from(PER_PAGE)
    }
```

- `page.unwrap_or(1).max(1)` で、ページ番号を必ず 1 以上にしています。だから `self.page - 1` が 0 より小さくなる（`u32` で引き算があふれる）ことはありません。`?page=0` が来ても、1 ページ目として扱います。
- 何件飛ばすか（`offset`）は、`u32` のままではなく `u64` に広げてから掛けています。`u32` の最大値どうしを掛けても、`u64` ならあふれません。なぜこう書くのかは、問2で確かめます。

### 練習問題

**問1:** release ビルドの `rustnote.exe` だけを、別のフォルダ（たとえば `dist`）にコピーして起動すると、どうなるでしょうか。予想してから確かめてください。そのあと、そのフォルダで RustNote を起動できるようにするには、何をコピーすればよいでしょうか。起動できたら、DB ファイルはどこにできたかも確かめてください。

**問2:** もし `NoteQuery::offset` を `u64` に広げずに、`u32` のまま `(self.page - 1) * PER_PAGE` と書いていたら、URL に `?page=214748366` を付けて開いたとき、debug と release でそれぞれどうなるでしょうか。小さなプログラムで確かめてください。

**問3:** 公開した実行ファイルについて、「どのコミット・どの Rust・どの `Cargo.lock` から作ったか」を後から確かめられるように、PowerShell で記録のファイル（`release-record.txt`）を作ってください。練習用のフォルダを Git で管理している（`git init` してコミットしてある）ものとします。

### 解答と解説

**問1の解答:**

予想: 起動しない。実行ファイルは「自分の隣の `assets\`」を読むのに、`dist` には `assets\` が無いからです。

```powershell
New-Item -ItemType Directory dist
Copy-Item target\release\rustnote.exe dist\
cd dist
.\rustnote.exe
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`.\rustnote.exe`**（PowerShell）: 今いるフォルダの `rustnote.exe` を動かす書き方。

<!-- /first-use -->

```text
Error: アセットの束（assets/）がありません。先に `topcoat asset bundle` を実行するか、`topcoat dev` で起動してください

Caused by:
    no asset bundle at ...\dist\assets
（終了コード: 1）
```

- 今いるフォルダではなく、**実行ファイルのある場所**（`dist\assets`）を探しました。`target\release\assets` があっても、使われません。
- `target\release\assets` を、フォルダごと `dist` にコピーすると起動できます。`Copy-Item -Recurse ..\target\release\assets .\assets` のあと、もう一度起動して `/health` を開くと、`{"status":"ok"}` が返りました。

```text
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
RustNote を起動しました: http://127.0.0.1:3000
（/health: {"status":"ok"}）
（dist の中: assets rustnote.db rustnote.exe ）
```

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 220" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0103" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="20" width="300" height="180" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="40" y="46" font-size="13" font-weight="700" fill="#0f172a" font-family="Consolas, monospace">dist\（ここで .\rustnote.exe を実行）</text>
<rect x="44" y="64" width="250" height="34" rx="6" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="169" y="86" font-size="12" font-weight="700" fill="#1e40af" text-anchor="middle">rustnote.exe</text>
<rect x="44" y="108" width="250" height="34" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="169" y="130" font-size="12" font-weight="700" fill="#047857" text-anchor="middle" font-family="Consolas, monospace">assets\（コピーした）</text>
<rect x="44" y="152" width="250" height="34" rx="6" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="169" y="174" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">rustnote.db（起動したらできた）</text>
<text x="370" y="96" font-size="12" font-weight="700" fill="#047857">アセット: 実行ファイルの隣を探す</text>
<text x="370" y="116" font-size="11" fill="#475569">（AssetBundle::load()。今いるフォルダは関係ない）</text>
<text x="370" y="160" font-size="12" font-weight="700" fill="#c2410c">DB: 今いるフォルダにできる</text>
<text x="370" y="180" font-size="11" fill="#475569">（DATABASE_URL の既定値 rustnote.db）</text>
<line x1="364" y1="104" x2="298" y2="125" stroke="#10b981" stroke-width="2" marker-end="url(#ar-12-0103)"/>
<line x1="364" y1="168" x2="298" y2="169" stroke="#f97316" stroke-width="2" marker-end="url(#ar-12-0103)"/>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-5: 探す場所の決まりの違い。アセットは実行ファイルの隣を、DB ファイルは今いるフォルダを使う</div>
</div>

- 起動したあとの `dist` には、`rustnote.exe`・`assets`・`rustnote.db` の3つがありました。DB ファイルは、今いるフォルダ（`dist`）にできます。アセットは「実行ファイルの隣」、DB は「今いるフォルダ」と、探す場所の決まりが違うことに注意してください。本番では、DB の場所を `DATABASE_URL` で決めておきます（RustNote の `Dockerfile` は `/data/rustnote.db`）。

**問2の解答:**

`examples/u01_q2.rs` です。RustNote と同じ `u64` の計算と、`checked_mul`、`u32` のままのふつうの `*` を並べます。

```rust
//! 問2の解答: ページ番号から「何件飛ばすか」（offset）を計算するとき、
//! u32 のままだとあふれる。RustNote の NoteQuery::offset と比べる。
//!   cargo run -q --example u01_q2
//!   cargo run -q --release --example u01_q2

use std::hint::black_box;

const PER_PAGE: u32 = 20;

fn main() {
    // URL の ?page=214748366 から来たページ番号
    let page: u32 = black_box(214_748_366);

    // RustNote と同じ: u64 に広げてから掛ける（u32 の最大値どうしを掛けてもあふれない）
    let wide = u64::from(page - 1) * u64::from(PER_PAGE);
    println!("u64 に広げて計算: {wide}");

    // checked_mul は、あふれたら None を返す
    println!(
        "u32 のまま checked_mul: {:?}",
        (page - 1).checked_mul(PER_PAGE)
    );

    // u32 のまま、ふつうの * で掛ける
    let narrow = (page - 1) * PER_PAGE;
    println!("u32 のまま *: {narrow}");
}
```

```powershell
cargo run -q --example u01_q2
cargo run -q --release --example u01_q2
```

```text
u64 に広げて計算: 4294967300
u32 のまま checked_mul: None

thread 'main' (25752) panicked at examples\u01_q2.rs:25:18:
attempt to multiply with overflow
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

```text
u64 に広げて計算: 4294967300
u32 のまま checked_mul: None
u32 のまま *: 4
```

- 正しい答えは 4,294,967,300 件飛ばすこと（`u64` の結果）です。これは `u32` の最大値（4,294,967,295）を少しだけ超えます。
- debug では、掛け算があふれて panic しました。RustNote のページの処理の中なら、500 の返事になります（第9巻 UNIT 04 の寄り道）。
- release では、`4` になりました。4,294,967,300 から 4,294,967,296 を引いた余りです。つまり、**とても大きなページ番号を付けただけで、5 件目からのノートが表示されてしまう**のです。エラーにもならないので、気づくのはとても難しくなります。
- `checked_mul` は、あふれるときに `None` を返すので、「あふれた」ことをプログラムで扱えます。RustNote のように、はじめから大きな型で計算するのも、確実な方法です。

**問3の解答:**

```powershell
$exe = "target\release\rustnote.exe"
@(
    "commit:     $(git rev-parse --short HEAD)"
    "rustc:      $(rustc --version)"
    "Cargo.lock: $((Get-FileHash Cargo.lock).Hash)"
    "rustnote:   $((Get-FileHash $exe).Hash)"
    "built at:   $((Get-Item $exe).LastWriteTimeUtc.ToString('u'))"
) | Set-Content -Encoding utf8 release-record.txt
Get-Content release-record.txt
```

```text
commit:     96b513a
rustc:      rustc 1.100.1 (20ddd0171 2026-11-25)
Cargo.lock: 28AE65F8001C747A203F6B1DDE7EBAD2573B18C8E55FE58A37E4E81487FCC122
rustnote:   2467CC60D548ABFA02411FBCA8DB8CF6E82E5E25E9E4F39A6895F19DE8A4F467
built at:   2026-12-24 21:50:36Z
```

- `git rev-parse --short HEAD` は、今のコミットの短い名前です。`rustc --version` は、このフォルダで使われる Rust の版（`rust-toolchain.toml` の 1.100.1）です。`Get-FileHash` は、ファイルの SHA-256 の指紋を計算します。
- `built at` は、実行ファイルを最後に書き換えた時刻（UTC）です。この例では、例1-3で調べた2回目のビルドの「リンクした時刻」（1798149036 秒）と同じ、2026-12-24 21:50:36（UTC）になりました。
- この記録があれば、本番で問題が起きたとき、「このコミットを、この Rust と、この `Cargo.lock` で作った物」とたどれます。`/Brepro` などで再現できるように作ってあれば、同じコミットからもう一度作って、`rustnote` の指紋が一致するかで確かめることもできます。
- 記録のファイルは、Git に入れるより、実行ファイルと一緒に保管するほうが向いています（コミットの名前を、そのコミットの中に書くことはできないからです）。

### まとめ

- 公開するのは release ビルド。この PC では、debug より大きさが約半分、パスワードのハッシュ化が約 20 倍速かった。ただし release は整数のあふれを確かめないので、大きい型や `checked_*` で計算するか、`overflow-checks = true` を設定する。
- 本番用の実行ファイルは、`cargo build --release --locked` → `topcoat asset bundle --release` の順で作り、実行ファイルと `assets\` を必ず一緒に置く。実行ファイルは「自分の隣の `assets\`」を、DB は「今いるフォルダ」（または `DATABASE_URL`）を使う。
- 作る時刻と場所は、実行ファイルの中身に入り込む。同じソースから同じ物を作れるよう、作る場所と道具を固定し（Docker）、コミット・Rust の版・`Cargo.lock`・実行ファイルの指紋を記録しておく。

## UNIT 02: multi-stage の Dockerfile

### この単元のゴール

- RustNote の `Dockerfile` の2つの段（作る段と動かす段）が、それぞれ何を入れ、何を入れないかを、本物のビルドと `docker history` で説明できる
- 1段だけの Dockerfile と比べて、イメージの大きさ・入っている物・動かす利用者が、どう違うかを言える
- Docker のキャッシュが段ごとに効くことと、ソースを1行変えたときに何がやり直しになるかを、ビルドの記録で読める。キャッシュのマウントで、やり直しを短くできる
- 実行用の段の決まり（同じ Debian にそろえる・`COPY --from` の場所・`/data` の持ち主）を守らないと何が起きるかを、エラーで確かめられる

### たとえ話でつかむ

<img src="images/R12-02_analogy.webp" alt="たとえ話の絵（multi-stage の Dockerfile）: パン屋さんの、工房とお店の棚を考えます。" style="width: 100%;">

パン屋さんの、**工房**と**お店の棚**を考えます。

- 工房（builder の段）には、オーブン・こね台・粉の袋が、全部そろっています。パンを焼くには、どれも要ります。
- お店の棚（実行用の段）に並べるのは、**焼き上がったパンと、値札だけ**です。オーブンや粉の袋まで棚に置いたら、場所を取るうえに、お客さんが勝手に触ってしまうかもしれません。
- 店員さん（利用者 `app`）は、棚の商品（`/app`）を作り替えることはできず、**在庫の置き場**（`/data`）だけを使います。
- 工房とお店の**電気の方式**（Linux の種類と glibc）は、そろえておきます。少し古い方式のお店でも動くことはありますが、約束はありません。方式がまるで違うお店では、まったく動きません（エラー1）。
- 粉の袋の中身（依存クレート）が変わらないなら、**仕込みの途中までを取っておく**と、毎回はじめからこねなくて済みます（キャッシュ）。

| パン屋さん | RustNote の `Dockerfile` |
|---|---|
| 工房 | `FROM rust:1.100.1-trixie AS builder`（Rust と topcoat CLI が入った大きな段） |
| 焼き上がったパンと値札 | 実行ファイル `rustnote` と、CSS の束 `assets/` |
| お店の棚 | `FROM debian:trixie-slim`（小さな Debian の段） |
| 工房から棚へ運ぶ | `COPY --from=builder …`（要る物だけを運ぶ） |
| 店員さん | 利用者 `app`（uid 10001。root ではない） |
| 在庫の置き場 | `/data`（DB のファイルを置く、`app` が書ける唯一の場所） |
| 電気の方式をそろえる | builder と実行用を、同じ Debian 13（trixie）にする |

> **用語:** multi-stage ビルド（マルチステージ・ビルド：1つの Dockerfile に `FROM` を2つ以上書き、前の段で作った物の中から、要る物だけを次の段へ `COPY --from` で運ぶ作り方）

<!-- -->

> **用語:** レイヤー（Docker のイメージを作る1つ1つの段の結果。`RUN`・`COPY` ごとに1つでき、同じ手順・同じ材料なら、前のビルドの結果（キャッシュ）を使い回す）

<!-- -->

> **用語:** glibc（ジー・リブ・シー：Linux の C の基本のライブラリ。Rust の実行ファイルも、ふつうはこれを使う。新しい glibc で作った実行ファイルは、古い glibc の上では動かないことがある）

### 図で理解する

教材の `Dockerfile` の2つの段と、それぞれに入る物です（例2-1・例2-2の結果）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0201" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="20" width="300" height="200" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="170" y="44" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">① builder（rust:1.100.1-trixie・2.24GB）</text>
<text x="36" y="72" font-size="11" fill="#0f172a">cargo・rustc（Rust の道具）</text>
<text x="36" y="94" font-size="11" fill="#0f172a">topcoat CLI 0.12.1</text>
<text x="36" y="116" font-size="11" fill="#0f172a">ソース（/app/src など）</text>
<text x="36" y="138" font-size="11" fill="#0f172a">target/（途中の成果物）</text>
<text x="36" y="166" font-size="11" fill="#047857">target/release/rustnote</text>
<text x="36" y="188" font-size="11" fill="#047857">target/release/assets/</text>
<rect x="420" y="20" width="280" height="200" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="560" y="44" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">② 実行用（debian:trixie-slim）</text>
<text x="436" y="72" font-size="11" fill="#0f172a">Debian の土台: 110MB</text>
<text x="436" y="94" font-size="11" fill="#0f172a">ca-certificates: 4.67MB</text>
<text x="436" y="116" font-size="11" fill="#0f172a">利用者 app・/data: 73.7kB</text>
<text x="436" y="138" font-size="11" fill="#047857">/app/rustnote: 17.3MB</text>
<text x="436" y="160" font-size="11" fill="#047857">/app/assets/: 24.6kB</text>
<text x="436" y="196" font-size="12" font-weight="700" fill="#047857">できたイメージ: 170MB</text>
<line x1="320" y1="176" x2="416" y2="150" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0201)"/>
<text x="368" y="146" font-size="10" fill="#475569" text-anchor="middle">COPY --from</text>
<rect x="20" y="240" width="680" height="48" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="1.5"/>
<text x="34" y="260" font-size="12" fill="#b91c1c">比べるための1段だけの Dockerfile: イメージは 4.02GB、root で動き、cargo・rustc・ソース・target/ が</text>
<text x="34" y="278" font-size="12" fill="#b91c1c">全部入ったまま（例2-2）</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-6: 2つの段。大きな builder の段で作り、実行用の段には、実行ファイルと assets/ の2つだけを運ぶ。数は docker history と docker image ls の結果</div>
</div>

ソースを1行変えたとき、どの段がやり直しになるかです（例2-3の結果）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 240" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0202" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="20" width="140" height="44" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="90" y="38" font-size="11" fill="#047857" text-anchor="middle">FROM・WORKDIR</text>
<text x="90" y="56" font-size="11" font-weight="700" fill="#047857" text-anchor="middle">CACHED</text>
<rect x="180" y="20" width="160" height="44" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="260" y="38" font-size="11" fill="#047857" text-anchor="middle">cargo install topcoat-cli</text>
<text x="260" y="56" font-size="11" font-weight="700" fill="#047857" text-anchor="middle">CACHED</text>
<rect x="360" y="20" width="110" height="44" rx="6" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="415" y="38" font-size="11" fill="#c2410c" text-anchor="middle">COPY . .</text>
<text x="415" y="56" font-size="11" font-weight="700" fill="#c2410c" text-anchor="middle">変わった</text>
<rect x="490" y="20" width="210" height="44" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="2"/>
<text x="595" y="38" font-size="11" fill="#b91c1c" text-anchor="middle">cargo build --release --locked</text>
<text x="595" y="56" font-size="11" font-weight="700" fill="#b91c1c" text-anchor="middle">全部やり直し 88 秒</text>
<line x1="160" y1="42" x2="176" y2="42" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0202)"/>
<line x1="340" y1="42" x2="356" y2="42" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0202)"/>
<line x1="470" y1="42" x2="486" y2="42" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0202)"/>
<text x="20" y="96" font-size="12" fill="#0f172a">COPY より前の段は、材料が同じなので使い回す。COPY で材料が変わると、そのあとの段は全部やり直し。</text>
<text x="20" y="118" font-size="12" fill="#0f172a">cargo build は、まっさらな target/ から始まるので、依存クレートも含めた 288 個を、もう一度コンパイルする。</text>
<rect x="20" y="140" width="680" height="84" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
<text x="34" y="164" font-size="12" font-weight="700" fill="#1d4ed8">キャッシュのマウント（問2）</text>
<text x="34" y="186" font-size="12" fill="#1d4ed8">RUN --mount=type=cache,…,target=/app/target で、target/ をビルドをまたいで取っておく。</text>
<text x="34" y="208" font-size="12" fill="#1d4ed8">ソースを1行変えたときの cargo build: 18.8 秒（依存クレートはコンパイルし直さない）</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-7: Docker のキャッシュは段ごと。材料（COPY）が変わった段から下は全部やり直しになる。target/ をキャッシュのマウントで残すと、Rust のビルドは変わった所だけで済む</div>
</div>

### まず動かす最小コード

#### 例2-1: 教材の Dockerfile でイメージを作る

> **▼ このファイルがやること（先に日本語で）:** builder の段で、Rust 1.100.1 の入った Debian 13 のイメージに topcoat CLI を入れ、ソースをコピーして release ビルドとアセットの束を作ります。実行用の段では、小さな Debian に証明書と利用者 `app` と `/data` を用意し、builder の段から実行ファイルと `assets/` だけをコピーして、`0.0.0.0:8080` で動かします。

```dockerfile
# RustNote のコンテナイメージ（Fly.io で動かす）
#
# 2 段階（multi-stage）ビルド:
#   1. builder … Rust と topcoat CLI でアプリをビルドし、CSS の束（assets/）を作る
#   2. 実行用   … 小さな Debian に、実行ファイルと assets/ だけをコピーする
#
# ビルド: docker build -t rustnote .
# 実行:   docker run --rm -p 8080:8080 rustnote

# ---- 1. builder ----
# builder と実行用は、同じ Debian 13（trixie）にそろえる（実行ファイルが使う glibc の版を合わせるため）
FROM rust:1.100.1-trixie AS builder
WORKDIR /app

# アセットの束を作る topcoat CLI（アプリの Topcoat と同じ 0.12.1）
RUN cargo install topcoat-cli --version 0.12.1 --locked

# ソースをコピーしてビルドする（Cargo.lock の版をそのまま使う）
COPY . .
RUN cargo build --release --locked

# 実行ファイルの隣（target/release/assets/）に CSS の束を作る
RUN topcoat asset bundle --release

# ---- 2. 実行用 ----
FROM debian:trixie-slim

# Turso へ HTTPS でつなぐための証明書
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# root ではない利用者で動かす。/data はローカルの DB ファイル置き場
RUN useradd --create-home --uid 10001 app \
    && mkdir -p /data \
    && chown app:app /data

WORKDIR /app
# AssetBundle::load() は「実行ファイルの隣の assets/」を読むので、同じ並びでコピーする
COPY --from=builder /app/target/release/rustnote /app/rustnote
COPY --from=builder /app/target/release/assets /app/assets

USER app

# 0.0.0.0:8080 で待ち受ける（fly.toml の internal_port と合わせる）
ENV HOST=0.0.0.0 \
    PORT=8080 \
    DATABASE_URL=/data/rustnote.db
EXPOSE 8080

CMD ["/app/rustnote"]
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`\`**（Docker）: Dockerfile の行の最後の `\` は、「次の行へ続く」という印です。長い `RUN` を、見やすく分けて書けます。
> - **`COPY --from=`**（Docker）: `COPY --from=builder /app/target/release/rustnote /app/rustnote` は、前の段（`builder`）で作った物を、この段にコピーします。
> - **`USER`**（Docker）: `USER app` は、これより後の命令と、コンテナでアプリを動かす時の利用者を `app` にします。管理者（root）で動かさないことで、もし乗っ取られても、できることを小さくします。
> - **`ENV`**（Docker）: `ENV HOST=0.0.0.0` は、イメージに環境変数を書き込みます。イメージを見ればだれでも読めるので、秘密の値は書きません。
> - **`EXPOSE`**（Docker）: `EXPOSE 8080` は、「このコンテナは 8080 番で待ち受けます」という説明の印です。これだけではポートは開かず、`docker run -p` で開きます。
> - **`CMD`**（Docker）: `CMD ["/app/rustnote"]` は、コンテナを動かした時に、最初に動かすプログラムです。
> - **`["…"]`**（Docker）: `CMD ["/app/rustnote"]` のように `[ ]` と `"…"` で書く形（exec 形式）は、シェルを通さずに、プログラムを直接動かします。止める合図（Ctrl+C など）が、アプリに正しく届きます。
> - **`apt-get`**（WSL・bash）: Debian・Ubuntu の部品（パッケージ）を入れる・新しくする道具です。`apt-get update` で部品の一覧を新しくし、`apt-get install -y 名前` で入れます。
> - **`apt-get -y`**（WSL・bash）: `-y`（yes）は、「入れますか？」の質問に全部「はい」と答えて進める指定です。Dockerfile のように、人が答えられない所で使います。
> - **`apt-get --no-install-recommends`**（WSL・bash）: `--no-install-recommends` は、「おすすめ」の部品は入れず、どうしても要る物だけを入れる指定です。コンテナを小さくできます。
> - **`useradd`**（WSL・bash）: Linux に、新しい利用者（ユーザー）を作るコマンドです。コンテナの中で、管理者（root）ではない利用者でアプリを動かすために使います。
> - **`useradd --create-home`**（WSL・bash）: `--create-home` は、利用者を作る時に、その人のホームフォルダ（`/home/名前`）も作る指定です。
> - **`useradd --uid`**（WSL・bash）: `--uid 10001` は、利用者の番号（UID）を決める指定です。番号を決めておくと、フォルダの持ち主の設定がそろいます。
> - **`chown`**（WSL・bash）: ファイルやフォルダの持ち主を変えるコマンドです。`chown app:app /data` は、`/data` の持ち主を、利用者 `app`・グループ `app` にします。

<!-- /first-use -->

教材のフォルダの中身（`.dockerignore` も含む）をコピーしたフォルダで、ビルドしました。

```powershell
docker build --progress=plain -t rustnote:u02 .
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`docker build --progress`**（Docker）: `--progress=plain` は、組み立ての途中の表示を、まとめずに全部、1 行ずつそのまま出す指定です。どの段で何が起きたかを調べる時に使います。

<!-- /first-use -->

```text
Docker 29.3.1（linux/arm64）
```

（`--progress=plain` の表示は 1,159 行あるので、手順の見出しと、終わった（`DONE`）行だけを載せています。手順の中で動いたコマンドの表示は省いています）

```text
#1 [internal] load build definition from Dockerfile
#1 DONE 0.2s
#2 [internal] load metadata for docker.io/library/rust:1.100.1-trixie
#3 [internal] load metadata for docker.io/library/debian:trixie-slim
#3 DONE 0.4s
#2 DONE 0.4s
#4 [internal] load .dockerignore
#4 transferring context: 150B 0.0s done
#4 DONE 0.1s
#5 [internal] load build context
#6 [stage-1 1/6] FROM docker.io/library/debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
#7 [builder 1/6] FROM docker.io/library/rust:1.100.1-trixie@sha256:d8efef4176c256ac3b3a94cb964ce570e37906df5a818b4e8a0993a886b5932f
#6 DONE 0.4s
#8 [stage-1 2/6] RUN apt-get update     && apt-get install -y --no-install-recommends ca-certificates     && rm -rf /var/lib/apt/lists/*
#5 transferring context: 264.58kB 0.2s done
#5 DONE 0.7s
#7 DONE 1.1s
#9 [builder 2/6] WORKDIR /app
#9 DONE 0.2s
#10 [builder 3/6] RUN cargo install topcoat-cli --version 0.12.1 --locked
#8 DONE 14.9s
#11 [stage-1 3/6] RUN useradd --create-home --uid 10001 app     && mkdir -p /data     && chown app:app /data
#11 DONE 1.2s
#12 [stage-1 4/6] WORKDIR /app
#12 DONE 0.4s
#10 DONE 50.1s
#13 [builder 4/6] COPY . .
#13 DONE 0.5s
#14 [builder 5/6] RUN cargo build --release --locked
#14 DONE 87.3s
#15 [builder 6/6] RUN topcoat asset bundle --release
#15 DONE 1.4s
#16 [stage-1 5/6] COPY --from=builder /app/target/release/rustnote /app/rustnote
#16 DONE 0.4s
#17 [stage-1 6/6] COPY --from=builder /app/target/release/assets /app/assets
#17 DONE 0.2s
#18 DONE 3.3s
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: 2つの段は、並んで進む

- 記録の `[builder 3/6]` は builder の段の3つ目の手順、`[stage-1 2/6]` は実行用の段（名前を付けていないので `stage-1`）の2つ目の手順です。2つの段は、互いに待たなくてよい所は、同時に進みます。実行用の段の `COPY --from=builder` だけは、builder の段が終わるのを待ちます。
- この PC で、Topcoat 0.12.1・Rust 1.100.1 のイメージを作るのは初めてだったので、どの手順も、はじめから動きました（`DONE`）。2回目からは、手順も材料も前と同じ所に `CACHED`（前の結果をそのまま使った）と出ます（例2-3）。
- 時間がかかったのは、`cargo install topcoat-cli`（50.1 秒）と `cargo build --release --locked`（87.3 秒）でした。実行用の段の準備（`apt-get` の 14.9 秒など）は、builder の段の `cargo install` と同時に進んで、先に終わっています。

##### 解説2: 実行用の段の中身を見る

`docker history` で、できたイメージのレイヤーと大きさを、上（新しい）から並べました。

```powershell
docker history rustnote:u02 --format "{{.Size}}`t{{.CreatedBy}}"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`docker history`**（Docker）: イメージが、どの手順で、どれだけの大きさを使って作られたかを表示するコマンド。
> - **`docker history --format`**（Docker）: `` --format "{{.Size}}`t{{.CreatedBy}}" `` は、イメージの層（Dockerfile の 1 行ずつ）の一覧を、大きさと作った命令だけにします。
> - **`` `t ``**（PowerShell）: `"…"` の中の `` `t `` はタブ（広めの空白のような区切りの文字）です。

<!-- /first-use -->

```text
0B	CMD ["/app/rustnote"]
0B	EXPOSE [8080/tcp]
0B	ENV HOST=0.0.0.0 PORT=8080 DATABASE_URL=/dat…
0B	USER app
24.6kB	COPY /app/target/release/assets /app/assets …
17.3MB	COPY /app/target/release/rustnote /app/rustn…
8.19kB	WORKDIR /app
73.7kB	RUN /bin/sh -c useradd --create-home --uid 1…
4.67MB	RUN /bin/sh -c apt-get update     && apt-get…
110MB	# debian.sh --arch 'arm64' out/ 'trixie' '@1…
```

```text
rustnote:u02 の大きさ: 170MB
rust:1.100.1-trixie の大きさ: 2.24GB
debian:trixie-slim の大きさ: 142MB
```

- いちばん大きいのは、Debian の土台（110MB）です。RustNote の実行ファイルは 17.3MB、CSS の束は 24.6kB、証明書は 4.67MB でした。builder の段の 2GB 以上は、どこにも入っていません。
- `docker image ls` の 170MB と、`docker history` の合計が少し違うのは、数え方（圧縮・メタデータ）の違いです。

イメージの中で、だれとして動き、どこに書けるかを確かめました。

```powershell
docker run --rm rustnote:u02 sh -c 'id; ls -la /app /data; touch /app/x; touch /data/x && echo "/data に書けた"'
```

```text
uid=10001(app) gid=10001(app) groups=10001(app)
/app:
total 16884
drwxr-xr-x 1 root root     4096 Dec 24 22:02 .
drwxr-xr-x 1 root root     4096 Dec 24 22:04 ..
drwxr-xr-x 2 root root     4096 Dec 24 22:02 assets
-rwxr-xr-x 1 root root 17275912 Dec 24 22:02 rustnote

/data:
total 8
drwxr-xr-x 2 app  app  4096 Dec 24 22:00 .
drwxr-xr-x 1 root root 4096 Dec 24 22:04 ..
touch: cannot touch '/app/x': Permission denied
/data に書けた
```

- 利用者は `app`（uid 10001）です。`/app` の中（実行ファイルと assets）は root の物なので、`app` は書き換えられません（`Permission denied`）。書けるのは、`chown app:app` した `/data` だけです。
- もし RustNote に、ファイルを書き換えられてしまうような弱点があっても、実行ファイルそのものは書き換えられません。権限を必要な分だけにしておく考え方です（最小権限）。

### もう一歩: 実務に近い形

#### 例2-2: 1段だけの Dockerfile と比べる

比べるために、作る道具ごとそのまま動かす、1段だけの Dockerfile を書き、`Dockerfile.single` という名前で RustNote のフォルダに保存して、`docker build -f Dockerfile.single -t rustnote:single .` でビルドしました（`-f` は、使う Dockerfile の名前を指定します）。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`docker build -f`**（Docker）: `docker build -f Dockerfile.single -t rustnote:single .` の `-f` は、使う Dockerfile のファイルの名前を指定します。付けないと、`Dockerfile` という名前のファイルを使います。

<!-- /first-use -->

```dockerfile
# 比べるための、1段だけの Dockerfile（作る道具ごと、そのまま動かす）
FROM rust:1.100.1-trixie
WORKDIR /app
RUN cargo install topcoat-cli --version 0.12.1 --locked
COPY . .
RUN cargo build --release --locked && topcoat asset bundle --release
ENV HOST=0.0.0.0 PORT=8080 DATABASE_URL=/app/rustnote.db
CMD ["/app/target/release/rustnote"]
```

できたイメージの大きさを見て、中で `id`・`which cargo rustc`・`ls /app` を動かしました。

```text
rustnote:single の大きさ: 4.02GB
uid=0(root) gid=0(root) groups=0(root)
/usr/local/cargo/bin/cargo
/usr/local/cargo/bin/rustc
Cargo.lock
Cargo.toml
Dockerfile
Dockerfile.single
README.md
assets
ci.yml
fly.toml
migrations
rust-toolchain.toml
rustfmt.toml
src
target
tests
```

- イメージは **4.02GB** で、2段のイメージ（170MB）の 20 倍以上でした。Rust の道具（2.24GB）に、`target/` の途中の成果物まで、全部入っているからです。Fly.io に送るたび、起動するたびに、この大きさを運ぶことになります。
- **root** で動き、`cargo` と `rustc` が入ったまま、`/app` にはソース・`tests`・`target`（と、`Dockerfile.single` 自身）が残っています。万一、中に入り込まれたら、その場でプログラムを作って動かせてしまいます。

#### 例2-3: ソースを1行変えて、ビルドし直す

`src/routes/health.rs` の最後に、コメントを1行足して、教材の Dockerfile でビルドし直しました（`builder` の段の所だけを載せています）。

```text
#8 [builder 2/6] WORKDIR /app
#8 CACHED
#9 [builder 3/6] RUN cargo install topcoat-cli --version 0.12.1 --locked
#9 CACHED
#10 [builder 4/6] COPY . .
#10 DONE 0.2s
#11 [builder 5/6] RUN cargo build --release --locked
#11 DONE 87.7s
#12 [builder 6/6] RUN topcoat asset bundle --release
#12 DONE 1.2s
```

- `COPY . .` より前（`WORKDIR`・`cargo install topcoat-cli`）は `CACHED` でした。`COPY . .` で材料が変わったので、そのあとの `cargo build` は、依存クレートを含めて全部やり直しになり、87.7 秒かかりました（`Compiling` の行が 288 行）。
- ただし、そのあとの実行用の段の `COPY --from=builder … /app/rustnote` は `CACHED` でした。足したのはコメントだけなので、できた実行ファイルが、前のビルドと**1バイトも違わなかった**からです（UNIT 01 で見た再現性。Docker の中では、作る場所と道具がいつも同じ）。
- `cargo build` は、レイヤーの中で、まっさらな `target/` から始まるからです。手元の PC の `cargo build` なら、変わった RustNote の部分だけをコンパイルし直すので、数秒で終わります。
- ビルドの記録には、`info: downloading 2 components` という行もありました。`rust-toolchain.toml` の `components = ["rustfmt", "clippy"]` のため、イメージに入っていない rustfmt と clippy を、ビルドのたびに取りに行っているのです。実行ファイルを作るだけなら要らない物です（改善点）。

### よくあるエラーと読み方

#### エラー1: 実行用の段を alpine にした（exec … no such file or directory）

小さなイメージとしてよく使われる alpine を、実行用の段に使ってみました（alpine には `useradd` が無いので、利用者を作る行も alpine の書き方に直しました）。

```diff
--- a/Dockerfile
+++ b/Dockerfile
@@ -23,15 +23,13 @@
 RUN topcoat asset bundle --release
 
 # ---- 2. 実行用 ----
-FROM debian:trixie-slim
+FROM alpine:3.22
 
 # Turso へ HTTPS でつなぐための証明書
-RUN apt-get update \
-    && apt-get install -y --no-install-recommends ca-certificates \
-    && rm -rf /var/lib/apt/lists/*
+RUN apk add --no-cache ca-certificates
 
 # root ではない利用者で動かす。/data はローカルの DB ファイル置き場
-RUN useradd --create-home --uid 10001 app \
+RUN adduser -D -u 10001 app \
     && mkdir -p /data \
     && chown app:app /data
```

```text
exec /app/rustnote: no such file or directory
（終了コード: 255）
```

- **何が起きたか:** ビルドは通りましたが、起動すると `exec /app/rustnote: no such file or directory`（そのファイルがありません）で止まりました。ところが、ファイルはあります。

```text
-rwxr-xr-x    1 root     root      17275912 Dec 24 22:10 /app/rustnote
ls: /lib/ld-linux-aarch64.so.1: No such file or directory
/lib/ld-musl-aarch64.so.1
```

- **読み方:** 実行ファイルは `/app/rustnote` にあります。無いのは、実行ファイルを読み込むための道具（glibc の `ld-linux-aarch64.so.1`）です。alpine は glibc ではなく musl という別の C のライブラリを使うので、glibc 向けに作った RustNote の実行ファイルは動きません。「ファイルが無い」という文は、実行ファイルそのものではなく、それを読み込む道具が無いという意味でした。
- **直し方:** 実行用の段は、builder の段と同じ Debian（`debian:trixie-slim`）にします。どうしても alpine にしたいなら、builder の段も musl 向け（この PC の Docker なら `aarch64-unknown-linux-musl` のターゲット）で作ります。

比べるために、実行用の段だけを1つ古い Debian 12（`debian:bookworm-slim`。glibc 2.36）にしたイメージも作りました。

```text
実行用の段: ldd (Debian GLIBC 2.36-9+deb12u14) 2.36
/health: {"status":"ok"}
--- ログ
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
RustNote を起動しました: http://0.0.0.0:8080
```

- こちらは、glibc 2.41 の trixie で作った実行ファイルが、glibc 2.36 の上でも、エラー無く動きました。RustNote が、新しい glibc にしか無い機能を使っていなかったからです。ただし、これはたまたまで、Rust や依存クレートの版が上がると、`GLIBC_2.38 not found` のようなエラーで止まることがあります。だから、builder と実行用は、同じ版にそろえておきます（`Dockerfile` の先頭のコメントのとおり）。

#### エラー2: `COPY --from` の場所を間違えた

実行用の段の `COPY --from=builder /app/target/release/rustnote` を、`/app/target/rustnote`（`release` が抜けた）にしてビルドしました。

```text
#16 ERROR: failed to calculate checksum of ref dh3liq5heezeb2pggtmsep689::sv17mxmx9iq27toa2dwyzxuf1: "/app/target/rustnote": not found
ERROR: failed to build: failed to solve: failed to compute cache key: failed to calculate checksum of ref dh3liq5heezeb2pggtmsep689::sv17mxmx9iq27toa2dwyzxuf1: "/app/target/rustnote": not found
```

- **何が起きたか:** ビルドの最後の段で、「`/app/target/rustnote` が見つかりません（not found）」と止まりました。builder の段の中に、その場所のファイルが無いからです。
- **読み方:** `failed to calculate checksum of ref …` は、Docker がコピーする物の指紋を計算しようとして、物が無かった、という意味です。止まるのはビルドのときなので、壊れたイメージが公開されることはありません。CI の `docker build` で、毎回確かめられます。
- **直し方:** builder の段で、物がどこにできるかを確かめます（release ビルドは `target/release/`）。

#### エラー3: `/data` を作らずに、root でない利用者で動かした

実行用の段の `RUN useradd … && mkdir -p /data && chown app:app /data` から、`/data` を作る部分を消してビルドし、起動しました。

```text
Error: DB（/data/rustnote.db）を開けませんでした

Caused by:
    Failed to connect to database: `Unable to open connection to local database /data/rustnote.db: 14`
（終了コード: 1）
```

- **何が起きたか:** ビルドは通りましたが、起動すると「DB（/data/rustnote.db）を開けませんでした」で止まりました。原因の `14` は、SQLite の「ファイルを開けません（SQLITE_CANTOPEN）」の番号です。
- **読み方:** `/data` が無いので、DB のファイルを作る場所がありません。root なら `/` の下に作れるかもしれませんが、利用者 `app` には書く権限がありません。最小権限にしたので、書ける場所を、こちらで用意する必要があるのです。
- **直し方:** `mkdir -p /data && chown app:app /data` で、`app` が書けるフォルダを用意します。Fly.io で volume を使うときも、同じ `/data` に付けます。本番の RustNote は Turso を使うので、`/data` は使いません（UNIT 05・09）。

### RustNote ではここで使う

- **CI:** `ci.yml` の `docker` のジョブは、テストが通ったあとに `docker build -t rustnote Rust/rustnote` をします。Dockerfile が壊れていないか（エラー2のような書き間違い）を、毎回確かめられます（第13巻 UNIT 10）。
- **Fly.io:** `fly deploy` は、`fly.toml` の `[build] dockerfile = "Dockerfile"` で、この Dockerfile からイメージを作って公開します（UNIT 04・08）。
- **改善点（この単元で見つかったこと）:**
  - ソースを1行変えるだけで、依存クレートまで全部コンパイルし直します（例2-3）。キャッシュのマウントで短くできます（問2）。
  - `rust-toolchain.toml` の `components` のため、ビルドのたびに rustfmt と clippy をダウンロードしています。

### 練習問題

**問1:** 教材の Dockerfile で、`RUN cargo install topcoat-cli …` を `COPY . .` より**前**に書いているのは、なぜでしょうか。例2-3の記録から考えてください。

**問2:** ソースを1行変えたときのビルドを短くするために、`cargo build` の `target/` を、ビルドをまたいで取っておく（キャッシュのマウント）ように、Dockerfile を直してください。直す前と後で、時間を比べます。

**問3:** 例2-1で、`/app` に書けず、`/data` には書けました。もし実行用の段で `USER app` を書き忘れると、どうなるでしょうか。

### 解答と解説

**問1の解答:**

- Docker は、段を上から順に見て、「手順も材料も前と同じ」ならキャッシュを使います。1つでも変わると、そこから下は全部やり直しです。
- `cargo install topcoat-cli` は、ソースと関係が無く、1 分近くかかる手順です（例2-1の、何も無い所からのビルドでは 50.1 秒）。`COPY . .` より前に置くと、ソースを変えても `CACHED` のままです（例2-3）。もし `COPY . .` のあとに置いていたら、ソースを1行変えるたびに、topcoat CLI のインストールからやり直しになります。
- 時間のかかる手順で、あまり変わらない物ほど、上に置きます。

**問2の解答:**

`cargo build` の `RUN` に、ダウンロードしたクレートの置き場（`/usr/local/cargo/registry`）と `target/` を、キャッシュのマウント（`--mount=type=cache`）として付けました。マウントした所はイメージに残らないので、できた実行ファイルと `assets/` は、同じ `RUN` の中で `/out` にコピーし、実行用の段は `/out` から運びます。`id=` は、ほかのプロジェクトのキャッシュと混ざらないための名前です。

```diff
--- a/Dockerfile
+++ b/Dockerfile
@@ -17,10 +17,15 @@
 
 # ソースをコピーしてビルドする（Cargo.lock の版をそのまま使う）
 COPY . .
-RUN cargo build --release --locked
-
-# 実行ファイルの隣（target/release/assets/）に CSS の束を作る
-RUN topcoat asset bundle --release
+# ダウンロードしたクレートと target/ を、ビルドをまたいで取っておく（キャッシュのマウント）。
+# マウントした所はイメージに残らないので、できた物は /out にコピーしておく
+RUN --mount=type=cache,id=rustnote-registry,target=/usr/local/cargo/registry \
+    --mount=type=cache,id=rustnote-target,target=/app/target \
+    cargo build --release --locked \
+    && topcoat asset bundle --release \
+    && mkdir -p /out \
+    && cp target/release/rustnote /out/rustnote \
+    && cp -r target/release/assets /out/assets
 
 # ---- 2. 実行用 ----
 FROM debian:trixie-slim
@@ -37,8 +42,8 @@
 
 WORKDIR /app
 # AssetBundle::load() は「実行ファイルの隣の assets/」を読むので、同じ並びでコピーする
-COPY --from=builder /app/target/release/rustnote /app/rustnote
-COPY --from=builder /app/target/release/assets /app/assets
+COPY --from=builder /out/rustnote /app/rustnote
+COPY --from=builder /out/assets /app/assets
 
 USER app
```

```text
#14 [builder 5/5] RUN --mount=type=cache,id=rustnote-registry,target=/usr/local/cargo/registry     --mount=type=cache,id=rustnote-target,target=/app/target     cargo build --release --locked     && topcoat asset bundle --release     && mkdir -p /out     && cp target/release/rustnote /out/rustnote     && cp -r target/release/assets /out/assets
#14 DONE 92.2s
```

ソースを1行変えて、もう一度ビルドしました。

```text
#11 [builder 5/5] RUN --mount=type=cache,id=rustnote-registry,target=/usr/local/cargo/registry     --mount=type=cache,id=rustnote-target,target=/app/target     cargo build --release --locked     && topcoat asset bundle --release     && mkdir -p /out     && cp target/release/rustnote /out/rustnote     && cp -r target/release/assets /out/assets
#11 DONE 18.8s
```

```text
rustnote:cache2 の大きさ: 170MB
/health: {"status":"ok"}
```

- 1回目（キャッシュが空）は、`cargo build` の段が 92.2 秒（依存クレートを含めて全部）でした。ソースを1行変えた2回目は **18.8 秒**で、コンパイルしたのは RustNote の1つだけ（`Compiling` の行が1行）でした。2回目は、ビルド全体でも 23 秒で終わりました（1回目は、試しの前に Docker のビルドのキャッシュを空にしたので、topcoat CLI のインストールからやり直して 152 秒でした）。
- できたイメージは 170MB で、`/health` も 200 でした。キャッシュのマウントは、イメージの中身を変えずに、作る時間だけを短くします。
- ただし、キャッシュのマウントは、ビルドする PC（や CI の機械）の中に残る物です。毎回まっさらな機械でビルドする CI では、効きません。その場合は、依存クレートだけを先にビルドする段を分ける（`cargo-chef` などの道具を使う）方法があります。

**問3の解答:**

- 例2-2の1段だけのイメージと同じく、root で動きます。`/app` の実行ファイルも、`/etc` の中も、RustNote のプロセスから書き換えられる状態になります。
- `USER app` は、RustNote の動きには何の影響も無い1行ですが、「万一のときに、被害を小さくする」ための大事な1行です。例2-1の `id` の結果（`uid=10001(app)`）で、毎回確かめられます。

### まとめ

- RustNote の `Dockerfile` は、builder の段（`rust:1.100.1-trixie`・2.24GB）で release ビルドとアセットの束を作り、実行用の段（`debian:trixie-slim`）に、実行ファイル（17.3MB）と `assets/`（24.6kB）だけを運ぶ。できたイメージは 170MB で、利用者 `app` が動かし、書けるのは `/data` だけ。1段だけだと 4.02GB・root・道具入り。
- Docker のキャッシュは段ごと。`COPY . .` で材料が変わると、そのあとの `cargo build` は依存クレートから全部やり直し（88 秒）。時間がかかって変わらない手順は上に置き、`target/` はキャッシュのマウントで残せる。
- builder と実行用の Linux はそろえる。alpine（musl）では `exec … no such file or directory` で動かない。1つ古い Debian では今は動いたが、約束は無い。`COPY --from` の場所の書き間違いはビルドで止まり、`/data` を作り忘れると起動で止まる（SQLite の 14）。

## UNIT 03: アセットの束を本番用に作る

### この単元のゴール

- `topcoat asset bundle --release` が、何を読み、何を作るか（中の `cargo build`・目録 `manifest.toml`・指紋付きの CSS）を、実際にできたファイルで説明できる
- 束がどう配られるか（URL・1年間のキャッシュ・gzip と br の圧縮）を、本物の応答で確かめられる
- CSS を変えたのに束を作り直し忘れると、エラーも無く古い CSS のままになることを確かめ、公開の手順に「束を作る」を必ず入れる理由を言える
- topcoat CLI と、RustNote の `topcoat` クレートの版がずれたときの知らせを読める

### たとえ話でつかむ

<img src="images/R12-03_analogy.webp" alt="たとえ話の絵（アセットの束を本番用に作る）: お店の値札とチラシを考えます。" style="width: 100%;">

お店の**値札とチラシ**を考えます。

- 値札（CSS）は、**本部の印刷所**（`topcoat asset bundle`）で刷ります。印刷所は、まずお店の商品の一覧（実行ファイルの中の `asset!` の印）を見て、要る値札を全部刷ります。
- 刷った値札には、**中身から作った番号**（指紋）を入れます。値段を1円でも変えると、番号が変わります。お客さん（ブラウザ）は、「同じ番号の値札は、1年間、取り寄せ直さない」と決めています。
- 値札の束には、**目録**（`manifest.toml`）を付けます。「この商品の値札は、この番号のものです」という対応の表です。
- 遠くのお客さんには、値札を**たたんで（圧縮して）**送ります。広げると元どおりです。
- 値段を変えたのに、**値札を刷り直し忘れる**と、お店には古い値段の値札が並んだままです。だれも「刷り忘れです」とは言ってくれません。

| お店の値札 | RustNote のアセットの束 |
|---|---|
| 本部の印刷所 | `topcoat asset bundle --release` |
| お店の商品の一覧 | 実行ファイルの中の `asset!("assets/style.css")` の印 |
| 中身から作った番号 | `style-ce2f1f09a578ef1e.css` の `ce2f1f09a578ef1e` |
| 目録 | `assets/manifest.toml` |
| 1年間、取り寄せ直さない | `cache-control: public, max-age=31536000, immutable` |
| たたんで送る | `content-encoding: gzip`・`br` |
| 刷り直し忘れ | CSS を変えて、束を作り直さない（例3-3） |

> **用語:** アセットの束（バンドル：実行ファイルが使う CSS などのファイルを、指紋付きの名前にして、目録と一緒に1つのフォルダにまとめたもの。RustNote では、実行ファイルの隣の `assets/`）

<!-- -->

> **用語:** 圧縮（あっしゅく：送る中身を、同じ情報のまま小さくすること。gzip と br（Brotli）は、HTTP でよく使う圧縮の方式。ブラウザは `Accept-Encoding` で、読める方式を伝える）

### 図で理解する

束ができてから、ブラウザに届くまでです（例3-1・例3-2の結果）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 290" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0301" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="20" width="200" height="110" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="120" y="44" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="middle">topcoat asset bundle --release</text>
<text x="34" y="70" font-size="11" fill="#0f172a">① 中で cargo build --release</text>
<text x="34" y="92" font-size="11" fill="#0f172a">② 実行ファイルの asset! の印を読む</text>
<text x="34" y="114" font-size="11" fill="#0f172a">③ CSS の中身から指紋を作る</text>
<rect x="260" y="20" width="210" height="110" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="365" y="44" font-size="12" font-weight="700" fill="#047857" text-anchor="middle" font-family="Consolas, monospace">target\release\assets\</text>
<text x="274" y="70" font-size="11" fill="#0f172a">manifest.toml（185 バイト）</text>
<text x="274" y="92" font-size="11" fill="#0f172a">style-ce2f1f09a578ef1e.css</text>
<text x="274" y="112" font-size="11" fill="#0f172a">（4,949 バイト）</text>
<rect x="510" y="20" width="190" height="110" rx="8" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="605" y="44" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">rustnote.exe が配る</text>
<text x="522" y="70" font-size="11" fill="#0f172a">/_topcoat/assets/style-…css</text>
<text x="522" y="92" font-size="11" fill="#0f172a">1年間 immutable</text>
<text x="522" y="114" font-size="11" fill="#0f172a">gzip・br で圧縮</text>
<line x1="220" y1="75" x2="256" y2="75" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0301)"/>
<line x1="470" y1="75" x2="506" y2="75" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0301)"/>
<text x="20" y="166" font-size="12" font-weight="700" fill="#0f172a">ブラウザが受け取るバイト数（例3-2）</text>
<rect x="20" y="180" width="466" height="22" rx="4" fill="#fed7aa"/>
<text x="496" y="196" font-size="12" fill="#0f172a">圧縮なし 4,949</text>
<rect x="20" y="210" width="137" height="22" rx="4" fill="#a7f3d0"/>
<text x="174" y="226" font-size="12" fill="#0f172a">gzip 1,454</text>
<rect x="20" y="240" width="135" height="22" rx="4" fill="#a7f3d0"/>
<text x="174" y="256" font-size="12" fill="#0f172a">br 1,439（約 29%）</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-8: アセットの束の作られ方と配られ方。束は実行ファイルの隣に置き、配るときはブラウザが読める方式で圧縮する</div>
</div>

### まず動かす最小コード

#### 例3-1: 何も無い状態から、束だけを作る

UNIT 01 では、先に `cargo build --release --locked` をしてから束を作りました。束を作るコマンドだけを動かすと、どうなるでしょうか。何も無い `target` で試しました（`CARGO_TARGET_DIR` で、新しいフォルダを指定）。

```powershell
$env:CARGO_TARGET_DIR = "target-u03"
topcoat asset bundle --release
```

```text
bundled assets into ...\rustnote\target-u03\release\assets
```

```text
--- target-u03/release の中（実行ファイルと assets）
drwxr-xr-x 0 assets
-rwxr-xr-x 11794944 rustnote.exe
--- assets の中
184 manifest.toml
4949 style-ce2f1f09a578ef1e.css
--- manifest.toml
version = 1

[[assets]]
id = 164192118553196511
file = "style-ce2f1f09a578ef1e.css"
hash = "ce2f1f09a578ef1e838ba7c3b0254ebc47c5d5d91d4146bd51a5c60aa86d21c6"
content_type = "text/css"
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: topcoat CLI は、中で cargo build をする

- 何も無い所から、束だけのコマンドで、実行ファイル（`rustnote.exe`）までできました。topcoat CLI は、中で `cargo build --release` を動かして実行ファイルを用意し、その中の `asset!` の印を読んで、束を作るからです（topcoat-cli 0.11.0 のソースで、`cargo build --message-format=json…` を呼んでいることを確かめました）。
- ただし、topcoat CLI の `cargo build` には `--locked` が付きません。だから、教材の手順と `Dockerfile` では、先に `cargo build --release --locked` で、`Cargo.lock` のとおりの版で作っておきます。そうすれば、topcoat CLI の `cargo build` は、もうできている実行ファイルをそのまま使います（UNIT 01）。

##### 解説2: 目録と、指紋付きの名前

- `manifest.toml` は、目録です。`id` は `asset!` ごとの番号、`file` は束の中のファイルの名前、`hash` は中身の SHA-256 の指紋、`content_type` は配るときの種類です。
- ファイルの名前の `ce2f1f09a578ef1e` は、`hash` の先頭 16 文字です。CSS を1文字でも変えると、`hash` が変わり、名前も変わります（例3-3）。
- `id` は、実行ファイルの中の `asset!` の印と、束の中の CSS を結び付ける番号です。Topcoat 0.12.1 では、Windows で作っても、コンテナの中（Linux）で作っても、同じ `id` でした（例3-2のあとのコンテナの束）。前の版（Topcoat 0.11.0）では、`asset!` を書いたファイルの名前（Windows は `src\views.rs`、Linux は `src/views.rs`）も使って計算していたので、`id` が違っていました。どちらにしても、実行ファイルと束は、**同じビルドで作った組**で置きます（組が合わないと、エラー1のように配れません）。

### もう一歩: 実務に近い形

#### 例3-2: 束がどう配られるかを見る

例3-1の実行ファイルを起動し、HTML の `<link>` の URL の CSS を、`Accept-Encoding`（読める圧縮の方式）を変えて3回取りました。

```text
HTML の <link>: /_topcoat/assets/style-ce2f1f09a578ef1e.css
--- Accept-Encoding なし
HTTP/1.1 200 OK
content-type: text/css
cache-control: public, max-age=31536000, immutable
vary: accept-encoding
content-length: 4949
受け取ったバイト数: 4949
--- Accept-Encoding: gzip
HTTP/1.1 200 OK
content-type: text/css
cache-control: public, max-age=31536000, immutable
vary: accept-encoding
content-encoding: gzip
受け取ったバイト数: 1454
--- Accept-Encoding: br
HTTP/1.1 200 OK
content-type: text/css
cache-control: public, max-age=31536000, immutable
vary: accept-encoding
content-encoding: br
受け取ったバイト数: 1439
```

- `cache-control: public, max-age=31536000, immutable` は、「だれが持ってもよい・1年間・中身は変わらない」です。名前に指紋が入っているので、中身が変われば URL が変わり、長くキャッシュさせても困りません（第13巻 UNIT 09）。
- `Accept-Encoding: gzip` や `br` を付けると、RustNote（Topcoat）は、圧縮して送りました。4,949 バイトが、約 1,450 バイト（約 29%）になりました。今のブラウザは、どれも `Accept-Encoding` を付けて頼むので、ふつうは圧縮されて届きます。
- `vary: accept-encoding` は、「同じ URL でも、`Accept-Encoding` によって中身が違う」という印です。途中のキャッシュ（CDN など）が、圧縮した物を、圧縮を読めない相手に渡さないようにするためです。

コンテナの中（UNIT 02 のイメージ）の束も見ました。

```powershell
docker run --rm rustnote:u02 sh -c 'ls -l /app/assets; cat /app/assets/manifest.toml'
```

```text
total 12
-rw-r--r-- 1 root root  184 Dec 24 22:02 manifest.toml
-rw-r--r-- 1 root root 4949 Dec 24 22:02 style-ce2f1f09a578ef1e.css
version = 1

[[assets]]
id = 164192118553196511
file = "style-ce2f1f09a578ef1e.css"
hash = "ce2f1f09a578ef1e838ba7c3b0254ebc47c5d5d91d4146bd51a5c60aa86d21c6"
content_type = "text/css"
```

- ファイルの名前（`style-ce2f1f09a578ef1e.css`）と `hash` は、Windows で作った束と同じでした。CSS の中身が同じだからです。`id` も同じでした（解説2）。

#### 例3-3: CSS を変えたのに、束を作り直し忘れた

練習用のコピーの `assets/style.css` の最後に、トップページの見出しに線を引く規則（`.hero h1 { border-top: 4px solid #2563eb; }`）を1つ足しました。そして、束を作り直さずに起動し、そのあと作り直して起動しました。

```text
--- CSS を変えて、束を作り直さずに起動
HTML の <link>: /_topcoat/assets/style-ce2f1f09a578ef1e.css
CSS の中に border-top: 4px の行があるか: 0 行
--- topcoat asset bundle --release で作り直して起動
HTML の <link>: /_topcoat/assets/style-82a5d02824afdedf.css
CSS の中に border-top: 4px の行があるか: 1 行
前の URL: 404
--- assets の中
manifest.toml
style-82a5d02824afdedf.css
```

- 作り直す前は、`<link>` は前と同じ URL で、配られた CSS に、足した規則（`border-top: 4px`）はありませんでした。**エラーも警告も出ません**。束を作るのは topcoat CLI で、実行ファイルは、置いてある束をそのまま配るだけだからです。
- 作り直すと、指紋が `82a5d02824afdedf` に変わり、足した規則が入りました。前の URL は 404 です。束の中には、新しい CSS だけがあります。
- だから、公開の手順（`Dockerfile`）では、`cargo build` のあとに、**必ず**束を作ります。CSS だけを直したときも、ビルドと束を、いつも一緒に作り直します。

### よくあるエラーと読み方

#### エラー1（警告）: topcoat CLI の版が、RustNote の topcoat とちがう

前の版の教材で使っていた topcoat CLI 0.11.0 で、topcoat 0.12.1 の RustNote の束を作り、起動しました（試すために、`cargo install topcoat-cli --version 0.11.0 --locked --root 別のフォルダ` で、いつもの topcoat とは別の場所に入れて動かしました。`--root` は、入れる場所を指定するオプションです）。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`cargo install --root`**（cargo のコマンド）: `cargo install … --root 別のフォルダ` の `--root` は、道具を入れる場所を指定します。付けないと、ホームフォルダの `.cargo\bin` に入れます。いつもの版を残したまま、別の版を試すときに使います（入れた道具は `別のフォルダ\bin` にできます）。

<!-- /first-use -->

```text
topcoat 0.11.0
```

```text
warning: this project depends on topcoat 0.12.1, but the topcoat CLI is 0.11.0
  install a matching CLI with `cargo install topcoat-cli@0.12 --locked`
bundled assets into ...\rustnote\target-u03\release\assets
exit=0
--- 古い CLI（0.11.0）で作った束の目録（manifest.toml）
version = 1
assets = []
--- その束で起動して、トップページを開く
HTTP/1.1 500 Internal Server Error
--- サーバーの表示（起動の行と、最初の panic）
RustNote を起動しました: http://127.0.0.1:3000

thread 'tokio-rt-worker' (26772) panicked at C:\Users\...\.cargo\registry\src\index.crates.io-1949cf8c6b5b557f\topcoat-view-0.12.1\src\html\attribute.rs:68:28:
failed to resolve asset Asset { id: AssetId(164192118553196511) } in the asset catalog
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

- **何が起きたか:** 「このプロジェクトは topcoat 0.12.1 を使っていますが、topcoat CLI は 0.11.0 です」という警告と、「合う CLI を `cargo install topcoat-cli@0.12 --locked` で入れてください」という案内が出ました。topcoat CLI は、`Cargo.lock` を読んで、版を比べています。
- **読み方:** 束を作るコマンドは成功（`exit=0`）しましたが、目録（`manifest.toml`）は `assets = []`（中身が空）でした。0.11.0 の CLI は、0.12.1 で作った実行ファイルの中の `asset!` の印を読めなかったのです。RustNote は起動できますが、トップページを開くと 500 になり、サーバーには `failed to resolve asset … in the asset catalog`（目録に、その CSS が見つからない）という panic が出ました。ページを開くたびに、同じ panic が出ます。
- 前の版（topcoat 0.11.0 の RustNote を、CLI 0.10.0 で束ねたとき）は、警告が出ても CSS を配れました。版がずれていても動くという約束は無く、今回のように、**作れても配れない**ことがあります。しかも、束を作る所ではエラーにならないので、警告を見落とすと、公開してから気づくことになります。警告が出たら、案内のとおり、CLI を同じ版にそろえます。
- **直し方:** `cargo install topcoat-cli --version 0.12.1 --locked`。RustNote の `Dockerfile` も、CLI の版を `Cargo.toml` の topcoat と同じ 0.12.1 に固定しています（第13巻 UNIT 01）。

#### エラー2: 束の場所がちがう（no asset bundle at …）

UNIT 01 のエラー1と問1で見たとおり、実行ファイルは「自分の隣の `assets\`」しか探しません。`--release` を付け忘れた束（`target\debug\assets`）や、実行ファイルだけをコピーしたフォルダでは、起動の時点で止まります。止まるのは DB に触る前なので、DB のファイルは作られません。

### RustNote ではここで使う

- **Dockerfile:** builder の段の最後の `RUN topcoat asset bundle --release` が、`/app/target/release/assets/` に束を作り、実行用の段の `COPY --from=builder /app/target/release/assets /app/assets` で、実行ファイルの隣に置きます（UNIT 02）。
- **RustNote のコード:** `src/views.rs` の `STYLESHEET`（`asset!("assets/style.css")`）と、`src/main.rs` の `AssetBundle::load()` です（第13巻 UNIT 03・09）。
- **テスト:** テストは、本物の束の代わりに、目録だけを作って渡します（第13巻 UNIT 10）。束の作り直し忘れは、テストでは見つかりません。

### 練習問題

**問1:** 例3-1の目録の `hash` と、CSS のファイルの名前を比べてください。ファイルの名前は、どう決まっているでしょうか。

**問2:** 例3-3のように、CSS だけを直して公開するとき、`Dockerfile` を使う場合と、自分の PC で作った実行ファイルを置く場合で、それぞれ何をすればよいでしょうか。

**問3:** 圧縮で、CSS は約 29% の大きさになりました。RustNote の CSS は 4,949 バイトと小さいのに、なぜ圧縮が役に立つのでしょうか。

### 解答と解説

**問1の解答:**

- `hash` は `ce2f1f09a578ef1e838ba7c3b0254ebc47c5d5d91d4146bd51a5c60aa86d21c6`、ファイルの名前は `style-ce2f1f09a578ef1e.css` でした。元のファイルの名前（`style`）に、`hash` の先頭 16 文字を付けた名前です。
- 例3-3で CSS を変えたあとは、`style-82a5d02824afdedf.css` になりました。中身が同じなら、いつ・どこで作っても同じ名前（コンテナの中でも同じ）、中身が変われば別の名前です。

**問2の解答:**

- **Dockerfile を使う場合:** そのまま、もう一度イメージを作ります。`COPY . .` で新しい CSS が入るので、`cargo build` と `topcoat asset bundle --release` が両方やり直しになり、新しい束が入ります（UNIT 02 の例2-3）。
- **自分の PC で作る場合:** `topcoat asset bundle --release` を、もう一度動かします。そして、実行ファイルと `assets\` を、**両方**置き直します。CSS だけを直したつもりでも、束の目録（`manifest.toml`）と実行ファイルは組なので、片方だけを替えると、`id` や名前が合わなくなるおそれがあります。

**問3の解答:**

- 1つのファイルは小さくても、CSS は、初めて開くすべてのページで読み込まれます。スマホの回線では、1回の往復と、受け取るバイト数の両方が待ち時間になります。約 3,500 バイト減れば、それだけ早く画面が整います。
- しかも、圧縮は、Topcoat が自動でしてくれるので、こちらの手間はありません。指紋付きの名前と1年間のキャッシュで、2回目からは取りにさえ来ないので、圧縮と合わせて、CSS の待ち時間は、ほとんど無くなります。

### まとめ

- `topcoat asset bundle --release` は、中で `cargo build --release` をして、実行ファイルの `asset!` の印を読み、中身の SHA-256 の先頭 16 文字を付けた名前の CSS と、目録 `manifest.toml` を、実行ファイルの隣の `assets\` に作る。`--locked` は付かないので、先に `cargo build --release --locked` をしておく。
- 束は `/_topcoat/assets/style-<指紋>.css` で、1年間 `immutable` のキャッシュと、gzip・br の圧縮（4,949 → 約 1,450 バイト）で配られる。
- CSS を変えて束を作り直し忘れても、エラーは出ず、古い CSS のまま。ビルドと束は、いつも一緒に作り、実行ファイルと `assets\` を組で置く。CLI の版がずれると警告が出る（束は空になり、ページが 500 になることもある）ので、CLI を同じ版にそろえる。

## UNIT 04: fly launch・fly.toml・ポート

### この単元のゴール

- `fly.toml` の各項目（`app`・`primary_region`・`[build]`・`[env]`・`[http_service]`・ヘルスチェック・`[[vm]]`）が、RustNote のどの設定と結びついているかを説明できる
- ブラウザから RustNote に届くまでの、アドレスとポートの道筋（443 → Fly.io の入口 → `internal_port` 8080 → `0.0.0.0:8080`）を言える
- `fly launch` が何をするかを、公式のドキュメントにそって説明できる（この巻では実行しない）
- `fly.toml` と `Dockerfile` を読んで食い違いを見つける小さな道具で、手元のコンテナと合わせて確かめられる

### たとえ話でつかむ

<img src="images/R12-04_analogy.webp" alt="たとえ話の絵（fly launch・fly.toml・ポート）: 大きなマンションの宅配の受付を考えます。" style="width: 100%;">

大きな**マンションの宅配の受付**を考えます。

- 荷物（リクエスト）は、まずマンションの**正面の受付**（Fly.io の入口）に届きます。受付は、外からの荷物を、どの部屋に回すかを知っています。
- 部屋の中の住人（RustNote）は、**部屋番号 8080 の扉**の前で待っています。受付の帳簿（`fly.toml` の `internal_port`）に書いた番号と、住人が待つ扉の番号（`PORT`）が違うと、荷物は届きません。
- 住人が「この部屋の中の人からだけ受け取る」（`127.0.0.1`）と決めていたら、受付からの荷物も受け取れません。「どこからでも受け取る」（`0.0.0.0`）にします。
- 受付は、鍵の付いていない裏口（`http://`）に来た人を、**鍵付きの正面**（`https://`）へ回します（`force_https`）。
- 受付の人は、30 秒ごとに部屋をノックして「元気ですか」と聞きます（ヘルスチェック）。返事が無ければ、その部屋には荷物を回しません。
- 帳簿は、だれでも見られる**掲示板**に貼り出す物です。合鍵の番号（トークン）を書いてはいけません。

| マンションの受付 | Fly.io と RustNote |
|---|---|
| 正面の受付 | Fly.io の入口（プロキシ。`https://アプリ名.fly.dev` の 443 番） |
| 受付の帳簿の部屋番号 | `fly.toml` の `[http_service] internal_port = 8080` |
| 住人が待つ扉の番号 | RustNote が読む `PORT`（`[env]` と `Dockerfile` の `PORT=8080`） |
| どこからでも受け取る | `HOST=0.0.0.0` |
| 裏口から正面へ回す | `force_https = true` |
| 30 秒ごとのノック | `[[http_service.checks]]` の `GET /health` |
| 掲示板に貼る帳簿 | `fly.toml`（Git に入れる。秘密は書かない） |

> **用語:** fly.toml（フライ・トムル：Fly.io でアプリを動かすときの設定ファイル。TOML という書き方で、アプリの名前・地域・ポート・ヘルスチェック・マシンの大きさなどを書く）

<!-- -->

> **用語:** リージョン（region：Fly.io の、マシンを置く場所（都市）。`nrt` は東京。3文字の名前で表す）

### 図で理解する

ブラウザから RustNote まで、リクエストが届く道筋です。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 270" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0401" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="10" y="30" width="130" height="70" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="75" y="58" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">ブラウザ</text>
<text x="75" y="80" font-size="10" fill="#475569" text-anchor="middle">https://…fly.dev</text>
<rect x="190" y="30" width="170" height="70" rx="8" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="275" y="54" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">Fly.io の入口</text>
<text x="275" y="74" font-size="10" fill="#c2410c" text-anchor="middle">443 で受けて HTTPS をほどく</text>
<text x="275" y="90" font-size="10" fill="#c2410c" text-anchor="middle">http:// は https:// へ</text>
<rect x="410" y="20" width="300" height="160" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="560" y="42" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">マシン（primary_region = "nrt"）</text>
<rect x="430" y="56" width="260" height="56" rx="6" fill="#ffffff" stroke="#10b981" stroke-width="1.5"/>
<text x="560" y="78" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">RustNote（Docker のイメージ）</text>
<text x="560" y="98" font-size="11" fill="#0f172a" text-anchor="middle">HOST=0.0.0.0・PORT=8080 で待ち受け</text>
<text x="430" y="138" font-size="11" fill="#047857">internal_port = 8080 へ届ける</text>
<text x="430" y="160" font-size="11" fill="#047857">[[vm]] shared・1 CPU・512mb</text>
<line x1="140" y1="65" x2="186" y2="65" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0401)"/>
<line x1="360" y1="65" x2="426" y2="80" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0401)"/>
<text x="393" y="58" font-size="10" fill="#475569" text-anchor="middle">8080</text>
<line x1="275" y1="100" x2="275" y2="196" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/>
<line x1="275" y1="196" x2="670" y2="196" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/>
<line x1="670" y1="196" x2="670" y2="116" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#ar-12-0401)"/>
<text x="300" y="214" font-size="11" fill="#475569">ヘルスチェック: 起動から 10 秒待ってから、30 秒ごとに GET /health（5 秒で時間切れ）</text>
<text x="10" y="248" font-size="11" fill="#b91c1c">PORT と internal_port が違う・HOST が 127.0.0.1 → 入口から届かず、ヘルスチェックも失敗（エラー）</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-9: リクエストの道筋。HTTPS は Fly.io の入口でほどかれ、マシンの中の RustNote には internal_port の 8080 で届く</div>
</div>

### まず動かす最小コード

#### 例4-1: fly.toml を読む

> **▼ このファイルがやること（先に日本語で）:** アプリの名前と置く場所（東京）、ビルドに使う Dockerfile、秘密でない環境変数（`HOST`・`PORT`）、外からのリクエストの受け方（8080 番へ・HTTPS へ回す・使われていないときは止める）、ヘルスチェック、マシンの大きさを決めます。DB の URL とトークンは、ここには書かず `fly secrets set` で渡します（UNIT 05）。

```toml
# Fly.io の設定ファイル
# app の名前は世界で1つだけなので、自分用の名前に変えてから `fly launch --no-deploy` / `fly deploy` する。
# DB（Turso）の URL とトークンは秘密の値なので、ここには書かず `fly secrets set` で渡す:
#   fly secrets set DATABASE_URL=libsql://<DB名>-<組織名>.turso.io DATABASE_AUTH_TOKEN=<トークン>

app = "rustnote-example"
primary_region = "nrt"

[build]
  dockerfile = "Dockerfile"

# アプリに渡す環境変数（秘密でないもの）
[env]
  HOST = "0.0.0.0"
  PORT = "8080"

[http_service]
  # アプリが待ち受けるポート（PORT と同じ）
  internal_port = 8080
  # http:// で来たら https:// へ転送する（セッションのクッキーは Secure なので HTTPS が必須）
  force_https = true
  # アクセスが無いときはマシンを止め、来たら起動する
  auto_stop_machines = "stop"
  auto_start_machines = true
  min_machines_running = 0

  # ヘルスチェック: GET /health が 200 を返せば正常
  [[http_service.checks]]
    grace_period = "10s"
    interval = "30s"
    method = "GET"
    path = "/health"
    timeout = "5s"

[[vm]]
  memory = "512mb"
  cpu_kind = "shared"
  cpus = 1
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`app =`**（設定ファイル（TOML））: `fly.toml` の `app = "rustnote-example"` は、Fly.io の上のアプリの名前です。
> - **`primary_region =`**（設定ファイル（TOML））: `primary_region = "nrt"` は、アプリを動かす主な場所（地域）です。`nrt` は東京（成田）です。
> - **`[build]`**（設定ファイル（TOML））: `fly.toml` の `[build]` は、イメージの作り方の見出しです。
> - **`dockerfile =`**（設定ファイル（TOML））: `dockerfile = "Dockerfile"` は、イメージを作る時に使う Dockerfile のファイル名です。
> - **`[env]`**（設定ファイル（TOML））: `fly.toml` の `[env]` の下には、アプリに渡す環境変数を `名前 = "値"` で書きます。秘密の値（パスワードなど）は、ここではなく `fly secrets set` で渡します（`fly.toml` は Git に入れて、みんなに見えるからです）。
> - **`HOST =`**（設定ファイル（TOML））: `[env]` の `HOST = "0.0.0.0"` は、「どのアドレスで待ち受けるか」を渡します。`0.0.0.0` は「全部」で、コンテナの外から届くようにするために要ります。
> - **`PORT =`**（設定ファイル（TOML））: `[env]` の `PORT = "8080"` は、アプリが待ち受けるポート番号です。`[http_service]` の `internal_port` と同じ数にします。
> - **`[http_service]`**（設定ファイル（TOML））: `fly.toml` の `[http_service]` は、外からの HTTP（Web）の受け方の見出しです。
> - **`internal_port =`**（設定ファイル（TOML））: `internal_port = 8080` は、Fly.io が、外から来た要求を、アプリのどのポートに渡すかです。アプリが待ち受けるポート（`PORT`）と同じでないと、つながりません。
> - **`force_https =`**（設定ファイル（TOML））: `force_https = true` は、`http://` で来た人を、暗号化した `https://` へ移す設定です。
> - **`auto_stop_machines =`**（設定ファイル（TOML））: `auto_stop_machines = "stop"` は、だれも使っていない時に、アプリの機械（マシン）を自動で止める設定です。お金を節約できます。
> - **`auto_start_machines =`**（設定ファイル（TOML））: `auto_start_machines = true` は、止まっている時に要求が来たら、自動で起こす設定です。
> - **`min_machines_running =`**（設定ファイル（TOML））: `min_machines_running = 0` は、いつも動かしておく機械の最低の数です。0 なら、だれも使っていない時は全部止まります（最初の 1 回の表示が少し遅くなります）。
> - **`[[vm]]`**（設定ファイル（TOML））: `fly.toml` の `[[vm]]` は、アプリを動かす機械（マシン）の大きさの見出しです。
> - **`memory =`**（設定ファイル（TOML））: `memory = "512mb"` は、機械のメモリの大きさです。
> - **`cpu_kind =`**（設定ファイル（TOML））: `cpu_kind = "shared"` は、CPU をほかの人と分け合う、安い種類にする設定です。
> - **`cpus =`**（設定ファイル（TOML））: `cpus = 1` は、CPU の数です。

<!-- /first-use -->

TOML として正しく読めるかを、Python の標準の `tomllib` で読んで、JSON の形で表示しました（Fly.io にはつながりません）。

```powershell
python -c "import tomllib, json, sys; print(json.dumps(tomllib.load(open(sys.argv[1], 'rb')), ensure_ascii=False, indent=2))" fly.toml
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`python`**（Python の道具）: Python を動かすコマンド。`python -c "…"` は、`"…"` の中の Python のコードを 1 回だけ動かします。
> - **`python -c`**（Python の道具）: `python -c "…"` は、後ろの文字を Python のプログラムとして、その場で動かします。ファイルを作るほどでない、短い確かめに使います。

<!-- /first-use -->

```text
{
  "app": "rustnote-example",
  "primary_region": "nrt",
  "build": {
    "dockerfile": "Dockerfile"
  },
  "env": {
    "HOST": "0.0.0.0",
    "PORT": "8080"
  },
  "http_service": {
    "internal_port": 8080,
    "force_https": true,
    "auto_stop_machines": "stop",
    "auto_start_machines": true,
    "min_machines_running": 0,
    "checks": [
      {
        "grace_period": "10s",
        "interval": "30s",
        "method": "GET",
        "path": "/health",
        "timeout": "5s"
      }
    ]
  },
  "vm": [
    {
      "memory": "512mb",
      "cpu_kind": "shared",
      "cpus": 1
    }
  ]
}
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: アプリの名前・場所・ビルド

- `app` は、Fly.io の中で**世界に1つだけ**の名前です。`rustnote-example` は教材の例なので、自分で公開するときは、自分用の名前に変えます。公開すると、`https://アプリ名.fly.dev` で開けるようになります。
- `primary_region = "nrt"` は、マシンを東京に置くという意味です。`fly deploy` は、ここにマシンを作ります（公式のドキュメント）。DB（Turso）も近くに置くと、速くなります（UNIT 09）。
- `[build] dockerfile = "Dockerfile"` で、UNIT 02 の Dockerfile からイメージを作ります。

##### 解説2: [env] と [http_service]

- `[env]` には、秘密でない環境変数だけを書きます。値は文字列で書きます（`PORT = "8080"`）。同じ名前の secret（`fly secrets set`）があると、そちらが勝ちます（公式のドキュメント）。
- `internal_port = 8080` は、Fly.io の入口が、マシンの中の**どのポートへ**リクエストを届けるかです。RustNote は `PORT` で待ち受けるので、`[env]` の `PORT`・`Dockerfile` の `ENV PORT=8080`・`internal_port` の3つを、同じ 8080 にそろえます。
- `force_https = true` は、`http://` で来たリクエストを `https://` へ移します。RustNote のログインのクッキー `__Host-session` は `Secure`（HTTPS でしか送らない）なので、HTTPS でないと、ログインしても次のリクエストでクッキーが送られません（第8巻）。
- `auto_stop_machines = "stop"` と `auto_start_machines = true` は、使われていない間はマシンを止め、リクエストが来たら動かす設定です。値は `"off"`・`"stop"`・`"suspend"` のどれかで、公式のドキュメントは、止める・動かすの両方を有効にするか、両方を無効にするかを勧めています。`min_machines_running = 0` なので、だれも使っていなければ、0 台になります（問2）。

##### 解説3: ヘルスチェックとマシンの大きさ

- `[[http_service.checks]]` は、起動してから `grace_period`（10 秒）待ってから、`interval`（30 秒）ごとに `GET /health` を送り、`timeout`（5 秒）以内に 2xx が返れば正常とみなします。リダイレクト（301・302）は追いかけません（公式のドキュメント）。RustNote の `/health` は、DB に `SELECT 1` をして 200 か 503 を返します（UNIT 06）。
- `[[vm]]` は、マシンの大きさです。`cpu_kind = "shared"`（ほかと分け合う CPU）を 1 つ、メモリ 512MB です。Argon2 は1回に 19 MiB 使うので、同時のログインが多いと足りなくなることがあります（第11巻 UNIT 09）。

#### fly launch がすること（この巻では実行しない）

公式のドキュメントによると、`fly launch` は、次の順に進みます。

1. ソースを調べて、どんなアプリかを見分けます。`Dockerfile` があるときは、ふつう、それをそのまま使います。
2. 組織・アプリの名前（フォルダの名前から作る。世界で1つだけ）・リージョン・マシンの大きさを提案し、変えるかを聞きます。
3. `fly.toml` を作ります。すでにあるときは、その設定を新しいアプリに写すかを聞きます。
4. そのまま公開（deploy）まで進みます。`--no-deploy` を付けると、公開の前で止まります。

```powershell
# RustNote のフォルダで（この巻では実行しない。Fly.io のアカウントでのログインが要る）
fly launch --no-deploy --name 自分用のアプリ名
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`fly launch`**（Fly.io）: Fly.io に、新しいアプリを作る準備をするコマンド。`fly.toml`（設定のファイル）を作ります。`--no-deploy` で、まだ公開はしません（第12巻）。
> - **`fly launch --no-deploy`**（Fly.io）: `--no-deploy` は、アプリの登録と `fly.toml` 作りだけをして、まだ公開（deploy）しない指定です。設定を見直してから公開できます。
> - **`fly launch --name`**（Fly.io）: `--name 自分用のアプリ名` は、Fly.io の上のアプリの名前を決めます。名前は世界中で 1 つだけなので、ほかの人と重ならない名前にします。

<!-- /first-use -->

- RustNote には、`Dockerfile` と `fly.toml` がもう用意してあるので、`fly launch` は、アプリを Fly.io に登録して、`fly.toml` の `app` を新しい名前にするところまでで済みます。DB の URL とトークンを `fly secrets set` で渡してから（UNIT 05）、`fly deploy` で公開します（UNIT 08）。

### もう一歩: 実務に近い形

#### 例4-2: fly.toml と Dockerfile の食い違いを、手元で確かめる道具

Fly.io に出す前に、`fly.toml` と `Dockerfile` がそろっているかを確かめる、小さな Python の道具を作りました。ヘルスチェックの `path` は、手元で動かしているコンテナにも送ってみます。

> **▼ このコードがやること（先に日本語で）:** `fly.toml` を `tomllib` で、`Dockerfile` を文字列として読み、`internal_port`・`[env]` の `PORT`・`Dockerfile` の `PORT` がそろっているか、`HOST` が `0.0.0.0` か、`force_https` が有効か、`[env]` に秘密の値を書いていないかを確かめます。URL を渡すと、ヘルスチェックの `path` を、実際に開いてみます。1つでもだめなら、終了コード 1 で終わります。

```python
"""fly.toml と Dockerfile が、RustNote の待ち受けの設定とそろっているかを確かめる（Fly.io にはつながない）。
使い方: python check_fly.py [fly.toml のあるフォルダ] [確かめる URL（例: http://127.0.0.1:18080）]
"""
import re
import sys
import tomllib
import urllib.request
from pathlib import Path

folder = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
base = sys.argv[2] if len(sys.argv) > 2 else None
fly = tomllib.loads((folder / "fly.toml").read_text(encoding="utf-8"))
docker = (folder / "Dockerfile").read_text(encoding="utf-8")
problems = 0


def check(ok, message):
    global problems
    print(("OK  " if ok else "NG  ") + message)
    if not ok:
        problems += 1


service = fly.get("http_service", {})
env = fly.get("env", {})
port = service.get("internal_port")
docker_port = re.search(r"PORT=(\d+)", docker)
docker_host = re.search(r"HOST=([0-9.]+)", docker)

check(port is not None, f"[http_service] internal_port = {port}")
check(env.get("PORT") == str(port), f"[env] PORT = {env.get('PORT')!r} と internal_port がそろっている")
check(docker_port is not None and docker_port.group(1) == str(port),
      f"Dockerfile の PORT = {docker_port.group(1) if docker_port else None} と internal_port がそろっている")
check(env.get("HOST") == "0.0.0.0", f"[env] HOST = {env.get('HOST')!r}（外から届くには 0.0.0.0）")
check(docker_host is not None and docker_host.group(1) == "0.0.0.0",
      f"Dockerfile の HOST = {docker_host.group(1) if docker_host else None}")
check(service.get("force_https") is True, "force_https = true（__Host-session クッキーは Secure なので HTTPS が要る）")
secrets_in_env = [k for k in env if "TOKEN" in k or "SECRET" in k or k == "DATABASE_URL"]
check(not secrets_in_env, f"[env] に秘密の値を書いていない（見つかったもの: {secrets_in_env}）")
checks = service.get("checks", [])
for c in checks:
    path = c.get("path")
    if base and path:
        try:
            with urllib.request.urlopen(base + path, timeout=5) as r:
                code = r.status
        except Exception as error:  # 届かない・4xx・5xx
            code = getattr(error, "code", type(error).__name__)
        check(code == 200, f"ヘルスチェック {c.get('method', 'GET')} {path} → {code}（{base}）")
    else:
        check(bool(path), f"ヘルスチェックの path = {path}")
print(f"だめだった数: {problems}")
sys.exit(1 if problems else 0)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`from`**（Python）: `from パッケージ import 名前` の一部で、「どこから読み込むか」を書きます。`from pathlib import Path`。
> - **`None`**（Python）: Python の「値が無い」ことを表す値。調べる時は `x is None` と書きます。
> - **`global`**（Python）: 関数の中で、外（ファイル全体）の変数を書きかえる時に使う宣言。
> - **`not`**（Python）: Python で「〜ではない」。`if not ok:` は「`ok` が成り立たなければ」。
> - **`is`**（Python）: 「同じ物か」を調べる書き方。`x is None`・`x is not None` のように、`None` と比べる時に使います。
> - **`and`**（Python）: Python で「かつ」。両方が成り立つ時だけ `True` になります。
> - **`True`**（Python）: Python の「正しい（はい）」の値。反対は `False`。
> - **`or`**（Python）: 「または」。`a or b` は、`a` が空（`None`・`""`・0 など）なら `b` を使います。
> - **`try`**（Python）: Python で、失敗するかもしれない処理を `try:` の中に書き、失敗した時の処理を `except:` に書く書き方。
> - **`with`**（Python）: 使い終わったら自動で片づける（ファイルや接続を閉じる）書き方。`with open(…) as f:` の中で使った物は、抜ける時に閉じられます。
> - **`as`**（Python）: Python で、別の名前を付ける書き方。`except Exception as error:`（起きたエラーを `error` で受け取る）・`import numpy as np`・`with open(…) as f:` のように使います。
> - **`except`**（Python）: `try:` の中でエラーが起きた時に動く所。`except Exception as error:` で、起きたエラーを `error` という名前で受け取ります。
> - **`.loads()`**（Python）: 文字列から読み取るメソッド。`tomllib.loads(文字列)` は TOML、`json.loads(文字列)` は JSON を、Python の辞書にします。
> - **`.read_text()`**（Python）: `Path` のファイルの中身を、全部文字列として読むメソッド。`encoding="utf-8"` を付けて読みます。
> - **`.get()`**（Python）: 辞書（`dict`）から、キーで値を取り出すメソッド。`d.get("port", 8080)` は、キーが無ければ 2 つ目の値（無ければ `None`）を返すので、`d["port"]` と違ってエラーになりません。
> - **`.search()`**（Python）: `re.search(パターン, 文字列)` は、文字列の中から正規表現に合う所を探し、見つかれば「合った物」（`Match`）を、無ければ `None` を返します。`m.group(1)` で、かっこで囲んだ部分を取り出せます。
> - **`.group()`**（Python）: 正規表現で見つかった所から、かっこ `( )` の中の部分を取り出すメソッド。`m.group(1)` は 1 つ目のかっこの中です。
> - **`.urlopen()`**（Python）: `urllib.request.urlopen(URL)` は、URL にアクセスして、返事を受け取る関数です。
> - **`.exit()`**（Python）: `sys.exit(番号)` は、Python のプログラムを、その終了コードで終える関数です。
> - **`len()`**（Python）: 長さ（中身の数）を返す関数。`len("abc")` は 3、`len([1, 2])` は 2、`len(sys.argv)` は「渡された引数の数＋1」です。
> - **`str()`**（Python）: 値を文字列に変える関数。`str(8080)` は `"8080"`。数と文字列は `==` で比べても等しくならないので、そろえる時に使います。
> - **`getattr()`**（Python）: 物から、名前で属性（中の値）を取り出す関数。`getattr(error, "code", 既定値)` は、`code` が無ければ既定値を返します。
> - **`type()`**（Python）: 値の型を返す関数。`type(error).__name__` は、エラーの種類の名前です。
> - **`bool()`**（Python）: 値を `True`・`False` にする関数。空の文字列や `None` は `False`、中身があれば `True` です。
> - **`\d`**（正規表現）: 正規表現の `\d` は、「数字 1 つ（0〜9）」を表します。
> - **`.`**（正規表現）: 正規表現の `.` は、「どんな 1 文字でも」を表します。`.` という文字そのものを表したい時は、`\.` と書きます。
> - **`{値!r}`**（Python）: f 文字列の `{no!r}` の `!r` は、値を `repr()` の形（プログラマー向けの形）で表示する指定です。文字なら `'012345'` のように `'` が付くので、空白や空の文字が見分けやすくなります。
> - **`+=`**（Python）: `total += n` は `total = total + n` の短い形です。
> - **`==`**（Python）: `a == b` は、「a と b が等しいか」です。`=`（1 つ）は「値を入れる」です。
> - **`is not`**（Python）: `x is not None` は、「x が None ではない」です。`None` かどうかは、`==` ではなく `is` で調べます。
> - **`__name__`**（Python）: `__name__` は、今のファイル（モジュール）の名前が入った、特別な変数です。ファイルを直接動かした時は `"__main__"` になります。`type(error).__name__` は、エラーの種類の名前です。
> - **`Path`**（Python）: `Path`（`pathlib`）は、ファイルやフォルダの場所を表す型です。`Path("memo.txt").exists()`・`.read_text()`・`/` でのつなぎ（`BASE_DIR / "media"`）ができます。
> - **`Exception`**（Python）: `Exception` は、Python のふつうのエラー全部の、元になる型です。`class TransitionError(Exception):` で、自分のエラーの種類を作れます。`except Exception as e:` は、ほとんど全部のエラーを受け止めます。

<!-- /first-use -->

UNIT 02 のイメージを `-p 18080:8080`（外の 18080 を、コンテナの 8080 へ）で動かして、教材の `fly.toml` と `Dockerfile` を確かめました。

```powershell
docker run -d --name rn-u04 -p 18080:8080 rustnote:u02
python check_fly.py . http://127.0.0.1:18080
```

```text
Python 3.12.0
```

```text
OK  [http_service] internal_port = 8080
OK  [env] PORT = '8080' と internal_port がそろっている
OK  Dockerfile の PORT = 8080 と internal_port がそろっている
OK  [env] HOST = '0.0.0.0'（外から届くには 0.0.0.0）
OK  Dockerfile の HOST = 0.0.0.0
OK  force_https = true（__Host-session クッキーは Secure なので HTTPS が要る）
OK  [env] に秘密の値を書いていない（見つかったもの: []）
OK  ヘルスチェック GET /health → 200（http://127.0.0.1:18080）
だめだった数: 0
（終了コード: 0）
```

- 8つとも OK でした。手元のコンテナは、Fly.io の入口の代わりに、Docker が 18080 を 8080 へつないでいます。

### よくあるエラーと読み方

#### エラー: fly.toml に、よくある書き間違いを3つ入れた

`[env]` の `PORT` を 3000 に、`force_https` を `false` に変え、`[env]` にトークンを書いた `fly.toml` を作りました。

```diff
--- a/fly.toml
+++ b/fly.toml
@@ -12,13 +12,14 @@
 # アプリに渡す環境変数（秘密でないもの）
 [env]
   HOST = "0.0.0.0"
-  PORT = "8080"
+  DATABASE_AUTH_TOKEN = "u04-fake-token"
+  PORT = "3000"
 
 [http_service]
   # アプリが待ち受けるポート（PORT と同じ）
   internal_port = 8080
   # http:// で来たら https:// へ転送する（セッションのクッキーは Secure なので HTTPS が必須）
-  force_https = true
+  force_https = false
   # アクセスが無いときはマシンを止め、来たら起動する
   auto_stop_machines = "stop"
   auto_start_machines = true
```

Fly.io と同じように、`[env]` の `PORT=3000` をコンテナに渡して動かし（Docker は、外の 18080 を `internal_port` の 8080 へつなぐ）、道具で確かめました。

```text
OK  [http_service] internal_port = 8080
NG  [env] PORT = '3000' と internal_port がそろっている
OK  Dockerfile の PORT = 8080 と internal_port がそろっている
OK  [env] HOST = '0.0.0.0'（外から届くには 0.0.0.0）
OK  Dockerfile の HOST = 0.0.0.0
NG  force_https = true（__Host-session クッキーは Secure なので HTTPS が要る）
NG  [env] に秘密の値を書いていない（見つかったもの: ['DATABASE_AUTH_TOKEN']）
NG  ヘルスチェック GET /health → RemoteDisconnected（http://127.0.0.1:18080）
だめだった数: 4
（終了コード: 1）
```

```text
RustNote を起動しました: http://0.0.0.0:3000
```

- **ポートの食い違い:** RustNote は `PORT` を読んで、コンテナの中の **3000** で待ち受けました（ログ）。ところが、入口は `internal_port` の **8080** へ届けるので、そこにはだれもいません。ヘルスチェックの `GET /health` は、つながってすぐ切られました（`RemoteDisconnected`）。Fly.io でも、ヘルスチェックが失敗し続け、そのマシンにはリクエストが回されません。
- **force_https = false:** `http://` のまま使えてしまいます。RustNote のログインのクッキーは `Secure` なので、ブラウザは `http://` ではクッキーを送らず、ログインしても、ログインしていない扱いになります。
- **[env] のトークン:** `fly.toml` は Git に入れて、だれでも読める物です。トークンは `fly secrets set` で渡します（UNIT 05）。
- **直し方:** 道具が NG と言った所を、例4-2の OK の形に戻します。CI で、この道具を動かすこともできます。

### RustNote ではここで使う

- **fly.toml と Dockerfile:** `internal_port = 8080`・`[env] PORT = "8080"`・`ENV PORT=8080` と、`HOST=0.0.0.0` の組です（第13巻 UNIT 10）。手元の開発では、`.env.example` のとおり `127.0.0.1:3000` です。
- **ヘルスチェック:** `src/routes/health.rs` の `GET /health`（UNIT 06）。
- **このあとの単元:** 秘密の値の渡し方（UNIT 05）、ヘルスチェックと起動の順番（UNIT 06）、公開と確かめ（UNIT 08）、地域と費用（UNIT 09）。

### 練習問題

**問1:** `primary_region` を、東京（`nrt`）から、アメリカのリージョンに変えると、日本の利用者にとって、何が変わるでしょうか。

**問2:** `auto_stop_machines = "stop"`・`min_machines_running = 0` のとき、しばらくだれも使わなかったあとの、最初のリクエストは、どうなるでしょうか。

**問3:** 例4-2の道具に、もう1つ確かめを足すとしたら、何を確かめますか。

### 解答と解説

**問1の解答:**

- 日本からアメリカまでの往復の時間が、毎回のリクエストに加わります。さらに、RustNote は1回のページの表示で、DB に何回も問い合わせるので、DB（Turso）をどこに置くかも大事です。マシンと DB の距離が、ページの表示の時間に何倍にもなって効くことを、UNIT 09 で測ります。
- 利用者が日本にいるなら、マシンも DB も、日本の近くに置きます。

**問2の解答:**

- マシンが止まっているので、Fly.io の入口がマシンを動かしてから、リクエストを届けます。そのぶん、最初のリクエストだけ遅くなります（RustNote が起動して、DB を開き、マイグレーションを確かめる時間。UNIT 06 で測ります）。
- 1台も止めたくなければ `min_machines_running = 1` にしますが、そのぶん、動かしている時間の費用がかかります（UNIT 09）。

**問3の解答（例）:**

- `[[http_service.checks]]` の `path` が、RustNote にある URL か（打ち間違いで `/healthz` にすると、ずっと失敗する）。例4-2の道具は、実際に開いて確かめているので、これはもう確かめています。
- `grace_period` が、RustNote の起動にかかる時間より長いか（短いと、起動の途中で「元気でない」とされる）。起動の時間は、UNIT 06 で測ります。
- `[[vm]] memory` が、同時に来るログインの Argon2 の分（1回 19 MiB）より十分に大きいか（第11巻 UNIT 09）。

### まとめ

- `fly.toml` は、アプリの名前（世界で1つ）・場所（`nrt`）・Dockerfile・`[env]`（秘密でない値だけ）・`[http_service]`（`internal_port`・`force_https`・止める／動かす）・ヘルスチェック（10 秒待って 30 秒ごとに `GET /health`）・マシンの大きさ（shared 1 CPU・512MB）を決める。
- 届く道筋は、ブラウザ → 443 の入口（HTTPS をほどく）→ `internal_port` 8080 → `HOST=0.0.0.0`・`PORT=8080` の RustNote。`PORT` と `internal_port` がずれると、待ち受けている所に届かず、ヘルスチェックも失敗する。
- `fly launch` は、ソースを調べ、名前と場所を決め、`fly.toml` を作って（あれば写して）、公開まで進む（`--no-deploy` で止める）。出す前に、`fly.toml` と `Dockerfile` の食い違いを、手元の道具とコンテナで確かめておく。

## UNIT 05: secrets・設定・入れ替え

### この単元のゴール

- RustNote の設定のうち、秘密の値（Turso のトークン）と、秘密でない値（`HOST`・`PORT` など）を見分け、それぞれをどこに書くか（`fly secrets`・`fly.toml` の `[env]`・`Dockerfile`）を決められる
- 秘密の値をイメージに焼き込むと、だれが・どこから読めてしまうかを、`docker image inspect` と `docker history` で確かめられる
- `.dockerignore` が、手元の `.env`（秘密の値）を、ビルドに送らないための守りであることを、実際のビルドで示せる
- `fly secrets set`・`--stage`・`fly secrets deploy`・トークンの入れ替えの手順を、公式のドキュメントにそって説明できる（この巻では実行しない）

### たとえ話でつかむ

<img src="images/R12-05_analogy.webp" alt="たとえ話の絵（secrets・設定・入れ替え）: 会社の金庫の暗証番号を考えます。" style="width: 100%;">

会社の**金庫の暗証番号**を考えます。

- 暗証番号を、社員みんなが見る**業務マニュアル**（イメージ）に書き込んではいけません。マニュアルは何冊も印刷して配られ（イメージは何度もコピーされ）、後から消すことができません。
- 暗証番号は、**その日に金庫の前に立つ人にだけ**、口頭で伝えます（動かすときに環境変数で渡す）。マニュアルには「暗証番号は、当日に伝えます」とだけ書きます。
- 手元のメモ帳（`.env`）に暗証番号を書いておくのは構いませんが、マニュアルを印刷所に送るとき（`docker build`）、メモ帳まで一緒に送らないように、**送らない物の一覧**（`.dockerignore`）を作っておきます。
- 暗証番号は、**ときどき変えます**。この金庫は、番号を変えると、それまでの番号が全部使えなくなるしくみなので、変える間だけ、少し金庫が開かない時間ができます。

| 金庫の暗証番号 | RustNote |
|---|---|
| 暗証番号 | `DATABASE_AUTH_TOKEN`（Turso のトークン） |
| 業務マニュアル | Docker のイメージ（`Dockerfile` の `ENV` も含む） |
| 当日に口頭で伝える | `fly secrets set`（Fly.io が、マシンの起動のときに環境変数として渡す） |
| 「当日に伝えます」とだけ書く | `fly.toml` の `[env]` には、秘密でない値だけ |
| 手元のメモ帳 | `.env`（開発用。Git にも入れない） |
| 送らない物の一覧 | `.dockerignore` |
| ときどき変える | トークンの入れ替え（rotation） |

> **用語:** secret（シークレット：パスワードやトークンのような、秘密の設定の値。Fly.io では `fly secrets set` で、暗号にして保管され、マシンが動くときに環境変数として渡される）

<!-- -->

> **用語:** 入れ替え（ローテーション：秘密の値を、決まった時期や、漏れたおそれがあるときに、新しい値に替えること）

### 図で理解する

RustNote の設定の値が、どこに書かれ、どうやってアプリに届くかです。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 280" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0501" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="20" width="200" height="66" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="120" y="44" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">Dockerfile の ENV</text>
<text x="120" y="66" font-size="11" fill="#475569" text-anchor="middle">HOST・PORT・DATABASE_URL（既定）</text>
<rect x="20" y="102" width="200" height="66" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="120" y="126" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="middle">fly.toml の [env]</text>
<text x="120" y="148" font-size="11" fill="#1d4ed8" text-anchor="middle">HOST・PORT（秘密でない）</text>
<rect x="20" y="184" width="200" height="66" rx="8" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="120" y="204" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">fly secrets set</text>
<text x="120" y="222" font-size="11" fill="#c2410c" text-anchor="middle">DATABASE_URL</text>
<text x="120" y="240" font-size="11" fill="#c2410c" text-anchor="middle">DATABASE_AUTH_TOKEN</text>
<rect x="300" y="90" width="170" height="90" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="385" y="116" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">マシンの起動</text>
<text x="385" y="138" font-size="11" fill="#047857" text-anchor="middle">環境変数として渡す</text>
<text x="385" y="158" font-size="10" fill="#047857" text-anchor="middle">（secrets ＞ [env] ＞ ENV）</text>
<rect x="530" y="90" width="170" height="90" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="615" y="116" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">RustNote</text>
<text x="615" y="138" font-size="11" fill="#0f172a" text-anchor="middle">Config::from_env</text>
<text x="615" y="158" font-size="11" fill="#0f172a" text-anchor="middle">トークンは Secret に包む</text>
<line x1="220" y1="53" x2="296" y2="110" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0501)"/>
<line x1="220" y1="135" x2="296" y2="135" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0501)"/>
<line x1="220" y1="217" x2="296" y2="160" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0501)"/>
<line x1="470" y1="135" x2="526" y2="135" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0501)"/>
<text x="20" y="272" font-size="11" fill="#b91c1c">イメージ（ENV）と fly.toml は、たくさんの人が読める物。秘密の値は、起動のときにだけ渡す secrets に置く</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-10: 設定の置き場所。同じ名前があれば、secrets が [env] に、[env] が Dockerfile の ENV に勝つ</div>
</div>

### まず動かす最小コード

#### 例5-1: Turso の URL なのに、トークンが無い

Turso の URL（`libsql://…`）だけを渡して、トークンを渡さずに、UNIT 02 のイメージを起動しました。設定の段で止まるので、ネットにはつながりません。

```powershell
docker run --rm -e DATABASE_URL=libsql://rustnote-example.turso.io rustnote:u02
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`docker run -e`**（Docker）: `-e DATABASE_URL=…` は、コンテナの中のプログラムに、環境変数を渡す指定です。

<!-- /first-use -->

```text
Error: 設定を読み込めませんでした

Caused by:
    DATABASE_URL が Turso（libsql://rustnote-example.turso.io）なのに DATABASE_AUTH_TOKEN が設定されていません
（終了コード: 1）
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: 秘密の値と、そうでない値

| 値 | 秘密か | 置き場所 |
|---|---|---|
| `HOST`・`PORT` | 秘密でない | `Dockerfile` の `ENV`・`fly.toml` の `[env]` |
| `DATABASE_URL` | 秘密に近い（どの DB かが分かる） | `fly secrets set`（`Dockerfile` には手元用の既定値だけ） |
| `DATABASE_AUTH_TOKEN` | **秘密** | `fly secrets set` だけ |

- RustNote の `Config::from_env` は、Turso の URL（`libsql://`・`https://`・`wss://`）なのにトークンが無いと、DB に触る前に止まります（第13巻 UNIT 03）。設定を忘れたことに、起動の時点で気づけます。
- トークンは、読んだらすぐ `Secret` 型に包むので、`{:?}` でログに出しても `Secret(********)` としか表示されません（第13巻 UNIT 03）。

### もう一歩: 実務に近い形

#### 例5-2: トークンをイメージに焼き込むと（まちがった例）

UNIT 02 のイメージに、`ENV` でトークン（ここでは、本物ではない、ためしの文字列）を足しただけのイメージを作り、だれでもできる2つのコマンドで、中を見ました。

```dockerfile
# まちがった例: 秘密の値を ENV でイメージに書き込む
FROM rustnote:u02
ENV DATABASE_AUTH_TOKEN=u05-fake-token-not-a-real-secret
```

```powershell
docker image inspect rustnote:baked --format "{{range .Config.Env}}{{println .}}{{end}}"
docker history rustnote:baked --format "{{.CreatedBy}}" --no-trunc
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`docker image inspect --format`**（Docker）: `docker image inspect イメージ --format "{{range .Config.Env}}{{println .}}{{end}}"` は、イメージのくわしい情報から、環境変数の一覧だけを 1 行ずつ取り出します。
> - **`docker history --no-trunc`**（Docker）: `--no-trunc` は、長い命令を途中で切らずに、全部表示する指定です。

<!-- /first-use -->

```text
--- docker image inspect（イメージの設定の環境変数）
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
HOST=0.0.0.0
PORT=8080
DATABASE_URL=/data/rustnote.db
DATABASE_AUTH_TOKEN=u05-fake-token-not-a-real-secret
--- docker history（作った手順の記録）
ENV DATABASE_AUTH_TOKEN=u05-fake-token-not-a-real-secret
```

- イメージの設定にも、作った手順の記録にも、トークンがそのまま出ました。イメージを手に入れた人（Fly.io のレジストリに送ったイメージ・CI の記録・同じ PC の人）は、だれでも読めます。あとから `ENV` の行を消して作り直しても、前のイメージを持っている人の手元からは消えません。

#### 例5-3: 動かすときに渡すと

同じトークンを、イメージには書かず、`docker run -e` で渡しました。Fly.io の `fly secrets set` も、マシンの起動のときに、環境変数として渡すしくみです。

```powershell
docker run -d --name rn-u05 -e DATABASE_AUTH_TOKEN=u05-fake-token-not-a-real-secret rustnote:u02
```

```text
--- イメージの環境変数（rustnote:u02）
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
HOST=0.0.0.0
PORT=8080
DATABASE_URL=/data/rustnote.db
--- 動いているコンテナの環境変数（docker inspect rn-u05）
DATABASE_AUTH_TOKEN=u05-fake-token-not-a-real-secret
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
HOST=0.0.0.0
PORT=8080
DATABASE_URL=/data/rustnote.db
--- コンテナのログ
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
RustNote を起動しました: http://0.0.0.0:8080
```

- イメージ（`rustnote:u02`）の環境変数には、トークンがありません。動いているコンテナの設定（`docker inspect rn-u05`）にはあるので、そのコンテナを見られる人（管理する人）には読めますが、イメージを配っても漏れません。
- `DATABASE_URL` がローカルのファイルなので、RustNote はトークンを使わずに起動しました。

#### 例5-4: 手元の .env が、ビルドにまぎれ込むか

`.env` に、Turso の URL とトークン（ためしの文字列）を書いたフォルダから、`.dockerignore` がある場合と無い場合で、ビルドしました。builder の段だけのイメージ（`--target builder`）と、できたイメージの両方を調べました。

```text
--- .dockerignore あり
builder の段の /app/.env: 無い
できたイメージの /app/.env: 無い
--- .dockerignore なし
builder の段の /app/.env: ある
  （トークンの行: 1 行）
できたイメージの /app/.env: 無い
```

- `.dockerignore` が無いと、builder の段の `/app/.env` に、トークンの行ごと入りました。`COPY . .` が、フォルダの中身を全部コピーするからです。
- できたイメージには、どちらも `.env` はありません。実行用の段には、実行ファイルと `assets/` しか運ばないからです（UNIT 02）。multi-stage が、ここでも守りになっています。
- それでも、`.env` は、ビルドのときに Docker へ送られています。Fly.io の `fly deploy` は、ふつう、フォルダの中身を Fly.io のビルド用のマシンへ送ってビルドするので、`.dockerignore` が無いと、手元の秘密の値まで送ってしまいます。RustNote の `.dockerignore` は、`.env` を送らない一覧に入れています（第13巻 UNIT 10）。

### よくあるエラーと読み方

#### エラー1: 秘密の値を設定し忘れた

例5-1のとおり、Turso の URL だけでトークンが無いと、`DATABASE_AUTH_TOKEN が設定されていません` で止まります。Fly.io では、マシンが起動のたびに止まり、ヘルスチェックも通りません（UNIT 06）。`fly secrets list` で、名前が登録されているかを確かめます（値は表示されません）。

#### エラー2: secrets を設定したのに、効かない

- `fly secrets set --stage` で登録したときは、まだどのマシンにも渡っていません。`fly secrets deploy` か `fly deploy` で、マシンを入れ替えたときに渡ります（公式のドキュメント）。
- 同じ名前を `[env]` にも書いていると、secrets が勝ちます。`[env]` を見て「ここが効いているはず」と思い込まないようにします。

### RustNote ではここで使う

公式のドキュメントで確かめた、RustNote の公開のときの secrets の手順です（この巻では実行しない。Fly.io のアカウントでのログインが要る）。

```powershell
# Turso の DB の URL とトークンを、Fly.io の金庫に入れる（入れると、マシンが入れ替わる）
fly secrets set DATABASE_URL=libsql://自分のDB名-組織名.turso.io DATABASE_AUTH_TOKEN=トークン

# 登録されている名前を見る（値は表示されない）
fly secrets list

# いらなくなったら消す
fly secrets unset DATABASE_AUTH_TOKEN
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`fly secrets`**（Fly.io）: Fly.io のアプリに、秘密の設定（データベースの合言葉など）を渡すコマンド。`fly secrets set 名前=値`。アプリには環境変数として届き、`fly.toml` や Git には書きません（第12巻）。

<!-- /first-use -->

- `fly secrets set` は、値を Fly.io の金庫に暗号にして保管し、そのアプリのマシンを全部入れ替えます（入れ替えのとき、マシンの一時的なディスクは消えます）。値は、マシンの起動のときに環境変数として渡され、イメージには入りません。
- 入れ替えずに登録だけしたいとき（ほかの変更と一緒に出したいとき）は `--stage` を付け、あとで `fly secrets deploy`（イメージを作り直さずに出し直す）か `fly deploy` をします。
- PowerShell の画面に打ったトークンは、コマンドの履歴に残ります。共有の PC では、履歴を消すか、ファイルから読む方法を使います。

**トークンの入れ替え（ローテーション）の順番:**

Turso の `turso db tokens invalidate DB名` は、トークンを1つずつではなく、その DB（と同じグループの DB）のトークンを**全部**使えなくします。トークンに署名する鍵を作り直すからです。公式のドキュメントは、短い停止が要ると書いています。だから、「新しいトークンを先に作って渡してから、古いトークンを止める」という順番は、Turso では使えません（先に作った新しいトークンも、一緒に使えなくなります）。

1. 次の3つのコマンドを、先に用意しておく（停止を短くするため）。
2. `turso db tokens invalidate DB名` で、今のトークンを全部使えなくする（ここから、RustNote は DB に入れず、`/health` は 503 になる。UNIT 06）。
3. `turso db tokens create DB名` で、新しいトークンを作る（`--expiration 7d` のように、期限を付けることもできる）。
4. `fly secrets set DATABASE_AUTH_TOKEN=新しいトークン` で渡す（マシンが新しいトークンで起動し直す）。
5. UNIT 08 のスモークテストで、動いていることを確かめる。

- 漏れたおそれがあるときは、すぐに 2 から始めます。決まった時期に入れ替えるときは、利用者の少ない時間に行います。

### 練習問題

**問1:** 例5-2のイメージを、Fly.io のレジストリに送ってしまいました。`ENV` の行を消して作り直し、もう一度送れば、大丈夫でしょうか。

**問2:** RustNote の `Dockerfile` には `ENV DATABASE_URL=/data/rustnote.db` があります。これは、秘密の値をイメージに書いていることになるでしょうか。

**問3:** 例5-4で、`.dockerignore` が無くても、できたイメージに `.env` は入りませんでした。それなら、`.dockerignore` は要らないでしょうか。

### 解答と解説

**問1の解答:**

- 大丈夫ではありません。前に送ったイメージ（と、それを取り込んだ人の手元）には、トークンが残っています。イメージは、作り直しても、前の物が上書きで消えるとは限りません。
- 秘密の値がイメージに入ったと分かったら、**その値は漏れたもの**として扱い、入れ替え（ローテーション）をします。新しいトークンを secrets で渡し、古いトークンを使えなくします。

**問2の解答:**

- なりません。`/data/rustnote.db` は、ローカルのファイルの場所（既定値）で、だれに知られても困りません。本番では、`fly secrets set DATABASE_URL=libsql://…` で上書きします（secrets が `ENV` に勝つ）。
- ただし、secrets を設定し忘れると、この既定値のまま、マシンの中のファイルで動いてしまいます。マシンを入れ替えるたびにデータが消えるので、気づきにくい事故になります（第13巻 UNIT 10 の問2）。

**問3の解答:**

- 要ります。例5-4のとおり、`.dockerignore` が無いと、`.env` は builder の段に入り、ビルドのたびに Docker（Fly.io のビルド用のマシンを含む）へ送られます。builder の段の結果（キャッシュ）は、ビルドしたマシンに残ります。
- さらに、`target/`（数 GB になることもある）や DB のファイルも送らずに済むので、ビルドも速くなります。「できたイメージに入らなければよい」ではなく、「秘密の値は、ビルドに送らない」が守り方です。

### まとめ

- 秘密の値（Turso のトークン）は `fly secrets set` だけに置き、`Dockerfile` の `ENV` と `fly.toml` の `[env]` には、秘密でない値だけを書く。同じ名前なら secrets ＞ `[env]` ＞ `ENV`。
- `ENV` で焼き込んだトークンは、`docker image inspect` と `docker history` で、だれでも読めた。`docker run -e`（Fly.io では secrets）で渡せば、イメージには残らない。漏れたら、作り直しではなく、入れ替える。
- `.dockerignore` が無いと、`.env` は builder の段に入り、ビルドに送られる（できたイメージには入らない）。Turso のトークンの入れ替えは、全部を使えなくする → 新しいトークンを作る → secrets で渡す → 確かめる、の順（短い停止がある）。

## UNIT 06: health check と起動の順番

### この単元のゴール

- RustNote の `GET /health` が何を確かめ、どんなときに 200・503 を返すかを、DB を止めたり動かしたりして確かめられる
- Fly.io のヘルスチェックが失敗したとき、何が起き、何が起きないか（振り分けを止める・マシンは動かし直さない）を、公式のドキュメントにそって言える
- 起動の順番（設定 → 束 → DB → マイグレーション → 待ち受け）のどこで止まると、プロセスが終わり、Fly.io の「動かし直し」（restart policy）に任されるかを説明できる
- `grace_period` を、実際に測った起動の時間から決められる

### たとえ話でつかむ

<img src="images/R12-06_analogy.webp" alt="たとえ話の絵（health check と起動の順番）: お店の開店と、見回りの係を考えます。" style="width: 100%;">

**お店の開店と、見回りの係**を考えます。

- 開店の前に、店長は、決まりの確認 → 看板 → 倉庫を開ける → 棚を整える、の順に準備します。倉庫の鍵が開かなければ、店は開けず、その日はいったん帰ります（プロセスが終わる）。本部は「店が閉まっていたら、少し待って、もう一度開けに行かせる」と決めています（restart policy）。
- 開店のあと、本部の**見回りの係**は、30 秒ごとに「倉庫まで歩いて行けますか」と聞きます（`GET /health`）。倉庫が使えなければ「使えません」（503）と答えます。
- 見回りの係が「使えません」を聞いたら、本部は、その店に**お客さんを案内しなくなります**。でも、店を閉めさせたり、店長を替えたりはしません。倉庫が直れば、また案内を始めます。
- 店を開けた直後は、まだ準備中かもしれないので、見回りは**少し待ってから**始めます（`grace_period`）。

| お店の開店と見回り | RustNote と Fly.io |
|---|---|
| 開店の準備の順番 | `main.rs` の起動の順番（第13巻 UNIT 03） |
| 倉庫の鍵が開かず、いったん帰る | DB に届かず、マイグレーションで止まって、終了コード 1 |
| もう一度開けに行かせる | Machine の restart policy（`on-fail`。5 分で最大 10 回） |
| 見回りの「倉庫まで歩けますか」 | `[[http_service.checks]]` の `GET /health`（DB に `SELECT 1`） |
| 「使えません」と答える | `503 {"status":"unavailable"}` |
| お客さんを案内しなくなる | 失敗しているマシンには、リクエストを振り分けない |
| 開店の直後は待つ | `grace_period = "10s"` |

> **用語:** ヘルスチェック（health check：動いているアプリに、決まった間をおいてリクエストを送り、正しく答えられるかを確かめること。RustNote では `GET /health`）

<!-- -->

> **用語:** sqld（エス・キュー・エル・ディー：libSQL のサーバー。Turso の DB と同じ形（Hrana という HTTP の決まり）で、ネットごしに SQL を受け付ける。この単元では、Turso の代わりに、手元の Docker で動かす）

### 図で理解する

DB が止まったときと、DB が無いまま起動したときの流れです（例6-2・エラーの結果）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0601" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<text x="20" y="22" font-size="13" font-weight="700" fill="#0f172a">① 動いている間に DB が止まった</text>
<rect x="20" y="34" width="150" height="50" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="95" y="56" font-size="11" fill="#047857" text-anchor="middle">/health 200</text>
<text x="95" y="74" font-size="10" fill="#047857" text-anchor="middle">振り分けられる</text>
<rect x="210" y="34" width="150" height="50" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="2"/>
<text x="285" y="56" font-size="11" fill="#b91c1c" text-anchor="middle">DB が止まる → 503</text>
<text x="285" y="74" font-size="10" fill="#b91c1c" text-anchor="middle">振り分けを止める</text>
<rect x="400" y="34" width="150" height="50" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="475" y="56" font-size="11" fill="#047857" text-anchor="middle">DB が戻る → 200</text>
<text x="475" y="74" font-size="10" fill="#047857" text-anchor="middle">また振り分ける</text>
<line x1="170" y1="59" x2="206" y2="59" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0601)"/>
<line x1="360" y1="59" x2="396" y2="59" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0601)"/>
<text x="570" y="52" font-size="10" fill="#475569">プロセスは動いたまま</text>
<text x="570" y="68" font-size="10" fill="#475569">（動かし直さない）</text>
<line x1="20" y1="104" x2="700" y2="104" stroke="#cbd5e1" stroke-width="1"/>
<text x="20" y="128" font-size="13" font-weight="700" fill="#0f172a">② DB が無いまま起動した</text>
<rect x="20" y="140" width="120" height="44" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="80" y="166" font-size="11" fill="#0f172a" text-anchor="middle">設定・束</text>
<rect x="160" y="140" width="150" height="44" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="2"/>
<text x="235" y="160" font-size="11" fill="#b91c1c" text-anchor="middle">マイグレーション</text>
<text x="235" y="176" font-size="10" fill="#b91c1c" text-anchor="middle">失敗 → 終了コード 1</text>
<rect x="330" y="140" width="170" height="44" rx="6" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="415" y="160" font-size="11" fill="#c2410c" text-anchor="middle">restart policy</text>
<text x="415" y="176" font-size="10" fill="#c2410c" text-anchor="middle">on-fail（5 分で最大 10 回）</text>
<rect x="520" y="140" width="180" height="44" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="610" y="160" font-size="11" fill="#047857" text-anchor="middle">DB が来たら起動</text>
<text x="610" y="176" font-size="10" fill="#047857" text-anchor="middle">（手元では 2 回目のあと）</text>
<line x1="140" y1="162" x2="156" y2="162" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0601)"/>
<line x1="310" y1="162" x2="326" y2="162" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0601)"/>
<line x1="500" y1="162" x2="516" y2="162" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0601)"/>
<path d="M415,184 V208 H235 V188" fill="none" stroke="#c2410c" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#ar-12-0601)"/>
<text x="250" y="224" font-size="10" fill="#c2410c">もう一度起動</text>
<rect x="20" y="240" width="680" height="48" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
<text x="34" y="260" font-size="12" fill="#1d4ed8">起動から /health が 200 になるまで、手元では約 0.9 秒。grace_period = "10s" は十分に長い</text>
<text x="34" y="280" font-size="12" fill="#1d4ed8">（Turso までの距離・マイグレーションの数が増えると長くなるので、測ってから決める）</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-11: ヘルスチェックと起動の順番。動いている間の DB の故障は「振り分けを止める」、起動の時の故障は「プロセスが終わって動かし直す」で扱われる</div>
</div>

### まず動かす最小コード

#### 例6-1: sqld につないで起動し、/health が 200 になるまでの時間を測る

Turso の代わりに、手元の Docker で sqld（`ghcr.io/tursodatabase/libsql-server`）を動かし、RustNote（UNIT 02 のイメージ）を、同じ Docker のネットワークの中から `http://sqld:8080` でつなぎました。`http://` はトークンが要らない、手元の sqld 用の形です（第13巻 UNIT 03）。

```powershell
docker network create rn-net
docker run -d --name sqld --network rn-net ghcr.io/tursodatabase/libsql-server:latest
docker run -d --name rn-app --network rn-net -p 18080:8080 -e DATABASE_URL=http://sqld:8080 rustnote:u02
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`docker network`**（Docker）: コンテナ（箱）どうしをつなぐネットワークを作る・見るコマンド。`docker network create rn-net` で作り、同じネットワークの箱どうしは名前で呼び合えます。

<!-- /first-use -->

```text
sqld のイメージ: arm64・latest
```

```text
起動してから /health が 200 になるまで: 約 0.9 秒
/health: 200 {"status":"ok"}
--- RustNote のログ
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
RustNote を起動しました: http://0.0.0.0:8080
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: /health がすること

- `src/routes/health.rs` の `health` は、`app_state(cx).db.ping()` で、DB に `SELECT 1` を送ります。答えが返れば `200 {"status":"ok"}`、返らなければ、ログに `[error] ヘルスチェックで DB に接続できません: …` と書いて、`503 {"status":"unavailable"}` を返します（第13巻 UNIT 07）。
- 「プロセスが動いているか」だけでなく、「DB まで届くか」まで確かめるので、DB が止まったときも、ヘルスチェックで分かります。
- 起動してから 200 になるまでは、約 0.9 秒でした（0.1 秒おきに `/health` を開いて測った）。マイグレーションの3つも、この中に入っています。

### もう一歩: 実務に近い形

#### 例6-2: 動いている間に DB を止め、また動かす

`docker stop sqld` で DB を止めて、`/health` を1秒おきに3回と、トップページを開きました。そのあと `docker start sqld` で動かし直しました。

```text
--- sqld を止めたあと
/health: 503 {"status":"unavailable"}
/health: 503 {"status":"unavailable"}
/health: 503 {"status":"unavailable"}
--- そのときの / （トップページ）: 200
```

```text
--- sqld を動かし直したあと
/health: 200 {"status":"ok"}
--- RustNote のログ（最後の5行）
RustNote を起動しました: http://0.0.0.0:8080
[error] ヘルスチェックで DB に接続できません: Hrana: `http error: `error trying to connect: dns error: failed to lookup address information: Name or service not known``
[error] ヘルスチェックで DB に接続できません: Hrana: `http error: `error trying to connect: dns error: failed to lookup address information: Name or service not known``
[error] ヘルスチェックで DB に接続できません: Hrana: `http error: `error trying to connect: dns error: failed to lookup address information: Name or service not known``
GET / -> 200 OK (18.253476ms)
```

- DB を止めると、`/health` は 503 になりました。ログには、DB の名前（`sqld`）が引けない（`dns error`）という原因が書かれました。止めたコンテナは、ネットワークから消えるからです。
- そのときでも、トップページは 200 でした。ログインしていない人のトップページは DB を使わず、画面の枠の `current_user` も、DB の失敗を「ログインしていない」と同じに扱うからです（第13巻 UNIT 07）。**ページが開けても、DB が使えるとは限りません**。ヘルスチェックの URL を、DB まで確かめる `/health` にしておく理由です。
- DB を動かし直すと、RustNote を動かし直さなくても、`/health` は 200 に戻りました。RustNote は、リクエストのたびに接続を作るからです（第13巻 UNIT 02）。

##### 解説2: Fly.io のヘルスチェックが失敗すると

公式のドキュメントで確かめた、Fly.io の動きです。

- `[[http_service.checks]]` に失敗したマシンは、入口（プロキシ）から「元気でない」とされ、**チェックが通るようになるまで、リクエストを振り分けられません**。
- ただし、チェックの失敗で、マシンが**動かし直されたり止められたりはしません**。プロセスが動いたまま DB だけが使えない、という状態は、例6-2のように、DB が戻れば自然に直ります。
- マシンが1台だけなら、振り分け先が無くなるので、そのあいだ、利用者には、Fly.io の入口からのエラーが返ります。DB が止まらないこと（Turso の側の守り）と、台数（UNIT 09）の両方が要ります。

### よくあるエラーと読み方

#### エラー: DB が動いていないときに、RustNote を起動した

sqld を止めたまま、RustNote を起動しました。

```text
Error: マイグレーションに失敗しました

Caused by:
    0: schema_migrations を準備できません
    1: Hrana: `http error: `error trying to connect: dns error: failed to lookup address information: Name or service not known``
（終了コード: 1）
```

- **何が起きたか:** 起動の順番（設定 → 束 → DB → マイグレーション）のうち、マイグレーションの最初（`schema_migrations` の表を用意する所）で、DB に届かず止まり、終了コード 1 で終わりました。
- **読み方:** `Caused by:` の `0:` と `1:` は、原因の鎖です。`0` が RustNote の言葉（`schema_migrations を準備できません`）、`1` が libsql の言葉（Hrana の HTTP のエラー・名前が引けない）です。下ほど、元の原因に近づきます。
- **Fly.io では:** プロセスが 0 でない終了コードで終わると、Machine の restart policy（`fly deploy` で作ったマシンの既定は `on-fail`）で、動かし直されます。公式のドキュメントによると、5 分のうちに最大 10 回まで試し、それでもだめなら止まったままになります。

Fly.io の `on-fail` の代わりに、Docker の `--restart on-failure:5` で起動し、4 秒たってから sqld を動かしました。

```powershell
docker run -d --name rn-app --network rn-net -p 18080:8080 --restart on-failure:5 -e DATABASE_URL=http://sqld:8080 rustnote:u02
# 4 秒後に
docker start sqld
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`docker start`**（Docker）: 止まっているコンテナを動かすコマンド。

<!-- /first-use -->

```text
/health: 200 {"status":"ok"}
動かし直した回数: 1
--- RustNote のログ
Error: マイグレーションに失敗しました

Caused by:
    0: schema_migrations を準備できません
    1: Hrana: `http error: `error trying to connect: dns error: failed to lookup address information: Name or service not known``
RustNote を起動しました: http://0.0.0.0:8080
```

- 1回失敗して動かし直されたあと、2回目の起動で sqld に届き、起動しました（何回動かし直されるかは、そのときの時間の具合で変わります。前の版で試したときは2回でした）。マイグレーションのログが無いのは、例6-1で、もう適用してあったからです。
- **直し方:** DB が先に動いていることを確かめてから、アプリを出します。Turso はいつも動いている前提ですが、トークンの入れ替え（UNIT 05）や、Turso の障害のときには、この形になります。

### RustNote ではここで使う

- **fly.toml:** `grace_period = "10s"`・`interval = "30s"`・`timeout = "5s"`・`path = "/health"` です（UNIT 04）。手元の起動は約 0.9 秒なので、10 秒の待ちは十分です。
- **起動の順番:** 設定・束の失敗は DB に触る前に止まり（第13巻 UNIT 03・本巻 UNIT 01）、DB の失敗はマイグレーションで止まります。どれも終了コード 1 なので、Fly.io の restart policy に任されます。
- **改善点:** `PORT` がおかしいときは、DB を作ってから止まります（第13巻 UNIT 03。直し方は第13巻の総合演習2）。

### 練習問題

**問1:** 例6-2で、DB が止まっている間も、トップページは 200 でした。もし `fly.toml` のヘルスチェックの `path` を `/`（トップページ）にしていたら、どうなるでしょうか。

**問2:** 起動に 15 秒かかるアプリで、`grace_period = "10s"` のままにすると、何が起きるでしょうか。

**問3:** `/health` で、DB に `SELECT 1` を送るのは、良いことばかりでしょうか。困る場面を考えてください。

### 解答と解説

**問1の解答:**

- DB が止まっていても、ヘルスチェックは通り続けます。Fly.io の入口は、そのマシンに振り分け続け、ログインやノートの一覧（DB を使うページ）は、500 になります。DB の故障に、ヘルスチェックでは気づけません。
- ヘルスチェックの URL は、アプリが本当に仕事をできるか（RustNote なら DB まで届くか）を確かめる物にします。

**問2の解答:**

- 起動の途中の 10 秒の時点で、最初のチェックが送られ、まだ待ち受けていないので失敗します。失敗したマシンには振り分けられないので、起動が終わってチェックが通るまで、そのマシンは使われません。deploy の確かめ方によっては、新しい版が「元気でない」とみなされ、公開が止まることもあります。
- `grace_period` は、測った起動の時間に、余裕を足して決めます。RustNote は約 0.9 秒でしたが、Turso までの距離やマイグレーションの数で変わるので、公開したあとのログ（`fly logs`。UNIT 08）でも確かめます。

**問3の解答（例）:**

- 30 秒ごとに、マシンの台数ぶんの問い合わせが DB に届きます。Turso は、読んだ行や問い合わせの数で費用が決まる面があるので、台数が多いと、ヘルスチェックだけで問い合わせが増えます（UNIT 09）。
- DB が一時的に遅いだけで、`timeout`（5 秒）を超えると、全部のマシンが一度に「元気でない」になり、だれにも振り分けられなくなることがあります。DB の故障のときに、アプリ全体を止める方が良いか、DB を使わないページだけでも出す方が良いかは、アプリによって決めます。RustNote は、DB が無いと何もできないので、DB まで確かめています。

### まとめ

- RustNote の `/health` は、DB に `SELECT 1` をして、届けば 200、届かなければ 503 とログ。手元の sqld で試すと、起動から 200 まで約 0.9 秒、DB を止めると 503（トップページは 200 のまま）、DB を戻すと、動かし直さずに 200 に戻った。
- Fly.io は、ヘルスチェックに失敗したマシンには振り分けないが、動かし直しはしない。プロセスが終了コード 1 で終わったときは、restart policy（`on-fail`。5 分で最大 10 回）で動かし直す。
- DB が無いまま起動すると、マイグレーションで止まって終了コード 1。`--restart on-failure` では、DB が来たところで起動できた。`grace_period` は、測った起動の時間に余裕を足して決める。

## UNIT 07: migration を出す順番と release command

### この単元のゴール

- RustNote が起動のたびにマイグレーションをかける作りのままで、何台ものマシンが同時に起動すると何が起きるかを、手元で確かめられる
- Fly.io の `release_command`（公開の前に、新しいイメージで1回だけ動かすコマンド）のしくみを、公式のドキュメントにそって説明し、RustNote に「マイグレーションだけをして終わる」動かし方を足して、その形を手元で確かめられる
- 「足すだけ」のマイグレーションと「名前を変える・消す」マイグレーションで、古い版のコードが動き続けられるかの違いを、実際に動かして言える
- 新しい列や表を、古い版を壊さずに出す順番（広げてから、縮める）を説明できる

### たとえ話でつかむ

<img src="images/R12-07_analogy.webp" alt="たとえ話の絵（migration を出す順番と release command）: 新しいお店の、棚の入れ替えを考えます。" style="width: 100%;">

**新しいお店の、棚の入れ替え**を考えます。

- 開店の朝、店員が3人、同時に来て、それぞれ「棚を組み立てる係」の紙を見て、同時に棚を組み立て始めました。2人目は、組み立てようとした棚が、もう1人目の手で置かれていたので、「もうあります」と言って、帰ってしまいました（起動のたびのマイグレーション）。
- そこで、**段取り係**を1人決めて、開店の前に、棚の組み立てだけを済ませてもらいます。店員たちは、そのあとで来て、もう組み立て終わった棚を使うだけです（release command）。
- 棚を**足す**だけなら、まだ古い手順書を持っている店員も、知らない棚を気にせず、いつもどおり働けます。
- ところが、棚の**名前を付け替える**と、古い手順書の「本の棚に置く」が、どの棚か分からなくなり、仕事ができません。
- 名前を替えたいときは、まず新しい名前の棚を**足して**、両方に置くようにし、全員の手順書を新しくしてから、古い棚を**片付けます**（広げてから、縮める）。

| 棚の入れ替え | RustNote と Fly.io |
|---|---|
| 店員それぞれが組み立てる | 起動のたびに `db::migrate`（`main.rs`） |
| 「もうあります」と帰る | `table users already exists` で、終了コード 1（例7-1） |
| 段取り係 | `fly.toml` の `[deploy] release_command` |
| 棚の組み立てだけを済ませる | `rustnote --migrate-only`（この単元で足した動かし方） |
| 棚を足す | `ALTER TABLE … ADD COLUMN`（古い版も動く。例7-3） |
| 名前の付け替え | `ALTER TABLE … RENAME COLUMN`（古い版が 500。エラー） |
| 広げてから、縮める | expand / contract の順番 |

> **用語:** release command（リリースコマンド：Fly.io で、新しい版のマシンを入れ替える前に、新しいイメージで1回だけ動かすコマンド。マイグレーションを、ここで済ませる）

<!-- -->

> **用語:** expand / contract（エクスパンド・コントラクト：DB の形を変えるとき、まず新しい列や表を足し（広げる）、全部のコードが新しい形を使うようになってから、古い物を消す（縮める）、という2段階の進め方）

### 図で理解する

起動のたびにマイグレーションをかける形と、release command の形の違いです（例7-1・例7-2の結果）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 290" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0701" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<text x="20" y="22" font-size="13" font-weight="700" fill="#0f172a">① 起動のたびに migrate（今の RustNote）</text>
<rect x="20" y="34" width="150" height="40" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="2"/>
<text x="95" y="52" font-size="11" fill="#b91c1c" text-anchor="middle">1台目: 0001 で失敗</text>
<text x="95" y="67" font-size="10" fill="#b91c1c" text-anchor="middle">already exists・終了</text>
<rect x="20" y="82" width="150" height="40" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="95" y="106" font-size="11" fill="#047857" text-anchor="middle">2台目: 3つを適用・200</text>
<rect x="20" y="130" width="150" height="40" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="2"/>
<text x="95" y="148" font-size="11" fill="#b91c1c" text-anchor="middle">3台目: 0001 で失敗</text>
<text x="95" y="163" font-size="10" fill="#b91c1c" text-anchor="middle">already exists・終了</text>
<rect x="200" y="34" width="120" height="136" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="260" y="98" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">同じ DB</text>
<text x="260" y="118" font-size="10" fill="#475569" text-anchor="middle">（sqld）</text>
<line x1="170" y1="54" x2="196" y2="70" stroke="#475569" stroke-width="1.5" marker-end="url(#ar-12-0701)"/>
<line x1="170" y1="102" x2="196" y2="102" stroke="#475569" stroke-width="1.5" marker-end="url(#ar-12-0701)"/>
<line x1="170" y1="150" x2="196" y2="134" stroke="#475569" stroke-width="1.5" marker-end="url(#ar-12-0701)"/>
<text x="380" y="22" font-size="13" font-weight="700" fill="#0f172a">② release command で先に1回</text>
<rect x="380" y="34" width="320" height="40" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="540" y="52" font-size="11" fill="#1d4ed8" text-anchor="middle">rustnote --migrate-only（新しいイメージで1回）</text>
<text x="540" y="67" font-size="10" fill="#1d4ed8" text-anchor="middle">4つを適用・終了コード 0</text>
<rect x="380" y="100" width="100" height="40" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="430" y="124" font-size="11" fill="#047857" text-anchor="middle">1台目 200</text>
<rect x="490" y="100" width="100" height="40" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="540" y="124" font-size="11" fill="#047857" text-anchor="middle">2台目 200</text>
<rect x="600" y="100" width="100" height="40" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="650" y="124" font-size="11" fill="#047857" text-anchor="middle">3台目 200</text>
<line x1="540" y1="74" x2="540" y2="96" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0701)"/>
<text x="380" y="166" font-size="11" fill="#475569">そのあとの起動では、もう適用済みなので、何もしない</text>
<rect x="20" y="194" width="680" height="84" rx="6" fill="#fff7ed" stroke="#f97316" stroke-width="1.5"/>
<text x="34" y="216" font-size="12" font-weight="700" fill="#c2410c">古い版と新しい DB（例7-3・エラー）</text>
<text x="34" y="240" font-size="12" fill="#0f172a">足すだけ（ADD COLUMN pinned）→ 古い v1 も、登録・作成・一覧が動く</text>
<text x="34" y="264" font-size="12" fill="#b91c1c">名前を変える（RENAME COLUMN body TO content）→ 古い v1 は、作成も一覧も 500</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-12: マイグレーションを出す順番。起動のたびにかけると、同時に起動したマシンがぶつかる。先に1回だけかけ、DB の形は「足すだけ」で変えると、古い版も動き続けられる</div>
</div>

### まず動かす最小コード

#### 例7-1: 空の DB に、3台を同時に起動する

手元の Docker で sqld を動かし（UNIT 06）、Windows の release の RustNote（教材のまま。v1）を、ポートを変えて3つ、同時に起動しました。どれも同じ sqld（`http://127.0.0.1:18081`）につなぎ、起動のときにマイグレーションをかけます。

```text
--- 3台のうちの 1 台目（ポート 18011）:/health 000
Error: マイグレーションに失敗しました

Caused by:
    0: マイグレーション 0001_users に失敗しました
    1: Hrana: `api error: `SQL input error: table users already exists (at offset 271)``
--- 3台のうちの 2 台目（ポート 18012）:/health 200
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
RustNote を起動しました: http://127.0.0.1:18012
--- 3台のうちの 3 台目（ポート 18013）:/health 000
Error: マイグレーションに失敗しました

Caused by:
    0: マイグレーション 0001_users に失敗しました
    1: Hrana: `api error: `SQLite error: table users already exists``
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: なぜ、ぶつかったのか

- RustNote の `db::migrate` は、①適用済みの版を `schema_migrations` から読み、②まだの版を、1つずつトランザクションの中で適用します（第13巻 UNIT 02）。
- 3台が同時に①をすると、どれも「まだ何も適用されていない（か、途中まで）」と読みます。そのあと、②で同じ `CREATE TABLE …`（今回は `0001_users` の `CREATE TABLE users`）を実行しようとし、先に済ませた1台以外は、`table users already exists` で失敗します。トランザクションは、1つの版を「全部か、無しか」にはしてくれますが、ほかのマシンと「だれがやるか」を決めてはくれません。
- 1台目と3台目は、終了コード 1 で終わりました。Fly.io なら、restart policy で動かし直され（UNIT 06）、2回目には適用済みなので起動できます。今回はたまたま無事に済みますが、マイグレーションが「途中まで動いて失敗すると困る」種類（データを書き換える物）だと、危険です。
- 2台目が、3つの版を全部適用して起動しました。前の版で試したときは、2台目だけが `0002_notes` で失敗し、3台目は、ほかの2台より少し遅れて①をしたので、もう適用済みと読み、何もせずに起動しました（問1）。どれが失敗するかは、毎回の動くタイミングしだいです。

### もう一歩: 実務に近い形

#### 例7-2: マイグレーションだけをして終わる動かし方を足し、release command の形で試す

Fly.io の `release_command` は、公式のドキュメントによると、次のように動きます。

- 新しいイメージから、一時的なマシンを作り、公開のたびに1回だけ動かす（`CMD` の代わりに、このコマンドを動かす）。
- 0 でない終了コードで終わったら、**公開を止める**（古い版のマシンは、そのまま動き続ける）。
- secrets と環境変数は受け取り、ネットにもつながる。ただし、**volume は付かない**（一時的なマシンのファイルは残らない）。時間の上限は、既定で 5 分。

RustNote の DB は Turso（ネットの向こう）なので、`release_command` でマイグレーションをかけられます（`/data` のローカルの DB では、volume が付かないので使えません）。ところが、今の RustNote には「マイグレーションだけをして終わる」動かし方がありません。教材のコードのコピーの `src/main.rs` に、`--migrate-only` を足しました（v2）。

```diff
--- a/src/main.rs
+++ b/src/main.rs
@@ -25,6 +25,18 @@
 
     let config = Config::from_env().context("設定を読み込めませんでした")?;
 
+    // `rustnote --migrate-only` は、マイグレーションだけをして終わる（Fly.io の release_command 用）
+    if std::env::args().any(|arg| arg == "--migrate-only") {
+        let db = Db::open(&config)
+            .await
+            .with_context(|| format!("DB（{}）を開けませんでした", config.database_url))?;
+        let applied = db::migrate(&db)
+            .await
+            .context("マイグレーションに失敗しました")?;
+        eprintln!("マイグレーションだけを行いました（新しく適用: {applied:?}）");
+        return Ok(());
+    }
+
     // `topcoat asset bundle`（または `topcoat dev`）が実行ファイルの隣に作る assets/ を読む。
     // 無ければ DB に触る前に止める
     let assets = AssetBundle::load().context(
```

`fly.toml` には、次のように書きます（この巻では Fly.io に公開しない）。

```toml
[deploy]
  # 新しい版のマシンを入れ替える前に、新しいイメージで1回だけ、マイグレーションをかける
  release_command = "/app/rustnote --migrate-only"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`[deploy]`**（設定ファイル（TOML））: `fly.toml` の `[deploy]` は、公開（deploy）のしかたの見出しです。
> - **`release_command =`**（設定ファイル（TOML））: `release_command = "/app/rustnote --migrate-only"` は、新しい版を動かす前に、1 回だけ動かすコマンドです。ここでは、データベースの表を新しい形にします（マイグレーション）。失敗したら、新しい版に切りかえません。

<!-- /first-use -->

手元では、空の sqld に、まず `rustnote --migrate-only` を1回動かし（release command の代わり）、そのあと3台を同時に起動しました。v2 には、足すだけのマイグレーション `0004_pinned`（例7-3）も入れてあります。

```text
v1 の rustnote.exe の SHA-256（先頭 16 文字）: 55a7bdfc3ea25fea
v2 の rustnote.exe の SHA-256（先頭 16 文字）: ebc599a3b9ade86a
v3 の rustnote.exe の SHA-256（先頭 16 文字）: 288f7266c57cd282
```

```text
--- release command（rustnote --migrate-only）
マイグレーションだけを行いました（新しく適用: ["0001_users", "0002_notes", "0003_sessions", "0004_pinned"]）
（終了コード: 0）
--- 1 台目（ポート 18011）: /health 200
RustNote を起動しました: http://127.0.0.1:18011
--- 2 台目（ポート 18012）: /health 200
RustNote を起動しました: http://127.0.0.1:18012
--- 3 台目（ポート 18013）: /health 200
RustNote を起動しました: http://127.0.0.1:18013
```

- `--migrate-only` は、4つの版を適用して、終了コード 0 で終わりました。待ち受けもせず、アセットの束も読みません。
- そのあとの3台は、どれもマイグレーションのログを出さず（適用済み）、3台とも `/health` が 200 でした。ぶつかる所がありません。
- 起動のときの `db::migrate` は残してあるので、手元の開発（`topcoat dev`）では、今までどおり自動でかかります。本番では、release command が先に済ませているので、何もしません。

#### 例7-3: 足すだけのマイグレーションのあとで、古い版を動かす

v2 のマイグレーション `0004_pinned` は、ノートに列を1つ足します。

```sql
-- 0004: ノートに「ピン留め」の列を足す（足すだけ。古い版のコードは、この列を知らなくても動く）
ALTER TABLE notes ADD COLUMN pinned INTEGER NOT NULL DEFAULT 0 CHECK (pinned IN (0, 1));
```

空の sqld で v2 を起動して登録とノートの作成をし、止めてから、同じ DB で古い v1（教材のまま）を動かしました。

```text
--- v2（0004_pinned を当てる）
登録 303・ノートの作成 303・一覧 200
--- そのあと v1（教材のまま）を、同じ DB で動かす
登録 409（もう登録済みならログイン: 303）・ノートの作成 303・一覧 200
POST /login -> 303 See Other (80.3699ms)
POST /notes -> 303 See Other (9.4613ms)
GET /notes -> 200 OK (31.3875ms)
```

- v1 は、`pinned` の列を知りませんが、登録（同じメールなので 409 で、ログインは 303）・ノートの作成・一覧が、全部動きました。v1 の `INSERT` は `pinned` を書かないので、既定値の 0 が入ります。
- しかも、v1 の `db::migrate` は、自分の知らない版（`0004_pinned`）が `schema_migrations` にあっても、気にせず起動します（第13巻 UNIT 02）。だから、v2 を出したあとで v1 に戻しても（UNIT 10）、動きます。

### よくあるエラーと読み方

#### エラー: 名前を変えるマイグレーションのあとで、古い版を動かした

v3 には、本文の列の名前を `body` から `content` に変えるマイグレーションを入れました（ここでは、マイグレーションの影響を見るためだけの版で、コードの直しは省いています）。

```sql
-- 0004: 本文の列の名前を body から content に変える（古い版のコードは body を探して失敗する）
ALTER TABLE notes RENAME COLUMN body TO content;
```

空の sqld で v3 を起動して `0004_rename_body` を当て、止めてから、同じ DB で古い v1 を動かしました。

```text
--- v3（0004_rename_body を当てる）
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
マイグレーションを適用しました: 0004_rename_body
--- そのあと v1（教材のまま）を、同じ DB で動かす
登録 303・ノートの作成 500・一覧 500
--- v1 のログ
[error] サーバーの中でエラーが起きました <- DB の操作に失敗しました <- Hrana: `stream error: `Error { message: "SQLite error: table notes has no column named body", code: "SQLITE_UNKNOWN" }``
POST /notes -> 500 Internal Server Error (7.5069ms)
[error] サーバーの中でエラーが起きました <- DB の操作に失敗しました <- Hrana: `stream error: `Error { message: "SQL input error: no such column: body (at offset 79)", code: "SQL_INPUT_ERROR" }``
GET /notes -> 500 Internal Server Error (8.1759ms)
```

- **何が起きたか:** v1 は、登録はできましたが（`users` の表は変わっていない）、ノートの作成と一覧が 500 になりました。ログには、`table notes has no column named body`（`body` という列が無い）と `no such column: body` が出ています。v1 の SQL は、`body` の列を使うからです。
- **なぜ困るか:** Fly.io の公開は、ふつう、マシンを順番に入れ替えます（rolling）。release command で `0004_rename_body` を当てた瞬間から、まだ入れ替わっていない古いマシンが、全部 500 を返し始めます。前の版に戻しても（UNIT 10）、DB は戻らないので、直りません。
- **直し方（広げてから、縮める）:**
  1. **広げる:** `content` の列を**足す**マイグレーションを出し、新しい版のコードは、`body` と `content` の両方に書く。古い版も動く。
  2. **写す:** 前からあるノートの `body` を、`content` に写す。
  3. **読む所を替える:** 次の版で、読むのを `content` に替える。
  4. **縮める:** すべてのマシンが新しい版になり、もう戻さないと決めてから、最後の版で `body` を消す。

### RustNote ではここで使う

- **今の形:** RustNote は、起動のたびに `db::migrate` をかけます。マシンが1台で、`min_machines_running = 0`（UNIT 04）なら、ぶつかることはまずありません。台数を増やすとき（UNIT 09）は、例7-2のような、マイグレーションだけをする動かし方と release command を用意します。
- **改善点（この単元で見つかったこと）:** 同時に起動すると、マイグレーションがぶつかります（例7-1）。`--migrate-only` の動かし方がありません（教材のコードは変えず、コピーで試しました）。
- **マイグレーションの書き方:** 新しい版を出すときは、「古い版のコードが、新しい DB の形でも動くか」を、例7-3とエラーの例のように確かめてから出します。

### 練習問題

**問1:** 前の版で例7-1を試したときは、2台目だけが、`0001_users` ではなく `0002_notes` で失敗しました（1台目と3台目は起動）。どんな順番で起きたと考えられるでしょうか。

**問2:** release command が失敗して、公開が止まりました。DB と、動いているマシンは、どうなっているでしょうか。

**問3:** マイグレーションの SQL を `CREATE TABLE IF NOT EXISTS notes …` にすれば、例7-1のぶつかりは無くなるでしょうか。

### 解答と解説

**問1の解答（考えられる順番）:**

- 2台目が `schema_migrations` を読んだとき、1台目は、もう `0001_users` を確定させていて、`0002_notes` は、まだ確定していなかったと考えられます。2台目は `0001` を飛ばし、`0002` の `CREATE TABLE notes` を実行しましたが、その直前に、1台目の `0002` が確定していて、ぶつかりました。
- 今回（例7-1）は、3台とも「まだ何も無い」と読み、2台目が先に `0001_users` を確定させたので、ほかの2台は `0001_users` でぶつかったと考えられます。
- どの版でぶつかるかは、毎回の動くタイミングしだいです。「たまたま」で結果が変わること自体が、問題の印です。

**問2の解答:**

- 公開は止まり、古い版のマシンは、そのまま動き続けます（公式のドキュメント）。新しい版のマシンは作られません。
- DB は、どこまで適用されたかによります。RustNote の `db::migrate` は、1つの版ずつトランザクションの中で適用するので、失敗した版は取り消され、その前の版までは確定しています（第13巻 UNIT 02）。足すだけのマイグレーションなら、古い版は、確定した分の形でも動きます（例7-3）。直してから、もう一度公開します。

**問3の解答:**

- `CREATE TABLE` のぶつかりは無くなりますが、それだけでは足りません。2台が同じ版を適用すると、そのあとの `INSERT INTO schema_migrations` が、主キー（`version`）の重なりで失敗します。`ALTER TABLE … ADD COLUMN` のように、`IF NOT EXISTS` を付けられない SQL もあります。
- 「1回だけ・1台だけが、マイグレーションをかける」ようにするのが、確実な方法です。release command（例7-2）か、DB の中でロック（だれがやるかの札）を取る方法があります。

### まとめ

- RustNote は起動のたびに `db::migrate` をかけるので、空の DB に3台を同時に起動すると、2台が `table users already exists` で終了コード 1 になった（どれが、いくつ失敗するかはタイミングしだい。前の版のときは、1台が `table notes already exists` で失敗した）。
- Fly.io の `release_command` は、新しいイメージで公開のたびに1回だけ動き、失敗すれば公開を止める（volume は無いので、Turso のように外の DB 向け）。コピーに `--migrate-only` を足し、先に1回かけてから3台を起動すると、ぶつからなかった。
- 足すだけのマイグレーション（`ADD COLUMN`）なら古い版も動き、名前を変える（`RENAME COLUMN`）と古い版は 500。DB の形は、広げてから縮める順番で変える。

## UNIT 08: deploy・ログ・動作の確かめ・独自ドメイン

### この単元のゴール

- `fly deploy` がすること（イメージを決める・マシンを順番に入れ替える・起動の直後を見張る）を、公式のドキュメントにそって説明できる（この巻では実行しない）
- 公開したあとに「本当に動いているか」を、決まった順番で確かめるスモークテストを作り、手元のコンテナで、正しい公開と壊れた公開の両方に試せる
- RustNote のアクセスログを読んで、スモークテストの1つ1つのリクエストを見つけられる
- 独自ドメインを使う手順（`fly certs add`・DNS のレコード・証明書）を説明できる

### たとえ話でつかむ

<img src="images/R12-08_analogy.webp" alt="たとえ話の絵（deploy・ログ・動作の確かめ・独自ドメイン）: 新しい自動販売機を、駅に置くところを考えます。" style="width: 100%;">

**新しい自動販売機を、駅に置く**ところを考えます。

- 置いたら、まず**電源が入っているか**（`/health`）、**表の見本が光っているか**（トップページ）を見ます。
- それだけでは足りません。実際に**お金を入れて、ボタンを押し、品物が出てくるか**（登録・ノートの作成・表示）まで、1回やってみます。これがスモークテストです。
- 確かめる順番と、合格の基準（どのボタンで、何が出れば良いか）は、**紙に書いて**おき、だれがやっても同じ確かめになるようにします。
- 販売機の**記録**（アクセスログ）には、いつ・どのボタンが押され・何が出たかが残っています。確かめの1回1回を、記録の中に見つけられます。
- 駅の名前（`アプリ名.fly.dev`）のほかに、**自分のお店の看板**（独自ドメイン）を掲げることもできます。看板には、正しい店だという**証明書**が要ります。

| 自動販売機 | RustNote の公開 |
|---|---|
| 置く | `fly deploy`（この巻では実行しない） |
| 電源と見本 | `GET /health`・`GET /` |
| お金を入れて品物が出るか | 登録 → 一覧 → 作成 → 作ったノートを開く → ログアウト |
| 紙に書いた確かめの順番 | スモークテストのスクリプト（`smoke.ps1`） |
| 販売機の記録 | アクセスログ（`docker logs`・Fly.io では `fly logs`） |
| 自分のお店の看板と証明書 | 独自ドメイン（`fly certs add`・DNS・Let's Encrypt） |

> **用語:** スモークテスト（smoke test：公開した直後に、大事な使い方をひととおり、本物の URL で試すこと。機械に電源を入れて、煙が出ないかを見ることから、こう呼ぶ）

<!-- -->

> **用語:** 独自ドメイン（自分で持っているドメイン（例: `notes.example.com`）で、アプリを開けるようにすること。DNS のレコードで、名前を Fly.io のアプリに向ける）

### 図で理解する

公開してから、確かめ終わるまでの流れです。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 270" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-0801" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="10" y="20" width="160" height="90" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="90" y="44" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="middle">fly deploy</text>
<text x="22" y="66" font-size="10" fill="#1d4ed8">イメージを決める</text>
<text x="22" y="82" font-size="10" fill="#1d4ed8">（Dockerfile から作る）</text>
<text x="22" y="98" font-size="10" fill="#1d4ed8">release command（UNIT 07）</text>
<rect x="200" y="20" width="160" height="90" rx="8" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="280" y="44" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">rolling で入れ替え</text>
<text x="212" y="66" font-size="10" fill="#c2410c">1台ずつ新しい版に</text>
<text x="212" y="82" font-size="10" fill="#c2410c">起動の直後 10 秒ほど見張る</text>
<text x="212" y="98" font-size="10" fill="#c2410c">（落ち続けたら止める）</text>
<rect x="390" y="20" width="150" height="90" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="465" y="44" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">ヘルスチェック</text>
<text x="402" y="66" font-size="10" fill="#047857">30 秒ごとに /health</text>
<text x="402" y="82" font-size="10" fill="#047857">通ったマシンに</text>
<text x="402" y="98" font-size="10" fill="#047857">振り分け（UNIT 06）</text>
<rect x="570" y="20" width="140" height="90" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="640" y="44" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">スモークテスト</text>
<text x="582" y="66" font-size="10" fill="#0f172a">本物の URL で</text>
<text x="582" y="82" font-size="10" fill="#0f172a">7つを順に</text>
<text x="582" y="98" font-size="10" fill="#0f172a">→ OK か NG か</text>
<line x1="170" y1="65" x2="196" y2="65" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0801)"/>
<line x1="360" y1="65" x2="386" y2="65" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0801)"/>
<line x1="540" y1="65" x2="566" y2="65" stroke="#475569" stroke-width="2" marker-end="url(#ar-12-0801)"/>
<rect x="10" y="140" width="700" height="114" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>
<text x="24" y="162" font-size="12" font-weight="700" fill="#0f172a">スモークテストの7つ（例8-1）</text>
<text x="24" y="186" font-size="11" fill="#0f172a">① GET /health 200　② GET / 200　③ POST /signup 303（新しいメール）　④ GET /notes 200</text>
<text x="24" y="208" font-size="11" fill="#0f172a">⑤ POST /notes 303　⑥ GET 作ったノート 200（⑤の Location）　⑦ POST /logout 303</text>
<text x="24" y="234" font-size="11" fill="#b91c1c">/health だけでは分からない故障（ログイン・保存・表示）も、⑥まで通れば、ひととおり動いている</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-13: 公開から確かめまで。Fly.io の見張り（起動の直後とヘルスチェック）のあとに、本物の使い方をひととおり試す</div>
</div>

### まず動かす最小コード

#### fly deploy がすること（この巻では実行しない）

公式のドキュメントで確かめた、`fly deploy` の動きです。

- **イメージを決める:** `--image` か `fly.toml` の `[build]` の指定、なければ `Dockerfile` から作ります。RustNote は `[build] dockerfile = "Dockerfile"`（UNIT 02・04）です。
- **release command:** `fly.toml` に `[deploy] release_command` があれば、マシンを入れ替える前に1回動かし、失敗すれば止めます（UNIT 07）。
- **入れ替え方（strategy）:** 既定は `rolling` で、マシンを1台ずつ新しい版にし、1台が成功してから次に進みます。ほかに、`canary`（1台だけ試してから）・`immediate`（全部いっぺんに）・`bluegreen`（新しいマシンを横に並べ、全部のヘルスチェックが通ってから切り替える）があります。
- **起動の直後の見張り（smoke checks）:** 新しいマシンが起動してから 10 秒ほど見張り、0 でない終了コードで落ち続けるなら、公開を止めます。RustNote の起動の失敗（設定・束・DB。UNIT 06）は、ここで止まります。

```powershell
# RustNote のフォルダで（この巻では実行しない。Fly.io のアカウントでのログインが要る）
fly deploy                # Dockerfile からイメージを作り、rolling で入れ替える
fly status                # マシンと、ヘルスチェックの状態を見る
fly logs                  # マシンのログ（RustNote のアクセスログなど）を見る
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`fly deploy`**（Fly.io）: アプリを作って（Docker のイメージ）、Fly.io に公開するコマンド。新しい版に、少しずつ入れかえます（第12巻）。
> - **`fly status`**（Fly.io）: Fly.io のアプリのマシンの状態と、ヘルスチェック（元気か）の結果を見るコマンド。
> - **`fly logs`**（Fly.io）: Fly.io で動いているアプリのログ（動作の記録）を見るコマンド。

<!-- /first-use -->

#### 例8-1: スモークテストを作る

公開したあとに動かす、スモークテストの PowerShell のスクリプトです。Fly.io の代わりに、手元のコンテナ（UNIT 02 のイメージ）に試しました。

> **▼ このコードがやること（先に日本語で）:** 渡された URL（`-Base`）に、`curl.exe` で7つのリクエストを順に送り、期待した状態コードかを、1行ずつ OK・NG で表示します。クッキーは一時ファイル（`New-TemporaryFile`）に入れて、登録のあとのリクエストに持ち回ります。登録には、毎回違うメール（日時入り）を使います。ノートを作ったら、303 の行き先（`redirect_url`）を開きます。1つでも NG なら、終了コード 1 で終わります。

```powershell
# 公開したあとの動作の確かめ（スモークテスト）。
# 使い方: powershell -File smoke.ps1 -Base https://あなたのアプリ.fly.dev
# 見るもの: /health・トップ・登録・一覧・ノートの作成と表示・ログアウト。1つでもだめなら終了コード 1
param([string]$Base = "http://127.0.0.1:8080")

$ErrorActionPreference = "Stop"
# 日本語の表示が文字化けしないよう、出力を UTF-8 にする
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$jar = New-TemporaryFile
$failed = 0
$email = "smoke-$(Get-Date -Format 'yyyyMMddHHmmss')@example.com"

# 1つ確かめて、結果を1行で表示する（表示は Write-Host。関数の戻り値は curl の結果だけにする）
function Check([string]$Name, [string]$Expected, [string[]]$CurlArgs) {
    $out = & curl.exe -s -o NUL -w "%{http_code} %{redirect_url}" -b $jar.FullName -c $jar.FullName @CurlArgs
    $code = ($out -split " ")[0]
    if ($code -eq $Expected) {
        Write-Host "OK   $Name（$code）"
    } else {
        Write-Host "NG   $Name（期待 $Expected・実際 $code）"
        $script:failed++
    }
    return $out
}

Check "GET /health" "200" @("$Base/health") | Out-Null
Check "GET /（トップ）" "200" @("$Base/") | Out-Null
$form = "email=$([uri]::EscapeDataString($email))&password=correct+horse+battery&password_confirm=correct+horse+battery"
Check "POST /signup（登録）" "303" @("-d", $form, "$Base/signup") | Out-Null
Check "GET /notes（一覧）" "200" @("$Base/notes") | Out-Null
$created = Check "POST /notes（作成）" "303" @("-d", "title=smoke&body=ok", "$Base/notes")
$url = ($created -split " ")[1]
if ($url) { Check "GET 作ったノート" "200" @($url) | Out-Null }
Check "POST /logout" "303" @("-X", "POST", "$Base/logout") | Out-Null

Remove-Item $jar
if ($failed -gt 0) {
    Write-Output "だめだった数: $failed"
    exit 1
}
Write-Output "全部 OK"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`param`**（PowerShell）: PowerShell のスクリプトが受け取る引数を決める書き方。`param([string]$Base = "http://…")` は、`-Base` で渡せる文字列の引数で、渡さなければ既定値になります。
> - **`New-TemporaryFile`**（PowerShell）: 一時的に使う、空のファイルを作るコマンド（作ったファイルの情報を返す）。テストでクッキーをためておく場所などに使い、使い終わったら `Remove-Item` で消します。
> - **`$ErrorActionPreference`**（PowerShell）: `$ErrorActionPreference = "Stop"` は、「エラーが起きたら、そこでスクリプトを止める」という設定です。付けないと、エラーが起きても次の行へ進んでしまいます（`.exe` のコマンドの失敗は止まらないので、`$LASTEXITCODE` も調べます）。
> - **`@名前`**（PowerShell）: `コマンド @CurlArgs` のように、`$` の代わりに `@` を付けて変数を渡すと、変数に入れた並び（や表）の中身を、引数としてばらして渡せます（スプラッティング）。
> - **`param( … )`**（PowerShell）: スクリプトの最初に書く `param([string]$Base = "http://…")` は、「このスクリプトが受け取る引数」の決まりです。`.\smoke.ps1 -Base http://…` のように、名前を付けて渡せます。`=` の右は、渡さなかった時の値です。

<!-- /first-use -->

```powershell
docker run -d --name rn-u08 -p 18080:8080 rustnote:u02
powershell -NoProfile -ExecutionPolicy Bypass -File smoke.ps1 -Base http://127.0.0.1:18080
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`powershell -NoProfile`**（PowerShell）: `-NoProfile` は、プロフィール（起動するたびに動く、自分用の設定のスクリプト）を読まずに起動する指定です。どのパソコンでも同じ動きになります。

<!-- /first-use -->

```text
OK   GET /health（200）
OK   GET /（トップ）（200）
OK   POST /signup（登録）（303）
OK   GET /notes（一覧）（200）
OK   POST /notes（作成）（303）
OK   GET 作ったノート（200）
OK   POST /logout（303）
全部 OK
（終了コード: 0）
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: スモークテストの作り方

- **本物の使い方を、ひととおり:** `/health` は「DB まで届くか」しか見ません（UNIT 06）。登録（Argon2・セッション）・作成（入力の検査・DB への書き込み）・表示（エスケープ・CSS の URL）は、実際に使って初めて分かります。
- **毎回違うメール:** 同じメールで2回目を試すと、409（登録済み）になります（第13巻 UNIT 07）。本番の DB に、確かめ用のユーザーとノートが残るので、確かめ用と分かる名前（`smoke-…@example.com`）にしておきます。消し方も、決めておきます。
- **リダイレクトは追いかけない:** `curl.exe` に `-L` を付けないので、303 は 303 のまま確かめられます。行き先は `%{redirect_url}` で受け取り、⑥で開いています。
- **表示は `Write-Host`:** PowerShell の関数の中で `Write-Output` を使うと、その文字が関数の戻り値に混ざってしまいます。結果の行は `Write-Host` で表示し、戻り値は `curl.exe` の結果だけにしています。

##### 解説2: アクセスログで、確かめを見つける

スモークテストのあとの、コンテナのログです（Fly.io では `fly logs` で見られる、同じ標準エラー出力）。

```text
マイグレーションを適用しました: 0001_users
マイグレーションを適用しました: 0002_notes
マイグレーションを適用しました: 0003_sessions
RustNote を起動しました: http://0.0.0.0:8080
GET / -> 200 OK (1.8318ms)
POST /signup -> 303 See Other (72.5372ms)
GET /notes -> 200 OK (1.3028ms)
POST /notes -> 303 See Other (11.076ms)
GET /notes/1 -> 200 OK (1.0788ms)
POST /logout -> 303 See Other (14.4748ms)
```

- スモークテストの7つのうち、6つがログに出ています。`GET /health` だけは、`access_log` が、わざと書かない決まりだからです（第13巻 UNIT 07）。
- 登録（`POST /signup`）は 70 ミリ秒ほどで、ほかより長いのは Argon2 です（第13巻 UNIT 06）。公開したあと、このくらいの時間で返っているかも、確かめの1つです。

### もう一歩: 実務に近い形

#### 例8-2: 壊れた公開に、スモークテストをかける

`HOST=127.0.0.1` で起動して、外から届かない（UNIT 04・第13巻 UNIT 10）コンテナに、同じスモークテストをかけました。

```powershell
docker run -d --name rn-u08 -p 18080:8080 -e HOST=127.0.0.1 rustnote:u02
powershell -NoProfile -ExecutionPolicy Bypass -File smoke.ps1 -Base http://127.0.0.1:18080
```

```text
NG   GET /health（期待 200・実際 000）
NG   GET /（トップ）（期待 200・実際 000）
NG   POST /signup（登録）（期待 303・実際 000）
NG   GET /notes（一覧）（期待 200・実際 000）
NG   POST /notes（作成）（期待 303・実際 000）
NG   POST /logout（期待 303・実際 000）
だめだった数: 6
（終了コード: 1）
```

- 6つとも NG（状態 000 は、返事が無かった）で、終了コード 1 でした。⑥は、⑤が失敗して行き先が無いので、動かしていません。
- 終了コードで成功・失敗が分かるので、CI（GitHub Actions）の最後の段に置けば、公開のあとに自動で確かめられます。失敗したら、UNIT 10 の手順で前の版に戻します。

### よくあるエラーと読み方

#### エラー: スモークテストが、CSS の故障を見逃す

UNIT 03 のように、束を作り直し忘れて古い CSS のまま公開しても、スモークテストの7つは全部 OK になります。状態コードしか見ていないからです。トップページの `<link>` の CSS の URL も、開いて確かめておくと安心です。

```text
トップの <link> の CSS: /_topcoat/assets/style-ce2f1f09a578ef1e.css
その CSS の状態: 200
```

- **読み方:** この結果は、CSS が**ある**ことまでは確かめますが、**新しい** CSS かどうかは分かりません。CSS を変えた版を出したときは、指紋（`ce2f1f09a578ef1e` の所）が変わったかも見ます（UNIT 03）。
- **直し方:** スモークテストに、「`<link>` の CSS を開いて 200 か」を足します。確かめたいことが増えたら、手で確かめる前に、スクリプトに足していきます。

### RustNote ではここで使う

#### 独自ドメインを使う（この巻では実行しない）

公式のドキュメントで確かめた手順です。

```powershell
# 1. アプリに、自分のドメインを足す（必要な DNS のレコードが表示される）
fly certs add notes.example.com

# 2. DNS の会社の画面で、レコードを作る
#    サブドメイン（notes.example.com など）: CNAME で、アプリの .fly.dev の名前に向ける
#    いちばん上（example.com）: A と AAAA のレコードで、アプリの IP アドレスに向ける
#      （IP アドレスが無ければ fly ips allocate で割り当てる）

# 3. 確かめる（DNS が届いたら、Let's Encrypt の証明書が自動で発行される）
fly certs check notes.example.com
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`fly certs`**（Fly.io）: Fly.io のアプリに、自分の名前（ドメイン）の HTTPS の証明書を付けるコマンド。

<!-- /first-use -->

- 証明書は、DNS が正しく向いたあとに、Fly.io が Let's Encrypt で自動で発行します。発行には回数の制限があるので、DNS の間違いを直してから、確かめ直します。
- RustNote の `__Host-session` クッキーは、ドメインを指定しない（`__Host-` の決まり）ので、`アプリ名.fly.dev` と独自ドメインでは、別々のログインになります。利用者には、どちらか1つの URL を案内します。

#### 公開のたびの確かめの順番

1. `fly deploy` の出力で、すべてのマシンが `success` になったか。
2. `fly status` で、ヘルスチェックが通っているか。
3. スモークテスト（例8-1）を、本物の URL で動かす。
4. `fly logs` で、スモークテストのリクエストと、`[error]` の行が無いかを見る。

### 練習問題

**問1:** スモークテストが、本番の DB に確かめ用のユーザーとノートを残します。困ることと、対策を考えてください。

**問2:** `/health` が 200 なのに、スモークテストの③（登録）だけが NG（500）になりました。何が考えられるでしょうか。ログのどこを見ればよいでしょうか。

**問3:** 例8-1のスクリプトに、`-L`（リダイレクトを追いかける）を付けた `curl.exe` を使うと、何が困るでしょうか。

### 解答と解説

**問1の解答:**

- 公開のたびにユーザーが1人ずつ増え、利用者の数を数えるとき、確かめ用のユーザーが混ざります。メールの形（`smoke-…@example.com`）で見分けられるようにし、決まった時期にまとめて消すか、スモークテストの最後に、自分で作ったノートを消す（`POST /notes/{id}/delete`）手順を足します。
- RustNote には、ユーザーを消す画面が無いので、消すときは DB を直接操作することになります。手順と、だれがするかを決めておきます。

**問2の解答:**

- `/health` は DB に `SELECT 1` をするだけなので、DB に**書く**ことや、Argon2・セッションのことは見ていません。登録の 500 は、たとえば、DB への書き込みができない（Turso のトークンが読み取り専用・容量の上限）、`sessions` の表がない（マイグレーションの抜け。UNIT 07）、などが考えられます。
- ログ（`fly logs`）で、`POST /signup -> 500` の直前の `[error]` の行を見ます。RustNote は、500 のときだけ、原因の鎖を `[error] … <- … <- …` の形で書きます（第13巻 UNIT 07）。

**問3の解答:**

- 303 を追いかけてしまうので、`POST /signup` の結果が、行き先の `GET /notes` の 200 になります。「登録が 303 で成功したか」と「一覧が開けたか」の区別がつかず、たとえば、登録に失敗してログインの画面へ戻されても、200 になって見逃すことがあります。
- 1つのリクエストで、1つのことを確かめるのが、スモークテストの基本です。

### まとめ

- `fly deploy` は、イメージを決め、release command を動かし、既定の `rolling` でマシンを1台ずつ入れ替え、起動の直後を 10 秒ほど見張る（落ち続けたら止める）。結果は `fly status` と `fly logs` で見る。
- スモークテストは、本物の URL で、大事な使い方の7つ（health・トップ・登録・一覧・作成・表示・ログアウト）を順に試し、終了コードで成功・失敗を返す。手元のコンテナでは全部 OK、`HOST=127.0.0.1` の壊れた公開では6つとも NG（000）だった。
- アクセスログで、確かめの1つ1つを見つけられる（`/health` は書かない決まり）。状態コードだけでは古い CSS を見逃すので、確かめは足していく。独自ドメインは `fly certs add` と DNS のレコードで、証明書は自動で発行される。

## UNIT 09: 台数・地域・費用・Turso との距離

### この単元のゴール

- RustNote と DB（Turso）の間の距離が、1回のページの表示に何回分も効くことを、遅れを入れた実験で示せる
- RustNote が DB に送ったリクエストを数えて、1回のページの表示で何回往復しているかを確かめられる
- マシンと DB の置き場所（リージョン）を、利用者の場所から決められる。台数（`min_machines_running`、止める／動かす）を、速さと費用の釣り合いで考えられる
- Fly.io と Turso の費用の決まり方を、公式の料金のページ（2026-10-31 に確かめたもの）で読める

### たとえ話でつかむ

<img src="images/R12-09_analogy.webp" alt="たとえ話の絵（台数・地域・費用・Turso との距離）: 図書館のカウンターと、離れた書庫を考えます。" style="width: 100%;">

**図書館のカウンターと、離れた書庫**を考えます。

- 利用者が「この本の一覧を見せて」と頼むと、カウンターの人は書庫まで何度か往復します。会員証を確かめに1回、本が何冊あるかを数えに1回、20 冊分を取りに1回……。
- 書庫がカウンターの**すぐ裏**なら、往復は一瞬です。書庫が**隣の町**にあると、1回の往復が長く、それが何回も重なります。
- だから書庫はカウンターの近くに置き、カウンターは利用者の近くに置きます。
- カウンターの人を何人置くか（台数）も決めます。だれも来ない夜はカウンターを閉めて（マシンを止めて）お金を節約できますが、朝いちばんの人は、開けるまで少し待ちます。
- 書庫が遠すぎると、見回りの係（ヘルスチェック）が「返事が無い」と判断してしまいます。

| 図書館 | RustNote と Fly.io・Turso |
|---|---|
| カウンター | RustNote のマシン（Fly.io の `primary_region`） |
| 書庫 | DB（Turso のリージョン） |
| 書庫まで往復する回数 | 1回のリクエストで、DB に送るリクエストの数（例9-2） |
| 隣の町の書庫 | 遠いリージョンの DB（例9-1の遅れ） |
| カウンターを閉める夜 | `auto_stop_machines = "stop"`・`min_machines_running = 0` |
| 「返事が無い」と判断する | ヘルスチェックの `timeout = "5s"`（エラー） |

> **用語:** レイテンシ（latency：1回の往復にかかる時間。遠いほど長くなる。光の速さには上限があるので、距離による遅れは、速い回線にしても無くならない）

<!-- -->

> **用語:** toxiproxy（トキシプロキシ：2つのプログラムの間にはさんで、通信をわざと遅くしたり切ったりできる道具。この単元では、RustNote と sqld の間に置いて、DB までの距離の代わりにする）

### 図で理解する

DB までの片道の遅れを増やしたときの、応答の時間です（例9-1の結果）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<text x="20" y="22" font-size="13" font-weight="700" fill="#0f172a">GET /notes（ログイン中・25 件）の応答の時間（7回の中央値）</text>
<text x="20" y="58" font-size="12" fill="#0f172a">ファイル</text>
<rect x="110" y="44" width="5" height="22" rx="3" fill="#a7f3d0"/>
<text x="122" y="60" font-size="11" fill="#0f172a">3 ms</text>
<text x="20" y="92" font-size="12" fill="#0f172a">遅れ 0 ms</text>
<rect x="110" y="78" width="13" height="22" rx="3" fill="#a7f3d0"/>
<text x="129" y="94" font-size="11" fill="#0f172a">15 ms</text>
<text x="20" y="126" font-size="12" fill="#0f172a">遅れ 10 ms</text>
<rect x="110" y="112" width="93" height="22" rx="3" fill="#fde68a"/>
<text x="209" y="128" font-size="11" fill="#0f172a">109 ms</text>
<text x="20" y="160" font-size="12" fill="#0f172a">遅れ 50 ms</text>
<rect x="110" y="146" width="318" height="22" rx="3" fill="#fed7aa"/>
<text x="434" y="162" font-size="11" fill="#0f172a">374 ms</text>
<text x="20" y="194" font-size="12" fill="#0f172a">遅れ 100 ms</text>
<rect x="110" y="180" width="564" height="22" rx="3" fill="#fecaca"/>
<text x="600" y="196" font-size="11" fill="#0f172a">663 ms</text>
<rect x="20" y="220" width="680" height="68" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
<text x="34" y="242" font-size="12" fill="#1d4ed8">片道が 100 ms 増えると、GET /notes は約 650 ms 増えた → 1回の表示で、DB と約 6.5 回往復している</text>
<text x="34" y="264" font-size="12" fill="#1d4ed8">数えると、待っている往復は 6 回（読む SQL が 3つ × 2回ずつ。例9-2）。遅れは、往復の回数だけ重なる</text>
<text x="34" y="282" font-size="10" fill="#475569">（「ファイル」は DB がコンテナの中のファイル /data/rustnote.db のとき。「遅れ 0 ms」は sqld に Docker のネットワークでつないだとき）</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-14: DB までの距離と応答の時間。遅れは、1回のリクエストの中で DB と往復する回数だけ、何倍にもなって効く</div>
</div>

1回の `GET /notes` で、RustNote が DB に送ったリクエストです（例9-2の結果）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 340" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-09a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d4ed8"/></marker>
<marker id="ar-12-09b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#94a3b8"/></marker>
</defs>
<rect x="20" y="16" width="130" height="270" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
<text x="85" y="40" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">RustNote</text>
<rect x="570" y="16" width="130" height="270" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
<text x="635" y="40" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">DB（sqld）</text>
<text x="360" y="62" font-size="11" fill="#0f172a" text-anchor="middle">① describe（ログイン中のユーザーを探す SQL の形を聞く）</text>
<line x1="155" y1="68" x2="565" y2="68" stroke="#1d4ed8" stroke-width="1.5" marker-end="url(#ar-12-09a)"/>
<text x="360" y="90" font-size="11" fill="#0f172a" text-anchor="middle">② cursor（その SQL を実行して、行を受け取る）</text>
<line x1="155" y1="96" x2="565" y2="96" stroke="#1d4ed8" stroke-width="1.5" marker-end="url(#ar-12-09a)"/>
<text x="360" y="118" font-size="11" fill="#64748b" text-anchor="middle">③ close（この接続はおしまい。返事を待たない）</text>
<line x1="155" y1="124" x2="565" y2="124" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#ar-12-09b)"/>
<text x="360" y="146" font-size="11" fill="#0f172a" text-anchor="middle">④ describe（ノートの数を数える SQL）</text>
<line x1="155" y1="152" x2="565" y2="152" stroke="#1d4ed8" stroke-width="1.5" marker-end="url(#ar-12-09a)"/>
<text x="360" y="174" font-size="11" fill="#0f172a" text-anchor="middle">⑤ cursor（数を受け取る）</text>
<line x1="155" y1="180" x2="565" y2="180" stroke="#1d4ed8" stroke-width="1.5" marker-end="url(#ar-12-09a)"/>
<text x="360" y="202" font-size="11" fill="#0f172a" text-anchor="middle">⑥ describe（1ページ分を読む SQL）</text>
<line x1="155" y1="208" x2="565" y2="208" stroke="#1d4ed8" stroke-width="1.5" marker-end="url(#ar-12-09a)"/>
<text x="360" y="230" font-size="11" fill="#0f172a" text-anchor="middle">⑦ cursor（20 件を受け取る）</text>
<line x1="155" y1="236" x2="565" y2="236" stroke="#1d4ed8" stroke-width="1.5" marker-end="url(#ar-12-09a)"/>
<text x="360" y="258" font-size="11" fill="#64748b" text-anchor="middle">⑧ close（返事を待たない）</text>
<line x1="155" y1="264" x2="565" y2="264" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#ar-12-09b)"/>
<rect x="20" y="298" width="680" height="34" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
<text x="360" y="320" font-size="12" fill="#1d4ed8" text-anchor="middle">青い矢印 6 本は、返事が来るまで次へ進めない → DB が遠いと、6 回分の往復を待つ</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-15: GET /notes 1回で、RustNote が DB に送った8つのリクエスト。読む SQL 1つにつき、describe と cursor の2回の往復になる</div>
</div>

### まず動かす最小コード

#### 例9-1: RustNote と DB の間に遅れを入れて、応答の時間を測る

UNIT 06 と同じく、手元の Docker で sqld を動かし、RustNote（UNIT 02 のイメージ）との間に toxiproxy をはさみました。toxiproxy の `latency` で、sqld から RustNote へ返る方向（片道）に、0・10・50・100 ms の遅れを入れました。それぞれ7回ずつ測った中央値です。ノートは 25 件作ってあります。`POST /login` は、ログインしていない状態（ログインのクッキーを持たない状態）から送りました。

```powershell
docker network create rn-net
docker run -d --name sqld --network rn-net ghcr.io/tursodatabase/libsql-server:latest
docker run -d --name toxiproxy --network rn-net -p 18474:8474 ghcr.io/shopify/toxiproxy:latest
# toxiproxy に「28080 で受けて sqld:8080 へつなぐ」道を作る
curl.exe -X POST http://127.0.0.1:18474/proxies -d '{\"name\":\"sqld\",\"listen\":\"0.0.0.0:28080\",\"upstream\":\"sqld:8080\"}'
# RustNote は、toxiproxy をはさんで sqld につなぐ
docker run -d --name rn-app --network rn-net -p 18080:8080 -e DATABASE_URL=http://toxiproxy:28080 rustnote:u02
# 片道 50 ms の遅れを入れる（ほかの値も同じように）
curl.exe -X POST http://127.0.0.1:18474/proxies/sqld/toxics `
  -d '{\"name\":\"lag\",\"type\":\"latency\",\"stream\":\"downstream\",\"attributes\":{\"latency\":50,\"jitter\":0}}'
```

```text
toxiproxy のイメージ: arm64
```

```text
遅れ（片道）| GET /health | GET /notes（ログイン中・25 件）| POST /login
0 ms | 6 ms | 15 ms | 56 ms
10 ms | 32 ms | 109 ms | 127 ms
50 ms | 131 ms | 374 ms | 308 ms
100 ms | 223 ms | 663 ms | 524 ms
```

比べるために、DB をコンテナの中のファイル（UNIT 02 の既定の `/data/rustnote.db`）にしたときも測りました。

```text
ローカルのファイル（/data/rustnote.db）| 2 ms | 3 ms | 36 ms
```

#### 例9-2: RustNote が DB に送ったリクエストを数える

例9-1の遅れから、往復の回数は見積もれます。本当にその回数なのかを、数えて確かめます。RustNote と sqld の間に、届いたリクエストを1行ずつ書き出すだけの「数える係」（Python の小さなプログラム）をはさみました。SQL の値（メールアドレスやトークン）は書き出さず、SQL の文の先頭だけを書きます。

`count_proxy.py`:

```python
# RustNote と sqld の間に置いて、RustNote が sqld に送った HTTP のリクエストを1行ずつ書き出す。
# 使い方: python count_proxy.py 待ち受けのポート 送り先のURL ログのファイル
import http.client
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

listen_port = int(sys.argv[1])
upstream = urlsplit(sys.argv[2])
log_path = sys.argv[3]
lock = threading.Lock()


def short(sqls) -> str:
    text = " ".join(" ".join((s or "").split()) for s in sqls)
    return text[:32] + "…" if len(text) > 32 else text


def describe(body: bytes) -> str:
    """Hrana の中身を「describe『SQL』, close」のように短く書く（値は書かない）"""
    try:
        data = json.loads(body)
    except ValueError:
        return f"{len(body)} バイト"
    if "batch" in data and "requests" not in data:
        # /v3/cursor: 1つの batch を送り、結果を順に受け取る
        steps = data["batch"].get("steps", [])
        return f"cursor「{short(step.get('stmt', {}).get('sql') for step in steps)}」"
    parts = []
    for req in data.get("requests", []):
        kind = req.get("type", "?")
        sqls = []
        if kind == "execute":
            sqls = [req.get("stmt", {}).get("sql")]
        elif kind == "batch":
            sqls = [step.get("stmt", {}).get("sql") for step in req.get("batch", {}).get("steps", [])]
        elif kind in ("sequence", "describe"):
            sqls = [req.get("sql")]
        text = short(sqls)
        parts.append(f"{kind}「{text}」" if text else kind)
    return ", ".join(parts) if parts else "（requests なし）"


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def read_body(self) -> bytes:
        if self.headers.get("Transfer-Encoding", "").lower() == "chunked":
            chunks = []
            while True:
                size = int(self.rfile.readline().strip().split(b";")[0], 16)
                if size == 0:
                    self.rfile.readline()
                    break
                chunks.append(self.rfile.read(size))
                self.rfile.readline()
            return b"".join(chunks)
        return self.rfile.read(int(self.headers.get("Content-Length", 0)))

    def forward(self):
        body = self.read_body()
        conn = http.client.HTTPConnection(upstream.hostname, upstream.port, timeout=30)
        headers = {
            k: v
            for k, v in self.headers.items()
            if k.lower() not in ("host", "transfer-encoding", "content-length", "connection")
        }
        conn.request(self.command, self.path, body=body if body else None, headers=headers)
        resp = conn.getresponse()
        data = resp.read()
        with lock, open(log_path, "a", encoding="utf-8") as log:
            line = f"{self.command} {self.path} → {resp.status}"
            if body:
                line += f": {describe(body)}"
            log.write(line + "\n")
        self.send_response(resp.status)
        for k, v in resp.getheaders():
            if k.lower() not in ("transfer-encoding", "content-length", "connection"):
                self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        conn.close()

    do_GET = forward
    do_POST = forward


ThreadingHTTPServer(("127.0.0.1", listen_port), Handler).serve_forever()
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`elif`**（Python）: Python の「そうでなくて、もし〜なら」（`else if` の短い形）。
> - **`class`**（Python）: クラス（データと、それを扱う関数をまとめた設計図）を作る書き方。`class Handler(BaseHTTPRequestHandler):` は、元のクラスを受け継いで作ります。
> - **`pass`**（Python）: 「何もしない」という Python の命令。中身が要らないけれど、形の上で何か書く必要がある所に置きます。
> - **`while`**（Python）: Python で、条件が `True` の間くり返す書き方。`while True:` は、`break` で抜けるまでずっとくり返します。
> - **`break`**（Python）: Python のくり返しを、途中で抜ける命令。
> - **`.Lock()`**（Python）: `threading.Lock()` は、いくつものスレッドが同時に同じ物を使わないようにする鍵を作る関数です。
> - **`.join()`**（Python）: Python で、区切り文字の方に付けて、リストの中身をつなぐメソッド。`" ".join(["a", "b"])` は `"a b"`（TypeScript とは書く順番が逆なので注意）。
> - **`.split()`**（Python）: Python で、文字列を分けてリストにするメソッド。`"a b  c".split()` のように何も渡さないと、空白（いくつ続いても）で分けます。
> - **`.append()`**（Python）: Python で、リストの後ろに 1 つ足すメソッド。
> - **`.lower()`**（Python）: 英字を小文字にした文字列を返すメソッド。
> - **`.readline()`**（Python）: 1 行だけ読むメソッド。
> - **`.strip()`**（Python）: 前後の空白や改行を取り除いたものを返すメソッド（Rust の `trim`）。
> - **`.HTTPConnection()`**（Python）: `http.client.HTTPConnection(ホスト, ポート)` は、HTTP で相手のサーバーにつなぐ物を作る関数です。
> - **`.items()`**（Python）: 辞書の「キーと値」の組を 1 つずつ取り出せる形にするメソッド。`for k, v in d.items():` で、両方を同時に使えます。
> - **`.request()`**（Python）: `http.client` の接続で、HTTP の頼み（メソッド・パス・本文・ヘッダー）を送るメソッド。
> - **`.getresponse()`**（Python）: 送った頼みに対する、相手の返事を受け取るメソッド。
> - **`.write()`**（Python）: ファイルに文字を書くメソッド。`f.write(line + "\n")`（改行は自分で付けます）。
> - **`.send_response()`**（Python）: HTTP のサーバーとして、答えの番号（200 など）を返し始めるメソッド。
> - **`.getheaders()`**（Python）: 受け取った返事のヘッダーを、`(名前, 値)` の組の並びで返すメソッド。
> - **`.send_header()`**（Python）: HTTP のサーバーとして、ヘッダーを 1 つ返すメソッド。
> - **`.end_headers()`**（Python）: ヘッダーの終わりを知らせるメソッド。このあとに本文を書きます。
> - **`.close()`**（Python）: 接続やファイルを閉じるメソッド。
> - **`.serve_forever()`**（Python）: HTTP のサーバーを、止めるまでずっと動かし続けるメソッド。
> - **`urlsplit()`**（Python）: URL を、部品（`scheme`・`hostname`・`port`・`path` など）に分ける関数。
> - **`b"…"`**（Python）: `b"…"` は、文字ではなく「バイトの並び」（`bytes`）を作る書き方です。`b"\xff\xd8\xff"` は、JPEG の画像のファイルの、最初の 3 バイトです。
> - **`\n`**（文字列の中の特別な書き方）: 文字列の中の `\n` は「改行」を表す書き方です。`\`（バックスラッシュ。日本語のキーボードやフォントでは `¥` に見えることがあります）と `n` の 2 文字で、改行 1 つを表します。`"1行目\n2行目"` を表示すると 2 行になります。
> - **`*args`**（Python）: `def f(*args):` の `*args` は、「いくつでも引数を受け取り、タプル（並び）にまとめる」書き方です。
> - **`{キー: 値 for …}`**（Python）: `{u.pk: u for u in users}` は、「1 つずつから、キーと値の組を作って、辞書にする」書き方です（辞書内包表記）。
> - **`[開始:終わり]`**（Python）: `text[1:4]` は、1 番目から 4 番目の手前まで（1, 2, 3）を取り出します（スライス）。`[:3]` は最初から、`[3:]` は 3 番目から最後まで、`[::-1]` は逆さまです。
> - **`-> 型`**（Python）: `def apply(self, action: str) -> None:` の `-> None` は、「この関数が返す物の型」の説明です（`None` は「何も返さない」）。
> - **`名前: 型`**（Python）: `def apply(self, action: str)` の `: str` は、「この引数は文字」という型の説明（型ヒント）です。Python は動かす時には確かめませんが、エディターや mypy が間違いを教えてくれます。
> - **`self`**（Python）: クラスの中の関数（メソッド）の最初の引数 `self` は、「その関数を呼んだ、その物自身」です。`self.amount` で、自分の項目を読み書きします。呼ぶ時は、`self` は書きません（`r.apply("submit")`）。
> - **`not in`**（Python）: `key not in TRANSITIONS` は、「`key` が `TRANSITIONS` の中に無い」です。`in` の反対です。
> - **`BaseHTTPRequestHandler`**（Python）: `BaseHTTPRequestHandler`（`http.server`）は、Python で小さな HTTP のサーバーを作る時の、要求を受ける係の元になる型です。`do_GET`・`do_POST` を書くと、その要求に答えます。
> - **`ThreadingHTTPServer`**（Python）: `ThreadingHTTPServer`（`http.server`）は、要求を同時にいくつもさばける、Python の小さな HTTP のサーバーです。
> - **`ValueError`**（Python）: `ValueError` は、「型は合っているが、値がおかしい」時のエラーです。`int("abc")` で起きます。
> - **`.headers`**（JavaScript・TypeScript）: `fetch` の答えの `.headers` は、返ってきた見出し（ヘッダー）です。`.headers.get("set-cookie")` で 1 つ読めます。
> - **`.path`**（Python）: `self.path` は、届いた HTTP の要求の場所（`/notes?page=2` のような URL の部分）です。

<!-- /first-use -->

```powershell
# 1つ目の PowerShell: sqld を動かし、その手前で「数える係」を待ち受けさせる
docker run -d --name sqld -p 18081:8080 ghcr.io/tursodatabase/libsql-server:latest
python count_proxy.py 28181 http://127.0.0.1:18081 proxy.log
```

```powershell
# 2つ目の PowerShell: release の RustNote を「数える係」につなぐ
$env:PORT = "18090"
$env:DATABASE_URL = "http://127.0.0.1:28181"
.\target\release\rustnote.exe
```

登録してノートを 25 件作ったあと、3つのリクエストを1つずつ送り、その間に `proxy.log` に増えた行を見ました。

```text
--- GET /health（状態 200）: sqld へのリクエスト 3 回
 1. POST /v3/pipeline → 200: describe「SELECT 1」
 2. POST /v3/cursor → 200: cursor「SELECT 1;」
 3. POST /v3/pipeline → 200: close
--- GET /notes（ログイン中・25 件）（状態 200）: sqld へのリクエスト 8 回
 1. POST /v3/pipeline → 200: describe「SELECT u.id, u.email FROM sessio…」
 2. POST /v3/cursor → 200: cursor「SELECT u.id, u.email FROM sessio…」
 3. POST /v3/pipeline → 200: close
 4. POST /v3/pipeline → 200: describe「SELECT COUNT(*) FROM notes WHERE…」
 5. POST /v3/cursor → 200: cursor「SELECT COUNT (*) FROM notes WHER…」
 6. POST /v3/pipeline → 200: describe「SELECT id, user_id, title, body,…」
 7. POST /v3/cursor → 200: cursor「SELECT id, user_id, title, body,…」
 8. POST /v3/pipeline → 200: close
--- POST /login（ログインしていない状態から）（状態 303）: sqld へのリクエスト 5 回
 1. POST /v3/pipeline → 200: describe「SELECT id, email, password_hash …」
 2. POST /v3/cursor → 200: cursor「SELECT id, email, password_hash …」
 3. POST /v3/pipeline → 200: close
 4. POST /v3/pipeline → 200: batch「INSERT INTO sessions (token_hash…」, get_autocommit, close
 5. POST /v3/pipeline → 200: batch「DELETE FROM sessions WHERE expir…」, get_autocommit, close
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: 遅れが、何倍にもなる

- 片道の遅れを 100 ms 増やすと、`GET /notes` は 15 ms → 663 ms と、約 650 ms 増えました。1回の往復ごとに 100 ms 増えるので、`GET /notes` は DB と**約 6.5 回**往復している、と見積もれます。
- 同じように、`POST /login` は 56 ms → 524 ms で約 4.7 回、`/health` は 6 ms → 223 ms で約 2.2 回でした。
- 遅れが小さいとき（10 ms）は、ほかの時間が混ざって、割り算の答えがずれます。いちばん大きい 100 ms の行で見積もるのが確かです。
- ファイルの DB（3 ms）と、遅れ 0 ms の sqld（15 ms）の差も、HTTP で DB と話す分の時間です。

##### 解説2: 数えると、読む SQL 1つで2回の往復

- RustNote が使う libSQL の crate は、リモートの DB（`http://`・`libsql://`）とは、HTTP の `/v3/pipeline` と `/v3/cursor` に JSON を送って話します。この決まりを Hrana と呼びます。
- 読む SQL（`conn.query`）を1つ送るたびに、`describe`（SQL の形を聞く）と `cursor`（実行して行を受け取る）の **2回** のリクエストを送っていました。書く SQL（`conn.execute`）は、`batch` の **1回** でした。
- `GET /notes` は、読む SQL が3つ（ログイン中のユーザーを探す・ノートの数を数える・1ページ分を読む）なので、3 × 2 ＝ 6 回です。これに、接続を閉じる `close` が2回付いて、全部で 8 回でした。
- `close` の返事は、応答の時間に入っていません。`/health` は3回送りましたが、片道 100 ms のときの時間は 223 ms で、3回分（300 ms 以上）より短いからです。待っている往復は、`/health` が2回・`GET /notes` が6回・`POST /login` が4回（探す SQL の2回、セッションを作る `INSERT` と期限切れを消す `DELETE` の1回ずつ）です。例9-1の見積もり（約 2.2・6.5・4.7）の方が少し多めですが、だいたい合います。
- ログイン中のユーザーは、画面の枠とページの両方で使いますが、探す SQL は1回だけでした。`#[memoize]` で、1つのリクエストの中では覚えておいた結果を使うからです（第13巻 UNIT 06）。
- 初めは、ログイン中のクッキーを付けたまま `POST /login` を送ってしまい、リクエストは **9 回**になりました。今のセッションを探す SQL（describe・cursor・close の3回）と、前のセッションの記録を消す `DELETE FROM sessions WHERE token_hash = ?1`（1回）が増えたからです。RustNote の `src/auth.rs` の `log_in` は、ログインのたびに前のセッションを消してから、新しいトークンを作ります（攻める人が先に用意したトークンを、本人にそのまま使わせる「セッション固定攻撃」を防ぐため。第8巻 UNIT 01・第13巻 UNIT 06）。数える・測るときは、どの状態から送ったかをそろえます。

##### 解説3: 置き場所の決め方

- 利用者が日本にいるなら、マシンは東京（Fly.io の `nrt`）に、DB も東京に置きます。Turso の東京は `aws-ap-northeast-1` です（Turso の公式のドキュメントの、場所の一覧で確かめました）。同じ地域なら、往復は短く済みます。
- マシンを東京、DB を海外の遠い地域に置くと、例9-1の「遅れ 50〜100 ms」の行のような速さになります。ページの表示ごとに 0.3〜0.7 秒ほど遅くなる計算です。
- 地域（リージョン）は、Fly.io では `fly.toml` の `primary_region` で、Turso では DB を作るとき（`turso db create`）に決めます。

### もう一歩: 実務に近い形

#### 台数の決め方

- **止める／動かすの1台（`min_machines_running = 0`）:** 使われていない間は0台になり、費用が少なくて済みます。そのかわり、止まったあとの最初のリクエストは、マシンの起動と RustNote の起動（UNIT 06 では約 0.9 秒）を待ちます。
- **いつも1台（`min_machines_running = 1`）:** 最初のリクエストも待たせませんが、いつも動いている分の費用がかかります。
- **2台以上:** 1台が止まったり入れ替わったりしても、もう1台が答えられます（UNIT 06・08）。ただし RustNote は起動のたびにマイグレーションをかけるので、同時の起動でぶつからないよう、release command（UNIT 07）を用意します。DB がマシンの中のファイル（`/data`）だと、マシンごとに別の DB になってしまいます。2台以上なら、共通の DB（Turso）が前提です。
- **マシンの大きさ:** Argon2 は1回に 19 MiB 使うので、同時のログインが多いと、512MB では足りなくなることがあります。第11巻 UNIT 09 では、同時に 48 のログインを送るとメモリが 292 MiB まで増え（3組くり返すと 307〜324 MiB）、整理券（同時の数の上限）を付けると 156 MiB に収まりました（3組で 151〜185 MiB）。

#### 費用の決まり方（2026-10-31 に、公式の料金のページで確かめたもの）

**Fly.io**（マシンの料金は地域で違います。下の値は、公式のページに書かれた、いちばん安い地域（`iad`・`ewr`）のものです）

| 項目 | 料金の決まり方 |
|---|---|
| マシン（動いている間） | 動いた時間で数える。shared-cpu-1x・512MB は月 $3.69 相当 |
| マシン（止めている間） | ルートのファイルシステムの分だけ、1GB あたり月 $0.15 |
| 入ってくる通信 | 無料 |
| 外への通信 | アジア太平洋・オセアニア・南アメリカの地域は、1GB あたり $0.04 |
| IP アドレス | 共有の IPv4 と IPv6 は無料。専用の IPv4 は月 $2（無くてもよい） |

**Turso**

| プラン | 中身 |
|---|---|
| Free（月 $0） | DB 100 個・保存 5GB・1か月に読む行 5 億・書く行 1,000 万・過去に戻せるのは 1 日 |
| Developer（月 $4.99） | DB の数は無制限・保存 9GB・読む行 25 億・書く行 2,500 万・過去に戻せるのは 10 日。超えた分は、保存 1GB $0.75・読む行 10 億 $1・書く行 100 万 $1 |

- Turso は、**読んだ行・書いた行**の数で量が決まります。`GET /notes` の `COUNT(*)` は、その人のノートの行を数えるために読みます。ヘルスチェックの `SELECT 1` も、30 秒ごとに台数分の問い合わせになります（UNIT 06 の問3）。
- 料金は変わることがあります。公開する前に、その時の公式のページで確かめます。

### よくあるエラーと読み方

#### エラー: DB が遠すぎ（遅すぎ）て、ヘルスチェックが時間切れになる

例9-1の遅れを、片道 1,500 ms と 3,000 ms にしました。`fly.toml` の `timeout = "5s"` と同じく、5 秒で打ち切る `curl.exe -m 5` で `/health` を開きました。

```text
遅れ（片道）1500 ms: 状態 200・かかった時間 3.031850 秒・curl の終了コード 0
遅れ（片道）3000 ms: 状態 000・かかった時間 5.012048 秒・curl の終了コード 28
```

- **何が起きたか:** 1,500 ms では約 3 秒で 200 が返りましたが、3,000 ms では5秒で打ち切られました（状態 000、curl の終了コード 28 は時間切れ）。`/health` は2回の往復を待つので、片道 3 秒なら 6 秒以上かかるからです。
- **Fly.io では:** ヘルスチェックが時間切れで失敗し続け、そのマシンには振り分けられなくなります（UNIT 06）。DB が遠いうえに、DB の側が一時的に遅くなると、全部のマシンが一度に「元気でない」になることがあります。
- **直し方:** DB をマシンの近くに置きます。`timeout` を長くするだけでは、利用者の待ち時間は変わりません。

### RustNote ではここで使う

- **fly.toml:** `primary_region = "nrt"`（東京）、`auto_stop_machines = "stop"`・`min_machines_running = 0`、`[[vm]]` は shared 1 CPU・512MB です（UNIT 04）。
- **Turso:** DB は東京（`aws-ap-northeast-1`）に作ると、マシンと同じ地域になります。場所は `turso db create` のときに選びます（この巻では実行しません）。
- **改善点（この単元で見つかったこと）:** `GET /notes` は、DB と6回の往復を待ちます。遠い DB では、この回数がそのまま待ち時間になります。問い合わせの数を減らすと、遠い DB でも速くなります（問3）。

### 練習問題

**問1:** 例9-1の結果から、マシンを東京に、DB を片道 80 ms の所に置いたとき、`GET /notes` はだいたい何 ms になると見積もれるでしょうか。

**問2:** 1日にほとんど使われない、自分だけのメモアプリとして RustNote を公開します。台数とマシンの大きさを、どう決めますか。

**問3:** `GET /notes` の DB との往復を減らすには、RustNote のどこを変えればよいでしょうか。

### 解答と解説

**問1の解答:**

- 遅れ 0 ms で 15 ms でした。片道が 1 ms 増えるごとに約 6.5 ms 増える（100 ms で約 650 ms 増えた）ので、15 ＋ 80 × 6.5 ＝ 535 で、**約 540 ms** と見積もれます。例9-1の 50 ms（374 ms）と 100 ms（663 ms）の間に入ります。
- 実際の回線では、遅れにばらつき（jitter）があったり、混んでいたりします。公開したあとに、ログの時間（UNIT 08）で確かめます。

**問2の解答（例）:**

- `min_machines_running = 0` で止める／動かすを有効にしたまま、1台にします。使われていない間の費用は、ルートのファイルシステムの分（1GB あたり月 $0.15）だけになります。最初のリクエストだけ、起動の分（約 1 秒）待ちます。
- 大きさは shared 1 CPU・512MB で十分です。自分だけなら、同時のログインは1つです。DB は Turso の Free プランで、上限（1か月に読む行 5 億）には、まず届きません。

**問3の解答（例）:**

- 一覧の `COUNT(*)` と `SELECT … LIMIT 20` は、同じ接続の、別々の問い合わせです（第13巻 UNIT 05）。例9-2のとおり、読む SQL は1つで2回の往復なので、ここで4回です。
- `COUNT(*) OVER ()`（ウィンドウ関数）を使えば、1ページ分の行と一緒に、条件に合う全部の数も1回の問い合わせで読めます。待つ往復は 6 回から 4 回に減るはずです。
- ただし、最後より後のページでは行が1つも返らないので、全部の数も分からなくなります。その時だけ数え直す、などの工夫が要ります。
- 減ったかどうかは、例9-2で数え、例9-1と同じ実験で、遅れ 100 ms のときの時間を比べれば確かめられます。

### まとめ

- RustNote と DB の間に遅れを入れると、片道 100 ms で `GET /notes` は 15 → 663 ms（約 6.5 回分の往復）、`POST /login` は約 4.7 回分、`/health` は約 2.2 回分になった。遠い DB の遅れは、往復の回数だけ重なる。
- 数えると、libSQL の crate は、読む SQL 1つに `describe` と `cursor` の2回、書く SQL 1つに `batch` の1回を送っていた。`GET /notes` は8回送り、そのうち6回の返事を待つ（`close` は待たない）。
- マシンと DB は、利用者の近くの同じ地域（Fly.io の `nrt`・Turso の `aws-ap-northeast-1`）に置く。台数は、止める／動かすで費用を抑えるか、いつも動かして待たせないかで決める。2台以上なら Turso と release command が前提。
- Fly.io は、動いた時間・止めている間のディスク・外への通信で、Turso は、読んだ行・書いた行・保存の量で費用が決まる（2026-10-31 の公式のページ）。DB が遅すぎると、`/health` が `timeout` の 5 秒に届き、振り分けられなくなる。

## UNIT 10: rollback・backup・障害からの復旧・更新

### この単元のゴール

- 動いている DB のファイルを、そのままコピーすると危ない場面を示し、`VACUUM INTO` で正しくバックアップを取れる
- 突然止まったあとの DB と、バックアップから戻す手順（`-wal`・`-shm` も一緒によける）を試し、間違った戻し方で何が起きるかを読める
- 壊れた版を公開してしまったときに、前の版のイメージに戻す（rollback）手順を、手元の Docker と Fly.io の公式の手順で説明できる。戻らない物（DB・secrets・`fly.toml`）を言える
- 依存の更新を、「別のフォルダで更新 → テスト → 公開 → 確かめる」の順で、安全に進められる

### たとえ話でつかむ

<img src="images/R12-10_analogy.webp" alt="たとえ話の絵（rollback・backup・障害からの復旧・更新）: 手帳と付箋を考えます。" style="width: 100%;">

**手帳と付箋**を考えます。

- 大事な手帳（DB）に、新しいことを書くときは、まず**付箋**（`-wal` のファイル）に書いて貼っておき、あとで手帳に清書します。
- 手帳を見る人が、だれもいなくなると、付箋の中身は清書されて、付箋ははがされます。
- だれかが手帳を開いたままだと、付箋は貼られたままです。このとき、**手帳だけをコピー**すると、付箋に書いた分が抜けます。
- **清書係**（`VACUUM INTO`）に頼むと、付箋の分も含めて、清書した写しを1冊作ってくれます。
- 写しから手帳を戻すとき、**古い付箋を貼ったまま**にすると、写しと付箋の話が合わず、手帳がおかしくなります。
- 書き方の説明書（アプリの版）を前の版に戻しても、手帳の中身は戻りません。

| 手帳と付箋 | RustNote |
|---|---|
| 手帳 | `data/rustnote.db` |
| 付箋 | `rustnote.db-wal`（と、目次の `rustnote.db-shm`） |
| 手帳を開いている人 | DB への接続（RustNote のリクエスト・ほかの道具） |
| 清書係の写し | `VACUUM INTO` のバックアップ（例10-1） |
| 古い付箋を貼ったまま戻す | `-wal` を残したまま、`rustnote.db` だけを上書き（エラー） |
| 説明書を前の版に戻す | 前の版のイメージで動かす（rollback。例10-3） |

> **用語:** WAL（ワル。Write-Ahead Logging：書き込みを、まず `-wal` のファイルに書き、あとで本体にまとめて書き戻す、SQLite のしくみ。RustNote は、ローカルの DB を WAL で開く。第7巻 UNIT 05）

<!-- -->

> **用語:** rollback（ロールバック：新しい版に問題があったとき、前の版に戻すこと。この単元では、アプリの版（イメージ）を戻すことを言う。DB の中身は戻らない）

### 図で理解する

ほかの接続が DB を開いている間に、バックアップを取った結果です（例10-1の場面B）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-10a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#dc2626"/></marker>
<marker id="ar-12-10b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#16a34a"/></marker>
</defs>
<text x="20" y="22" font-size="13" font-weight="700" fill="#0f172a">場面B: ほかの接続が DB を開いている間に、バックアップを取る</text>
<rect x="20" y="36" width="240" height="198" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
<text x="140" y="56" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">data フォルダ</text>
<rect x="36" y="66" width="208" height="46" rx="6" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.2"/>
<text x="140" y="85" font-size="12" fill="#0f172a" text-anchor="middle">rustnote.db（49,152 バイト）</text>
<text x="140" y="104" font-size="11" fill="#0369a1" text-anchor="middle">ノート 5 件まで</text>
<rect x="36" y="120" width="208" height="46" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.2"/>
<text x="140" y="139" font-size="12" fill="#0f172a" text-anchor="middle">rustnote.db-wal（37,112 バイト）</text>
<text x="140" y="158" font-size="11" fill="#b45309" text-anchor="middle">あとから足した 3 件</text>
<rect x="36" y="174" width="208" height="46" rx="6" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.2"/>
<text x="140" y="193" font-size="12" fill="#0f172a" text-anchor="middle">rustnote.db-shm（32,768 バイト）</text>
<text x="140" y="212" font-size="11" fill="#475569" text-anchor="middle">-wal の目次</text>
<line x1="248" y1="89" x2="464" y2="85" stroke="#dc2626" stroke-width="1.8" marker-end="url(#ar-12-10a)"/>
<text x="356" y="74" font-size="11" fill="#b91c1c" text-anchor="middle">rustnote.db だけをコピー</text>
<line x1="264" y1="150" x2="464" y2="183" stroke="#16a34a" stroke-width="1.8" marker-end="url(#ar-12-10b)"/>
<text x="372" y="150" font-size="11" fill="#15803d" text-anchor="middle">VACUUM INTO（-wal も読む）</text>
<rect x="470" y="50" width="230" height="70" rx="8" fill="#fee2e2" stroke="#dc2626" stroke-width="1.5"/>
<text x="585" y="77" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">copyB.db</text>
<text x="585" y="101" font-size="12" fill="#b91c1c" text-anchor="middle">notes: 5 行（3 件が抜けた）</text>
<rect x="470" y="150" width="230" height="70" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
<text x="585" y="177" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">backup.db</text>
<text x="585" y="201" font-size="12" fill="#15803d" text-anchor="middle">notes: 8 行（全部）</text>
<rect x="20" y="246" width="680" height="46" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
<text x="34" y="265" font-size="12" fill="#1d4ed8">ほかの接続が開いている間は、-wal が消えない。ファイルのコピーでは、-wal の分が抜ける</text>
<text x="34" y="284" font-size="12" fill="#1d4ed8">VACUUM INTO は SQLite を通して読むので、ある瞬間の DB 全体を、1つのファイルに写す</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-16: ファイルのコピーと VACUUM INTO。足した3件は、まだ -wal の中にあった</div>
</div>

壊れた版を出してから、前の版に戻すまでです（例10-3）。

<div style="max-width:720px;margin:18px auto;text-align:center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-12-10c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<text x="20" y="22" font-size="13" font-weight="700" fill="#0f172a">v1 → v2 → v1（DB は、同じボリュームのまま）</text>
<rect x="20" y="40" width="180" height="96" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
<text x="110" y="66" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">rustnote:v1</text>
<text x="110" y="92" font-size="12" fill="#15803d" text-anchor="middle">スモークテスト</text>
<text x="110" y="112" font-size="12" fill="#15803d" text-anchor="middle">全部 OK</text>
<rect x="270" y="40" width="180" height="96" rx="8" fill="#fee2e2" stroke="#dc2626" stroke-width="1.5"/>
<text x="360" y="66" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">rustnote:v2</text>
<text x="360" y="92" font-size="12" fill="#0f172a" text-anchor="middle">/health は 200</text>
<text x="360" y="112" font-size="12" fill="#b91c1c" text-anchor="middle">一覧だけ 500（NG 1つ）</text>
<rect x="520" y="40" width="180" height="96" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
<text x="610" y="66" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">rustnote:v1 に戻す</text>
<text x="610" y="92" font-size="12" fill="#15803d" text-anchor="middle">スモークテスト</text>
<text x="610" y="112" font-size="12" fill="#15803d" text-anchor="middle">全部 OK</text>
<line x1="202" y1="88" x2="266" y2="88" stroke="#475569" stroke-width="1.8" marker-end="url(#ar-12-10c)"/>
<text x="235" y="80" font-size="11" fill="#475569" text-anchor="middle">入れ替え</text>
<line x1="452" y1="88" x2="516" y2="88" stroke="#475569" stroke-width="1.8" marker-end="url(#ar-12-10c)"/>
<text x="485" y="80" font-size="11" fill="#475569" text-anchor="middle">戻す</text>
<line x1="110" y1="136" x2="110" y2="164" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="360" y1="136" x2="360" y2="164" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="610" y1="136" x2="610" y2="164" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 3"/>
<rect x="20" y="164" width="680" height="40" rx="6" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
<text x="360" y="189" font-size="12" fill="#0369a1" text-anchor="middle">ボリューム rn-u10data（/data/rustnote.db）: 入れ替えても、戻しても、同じ DB のまま</text>
<rect x="20" y="222" width="680" height="66" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
<text x="34" y="244" font-size="12" fill="#1d4ed8">ヘルスチェック（/health）は v2 でも通る → 公開は「成功」してしまう。スモークテストで気づく</text>
<text x="34" y="264" font-size="12" fill="#1d4ed8">Fly.io では: fly releases --image で前のイメージを探し、fly deploy --image で戻す</text>
<text x="34" y="282" font-size="11" fill="#475569">戻るのはイメージだけ。DB（マイグレーション）・secrets・fly.toml は戻らない</text>
</svg>
<div style="font-size:12px;color:#64748b;margin-top:6px;">図12-17: 前の版のイメージに戻す。アプリの版は戻るが、DB の中身はそのまま</div>
</div>

### まず動かす最小コード

#### 例10-1: 動いている DB の、バックアップを取る

release の RustNote を、ローカルのファイルの DB（`data/rustnote.db`）で動かし、登録してノートを5件作りました。そのあと、2つの場面で、「`rustnote.db` だけのコピー」と「`VACUUM INTO` の写し」を比べました。

- **場面A:** RustNote だけが動いていて、いまはだれもリクエストを送っていない
- **場面B:** ほかの道具が、DB に接続を開いたままにしている（この例では `u10_hold` で作る）。その間にノートを3件足す

使った小さなプログラムは、次の3つです。どれも RustNote の `Db::open_local`（第13巻 UNIT 02）で DB を開きます。

`examples/u10_backup.rs`（`VACUUM INTO` で写す）:

```rust
//! 第12巻 UNIT 10: 動いている RustNote の DB を、VACUUM INTO で、1つのファイルに写し取る（バックアップ）。
//! 実行: cargo run -q --example u10_backup -- 元の.db 写し.db

use rustnote::db::Db;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    let mut args = std::env::args().skip(1);
    let (Some(from), Some(to)) = (args.next(), args.next()) else {
        anyhow::bail!("使い方: u10_backup 元の.db 写し.db");
    };
    let db = Db::open_local(&from).await?;
    let conn = db.connect().await?;
    // VACUUM INTO は、ほかの接続が書いている途中でも、ある瞬間の DB 全体を1つのファイルに書き出す
    conn.execute("VACUUM INTO ?1", [to.as_str()]).await?;
    println!("{from} を {to} に写しました");
    Ok(())
}
```

`examples/u10_hold.rs`（接続を開いたままにする）:

```rust
//! 第12巻 UNIT 10: DB のファイルに、接続を1つ開いたままにする（ほかの道具が DB を開いている状態を作る）。
//! 実行: cargo run -q --example u10_hold -- 調べる.db 秒数

use std::time::Duration;

use rustnote::db::Db;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    let mut args = std::env::args().skip(1);
    let path = args.next().unwrap_or_else(|| "rustnote.db".to_string());
    let seconds: u64 = args.next().unwrap_or_else(|| "20".to_string()).parse()?;
    let db = Db::open_local(&path).await?;
    let conn = db.connect().await?;
    let mut rows = conn.query("SELECT COUNT(*) FROM notes", ()).await?;
    let count = match rows.next().await? {
        Some(row) => row.get::<i64>(0)?,
        None => 0,
    };
    drop(rows);
    println!("notes: {count} 行。接続を開いたまま {seconds} 秒待ちます");
    tokio::time::sleep(Duration::from_secs(seconds)).await;
    drop(conn);
    Ok(())
}
```

`examples/u10_count.rs`（数えて、壊れていないかも確かめる）:

```rust
//! 第12巻 UNIT 10: DB のファイルの中の、ユーザーとノートの数を数え、壊れていないかも確かめる（バックアップを確かめる）。
//! 実行: cargo run -q --example u10_count -- 調べる.db

use rustnote::db::Db;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    let path = std::env::args().nth(1).unwrap_or_else(|| "rustnote.db".to_string());
    let db = Db::open_local(&path).await?;
    let conn = db.connect().await?;
    for table in ["users", "notes"] {
        let mut rows = conn
            .query(&format!("SELECT COUNT(*) FROM {table}"), ())
            .await?;
        let count = match rows.next().await? {
            Some(row) => row.get::<i64>(0)?,
            None => 0,
        };
        println!("{table}: {count} 行");
    }
    // 第7巻 UNIT 10: 壊れていなければ「ok」の1行。壊れていれば、見つかった問題が1行ずつ返る
    let mut rows = conn.query("PRAGMA integrity_check", ()).await?;
    let mut problems = Vec::new();
    while let Some(row) = rows.next().await? {
        problems.push(row.get::<String>(0)?);
    }
    match problems.as_slice() {
        [only] if only == "ok" => println!("integrity_check: ok"),
        _ => {
            println!("integrity_check: 問題が {} 件", problems.len());
            for problem in problems.iter().take(3) {
                println!("  {problem}");
            }
        }
    }
    Ok(())
}
```

```powershell
# 1つ目の PowerShell（RustNote のフォルダ）: release の RustNote を、ローカルのファイルの DB で動かす
$env:DATABASE_URL = "data/rustnote.db"
.\target\release\rustnote.exe
```

```powershell
# 2つ目の PowerShell（同じフォルダ。場面B）: 接続を 60 秒開いたままにする（その間に、ブラウザでノートを3件足す）
cargo run -q --example u10_hold -- data\rustnote.db 60
# rustnote.db だけをコピーする
Copy-Item data\rustnote.db copyB.db
# VACUUM INTO で写す
cargo run -q --example u10_backup -- data\rustnote.db backup.db
# 数える
cargo run -q --example u10_count -- copyB.db
cargo run -q --example u10_count -- backup.db
```

```text
--- 場面A: data フォルダ（ノートを5件作ったあと）
  rustnote.db: 49152 バイト
--- rustnote.db だけをコピーしたもの（copyA.db）
  users: 1 行
  notes: 5 行
  integrity_check: ok
```

```text
--- 場面B: ほかの接続（u10_hold）
  notes: 5 行。接続を開いたまま 60 秒待ちます
--- 場面B: data フォルダ（ノートをもう3件、全部で8件作ったあと）
  rustnote.db: 49152 バイト
  rustnote.db-shm: 32768 バイト
  rustnote.db-wal: 37112 バイト
--- rustnote.db だけをコピーしたもの（copyB.db）
  users: 1 行
  notes: 5 行
  integrity_check: ok
--- VACUUM INTO で写したもの（backup.db）
  data\rustnote.db を backup.db に写しました
  users: 1 行
  notes: 8 行
  integrity_check: ok
```

#### ▼ コードを1つずつ分解して解説

##### 解説1: 場面A では、コピーでも足りた

- RustNote は、リクエストのたびに DB の接続を作り、終わると閉じます（`Db::connect`。第13巻 UNIT 02）。最後の接続が閉じると、SQLite は `-wal` の中身を本体に書き戻し、`-wal` を消します。
- だから場面A では、`data` フォルダに `rustnote.db` しか無く、コピーにも5件全部が入っていました。

##### 解説2: 場面B では、コピーから3件が抜けた

- ほかの接続（`u10_hold`）が開いている間は、`-wal` が消えません。足した3件は、まだ `rustnote.db-wal`（37,112 バイト）の中にあり、`rustnote.db` の大きさは 49,152 バイトのままでした。
- `rustnote.db` だけをコピーすると、`notes` は **5 行**で、3件が抜けました。エラーも出ないので、戻すときまで気づきません。
- `VACUUM INTO` は、SQLite を通して読むので、`-wal` の中身も含めた、ある瞬間の DB 全体を、1つのファイルに書き出します。写しには **8 行**ありました。
- 本番では、ほかの道具（DB を見る道具・バックアップの道具・2つ目のプロセス）が DB を開いていることがあります。ファイルのコピーで済ませず、`VACUUM INTO` を使います（第7巻 UNIT 10 でも、写しを `PRAGMA integrity_check` で確かめました）。

##### 解説3: Turso のときのバックアップ

- 本番の RustNote の DB は Turso にあり、マシンの中にファイルはありません。Turso の公式のドキュメントで確かめた方法は、次の2つです（この巻では実行しません）。
- **過去の時刻に戻した、新しい DB を作る（point-in-time recovery）:** `turso db create 新しい名前 --from-db 元の名前 --timestamp 2026-10-31T00:00:00Z`。戻せるのは、Free プランで直近の 24 時間、Developer プランで 10 日です。新しい DB ができるので、URL とトークンを入れ替えます（UNIT 05）。
- **SQL に書き出す:** `turso db shell 名前 .dump > dump.sql` で、DB を作り直せる SQL を書き出します。読み込むときは `turso db shell 新しい名前 < dump.sql` です。

### もう一歩: 実務に近い形

#### 例10-2: 突然止まったあとの DB と、バックアップからの戻し方

例10-1の場面Bのあとに、ノートをもう2件（全部で10件）作り、RustNote と `u10_hold` を、強制終了しました（マシンが急に落ちた代わりです）。

```text
--- 止まったあとの data フォルダ
  rustnote.db: 49152 バイト
  rustnote.db-shm: 32768 バイト
  rustnote.db-wal: 61832 バイト
--- 止まったあとの DB（-wal も一緒にあるもの）を数える
  users: 1 行
  notes: 10 行
  integrity_check: ok
```

- 強制終了なので、`-wal` が残りました（61,832 バイト）。それでも、3つのファイルがそろったまま開くと、SQLite が `-wal` を読んで、**10 行**全部が見えました。`-wal` は DB の一部です。落ちたあとに、「ゴミのファイル」だと思って消してはいけません。

次に、バックアップ（8件のとき）に戻します。古い `rustnote.db`・`-wal`・`-shm` の3つを、全部 `old` によけてから、`backup.db` を `rustnote.db` として置きました。

```text
--- 正しい戻し方: 古い rustnote.db・-wal・-shm を old/ によけて、backup.db を rustnote.db として置く
  rustnote.db: 49152 バイト
--- そのフォルダで RustNote を起動して、ログインと一覧
  ログイン: 303・一覧: 200 全8件
```

- ログインでき、一覧は **全8件**でした。バックアップのあとに作った2件（memo9・memo10）は戻りません。**バックアップは、取った時刻までしか戻せません**。どれだけ失ってよいか（1日分か、1時間分か）から、バックアップを取る間かくを決めます。

#### 例10-3: 壊れた版を公開してしまい、前の版のイメージに戻す

UNIT 02 で作ったイメージを `rustnote:v1` とし、一覧の SQL の列の名前を1文字まちがえた `rustnote:v2` を作りました。

```diff
--- a/src/repository/notes.rs
+++ b/src/repository/notes.rs
@@ -109,7 +109,7 @@
         // 2) このページに表示する分（新しく更新した順）
         let list_sql = format!(
             "SELECT {NOTE_COLUMNS} FROM notes WHERE {condition}
-             ORDER BY updated_at DESC, id DESC
+             ORDER BY update_at DESC, id DESC
              LIMIT ?3 OFFSET ?4"
         );
         let offset = i64::try_from(query.offset()).unwrap_or(i64::MAX);
```

v2 は、UNIT 02 と同じ `Dockerfile` で `docker build` して作りました（84 秒）。2つのイメージは、別々の ID で残っています。

```text
rustnote:v2  114ab1d88a8a  170MB
rustnote:v1  0f2f5996a3f5  170MB
```

DB は、`rn-u10data` というボリューム（`/data`）に置き、v1 → v2 → v1 の順に、同じボリュームで動かして、UNIT 08 のスモークテストをかけました。

```powershell
docker tag rustnote:u02 rustnote:v1
docker build -t rustnote:v2 .
docker run -d --name rn-u10 -p 18080:8080 -v rn-u10data:/data rustnote:v1
powershell -File smoke.ps1 -Base http://127.0.0.1:18080
# v2 に入れ替える（v1 のコンテナを消して、同じボリュームで v2 を動かす）
docker rm -f rn-u10
docker run -d --name rn-u10 -p 18080:8080 -v rn-u10data:/data rustnote:v2
powershell -File smoke.ps1 -Base http://127.0.0.1:18080
# 前の版に戻す
docker rm -f rn-u10
docker run -d --name rn-u10 -p 18080:8080 -v rn-u10data:/data rustnote:v1
powershell -File smoke.ps1 -Base http://127.0.0.1:18080
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`docker tag`**（Docker）: イメージに、別の名前（タグ）を付けるコマンド。`docker tag rustnote:u02 rustnote:v1`。
> - **`docker rm`**（Docker）: コンテナ（箱）を消すコマンド。`-f` で、動いていても止めて消します。

<!-- /first-use -->

v1 のとき:

```text
OK   GET /health（200）
OK   GET /（トップ）（200）
OK   POST /signup（登録）（303）
OK   GET /notes（一覧）（200）
OK   POST /notes（作成）（303）
OK   GET 作ったノート（200）
OK   POST /logout（303）
全部 OK
（終了コード: 0）
```

v2 に入れ替えたとき:

```text
GET /health: 200
OK   GET /health（200）
OK   GET /（トップ）（200）
OK   POST /signup（登録）（303）
NG   GET /notes（一覧）（期待 200・実際 500）
OK   POST /notes（作成）（303）
OK   GET 作ったノート（200）
OK   POST /logout（303）
だめだった数: 1
（終了コード: 1）
```

v2 のログ:

```text
[error] サーバーの中でエラーが起きました <- DB の操作に失敗しました <- SQLite failure: `no such column: update_at`
GET /notes -> 500 Internal Server Error (1.356642ms)
```

v1 に戻したとき:

```text
OK   GET /health（200）
OK   GET /（トップ）（200）
OK   POST /signup（登録）（303）
OK   GET /notes（一覧）（200）
OK   POST /notes（作成）（303）
OK   GET 作ったノート（200）
OK   POST /logout（303）
全部 OK
（終了コード: 0）
```

##### 解説: ヘルスチェックは通ったのに、一覧が壊れていた

- v2 でも `/health` は 200 でした。`/health` は `SELECT 1` しか確かめないので（UNIT 06）、Fly.io なら、公開は「成功」して終わります。気づけたのは、スモークテストの「一覧」が 500 だったからです。ログには `no such column: update_at`（そんな列は無い）が出ていました。
- 前の版のイメージ `rustnote:v1` を、同じボリュームで動かし直すと、全部 OK に戻りました。作り直し（ビルド）は要らないので、すぐに戻せます。
- このまちがいは、`cargo test` で見つかりました。v2 のフォルダでテストを動かすと、4つのテストが失敗しました。公開する前に、テスト（第11巻の CI）を通していれば、出さずに済みました。

```text
     Running unittests src\lib.rs 
test result: ok. 19 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
     Running unittests src\main.rs 
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
     Running tests\http.rs 
test empty_title_is_400 ... FAILED
test list_searches_and_paginates ... FAILED
test login_and_logout ... FAILED
test result: FAILED. 11 passed; 3 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.03s
error: test failed, to rerun pass `--test http`
     Running tests\repository.rs 
test search_filters_by_keyword_and_paginates ... FAILED
test result: FAILED. 7 passed; 1 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s
error: test failed, to rerun pass `--test repository`
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
error: 2 targets failed:
```

#### Fly.io で、前の版に戻す（公式のドキュメントで確かめた手順。この巻では実行しません）

```powershell
# 1. これまでの公開と、そのときのイメージを並べる
fly releases --image
# 2. 問題が起きる前のイメージを、もう一度公開する（作り直しはしない）
fly deploy --image registry.fly.io/rustnote-example:deployment-XXXXXXXX
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`fly releases`**（Fly.io）: Fly.io のアプリの、公開した版の歴史を見るコマンド。`--image` で、どのイメージだったかも表示し、前の版に戻す時に使います。
> - **`fly releases --image`**（Fly.io）: `fly releases --image` は、公開した版（リリース）の一覧に、それぞれが使ったイメージの名前も表示します。前の版に戻す時に使います。
> - **`fly deploy --image`**（Fly.io）: `fly deploy --image registry.fly.io/…` は、作り直さずに、指定したイメージで公開します。前に動いていたイメージを指定すれば、前の版に戻せます。

<!-- /first-use -->

- `fly releases` の `--image` は、それぞれの公開のイメージの名前を表示します。`fly deploy --image` は、ビルドをせず、指定したイメージでマシンを入れ替えます。
- 公式のドキュメント（rollback の手引き）によると、戻るのは**イメージだけ**です。DB（マイグレーション）・secrets・`fly.toml` の設定は戻りません。古いイメージは、今の `fly.toml` と secrets で動きます。
- Fly.io は、古いイメージをいつまでも取っておくとは約束していません。確実に戻れるようにするには、`fly deploy --image-label v1.2.3` のように名前を付けて公開するか、自分のレジストリ（GHCR など）にもイメージを置いておきます。
- 戻したあとも、`fly logs` とスモークテスト（UNIT 08）で、本当に直ったかを確かめます。

#### DB の形を変えた版は、イメージを戻しても直らない

- UNIT 07 のエラーでは、列の名前を変えるマイグレーション（`RENAME COLUMN`）のあとで古い版を動かすと、一覧が 500 になりました。イメージを前の版に戻しても、DB の列の名前は戻らないので、**戻した先の古い版が壊れます**。
- だから、マイグレーションは「足すだけ」で出し、古い版がそのまま動ける形にしておきます（UNIT 07 の「広げてから、縮める」）。そうしておけば、いつでもイメージを戻せます。

#### 例10-4: 依存の更新を、別のフォルダで試す

まず、何が新しくなるかを、`Cargo.lock` を書き換えずに見ます。

```powershell
cargo update --dry-run
```

```text
    Updating crates.io index
     Locking 16 packages to highest Rust 1.99 compatible versions
    Updating async-compression v0.4.54 -> v0.4.55
    Updating cc v1.15.0 -> v1.16.0
    Updating compression-codecs v0.4.49 -> v0.4.50
    Updating inventory v0.3.27 -> v0.3.29
    Updating js-sys v0.3.107 -> v0.3.108
    Updating libc v0.2.191 -> v0.2.192
    Updating rustix v1.1.6 -> v1.1.7
    Updating siphasher v1.0.5 -> v1.0.6
    Updating smallvec v1.16.6 -> v1.16.7
    Updating uuid v1.29.3 -> v1.30.0
    Updating wasm-bindgen v0.2.130 -> v0.2.131
    Updating wasm-bindgen-macro v0.2.130 -> v0.2.131
    Updating wasm-bindgen-macro-support v0.2.130 -> v0.2.131
    Updating wasm-bindgen-shared v0.2.130 -> v0.2.131
      Adding windows-link v0.101.0
      Adding windows-sys v0.101.0
note: pass `--verbose` to see 4 unchanged dependencies behind latest
warning: not updating lockfile due to dry run
```

新しくなるのは 16 個でした。14 個は版が上がり（`Updating` の行）、2 個（`windows-link` と `windows-sys` の 0.101.0）は新しく足されます（`Adding` の行）。前の版（Topcoat 0.11.0）で試したときは、`log` の1つだけでした。本物のフォルダの `Cargo.lock` は変えずに、コピーしたフォルダで `cargo update` をかけて、テストを通しました。

```powershell
# コピーしたフォルダで
cargo update
cargo test
```

```text
    Updating crates.io index
     Locking 16 packages to highest Rust 1.99 compatible versions
    Updating async-compression v0.4.54 -> v0.4.55
    Updating cc v1.15.0 -> v1.16.0
    Updating compression-codecs v0.4.49 -> v0.4.50
    Updating inventory v0.3.27 -> v0.3.29
    Updating js-sys v0.3.107 -> v0.3.108
    Updating libc v0.2.191 -> v0.2.192
    Updating rustix v1.1.6 -> v1.1.7
    Updating siphasher v1.0.5 -> v1.0.6
    Updating smallvec v1.16.6 -> v1.16.7
    Updating uuid v1.29.3 -> v1.30.0
    Updating wasm-bindgen v0.2.130 -> v0.2.131
    Updating wasm-bindgen-macro v0.2.130 -> v0.2.131
    Updating wasm-bindgen-macro-support v0.2.130 -> v0.2.131
    Updating wasm-bindgen-shared v0.2.130 -> v0.2.131
      Adding windows-link v0.101.0
      Adding windows-sys v0.101.0
note: pass `--verbose` to see 4 unchanged dependencies behind latest
```

`Cargo.lock` の、変わった行の一部です（`uuid` の所）。16 個の部品の分が、同じように書き換わりました。`windows-link`・`windows-sys` は、新しい版（0.101.0）が、前からの版と並んで入りました（1つのプログラムの中に、同じ部品の違う版が入ることがあります）。

```diff
-version = "1.29.3"
+version = "1.30.0"
-checksum = "3c14b15dffa2f4bd712103e857140aa04a4f2ff6e955c77d7eb8e53ee02a3b64"
+checksum = "22fba122fa19a06b197404c06a270ca3f71336b6be37e3caacbb1f8060bd844b"
```

```text
test result: ok. 19 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
test result: ok. 14 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.69s
test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.17s
test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
（cargo test にかかった時間: 75 秒）
```

- テストは全部通りました（19・14・8 件）。このあと、本物のフォルダで同じ更新をしてコミットし、CI → 公開 → スモークテストの順に進めます。公開してから問題が見つかっても、例10-3のとおり、前のイメージに戻せます。
- 弱点の知らせ（`cargo audit`）も見ました。結果は、第11巻 UNIT 10 と同じ、8件の弱点の知らせでした（`h2`・`rustls`・`rustls-webpki`。どれも libsql 0.10.0 の中で使われている部品です）。

```text
    Scanning Cargo.lock for vulnerabilities (355 crate dependencies)
error: 8 vulnerabilities found!
warning: 3 allowed warnings found
```

```text
libsql = "0.10.0"    # The libSQL database library
```

- crates.io の libsql は、今も 0.10.0 が最新でした（`cargo search libsql`）。`cargo update` では直せないので、第11巻 UNIT 10 のとおり、理由と見直す日を書いて受け入れ、`cargo audit` を毎日動かして、libsql の新しい版を見張ります。

### よくあるエラーと読み方

#### エラー: `-wal` を残したまま、`rustnote.db` だけを上書きして戻した

例10-2と同じ、強制終了のあとのフォルダで、`rustnote.db` だけを `backup.db` で上書きしました。`-wal` と `-shm` は残したままです。

```text
--- 間違った戻し方: rustnote.db だけを backup.db で上書き（-wal・-shm は残したまま）
  rustnote.db: 49152 バイト
  rustnote.db-shm: 32768 バイト
  rustnote.db-wal: 61832 バイト
--- 数える
  users: 1 行
  notes: 8 行
  Error: SQLite failure: `database disk image is malformed`
--- そのフォルダで RustNote を起動して、ログインと一覧
  ログイン: 500・一覧: 303
--- RustNote のログ
  [error] サーバーの中でエラーが起きました <- DB の操作に失敗しました <- SQLite failure: `database disk image is malformed`
  POST /login -> 500 Internal Server Error (42.7066ms)
  GET /notes -> 303 See Other (3.9066ms)
```

- **何が起きたか:** 数えると、users 1 行・notes 8 行で、一見だいじょうぶに見えました。ところが `PRAGMA integrity_check` で `database disk image is malformed`（DB のファイルの形が壊れている）になりました。RustNote でも、ログインが 500 になりました。
- **なぜ:** SQLite は、DB を開くとき、隣にある `rustnote.db-wal` を「この DB の、まだ書き戻していない分」として読みます。残っていたのは古い DB の `-wal` なので、写しの上に古い DB の書き込みが重なり、形が合わなくなりました。SQLite の公式のドキュメント（How To Corrupt An SQLite Database File）にも、DB のファイルを別のファイルで上書きするときに、元の DB の書きかけの記録を消さないと壊れやすい、とあります。
- **直し方:** 戻すときは、`rustnote.db`・`-wal`・`-shm` の3つを全部よけてから、写しを置きます（例10-2）。よけた3つは、すぐに消さずに取っておきます（あとで、そこから取り出したい行があるかもしれません）。戻したら、件数だけでなく `integrity_check` も確かめます。

### 復旧の手順書

障害が起きたときに、慌てずに動けるよう、先に表にしておきます（第7巻 UNIT 10 の「気づく → 止める → 調べる → 戻す → 確かめる → 振り返る」）。

| 起きたこと | まずすること | 戻す方法 | 確かめ |
|---|---|---|---|
| 新しい版で、一部のページが 500 | ログ（`fly logs`）でエラーを読む | 前の版のイメージ（`fly deploy --image`） | スモークテスト（UNIT 08） |
| 新しい版が起動しない・ヘルスチェックが通らない | Fly.io は、新しいマシンに振り分けない（UNIT 06）。ログを読む | 前の版のイメージ | `/health` とスモークテスト |
| Turso の DB のデータを消してしまった | 書き込みを止める（マシンを止める） | point-in-time recovery で、新しい DB を作り、URL とトークンを入れ替える（UNIT 05） | 件数と、スモークテスト |
| ローカルのファイルの DB が壊れた | アプリを止める。`-wal`・`-shm` も含めて、3つのファイルをよけて取っておく | `VACUUM INTO` の写しを置く（例10-2） | `integrity_check` と、ログインと一覧 |
| 依存に弱点の知らせ（`cargo audit`） | 弱点の中身と、直った版があるかを読む（第11巻 UNIT 10） | 別のフォルダで更新 → テスト → 公開（例10-4） | スモークテスト |
| トークンが漏れた | Turso のトークンを無効にする（UNIT 05 の順番） | 新しいトークンを secrets に入れる | ログインと一覧 |

### RustNote ではここで使う

- **バックアップ:** 本番の DB は Turso なので、point-in-time recovery（Free は 24 時間）と、`turso db shell … .dump` を使います。ローカルの DB は、`VACUUM INTO` で写します。
- **rollback:** 公開ごとのイメージは `fly releases --image` で見られます。RustNote のマイグレーションは、これまで全部「足すだけ」（`CREATE TABLE`）なので、前の版のイメージに戻しても動きます。
- **更新:** Rust の版は `rust-toolchain.toml` と `Dockerfile` の2か所、Topcoat の版は `Cargo.toml` と `Dockerfile`（topcoat CLI）の2か所に書いてあります。更新するときは、組で直します。

```text
rust-toolchain.toml: channel = "1.100.1"
Dockerfile:          FROM rust:1.100.1-trixie AS builder
Dockerfile:          RUN cargo install topcoat-cli --version 0.12.1 --locked
Cargo.toml:          topcoat = "=0.12.1"
Cargo.toml:          rust-version = "1.99"
```

### 練習問題

**問1:** 例10-1の場面A では、`rustnote.db` だけのコピーでも、5件全部が入っていました。それなら、RustNote しか DB を開いていない間は、ファイルのコピーでバックアップしてよいでしょうか。

**問2:** 例10-3で、v2 を公開していた間に、利用者が新しいノートを作りました。v1 に戻したあと、そのノートはどうなるでしょうか。

**問3:** Turso の DB で、まちがえて、ある人のノートを全部消してしまいました。消したのは 30 分前です。戻す手順と、気をつけることを書いてください。

### 解答と解説

**問1の解答:**

- よくありません。コピーしている、ちょうどその時にリクエストが来て書き込みが起きると、その間だけ `-wal` ができ、本体のファイルも書き換わっています。コピーが、書き込みの途中の形になるかもしれません。
- SQLite の公式のドキュメント（How To Corrupt An SQLite Database File）でも、ファイルのコピーで安全なのは、書き込みの途中でないときだけとされています。動いている DB でも安全な方法として、`VACUUM INTO` が挙げられています。
- `VACUUM INTO` は、SQLite を通して、ある瞬間の DB 全体を写すので、いつ取っても形がそろいます。取った写しは、`integrity_check` と件数で確かめます（`u10_count`）。

**問2の解答:**

- 残ります。イメージを戻しても、DB（ボリュームや Turso）の中身は変わらないからです。例10-3でも、v2 の間にスモークテストが作ったユーザーとノートは、同じボリュームの DB に書かれています。
- ただし v2 が、v1 の知らない列や表に書いていた場合は、その分を v1 は使いません。だから新しい列は「足すだけ」にして、v1 がそのまま動けるようにしておきます（UNIT 07）。

**問3の解答（例）:**

1. 消した時刻より前（たとえば 35 分前）を、UTC で決めます。
2. `turso db create rustnote-restore --from-db rustnote --timestamp 2026-10-31T01:25:00Z` のように、その時刻の、新しい DB を作ります。元の DB は、そのまま残ります。
3. 新しい DB のトークンを作り、`fly secrets set` で、`DATABASE_URL` と `DATABASE_AUTH_TOKEN` を入れ替えます（UNIT 05。マシンが動かし直されます）。
4. スモークテストと、その人のノートの数で確かめます。

- **気をつけること:** 戻した時刻のあとに、ほかの人が書いたノートは、新しい DB にはありません。元の DB から、その分だけを取り出して足すかを決めます（第7巻 UNIT 10 の `ATTACH` の考え方）。Free プランでは、戻せるのは 24 時間以内です。古い DB は、確かめ終わってから消します。

### まとめ

- 動いている DB の `rustnote.db` だけをコピーすると、ほかの接続が開いている間は、`-wal` にある分（例では3件）が抜けた。`VACUUM INTO` の写しには、全部（8件）入っていた。
- 突然止まったあとは `-wal` が残るが、3つそろったまま開けば全部（10件）見えた。戻すときは、`rustnote.db`・`-wal`・`-shm` を全部よけてから写しを置く。`-wal` を残したまま上書きすると、DB が壊れた（`database disk image is malformed`）。
- 壊れた版は、前の版のイメージで動かせば戻る。DB・secrets・`fly.toml` は戻らないので、マイグレーションは「足すだけ」にしておく。Fly.io では `fly releases --image` と `fly deploy --image`。
- 依存の更新は、`--dry-run` で見て、別のフォルダで更新し、テストを通してから公開する。版を書く場所が2か所ある物は、組で直す。

## この巻のまとめ

この巻の UNIT 01〜10 で、次のことができるようになったかを確かめましょう。できたものに印を付けてください。

**UNIT 01: release ビルドと再現性**

- ☐ debug と release の違いを、大きさ（約 22.1 MB と 11.8 MB）・速さ（ハッシュ化 約 740 ms と 35 ms）・整数のあふれ（panic と折り返し）で説明できる
- ☐ `cargo build --release --locked` → `topcoat asset bundle --release` の順で本番用の実行ファイルを作り、起動して `GET /health` で確かめられる
- ☐ 実行ファイルは「自分の隣の `assets\`」を、DB は「今いるフォルダ」（または `DATABASE_URL`）を使うことを説明できる
- ☐ `no asset bundle at ...` と `os error 10048` のエラーを読み、直し方を言える
- ☐ 同じソースから作った実行ファイルの中身が違う理由（リンクした時刻・識別番号）と、作る場所が中身に入り込むこと（ユーザーフォルダの場所・`asset!` のクレートの場所）を、実際の比べ方で説明できる
- ☐ release でも整数のあふれに気づけるよう、大きい型・`checked_*`・`overflow-checks = true` のどれかを選べる
- ☐ コミット・Rust の版・`Cargo.lock` と実行ファイルの指紋を、`release-record.txt` に記録できる

**UNIT 02: multi-stage の Dockerfile**

- ☐ RustNote の Dockerfile の builder の段と実行用の段が、それぞれ何を入れ、何を入れないかを、docker history の結果で説明できる
- ☐ 1段だけの Dockerfile と比べて、大きさ（3.98GB と 170MB）・中の道具・動かす利用者（root と app）の違いを言える
- ☐ Docker のキャッシュが段ごとに効くことと、ソースを1行変えると cargo build が全部やり直しになる理由を説明できる
- ☐ キャッシュのマウントで target/ を残し、やり直しを短くできる
- ☐ 実行用の段の Linux のちがい（alpine で no such file or directory）・COPY --from の場所・/data の持ち主のまちがいが、それぞれどこで、どう止まるかを言える

**UNIT 03: アセットの束を本番用に作る**

- ☐ topcoat asset bundle --release が、中で cargo build をして、実行ファイルの asset! の印から束を作ることと、先に --locked でビルドしておく理由を言える
- ☐ manifest.toml の id・file・hash・content_type と、指紋付きの名前の決まり方を説明できる
- ☐ 束が 1 年間 immutable のキャッシュと gzip・br の圧縮で配られることを、本物の応答で確かめられる
- ☐ CSS を変えて束を作り直し忘れると、エラーも無く古い CSS のままになることを示せる
- ☐ topcoat CLI と topcoat クレートの版がずれたときの警告を読み、CLI をそろえられる

**UNIT 04: fly launch・fly.toml・ポート**

- ☐ fly.toml の各項目（app・primary_region・[build]・[env]・[http_service]・ヘルスチェック・[[vm]]）と、RustNote の設定の対応を説明できる
- ☐ ブラウザから RustNote までの道筋（443 → 入口 → internal_port 8080 → 0.0.0.0:8080）を言える
- ☐ fly launch がすること（調べる・名前と場所・fly.toml・公開）と --no-deploy を、公式のドキュメントにそって説明できる
- ☐ fly.toml と Dockerfile の食い違い（PORT・force_https・[env] の秘密）を、手元の道具とコンテナで見つけられる

**UNIT 05: secrets・設定・入れ替え**

- ☐ RustNote の設定の値を、秘密の値（トークン）と秘密でない値に分け、置き場所（fly secrets・[env]・ENV）と勝ち負けを言える
- ☐ ENV で焼き込んだトークンが docker image inspect と docker history で読めることを示し、漏れたら入れ替える理由を言える
- ☐ .dockerignore が無いと .env が builder の段に入りビルドに送られることを、実際のビルドで示せる
- ☐ fly secrets set・--stage・fly secrets deploy・list・unset と、Turso のトークンの入れ替えの順番を説明できる

**UNIT 06: health check と起動の順番**

- ☐ RustNote の /health が DB に SELECT 1 をして 200・503 を返すことを、sqld を止めたり動かしたりして確かめられる
- ☐ Fly.io のヘルスチェックが失敗したマシンには振り分けないが、動かし直しはしないことを、公式のドキュメントにそって言える
- ☐ DB が無いまま起動すると、マイグレーションで止まって終了コード 1 になり、restart policy（on-fail）で動かし直されることを説明できる
- ☐ 起動から 200 までの時間を測って、grace_period を決められる

**UNIT 07: migration を出す順番と release command**

- ☐ 起動のたびに migrate をかける作りで、同時に起動したマシンがぶつかる理由を、例7-1の結果で説明できる
- ☐ Fly.io の release_command のしくみ（新しいイメージで1回・失敗で公開を止める・volume は無い）を言え、--migrate-only の動かし方を足して確かめられる
- ☐ 足すだけのマイグレーションと、名前を変えるマイグレーションで、古い版が動くかの違いを示せる
- ☐ 広げてから縮める（expand / contract）の4つの手順を言える

**UNIT 08: deploy・ログ・動作の確かめ・独自ドメイン**

- ☐ fly deploy がすること（イメージ・release command・rolling・起動の直後の見張り）を、公式のドキュメントにそって説明できる
- ☐ 本物の URL で7つを順に試すスモークテストを作り、正しい公開と壊れた公開の両方で結果を読める
- ☐ アクセスログで、スモークテストの1つ1つのリクエストを見つけられる
- ☐ 独自ドメインの手順（fly certs add・CNAME か A/AAAA・証明書の自動発行）を説明できる

**UNIT 09: 台数・地域・費用・Turso との距離**

- ☐ DB までの遅れを入れた実験で、1回の表示の時間が、往復の回数の分だけ増えることを示せる
- ☐ RustNote が DB に送ったリクエストを数えて、読む SQL 1つで describe と cursor の2回になることを確かめられる
- ☐ マシンと DB を、利用者の近くの同じ地域（nrt・aws-ap-northeast-1）に置く理由を説明できる
- ☐ 台数（止める／動かす・いつも1台・2台以上）と費用（Fly.io・Turso の公式の料金）の釣り合いを考えられる

**UNIT 10: rollback・backup・障害からの復旧・更新**

- ☐ ほかの接続が開いている間に DB のファイルだけをコピーすると、-wal の分が抜けることを示し、VACUUM INTO でバックアップを取れる
- ☐ 戻すときは rustnote.db・-wal・-shm を全部よけてから写しを置き、件数と integrity_check で確かめられる
- ☐ 壊れた版を、前の版のイメージで戻せる。Fly.io の fly releases --image・fly deploy --image と、戻らない物（DB・secrets・fly.toml）を言える
- ☐ 依存の更新を、dry-run → 別のフォルダで更新 → テスト → 公開の順に進め、版を書く場所を組で直せる

## 用語ミニ辞典

この巻（UNIT 01〜10）に出てきた用語です。

### UNIT 01 の用語

| 用語 | 意味 |
|---|---|
| debug ビルド | `cargo build` で作る試し用の実行ファイル。最適化なし、整数のあふれを確かめる。`target\debug` にできる |
| release ビルド | `cargo build --release` で作る本番用の実行ファイル。最適化あり、既定では整数のあふれを確かめない。`target\release` にできる |
| 最適化 | 同じ動きのまま、速く小さくなるように、コンパイラーがプログラムを作り直すこと |
| `cfg!(debug_assertions)` | debug ビルドなら `true`、release ビルドなら `false` になる式 |
| 整数のあふれ（オーバーフロー） | 計算の答えが、型で表せる範囲を超えること。debug は panic、release は既定で折り返す |
| `checked_add` / `checked_mul` | あふれたら `None` を返す計算。あふれたことをプログラムで扱える |
| `overflow-checks` | `[profile.release]` に書くと、release でもあふれを確かめる設定 |
| アセットの束 | `topcoat asset bundle` が作る、CSS などのファイルと目録（`manifest.toml`）。実行ファイルの隣の `assets\` に置く |
| 再現性 | 同じソース・同じ道具・同じ部品から、いつ誰が作っても同じ物ができること |
| SHA-256 の指紋 | ファイルの中身から計算した長い値。1 バイトでも違えば、まったく別の値になる。`Get-FileHash` で表示できる |
| `/Brepro` | Windows のリンカーに、時刻の代わりに中身から計算した値を使わせる指定 |
| `--remap-path-prefix` | 実行ファイルに入れるフォルダの場所の文字を、別の文字に置き換える rustc の指定 |
| `RUSTFLAGS` | cargo が rustc に渡す追加の指定を書く環境変数。変えると全部のクレートが作り直しになる |
| os error 10048 | Windows の「そのアドレスとポートは、もう使われている」エラー |

### UNIT 02 の用語

| 用語 | 意味 |
|---|---|
| multi-stage ビルド | 1つの Dockerfile に FROM を2つ以上書き、前の段で作った物から要る物だけを COPY --from で運ぶ作り方 |
| レイヤー | イメージを作る1つ1つの手順の結果。同じ手順・同じ材料なら、前のビルドの結果（キャッシュ）を使い回す |
| `CACHED` | docker build の記録で、その手順の結果を前のビルドから使い回したという印 |
| glibc | Linux の C の基本のライブラリ。新しい glibc で作った実行ファイルは、古い glibc の上では動かないことがある |
| `docker history` | イメージのレイヤーと、それぞれの大きさ・作った手順を並べて見るコマンド |
| キャッシュのマウント | `RUN --mount=type=cache,…` で、ビルドをまたいでフォルダ（target/ など）を取っておくしくみ。イメージには残らない |
| 最小権限 | プログラムに、要る分だけの権限しか与えない考え方。RustNote は app で動き、書けるのは /data だけ |

### UNIT 03 の用語

| 用語 | 意味 |
|---|---|
| アセットの束 | CSS などを指紋付きの名前にして、目録と一緒にまとめたフォルダ。RustNote では実行ファイルの隣の assets/ |
| `manifest.toml` | 束の目録。asset! の id と、束の中のファイルの名前・指紋・種類の対応を書く |
| 指紋（ハッシュ） | ファイルの中身から計算した値。中身が1文字でも変われば、別の値になる |
| 圧縮 | 同じ情報のまま、送る中身を小さくすること。HTTP では gzip と br（Brotli）がよく使われる |
| `Accept-Encoding` | ブラウザが、読める圧縮の方式を伝える見出し |
| `vary` | 同じ URL でも、ある見出し（ここでは Accept-Encoding）によって中身が違う、という印 |

### UNIT 04 の用語

| 用語 | 意味 |
|---|---|
| fly.toml | Fly.io でアプリを動かすときの設定ファイル（TOML）。名前・地域・ポート・ヘルスチェック・マシンの大きさを書く |
| リージョン | Fly.io のマシンを置く場所。3文字の名前（nrt は東京） |
| `internal_port` | Fly.io の入口が、マシンの中のどのポートへリクエストを届けるか |
| `force_https` | http:// のリクエストを https:// へ移す設定 |
| `auto_stop_machines` | 使われていない間、マシンを止めるか（"off"・"stop"・"suspend"） |
| `tomllib` | Python の標準の、TOML を読むための部品 |

### UNIT 05 の用語

| 用語 | 意味 |
|---|---|
| secret | パスワードやトークンのような秘密の設定の値。Fly.io では fly secrets set で保管し、起動のときに環境変数で渡す |
| 入れ替え（ローテーション） | 秘密の値を、決まった時期や漏れたおそれがあるときに、新しい値に替えること |
| `fly secrets set` | 秘密の値を Fly.io に保管し、マシンを入れ替えて渡すコマンド（`--stage` で、登録だけ） |
| `docker image inspect` | イメージの設定（環境変数・利用者・ポートなど）を見るコマンド |
| `turso db tokens invalidate` | その DB（同じグループ）のトークンを全部使えなくする Turso のコマンド。短い停止がある |

### UNIT 06 の用語

| 用語 | 意味 |
|---|---|
| ヘルスチェック | 動いているアプリに決まった間をおいてリクエストを送り、正しく答えられるかを確かめること |
| sqld | libSQL のサーバー。Turso と同じ形（Hrana）で、ネットごしに SQL を受け付ける。手元の Docker で動かせる |
| Hrana | libSQL のクライアントとサーバーの間の、HTTP などでの話し方の決まり |
| restart policy | マシン（コンテナ）のプロセスが終わったとき、動かし直すかの決まり。Fly.io の既定は on-fail |
| `grace_period` | 起動してから、最初のヘルスチェックまで待つ時間 |
| 503 | Service Unavailable。今は仕事ができない、という状態コード |

### UNIT 07 の用語

| 用語 | 意味 |
|---|---|
| release command | 新しい版のマシンを入れ替える前に、新しいイメージで1回だけ動かすコマンド。マイグレーションをここで済ませる |
| expand / contract | DB の形を変えるとき、まず足し（広げ）、全部のコードが新しい形になってから古い物を消す（縮める）進め方 |
| `--migrate-only` | この巻で RustNote のコピーに足した、マイグレーションだけをして終わる動かし方 |
| rolling | マシンを順番に入れ替える公開のやり方 |
| `ALTER TABLE … ADD COLUMN` | 表に列を足す SQL。古い版のコードはその列を知らなくても動く |

### UNIT 08 の用語

| 用語 | 意味 |
|---|---|
| スモークテスト | 公開した直後に、大事な使い方をひととおり、本物の URL で試すこと |
| 独自ドメイン | 自分のドメインで、アプリを開けるようにすること。DNS のレコードで Fly.io に向ける |
| CNAME | DNS のレコードの1つ。名前を、別の名前に向ける（サブドメインに使う） |
| A・AAAA | DNS のレコード。名前を、IPv4・IPv6 のアドレスに向ける |
| Let's Encrypt | HTTPS の証明書を自動で無料で発行するしくみ。Fly.io が使う |
| `fly logs` | Fly.io のマシンのログを見るコマンド |

### UNIT 09 の用語

| 用語 | 意味 |
|---|---|
| レイテンシ | 1回の往復にかかる時間。距離が遠いほど長くなる |
| toxiproxy | 2つのプログラムの間にはさんで、通信をわざと遅くしたり切ったりできる道具 |
| Hrana | libSQL のサーバーと HTTP で話すときの決まり。`/v3/pipeline`・`/v3/cursor` に JSON を送る |
| リージョン | マシンや DB を置く地域。Fly.io の `nrt`、Turso の `aws-ap-northeast-1` など |
| `min_machines_running` | いつも動かしておくマシンの最小の数。0 なら、使われていない間は全部止まる |
| 読んだ行・書いた行 | Turso の費用を決める量。SQL が読んだ行の数と、書いた行の数 |

### UNIT 10 の用語

| 用語 | 意味 |
|---|---|
| WAL | 書き込みを、まず -wal のファイルに書き、あとで本体に書き戻す SQLite のしくみ |
| `-wal`・`-shm` | WAL の書き込みの記録と、その目次のファイル。DB の一部なので、本体と組で扱う |
| `VACUUM INTO` | 動いている DB の、ある瞬間の全体を、1つのファイルに写す SQL |
| `PRAGMA integrity_check` | DB のファイルの形が壊れていないかを確かめる SQL。壊れていなければ ok |
| rollback | 新しい版に問題があったとき、前の版（イメージ）に戻すこと。DB の中身は戻らない |
| point-in-time recovery | Turso で、過去の時刻の状態の DB を、新しい DB として作ること |
