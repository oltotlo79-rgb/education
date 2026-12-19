<div style="page-break-after: always; text-align: center; margin: 0; padding: 0;">
<img src="assets/cover.jpg" alt="表紙" style="width: 100%; max-height: 175mm; object-fit: cover; border-radius: 10px;">
<div style="margin-top: 14px; font-size: 11px; letter-spacing: 0.18em; color: #c2410c; font-weight: 700;">VOLUME 20 / RUST BACKEND MASTERY — WINDOWS SERVER EDITION</div>
<div style="font-size: 26px; font-weight: 800; color: #0f172a; margin-top: 6px; line-height: 1.35;">Windows 版④ 画像を圧縮して DB にしまう</div>
<div style="font-size: 13px; color: #475569; margin-top: 8px;">ノートに画像を付ける。別の置き場所は使わず、できるだけ小さくしてから PostgreSQL の中にしまう</div>
</div>

# 第20巻: Windows 版④ 画像を圧縮して DB にしまう

## この巻で身に付けること

RustNote のノートに、画像（写真や、書類を撮った物）を付けられるようにします。

画像を置く場所は、**別には用意しません**。第18巻で入れた PostgreSQL の中に、ノートと一緒にしまいます。こうすると、バックアップは PostgreSQL の分だけで済み、「ノートはあるのに画像が無い」ということも起きません。

その代わり、画像はノートの文字よりずっと大きいので、そのまましまうと DB がすぐに大きくなります。そこで、受け取った画像を、**見た目をなるべく保ったまま、できるだけ小さく作り直して**からしまいます。この教材で実際に測ると、壁紙の写真は元の 2〜6%、書類の画像は元の 11% ほどになりました。

### 到達目標

この巻を終えると、次のことができるようになります。

- 画像を DB にしまう利点と注意を、別の置き場所を使う場合と比べて説明できる
- 画素・縦横の大きさ・画質・圧縮の形（JPEG・PNG・WebP）の関係を説明し、RustNote が「長い辺 1600 ピクセル・WebP・画質 75」にした理由を、測った数で説明できる
- Rust の image クレートと webp クレートで、画像を読み、向きを直し、縮め、WebP にするコードを読める
- 「画像の爆弾」（小さなファイルが、読むと巨大になる物）を、読む前に断る仕組みを説明でき、断れていなかった問題をテストで見つけて直した手順をたどれる
- ファイルを送るフォーム（multipart）を受け取り、重い仕事を別のスレッドに任せ、大きすぎる時に分かりやすいエラーを返せる
- PostgreSQL の `BYTEA`・TOAST・`STORAGE EXTERNAL` を説明し、画像が本当に圧縮し直されていないかを確かめられる
- 画像を返すときのヘッダー（`Cache-Control`・`X-Content-Type-Options`）の意味を説明できる
- DB の大きさの増え方を見積もり、見張る SQL を書ける

### 学習地図

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-20-001" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="6" y="30" width="708" height="110" rx="12" fill="#eff6ff"/>
<rect x="6" y="160" width="708" height="110" rx="12" fill="#ecfdf5"/>
<text x="360" y="20" font-size="13" fill="#475569" text-anchor="middle">上の段から順に進みます（各段の中は左から右へ）</text>
<text x="60" y="80" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">小さく</text>
<text x="60" y="100" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">する</text>
<text x="60" y="210" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">受け取って</text>
<text x="60" y="230" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">しまう</text>
<rect x="120" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="185" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 01</text>
<text x="185" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">DB にしまう</text>
<text x="185" y="110" font-size="11" fill="#475569" text-anchor="middle">利点と注意</text>
<rect x="268" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="333" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 02</text>
<text x="333" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">画像と圧縮</text>
<text x="333" y="110" font-size="11" fill="#475569" text-anchor="middle">測って決める</text>
<rect x="416" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="481" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 03</text>
<text x="481" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">Rust で縮める</text>
<text x="481" y="110" font-size="11" fill="#475569" text-anchor="middle">読む・回す・WebP</text>
<rect x="564" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="629" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 04</text>
<text x="629" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">上限と爆弾</text>
<text x="629" y="110" font-size="11" fill="#475569" text-anchor="middle">読む前に断る</text>
<line x1="250" y1="85" x2="264" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-20-001)"/>
<line x1="398" y1="85" x2="412" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-20-001)"/>
<line x1="546" y1="85" x2="560" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-20-001)"/>
<rect x="120" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="185" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 05</text>
<text x="185" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">受け取る</text>
<text x="185" y="240" font-size="11" fill="#475569" text-anchor="middle">multipart</text>
<rect x="268" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="333" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 06</text>
<text x="333" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">しまう</text>
<text x="333" y="240" font-size="11" fill="#475569" text-anchor="middle">BYTEA・TOAST</text>
<rect x="416" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="481" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 07</text>
<text x="481" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">見せる</text>
<text x="481" y="240" font-size="11" fill="#475569" text-anchor="middle">ヘッダーと 404</text>
<rect x="564" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="629" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 08</text>
<text x="629" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">見積もりと運用</text>
<text x="629" y="240" font-size="11" fill="#475569" text-anchor="middle">DB の大きさ</text>
<line x1="250" y1="215" x2="264" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-20-001)"/>
<line x1="398" y1="215" x2="412" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-20-001)"/>
<line x1="546" y1="215" x2="560" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-20-001)"/>
<path d="M629,125 L629,145 L185,145 L185,171" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-20-001)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図20-1: この巻の学習地図</div>
</div>

| 単元 | テーマ | ひとことで言うと |
|---|---|---|
| UNIT 01 | DB にしまう | 置き場所を1つにすると、守るのも戻すのも楽。その代わり、小さくしてからしまう |
| UNIT 02 | 画像と圧縮 | 縦横を縮め、WebP にすると、元の 2〜11% になった |
| UNIT 03 | Rust で縮める | 形を当てる → 読む → 向きを直す → 縮める → WebP |
| UNIT 04 | 上限と爆弾 | 大きさ・縦横・メモリの上限を、読む前に確かめる |
| UNIT 05 | 受け取る | ファイルを送るフォームを読み、重い仕事は別のスレッドで |
| UNIT 06 | しまう | `BYTEA` の列へ。PostgreSQL にもう一度圧縮させない |
| UNIT 07 | 見せる | ブラウザに「1年取っておいてよい」と伝え、他人の画像は 404 |
| UNIT 08 | 見積もりと運用 | 1年で何 GB 増えるかを測った数で見積もり、見張る |

### 前提知識（先に読んでおく巻）

- **第5巻（async）:** `spawn_blocking`（重い仕事を別のスレッドに任せる）。
- **第6巻（HTTP と Topcoat）:** フォーム、状態コード、ヘッダー。
- **第18巻・第19巻（Windows 版②③）:** PostgreSQL と、PostgreSQL 版の RustNote（リポジトリ・マイグレーション・テスト）。

> **注意:** この巻のコードは、完成したコード `Rust\rustnote_windows` の `src\images.rs`・`src\repository\images.rs`・`src\routes\notes\id\images.rs` と、その下の `image_id.rs` などです。画像のページを開くには、ログイン（第21巻）が要ります。この巻の HTTP の試しは、第21巻のやり方でログインしてから行いました。

### 使うツールと版

| 項目 | 版・内容 |
|---|---|
| image | 0.25.10（画像を読む・縮める Rust の部品） |
| webp | 0.3.1（画像を WebP にする部品。中で Google の libwebp を使う） |
| PostgreSQL | 19.0（練習のポートは 5433） |
| Topcoat | 0.12.1（`multipart` の機能を入れる） |
| Rust | 1.100.1 |
| 測ったパソコン | Windows 11（ARM64）の開発用のパソコン。時間は、本番と同じ最適化した版（`--release`）で測った |

## UNIT 01: 画像を DB にしまう考え方

### この単元のゴール

- 画像の置き場所を「DB の中」にする利点と注意を、「別の置き場所」と比べて説明できる
- 画像を小さくしてからしまう理由を説明できる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 210" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<rect x="20" y="20" width="330" height="170" rx="12" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="185" y="46" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">別の置き場所: 書類はキャビネット、写真は倉庫</text>
<text x="185" y="98" font-size="34" text-anchor="middle">🗄️ ＋ 🏚️</text>
<text x="185" y="134" font-size="12" fill="#0f172a" text-anchor="middle">2か所を、同じ時刻にそろえて守る必要がある</text>
<text x="185" y="156" font-size="12" fill="#0f172a" text-anchor="middle">片方だけ戻すと「書類はあるのに写真が無い」</text>
<rect x="370" y="20" width="330" height="170" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="535" y="46" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">DB の中: 写真を縮めて、書類と同じ封筒へ</text>
<text x="535" y="98" font-size="34" text-anchor="middle">🗄️ ✉️📷</text>
<text x="535" y="134" font-size="12" fill="#0f172a" text-anchor="middle">守るのも戻すのも、キャビネット1つ分</text>
<text x="535" y="156" font-size="12" fill="#0f172a" text-anchor="middle">ただし、封筒に入る大きさに縮めておく</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図20-2: たとえ話の絵。写真を縮めて、書類と同じ封筒に入れる</div>
</div>

会社の書類（ノート）と、それに付ける写真（画像）を、どこにしまうかを考えます。

- **別の置き場所:** 書類はキャビネット（DB）、写真は倉庫（ファイルの置き場所）にしまい、書類には「写真は倉庫の何番の棚」と書いておく。キャビネットと倉庫の2か所を、同じ時刻にそろえて守る（バックアップする）必要があります。片方だけ古い状態に戻すと、「書類はあるのに写真が無い」ことが起きます。
- **DB の中:** 写真を縮めて、書類と同じ封筒に入れる。守るのも戻すのも、キャビネット1つ分で済みます。ただし、封筒に入る大きさまで縮めておかないと、キャビネットがすぐにいっぱいになります。

RustNote の Windows 版は、仮想サーバー1台だけで動かし、別の置き場所を用意しない、と決めました。だから「DB の中」を選び、**縮めてからしまいます**。

### 図で理解する

| 比べること | 別の置き場所（ファイル・クラウドのストレージ） | DB の中（RustNote） |
|---|---|---|
| バックアップ | DB とファイルの2つ。時刻をそろえる工夫が要る | `pg_dump` の1つで済む（第18巻 UNIT 09） |
| 消したとき | ノートを消しても、ファイルが残ることがある | ノートを消すと、画像も一緒に消える（`ON DELETE CASCADE`） |
| 他人に見せない | ファイルの置き場所にも、見せる・見せないの設定が要る | ノートと同じ SQL の条件（持ち主）で守れる |
| DB の大きさ | 小さいまま | 画像の分だけ大きくなる → **小さくしてからしまう** |
| とても大きなファイル（動画など） | 向いている | 向いていない（RustNote は画像だけ・1枚 10 MB まで） |

### RustNote ではここで使う

- 画像の表 `note_images` を足しました（`migrations\0004_note_images.sql`。UNIT 06）。
- 受け取った画像は、`src\images.rs` の `compress` で小さくしてから（UNIT 02〜04）、表にしまいます。

### 練習問題

1. 画像を別の置き場所にしまうと、バックアップで何に気を付ける必要がありますか。
2. 画像を DB にしまうとき、いちばん気を付けることは何ですか。

### 解答と解説

1. DB と画像の置き場所の2つを、同じ時刻の状態にそろえて取ることです。ずれると、戻したときに「ノートはあるのに画像が無い」「画像はあるのにノートが無い」が起きます。
2. DB が大きくなりすぎないように、画像を小さくしてからしまうことです。DB が大きいと、バックアップや戻すのにも時間がかかります。

### まとめ

- RustNote の Windows 版は、画像を PostgreSQL の中にしまう。置き場所が1つなので、守るのも戻すのも楽。
- その代わり、画像は受け取ったときに、できるだけ小さく作り直してからしまう。

## UNIT 02: 画像と圧縮

### この単元のゴール

- 画素（ピクセル）・縦横の大きさ・ファイルの大きさの関係を説明できる
- JPEG・PNG・WebP の違いと、「画質」の意味を説明できる
- RustNote の決めた値（長い辺 1600・WebP・画質 75・サムネイル 320）を、測った数で説明できる

### たとえ話でつかむ

画像は、とても細かい**モザイクのタイル**（画素・ピクセル）を、縦と横に並べた物です。3840×2160 の画像は、横に 3840 枚・縦に 2160 枚、全部で約 830 万枚のタイルでできています。

タイルの数を減らせば（縦横を縮めれば）、絵は小さくなります。パソコンの画面で見るだけなら、横 1600 枚もあれば十分です。

さらに、「この辺りは同じような色だから、まとめて『青が 20 枚続く』と書く」ような書き方の工夫（圧縮）をすると、もっと小さくなります。

> **用語:** 画素・ピクセル（pixel：画像を作っている、いちばん小さな色の点。「3840×2160」は、横 3840 個・縦 2160 個の点でできている、という意味）

### 図で理解する

| 形 | 得意な物 | 縮め方 | RustNote では |
|---|---|---|---|
| JPEG（ジェイペグ） | 写真 | 目で分かりにくい細かい所を捨てる（元には戻らない） | 受け取れる |
| PNG（ピング） | 図・文字・画面の写し | 何も捨てない（元に戻せる） | 受け取れる |
| GIF（ジフ） | 色の少ない絵・動く絵 | 何も捨てないが、色は 256 色まで | 受け取れる（動く絵は最初の1枚） |
| WebP（ウェッピー） | 写真も図も | JPEG より小さくなりやすい。今のブラウザはみな表示できる | **しまう形はこれ** |

- 「何かを捨てて小さくする」縮め方を **非可逆圧縮**、「何も捨てない」縮め方を **可逆圧縮** と言います。
- **画質**（quality）は、非可逆圧縮で「どのくらい捨てるか」の目盛りです。0〜100 で、小さいほどファイルは小さく、ぼやけます。

> **用語:** 非可逆圧縮（ひかぎゃくあっしゅく：元に戻らない縮め方。目で分かりにくい情報を捨てる）・可逆圧縮（かぎゃくあっしゅく：元に完全に戻せる縮め方）

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`image/jpeg`・`image/png`・`image/gif`・`image/webp`**（Content-Type の値）: ブラウザやサーバーに、「中身はこの形の画像です」と伝える名前（MIME タイプ）。

<!-- /first-use -->

### まず動かす最小コード

RustNote と同じ方法で画像を縮めて、大きさを比べる小さなプログラムを用意しました（`examples\compress.rs`）。

```powershell
cargo run --release --example compress -- C:\Windows\Web\Screen\img100.jpg D:\claude-tmp\upl\document.jpg
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`cargo run --example 名前`**（cargo のコマンド）: `examples` フォルダの中の `名前.rs` を、ビルドして動かします。アプリ本体とは別の、試しや見本のためのプログラムを置く場所です。
> - **`cargo run … -- 引数`**（cargo のコマンド）: `--` より後ろは、cargo ではなく、動かすプログラムに渡されます。

<!-- /first-use -->

実際の出力です。

```text
    Finished `release` profile [optimized] target(s) in 0.72s
     Running `target\release\examples\compress.exe 'C:\Windows\Web\Screen\img100.jpg' 'D:\claude-tmp\upl\document.jpg'`
img100.jpg
  元の画像    : 3840×2160    1033330 バイト
  縮めた画像  : 1600×900      23048 バイト（元の 2.2%）
  サムネイル  :                 2960 バイト
  かかった時間: 0.41 秒
document.jpg
  元の画像    : 2479×3508     797278 バイト
  縮めた画像  : 1131×1600      89522 バイト（元の 11.2%）
  サムネイル  :                 5722 バイト
  かかった時間: 0.55 秒
```

- `img100.jpg` は、Windows に入っている壁紙の写真です（`C:\Windows\Web\Screen\`）。
- `document.jpg` は、書類をスキャンした画像の代わりに、第18巻の PDF の 64 ページを、300 dpi（1インチに 300 個の点）の画像にして、JPEG で保存した物です。
- `--release` は、最適化した版（本番と同じ速さ）でビルドする指定です（第11巻）。最適化しない版（`cargo run` だけ）では、1枚に 13 秒ほどかかりました（UNIT 05）。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`dpi`**（画像の言葉）: dots per inch。1インチ（2.54 cm）に並ぶ点の数。紙をスキャンするときの細かさで、300 dpi は書類のスキャンでよく使う細かさです。

<!-- /first-use -->

同じ方法で、Windows に入っている壁紙の写真など 10 枚を縮めた結果です。

| 画像 | 元の縦横 | 元の大きさ | 縮めた縦横 | 縮めた大きさ（元の何%） | サムネイル | かかった時間 |
|---|---|---|---|---|---|---|
| `Screen\img100.jpg` | 3840×2160 | 1,033,330 | 1600×900 | 23,048（2.2%） | 2,960 | 0.43 秒 |
| `Screen\img101.jpg` | 3840×2400 | 833,851 | 1600×1000 | 14,816（1.8%） | 1,628 | 0.56 秒 |
| `Screen\img102.jpg` | 6400×4000 | 1,389,605 | 1600×1000 | 22,004（1.6%） | 1,806 | 0.76 秒 |
| `Screen\img103.jpg` | 3839×2400 | 1,073,197 | 1600×1000 | 60,246（5.6%） | 5,726 | 0.55 秒 |
| `Screen\img104.jpg` | 3840×2400 | 680,031 | 1600×1000 | 16,596（2.4%） | 2,164 | 0.52 秒 |
| `Wallpaper\Spotlight\img14.jpg` | 3840×2400 | 1,602,752 | 1600×1000 | 48,800（3.0%） | 4,816 | 0.53 秒 |
| `Wallpaper\ThemeB\img24.jpg` | 3840×2401 | 1,150,704 | 1600×1000 | 56,298（4.9%） | 3,800 | 0.57 秒 |
| `Wallpaper\ThemeD\img32.jpg` | 3841×2400 | 1,077,710 | 1600×1000 | 26,484（2.5%） | 2,952 | 0.50 秒 |
| `Wallpaper\ThemeC\img28.jpg` | 3840×2400 | 1,111,289 | 1600×1000 | 34,464（3.1%） | 2,164 | 0.56 秒 |
| document.jpg（書類の代わり） | 2479×3508 | 797,278 | 1131×1600 | 89,522（11.2%） | 5,722 | 0.55 秒 |

（大きさの単位はバイト。壁紙は `C:\Windows\Web\` の下にある物。時間は 1 回だけ測った値で、毎回少し変わります）

- 10 枚の平均は、元が約 1,075,000 バイト（約 1 MB）、縮めた画像が約 39,000 バイト、サムネイルが約 3,400 バイトでした。**平均で元の約 3.6%** です。
- 壁紙の写真は、なめらかな色の変化が多く、とても小さくなりました。細かい模様の多い写真（img103・img24）は、少し大きめです。
- 書類の画像は 11.2% で、壁紙より大きめです。文字のふちのような、くっきりした細かい所が多いからです。

文字が読めるかを確かめるために、書類の画像の同じ場所を、並べて見ます。

<img src="images/R20-01_document_compare.webp" alt="元の写真（JPEG・2479×3508・797,278 バイト）の一部と、RustNote が保存した WebP（1131×1600・89,522 バイト）の同じ場所を、上下に並べた絵。下の WebP でも、日本語とコードの文字がはっきり読める。" style="width: 100%;">

<div style="font-size: 12px; color: #64748b; margin-top: 6px; text-align: center;">図20-3: 元の画像（上）と、保存した WebP（下）。同じ場所を同じ大きさに拡大して並べた</div>

- 下の WebP は、元の半分以下の縦横（1131×1600）で、大きさは 11.2% ですが、日本語もコードの文字も読めます。拡大すると、文字のふちが少しにじんでいます。
- 書類の細かい文字（小さな注意書きなど）を読む必要があるときは、UNIT 03 の `MAX_SIDE`（長い辺）を大きくします。その分、DB は大きくなります（UNIT 08）。

### もう一歩: 実務に近い形

#### RustNote の決めた値

`src\images.rs` の先頭で決めています。

```rust
/// 受け付けるファイルの大きさの上限（10 MiB）
pub const MAX_UPLOAD_BYTES: usize = 10 * 1024 * 1024;
/// 読み取ってよい縦・横の上限（ピクセル）
pub const MAX_DECODE_SIDE: u32 = 12_000;
/// 読み取るときに使ってよいメモリの上限（256 MiB）
pub const MAX_DECODE_ALLOC: u64 = 256 * 1024 * 1024;
/// 保存する画像の長い辺の上限（ピクセル）
pub const MAX_SIDE: u32 = 1600;
/// サムネイルの長い辺（ピクセル）
pub const THUMB_SIDE: u32 = 320;
/// WebP の画質（0〜100。数が小さいほど小さくなるが、ぼやける）
pub const QUALITY: f32 = 75.0;
/// サムネイルの画質（小さく表示するので、少し下げてもわからない）
pub const THUMB_QUALITY: f32 = 60.0;
/// 保存する画像の形（ブラウザに知らせる Content-Type）
pub const CONTENT_TYPE: &str = "image/webp";
```

| 値 | 決めた理由 |
|---|---|
| 長い辺 1600 | 社内のパソコンの画面（横 1920 ほど）で、ノートの中に大きく表示しても粗く見えない。書類の文字も読める（図20-3） |
| WebP | 同じ見た目なら JPEG より小さくなりやすく、今のブラウザ（Edge・Chrome・Firefox・Safari）がみな表示できる |
| 画質 75 | WebP を作る Google の道具（cwebp）の、既定の画質と同じ値。図20-3 のとおり、書類の文字も読める |
| サムネイル 320・画質 60 | 一覧で小さく表示するだけなので、小さく・粗くしてよい。1枚 2〜6 KB になった |

> **用語:** サムネイル（thumbnail：一覧で見せるための、小さく縮めた画像。「親指の爪」という意味）

> **用語:** MiB（メビバイト：1024 × 1024 = 1,048,576 バイト。MB（メガバイト）は 1,000,000 バイトのことも、1,048,576 バイトのこともあるので、はっきりさせたいときは MiB と書く）

> **注意:** この教材では、画質を変えて大きさや見た目を比べることはしていません。値を変えるときは、`examples\compress.rs` で、実際に使う画像を縮めて、大きさと見た目を見比べてから決めてください。

### よくあるエラーと読み方

- `examples\compress.rs` に、画像でないファイルを渡すと `notimage.jpg: 縮められません: JPEG・PNG・GIF・WebP の画像を選んでください` と表示されます（実際の表示です。UNIT 04）。

### RustNote ではここで使う

- アプリが受け取った画像は、すべてこの値で縮めてから、DB にしまいます。値を変えても、もう保存した画像は変わりません（新しく受け取った画像から変わります）。

### 練習問題

1. 3840×2400 の画像を、長い辺 1600 に縮めると、縦横はいくつになりますか。タイル（画素）の数は、だいたい何分の1になりますか。
2. JPEG と PNG の、縮め方の違いを説明してください。
3. 書類の画像が、壁紙の写真より大きめ（元の 11.2%）になったのはなぜですか。

### 解答と解説

1. 1600×1000 です（縦横の比 16:10 を保つ）。画素の数は 3840×2400＝約 922 万 → 1600×1000＝160 万なので、約 6 分の 1 です。
2. JPEG は、目で分かりにくい細かい所を捨てて小さくします（非可逆。元には戻らない）。PNG は、何も捨てずに小さくします（可逆。元に戻せる）。
3. 文字のふちのような、くっきりした細かい所が多く、そこは捨てにくい（捨てると読めなくなる）からです。

### まとめ

- 画像は画素（タイル）の並び。縦横を縮めると、画素の数がぐっと減る。
- RustNote は、長い辺 1600・WebP・画質 75 に作り直す。測ると、壁紙は元の 2〜6%、書類は 11% になった。
- 値を決めるときは、実際の画像で縮めて、大きさと見た目を確かめる。

## UNIT 03: Rust で縮める

### この単元のゴール

- `src\images.rs` の `compress` が、画像をどんな順番で作り直すかを説明できる
- image クレートで画像を読み、向きを直し、縮めるコードを読める
- webp クレートで WebP にするコードを読める

### たとえ話でつかむ

写真屋さんに、写真を「アルバム用に小さく焼き直して」と頼む場面です。写真屋さんは、次の順番で作業します。

1. 本当に写真か（ネガか、ただの紙か）を、**中身を見て**確かめる（袋に「写真」と書いてあっても信じない）
2. 大きすぎて作業台に乗らない物は、広げる前に断る（UNIT 04）
3. 横向きに撮った写真は、正しい向きに回す
4. アルバムの大きさに縮める
5. 小さく焼き直す。このとき、裏に書いてあった撮影の場所などのメモは写さない
6. 一覧用に、もっと小さい物も1枚作る

### まず動かす最小コード

`src\images.rs` の `compress` です。

```rust
/// 受け取ったファイルのバイト列を、WebP の画像とサムネイルにする
pub fn compress(bytes: &[u8]) -> Result<Compressed, ImageError> {
    if bytes.is_empty() {
        return Err(ImageError::Empty);
    }
    if bytes.len() > MAX_UPLOAD_BYTES {
        return Err(ImageError::TooLarge {
            max_mb: MAX_UPLOAD_BYTES / 1024 / 1024,
        });
    }

    // 1. ファイルの先頭のバイトを見て、何の形の画像かを当てる（拡張子は信じない）
    let mut reader = ImageReader::new(Cursor::new(bytes))
        .with_guessed_format()
        .map_err(|_| ImageError::Broken)?;
    match reader.format() {
        Some(ImageFormat::Jpeg | ImageFormat::Png | ImageFormat::Gif | ImageFormat::WebP) => {}
        _ => return Err(ImageError::UnsupportedFormat),
    }

    // 2. 読み取る前に、縦横とメモリの上限を決めておく
    let mut limits = Limits::default();
    limits.max_image_width = Some(MAX_DECODE_SIDE);
    limits.max_image_height = Some(MAX_DECODE_SIDE);
    limits.max_alloc = Some(MAX_DECODE_ALLOC);
    reader.limits(limits);

    let mut decoder = reader.into_decoder().map_err(decode_error)?;
    // into_decoder は「縦と横の上限」しか確かめない（ImageReader::decode なら、読み取りに要る
    // メモリも確かめるが、向きの情報を先に読むために into_decoder を使っている）。
    // そこで、読み取りに要るメモリ（縦 × 横 × 1 画素のバイト数）を、読み取る前にここで確かめる
    if decoder.total_bytes() > MAX_DECODE_ALLOC {
        return Err(ImageError::TooBigToDecode {
            max_mb: MAX_DECODE_ALLOC / 1024 / 1024,
        });
    }
    // 3. 写真の向きの情報を先に読んでおく（読めなければ、回さない）
    let orientation = decoder.orientation().unwrap_or(Orientation::NoTransforms);
    let mut image = DynamicImage::from_decoder(decoder).map_err(decode_error)?;
    image.apply_orientation(orientation);

    // 4. 大きすぎる画像は縮める。サムネイルは、縮めた後の画像から作る（そのほうが速い）
    let main = shrink(image, MAX_SIDE);
    let thumb = shrink(main.clone(), THUMB_SIDE);

    // 5・6. WebP にする
    Ok(Compressed {
        data: encode_webp(&main, QUALITY)?,
        thumb: encode_webp(&thumb, THUMB_QUALITY)?,
        width: main.width(),
        height: main.height(),
    })
}
```

> **▼ このコードがやること（日本語で）:** 空のファイルと、10 MiB より大きいファイルを断ります。ファイルの先頭のバイトを見て形を当て、JPEG・PNG・GIF・WebP 以外は断ります。読み取る前に、縦横とメモリの上限を確かめます（UNIT 04）。写真の向きの情報を読んでから画像を読み取り、正しい向きに回します。長い辺 1600 に縮めた画像と、長い辺 320 のサムネイルを作り、両方を WebP にします。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`std::io::Cursor::new(bytes)`**（Rust の標準ライブラリ）: メモリの中のバイト列を、ファイルのように先頭から読めるようにする包み。image クレートはファイルのような物から読むので、受け取ったバイト列をこれで包んで渡します。
> - **`ImageReader::new(…).with_guessed_format()`**（image クレート）: 画像を読む係を作り、ファイルの先頭のバイト（形ごとに決まった印がある）を見て、何の形かを当てます。ファイル名の拡張子（`.jpg` など）は見ません。
> - **`reader.format()`**（image クレート）: 当てた形。`Some(ImageFormat::Jpeg)` などで、分からなければ `None` です。
> - **`ImageFormat::Jpeg | ImageFormat::Png | …`**（Rust のパターン）: `match` の中の `|` は「どれかに当てはまれば」という意味です。
> - **`Limits`**（image クレート）: 画像を読み取るときの上限（縦・横の最大、使ってよいメモリの最大）を決める物。
> - **`reader.into_decoder()`**（image クレート）: 画像の中身を読み取る係（デコーダー）を取り出します。この時点では、縦横などの「頭の部分」だけを読んでいて、画素はまだ読んでいません。
> - **`decoder.orientation()`**（image クレート）: 写真に記録された「向き」の情報（Exif）を読みます。
> - **`DynamicImage::from_decoder(decoder)`**（image クレート）: 画素をすべて読み取り、メモリの中の画像（`DynamicImage`）にします。ここで初めて、画素の分のメモリを使います。
> - **`image.apply_orientation(…)`**（image クレート）: 向きの情報に従って、画像を回したり裏返したりします。

<!-- /first-use -->

> **用語:** Exif（イグジフ：写真のファイルに、撮った日時・カメラ・向き・場所（GPS）などを書き込んでおく決まり）

> **用語:** デコード（decode：圧縮された画像のファイルを、画素の並びに戻すこと。反対に、画素の並びを JPEG や WebP などのファイルにすることをエンコード（encode）と言う）

### もう一歩: 実務に近い形

#### 縮める（`shrink`）

```rust
/// 長い辺が side より大きければ、縦横の比を保ったまま縮める
fn shrink(image: DynamicImage, side: u32) -> DynamicImage {
    if image.width() <= side && image.height() <= side {
        return image;
    }
    // CatmullRom は、きれいさと速さの釣り合いがよい縮め方
    image.resize(side, side, FilterType::CatmullRom)
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`image.width()`・`image.height()`**（image クレート）: 画像の横と縦の画素の数。
> - **`image.resize(幅, 高さ, 縮め方)`**（image クレート）: 縦横の比を保ったまま、決めた幅と高さの枠に収まるように縮めます。`resize(1600, 1600, …)` なら、長い辺が 1600 になります。
> - **`FilterType::CatmullRom`**（image クレート）: 縮めるときに、まわりの画素の色をどう混ぜるかの方法の1つ。きれいさと速さの釣り合いがよい方法です。

<!-- /first-use -->

- 小さな画像（長い辺が 1600 以下）は、そのままにします。小さい画像を大きく引き伸ばしても、きれいにはならず、ファイルが大きくなるだけだからです。

#### WebP にする（`encode_webp`）

```rust
/// WebP にする。透明な部分がある画像は RGBA（色＋透明さ）、無い画像は RGB で渡す
fn encode_webp(image: &DynamicImage, quality: f32) -> Result<Vec<u8>, ImageError> {
    let mut config = webp::WebPConfig::new().map_err(|()| ImageError::Encode)?;
    config.quality = quality;
    // method は 0（速い）〜6（遅いが小さい）。保存は 1 回だけなので、いちばん小さくなる 6 にする
    config.method = 6;
    let (width, height) = (image.width(), image.height());
    let memory = if image.color().has_alpha() {
        let rgba = image.to_rgba8();
        webp::Encoder::from_rgba(&rgba, width, height).encode_advanced(&config)
    } else {
        let rgb = image.to_rgb8();
        webp::Encoder::from_rgb(&rgb, width, height).encode_advanced(&config)
    };
    memory.map(|m| m.to_vec()).map_err(|_| ImageError::Encode)
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`webp::WebPConfig::new()`**（webp クレート）: WebP を作るときの設定。`quality`（画質 0〜100）と `method`（0〜6。大きいほど時間をかけて小さくする）を決めます。
> - **`image.color().has_alpha()`**（image クレート）: その画像が、透明さ（アルファ）の情報を持っているか。
> - **`to_rgba8()`・`to_rgb8()`**（image クレート）: 画素を、「赤・緑・青・透明さ」の4つ（RGBA）か、「赤・緑・青」の3つ（RGB）の、それぞれ 8 ビットの並びにします。
> - **`webp::Encoder::from_rgb(…).encode_advanced(&config)`**（webp クレート）: 画素の並びを、設定に従って WebP のファイルのバイト列にします。
> - **`memory.to_vec()`**（webp クレート）: できた WebP を、Rust の `Vec<u8>`（バイトの並び）に写します。

<!-- /first-use -->

> **用語:** RGB・RGBA（色を、赤（Red）・緑（Green）・青（Blue）の明るさの組で表す方法。A は Alpha（透明さ））

- PNG の図には、透明な部分を持つ物があります。透明さの情報を捨てると、透明な所が黒くなってしまうので、持っている画像は RGBA のまま WebP にします。

#### 付属の情報（撮った場所など）は残らない

WebP は、縮めた後の**画素の並びだけ**から作り直します。だから、元の写真の Exif に書いてあった、撮った日時・カメラの種類・撮った場所（GPS）などは、保存する画像には入りません。スマートフォンで撮った写真を付けても、撮った場所が社内の人に見えてしまうことはありません。

#### 自動テスト

`src\images.rs` の中に、5つのテストを書いています。`cargo test --lib images::` で、この5つだけを動かした実際の出力です（UNIT 04 で直した後）。

```text
    Finished `test` profile [unoptimized + debuginfo] target(s) in 9.92s
     Running unittests src\lib.rs (target\debug\build\rustnote/6a4090753272f620\out\rustnote-6a4090753272f620.exe)

running 5 tests
test images::tests::empty_and_unknown_files_are_rejected ... ok
test images::tests::memory_limit_is_checked_before_decoding ... ok
test images::tests::too_many_pixels_are_rejected_before_decoding ... ok
test images::tests::small_image_keeps_its_size ... ok
test images::tests::big_image_is_shrunk_and_becomes_webp ... ok

test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 27 filtered out; finished in 18.43s
```

- `--lib` は「`src\lib.rs` の中のテストだけ」（第11巻）、`images::` は「名前に `images::` を含むテストだけ」という指定です。`27 filtered out` は、名前が合わずに飛ばしたテストの数です。
- 18 秒かかっているのは、最適化しない版で、3200×2400 の画像を縮めるテスト（`big_image_is_shrunk_and_becomes_webp`）があるからです。

### よくあるエラーと読み方

#### エラー1: 画像でないファイル

画像でないファイル（中身が文字の `notimage.jpg`）を送ったときの、実際の画面のメッセージです（UNIT 05 の試しで取りました）。

```text
400 Bad Request
JPEG・PNG・GIF・WebP の画像を選んでください
```

- 名前が `.jpg` でも、中身の先頭のバイトが画像の印でなければ、断ります（`with_guessed_format`）。

#### エラー2: 壊れた画像

先頭は画像の印なのに、途中が壊れているファイルは、読み取りの途中で失敗し、`画像を読み取れません（ファイルが壊れているかもしれません）` になります（このメッセージは、コードに書いた物です。壊れた画像を送る試しは、この教材ではしていません）。

### RustNote ではここで使う

- `compress` は、画像を受け取るページ（UNIT 05）から、別のスレッドで呼ばれます。`examples\compress.rs` も、同じ `compress` を呼んでいます。

### 練習問題

1. ファイル名が `photo.jpg` でも、中身が文字なら断られるのはなぜですか。
2. スマートフォンで撮った写真の、撮った場所（GPS）の情報は、RustNote に保存されますか。
3. 長い辺が 800 の画像を送ると、保存される画像の長い辺はいくつになりますか。

### 解答と解説

1. `with_guessed_format` は、拡張子ではなく、ファイルの先頭のバイト（形ごとに決まった印）で形を当てるからです。文字のファイルには画像の印が無いので、`UnsupportedFormat` になります。
2. 保存されません。WebP は、画素の並びだけから作り直すので、Exif の情報は入りません。
3. 800 のままです。`shrink` は、長い辺が 1600 より大きいときだけ縮めます。

### まとめ

- 形を中身で当てる → 上限を確かめる → 向きを直す → 長い辺 1600 に縮める → WebP（画質 75）。サムネイルは 320・画質 60。
- 透明な部分のある画像は RGBA のまま WebP にする。
- 作り直すので、撮った場所などの付属の情報は残らない。

## UNIT 04: 上限と「画像の爆弾」

### この単元のゴール

- 「画像の爆弾」が何かを説明でき、読み取る前に断る3つの上限（ファイルの大きさ・縦横・メモリ）を説明できる
- 上限が効いていなかった問題を、テストを先に書いて確かめ、直した手順をたどれる

### たとえ話でつかむ

小さく折りたたんだ紙が送られてきました。開いてみると、部屋いっぱいの大きさの地図でした。部屋が地図で埋まって、ほかの仕事ができなくなりました。

画像も同じです。PNG などは、同じ色が続く所をとても小さく書けるので、**ファイルは小さいのに、読み取ると何百 MB にもなる画像**を作れます。これを「画像の爆弾」（decompression bomb）と呼びます。サーバーのメモリを使い切らせたり、長い時間 CPU を使わせたりできてしまいます。

だから、紙を**開く前に**、表に書いてある「広げたときの大きさ」を見て、大きすぎれば断ります。

### 図で理解する

| 上限 | 値 | いつ確かめるか | 超えたとき |
|---|---|---|---|
| ファイルの大きさ | 10 MiB | 受け取った直後 | 413「画像のファイルが大きすぎます（10 MB まで）」 |
| 縦・横 | それぞれ 12000 ピクセル | 頭の部分を読んだ後（`into_decoder`） | 413「画像の縦か横が大きすぎます（12000 ピクセルまで）」 |
| 読み取りに要るメモリ | 256 MiB | 頭の部分を読んだ後、画素を読む前 | 413「画像の画素が多すぎます（読み取るのに 256 MB より多くのメモリが要ります）」 |

- 読み取りに要るメモリは、「縦 × 横 × 1画素のバイト数」です。RGB（3 バイト）の 12000×12000 なら、12000 × 12000 × 3 ＝ 432,000,000 バイト（約 412 MiB）です。縦も横も 12000 以下なので、縦横の上限では止められません。だから、メモリの上限が要ります。

### まず動かす最小コード

この教材では、次の2つのファイルを用意して、ログインした状態で、画像を受け取るページ（UNIT 05）に送りました。

| ファイル | 中身 | ファイルの大きさ |
|---|---|---|
| `wide.png` | 13000×10 の PNG（1色） | 502 バイト |
| `bomb.png` | 12000×12000 の RGB の PNG（黒1色） | 419,406 バイト |

**直す前**の結果です（PowerShell で送り、かかった時間を測りました）。

```text
upload wide.png (502 bytes): 413 63 ms
upload bomb.png (419406 bytes): 200 /notes/1 111932 ms
```

アプリのログ:

```text
POST /notes/1/images -> 413 Payload Too Large (3.8361ms)
[image] bomb.png: 419406 バイト → 4614 バイト（1600x1600、サムネイル 244 バイト）
POST /notes/1/images -> 303 See Other (111.8079887s)
```

- `wide.png` は、横が 12000 を超えるので、すぐに 413 で断られました。
- `bomb.png` は、**断られずに受け付けられ**、112 秒かかりました（最適化しない版で動かしたため。最適化した版でも、約 412 MiB のメモリを使います）。上の表の「メモリの上限」が、効いていなかったのです。

### もう一歩: 実務に近い形（テストを先に書いて直す）

#### 1. 原因を調べる

`compress` は、上限を `reader.limits(limits)` で渡していました。image クレートのソースコード（`src\io\image_reader_type.rs`）を読むと、次のことが分かりました。

```rust
    /// Convert the reader into a decoder.
    pub fn into_decoder(mut self) -> ImageResult<impl ImageDecoder + 'a> {
        let mut decoder =
            Self::make_decoder(self.require_format()?, self.inner, self.limits.clone())?;
        decoder.set_limits(self.limits)?;
        Ok(decoder)
    }
```

```rust
    pub fn decode(mut self) -> ImageResult<DynamicImage> {
        let format = self.require_format()?;

        let mut limits = self.limits;
        let mut decoder = Self::make_decoder(format, self.inner, limits.clone())?;

        // Check that we do not allocate a bigger buffer than we are allowed to
        // FIXME: should this rather go in `DynamicImage::from_decoder` somehow?
        limits.reserve(decoder.total_bytes())?;
        decoder.set_limits(limits)?;

        DynamicImage::from_decoder(decoder)
    }
```

- `decode`（画像を一度に読む方法）は、`limits.reserve(decoder.total_bytes())` で、**読み取りに要るメモリが上限を超えないか**を確かめています（コメントは「許されたより大きな入れ物を作らないように確かめる」という意味）。
- `into_decoder`（RustNote が、向きの情報を先に読むために使っている方法）は、`set_limits` だけで、メモリの確かめをしていません。`set_limits` が確かめるのは、縦と横の上限だけです。

> **ヒント:** 使っている部品のソースコードは、`%USERPROFILE%\.cargo\registry\src\` の下にあります（cargo がダウンロードした物）。部品の動きが説明書と違うように見えるときは、ソースコードを読むのが近道です。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`decoder.total_bytes()`**（image クレート）: その画像を読み取ったときに要るバイト数（縦 × 横 × 1画素のバイト数）。画素を読む前に、頭の部分だけから計算できます。
> - **`%USERPROFILE%`**（Windows の環境変数）: 今ログインしている人のフォルダ（`C:\Users\ユーザー名`）。

<!-- /first-use -->

#### 2. 失敗するテストを先に書く

直す前に、「12000×12000 の RGB は、大きすぎる画像として断られる」というテストを書きました。本物の 12000×12000 の画像を作ると、テストの中で何百 MB も使ってしまうので、**縦横だけを書いた PNG の頭の部分**を作る関数を用意しました（画素のデータは入っていません）。

```rust
    /// 縦横だけを決めた PNG の「頭の部分」を作る（画素のデータは入っていない）。
    /// 読み取る前に断られるかを試すのに使う（本物の画像を作ると、何百 MB も要るため）
    fn png_header_only(width: u32, height: u32) -> Vec<u8> {
        // PNG の各部分（チャンク）の終わりに付ける、壊れていないかの確かめの数（CRC-32）
        fn crc32(bytes: &[u8]) -> u32 {
            let mut crc = 0xFFFF_FFFF_u32;
            for &byte in bytes {
                crc ^= u32::from(byte);
                for _ in 0..8 {
                    crc = if crc & 1 == 1 { (crc >> 1) ^ 0xEDB8_8320 } else { crc >> 1 };
                }
            }
            !crc
        }
        // チャンク = 長さ（4 バイト）＋ 種類（4 文字）＋ 中身 ＋ CRC（4 バイト）
        fn chunk(out: &mut Vec<u8>, kind: &[u8; 4], data: &[u8]) {
            out.extend_from_slice(&u32::try_from(data.len()).unwrap().to_be_bytes());
            let mut body = kind.to_vec();
            body.extend_from_slice(data);
            out.extend_from_slice(&body);
            out.extend_from_slice(&crc32(&body).to_be_bytes());
        }
        let mut out = b"\x89PNG\r\n\x1a\n".to_vec();
        let mut ihdr = Vec::new();
        ihdr.extend_from_slice(&width.to_be_bytes());
        ihdr.extend_from_slice(&height.to_be_bytes());
        // 1 色 8 ビット・RGB（2）・圧縮の方法 0・フィルターの方法 0・飛び越し走査なし
        ihdr.extend_from_slice(&[8, 2, 0, 0, 0]);
        chunk(&mut out, b"IHDR", &ihdr);
        // 空のデータを zlib で包んだ物（画素は 1 つも入っていない）
        chunk(&mut out, b"IDAT", &[0x78, 0x9c, 0x03, 0x00, 0x00, 0x00, 0x00, 0x01]);
        chunk(&mut out, b"IEND", &[]);
        out
    }

    #[test]
    fn memory_limit_is_checked_before_decoding() {
        // 12000 x 12000 の RGB は、縦も横も上限（12000）の中だが、
        // 読み取ると 12000 x 12000 x 3 = 432,000,000 バイト（約 412 MiB）になる
        let error = compress(&png_header_only(12_000, 12_000)).unwrap_err();
        assert!(error.is_too_large(), "大きすぎる画像として断られませんでした: {error:?}");
    }
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **PNG のチャンク（`IHDR`・`IDAT`・`IEND`）**（PNG の決まり）: PNG のファイルは、最初の 8 バイトの印（`\x89PNG\r\n\x1a\n`）の後に、「チャンク」という部分が並んだ物です。`IHDR` は縦横や色の種類、`IDAT` は画素のデータ（zlib で圧縮した物）、`IEND` はおしまいの印です。
> - **CRC-32**（確かめの計算）: データが壊れていないかを確かめるための、32 ビットの数。PNG は、チャンクごとに付けます。
> - **`0xEDB8_8320`**（Rust の数の書き方）: `0x` は 16 進数、`_` は読みやすくするための区切りで、数の値には関係ありません。
> - **`to_be_bytes()`**（Rust の標準ライブラリ）: 数を、大きい桁が先に来る順（ビッグエンディアン）のバイトの並びにします。PNG の数は、この順で書く決まりです。
> - **`\x89`（`b"…"` の中）**（Rust の書き方）: バイトの並び（`b"…"`。第5巻）の中で、英数字で書けないバイトを、`\x` と 16 進数 2 桁で書く書き方。`\x89` は、16 進数で 89 のバイト1つです。`\r`（復帰）・`\n`（改行）も同じように、1 バイトを表します。
> - **`assert!(条件, "メッセージ {…:?}")`**（Rust の標準ライブラリ）: 条件が成り立たないとき、メッセージを表示してテストを失敗にします。

<!-- /first-use -->

直す前に、このテストを動かした実際の出力です。

```text
running 5 tests
test images::tests::empty_and_unknown_files_are_rejected ... ok
test images::tests::memory_limit_is_checked_before_decoding ... FAILED
test images::tests::too_many_pixels_are_rejected_before_decoding ... ok
test images::tests::small_image_keeps_its_size ... ok
test images::tests::big_image_is_shrunk_and_becomes_webp ... ok

failures:

---- images::tests::memory_limit_is_checked_before_decoding stdout ----

thread 'images::tests::memory_limit_is_checked_before_decoding' (33084) panicked at src\images.rs:253:9:
大きすぎる画像として断られませんでした: Broken
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace


failures:
    images::tests::memory_limit_is_checked_before_decoding

test result: FAILED. 4 passed; 1 failed; 0 ignored; 0 measured; 27 filtered out; finished in 19.04s
```

- `Broken` は「画像を読み取れません」のエラーです。大きすぎるとして断られず、**画素を読み取ろうとして**（画素のデータが入っていないので）失敗しました。本物の爆弾なら、ここで約 412 MiB を使って読み取っていたはずです。
- テストが「失敗するべき所で、ちゃんと失敗する」ことを、直す前に確かめておきます。そうしないと、直した後にテストが通っても、それが直したおかげなのか分かりません。

#### 3. 直す

`into_decoder` の後に、`total_bytes()` を自分で確かめるようにしました（UNIT 03 のコードの、`if decoder.total_bytes() > MAX_DECODE_ALLOC { … }` の所です）。エラーの種類も1つ足しました。

```rust
    #[error("画像の画素が多すぎます（読み取るのに {max_mb} MB より多くのメモリが要ります）")]
    TooBigToDecode { max_mb: u64 },
```

テストにも、どのエラーになるかを足しました。

```rust
        assert_eq!(error, ImageError::TooBigToDecode { max_mb: 256 });
```

直した後のテストの結果は、UNIT 03 の「自動テスト」のとおり、5つとも `ok` です。

#### 4. 本物のページで確かめる

直した後に、同じ2つのファイルを送った結果です。

```text
upload wide.png (502 bytes): 413 109 ms
upload bomb.png (419406 bytes): 413 118 ms
```

アプリのログでは、`bomb.png` は 21 ミリ秒で断られました（112 秒 → 0.02 秒）。

```text
POST /notes/1/images -> 413 Payload Too Large (21.0412ms)
```

画面に出るメッセージ（curl で取りました）:

```text
413 Payload Too Large
画像の画素が多すぎます（読み取るのに 256 MB より多くのメモリが要ります）
```

- 直す前に受け付けてしまった `bomb.png` の画像は、psql で `DELETE FROM note_images WHERE file_name = 'bomb.png';` を流して消しました。

### よくあるエラーと読み方

#### エラー1: 縦か横が大きすぎる

`wide.png`（13000×10）を送ったときの画面のメッセージです（実際の表示）。

```text
413 Payload Too Large
画像の縦か横が大きすぎます（12000 ピクセルまで）
```

- **直し方:** 画像を、ほかの道具で縮めてから送ります。ふつうのカメラやスマートフォンの写真は、縦横とも 12000 より小さいので、このエラーは出ません。

### RustNote ではここで使う

- 3つの上限は、`src\images.rs` の先頭の `MAX_UPLOAD_BYTES`・`MAX_DECODE_SIDE`・`MAX_DECODE_ALLOC` です。
- テストの `png_header_only` のように、「大きな物を本当に作らずに、大きいと言い張る小さなデータ」を作ると、上限のテストを速く書けます。

### 練習問題

1. 12000×12000 の RGB の画像は、縦横の上限（12000）では止められないのに、なぜ断られるのですか。
2. 失敗するテストを先に書いて、失敗することを確かめてから直すのはなぜですか。
3. 8000×8000 の RGB の画像は受け付けられますか。（読み取りに要るメモリを計算してください）

### 解答と解説

1. 読み取りに要るメモリ（12000 × 12000 × 3 ＝ 約 412 MiB）が、メモリの上限（256 MiB）を超えるからです。`total_bytes()` で、画素を読む前に確かめています。
2. テストが、直す前の問題をちゃんと見つけられることを確かめるためです。直した後にだけ動かしても、そのテストが「何でも通ってしまう」テストではないことが分かりません。
3. 8000 × 8000 × 3 ＝ 192,000,000 バイト（約 183 MiB）なので、256 MiB より小さく、受け付けられます（縦横も 12000 以下です）。

### まとめ

- ファイルは小さくても、読むと巨大になる「画像の爆弾」がある。読む**前に**、ファイルの大きさ・縦横・メモリの3つを確かめる。
- image クレートの `into_decoder` は、メモリの上限を確かめない。`total_bytes()` で自分で確かめる。
- 問題を見つけたら、失敗するテストを先に書いて、失敗を確かめてから直す。

## UNIT 05: 受け取る

### この単元のゴール

- ファイルを送るフォーム（`multipart/form-data`）を、Topcoat で受け取れる
- 受け取る大きさの上限（`BodyLimit`）を、ページごとに決められる
- 重い圧縮の仕事を、`spawn_blocking` で別のスレッドに任せる理由を説明できる
- 大きすぎるときに、分かりやすいエラーの画面を返せる

### たとえ話でつかむ

郵便の窓口です。小包（フォーム）には、いくつかの品物（欄）が入っています。窓口の人は、小包を開けて「画像」と書いた品物を探し、写真屋さん（`compress`）に回します。写真屋さんの作業は時間がかかるので、**窓口の人は自分で作業せず、奥の作業場（別のスレッド）に頼みます**。そうしないと、その間、窓口の前に並んだほかのお客さん（ほかのリクエスト）が待たされるからです。

また、窓口に入らない大きさの小包は、受け付けません。そのときは「大きすぎます」と、きちんと伝えます。

### まず動かす最小コード

ノートの詳細の画面のフォームです（`src\routes\notes\id.rs`）。

```rust
                <form
                    method="post"
                    action=(href!(images::upload, id: id))
                    enctype="multipart/form-data"
                    class="upload-form"
                >
                    <label for="image">"画像を追加（JPEG・PNG・GIF・WebP、10 MB まで）"</label>
                    <input
                        id="image"
                        name="image"
                        type="file"
                        accept="image/jpeg,image/png,image/gif,image/webp"
                        required=""
                    >
                    <button type="submit">"追加"</button>
                </form>
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`enctype="multipart/form-data"`**（HTML の属性）: フォームを、ファイルを送れる形（multipart：いくつかの部分に分けた形）で送ります。これが無いと、ファイルの中身は送られません。
> - **`<input type="file">`**（HTML）: ファイルを選ぶ欄。
> - **`accept="image/jpeg,…"`**（HTML の属性）: ファイルを選ぶ画面で、最初に見せるファイルの種類。あくまで「見せ方」で、ほかのファイルも選べてしまうので、サーバーでも確かめます（UNIT 03）。

<!-- /first-use -->

受け取るページ（`src\routes\notes\id\images.rs`）です。

```rust
/// このページが受け取るリクエストの本文の上限（画像 10 MiB ＋ 1 MiB の余裕）
pub const UPLOAD_BODY_LIMIT: usize = MAX_UPLOAD_BYTES + 1024 * 1024;

#[page(POST, with(BodyLimit::max(UPLOAD_BODY_LIMIT)))]
pub async fn upload(cx: &Cx, mut multipart: Multipart) -> Result<()> {
    let user = require_user(cx).await?;
    let note_id = *id(cx)?;

    // 1. フォームの欄を順番に読み、name="image" の欄（ファイル）を探す
    let mut file = None;
    while let Some(field) = multipart.next_field().await.map_err(too_large_to_image_error)? {
        if field.name() == Some("image") {
            let file_name = clean_file_name(field.file_name().unwrap_or(""));
            let bytes = field.bytes().await.map_err(too_large_to_image_error)?;
            file = Some((file_name, bytes));
            break;
        }
    }
    let Some((file_name, bytes)) = file else {
        return Err(AppError::from(ImageError::Empty).into());
    };
    let original_bytes = bytes.len();

    // 2. 圧縮は CPU を使う重い仕事なので、別のスレッドに任せる（第5巻 UNIT 07）
    let compressed = tokio::task::spawn_blocking(move || images::compress(&bytes))
        .await
        .map_err(AppError::internal)?
        .map_err(AppError::from)?;
    eprintln!(
        "[image] {file_name}: {original_bytes} バイト → {} バイト（{}x{}、サムネイル {} バイト）",
        compressed.data.len(),
        compressed.width,
        compressed.height,
        compressed.thumb.len()
    );

    // 3. DB に保存する（他人のノート・無いノートなら 404、数の上限なら 413）
    let image = NewImage {
        file_name,
        original_bytes,
        compressed,
    };
    app_state(cx)
        .images
        .insert(user.id, note_id, &image)
        .await
        .map_err(AppError::from)?;

    flash::set(cx, Flash::ImageAdded);
    Err(see_other(href!(super::show, id: note_id).resolve(cx)).into())
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`#[page(POST, with(BodyLimit::max(大きさ)))]`**（Topcoat）: このページだけ、受け取るリクエストの本文の上限を変えます。Topcoat の既定の上限は 2 MiB なので、画像を受け取るページだけ 11 MiB に上げています。
> - **`Multipart`**（Topcoat の `multipart` 機能）: `multipart/form-data` のフォームを、欄（field）ごとに順番に読む物。`Cargo.toml` で `topcoat` に `features = ["multipart"]` を付けると使えます（第19巻 UNIT 02）。
> - **`multipart.next_field().await`**（Topcoat）: 次の欄を読みます。もう欄が無ければ `None` です。
> - **`field.name()`・`field.file_name()`**（Topcoat）: 欄の名前（`name="image"`）と、送られてきたファイルの名前。
> - **`field.bytes().await`**（Topcoat）: 欄の中身（ファイルの中身）を、全部読み取ります。
> - **`let Some(…) = … else { … };`**（Rust の書き方）: 「`Some` なら中身を取り出して続ける。そうでなければ `else` の中を実行する（そこで必ず関数を抜ける）」という書き方（let-else）。

<!-- /first-use -->

- ファイルの名前は、`clean_file_name` で、フォルダの部分（`C:\Users\…\` など。古いブラウザが送ってくることがある）を取り除き、長すぎる名前を切り詰めてから使います。
- 圧縮は `spawn_blocking` で別のスレッドに任せます。`compress` は 1 枚に 0.4〜0.8 秒（最適化した版）CPU を使い続けるので、非同期の仕事をこなすスレッドで直接動かすと、その間ほかのリクエストが止まってしまいます（第5巻 UNIT 07）。

### もう一歩: 実務に近い形

#### 最適化しない版は、とても遅い

開発中（`cargo run`。最適化しない版）に、壁紙の写真を送ったときの時間です（PowerShell で送って測りました）。

```text
upload img100.jpg (1033330 bytes): 200 /notes/1 13181 ms
upload img101.jpg (833851 bytes): 200 /notes/1 13303 ms
```

1 枚に 13 秒かかりました。最適化した版（`--release`）で同じ画像を縮めると、0.4〜0.6 秒でした（UNIT 02）。画像の圧縮のような、計算の多い仕事は、最適化しない版だと何十倍も遅くなります。**本番の仮想サーバーには、必ず `--release` でビルドした実行ファイルを置きます**（第22巻）。

#### 上限を超えた本文を、分かりやすいエラーにする

本文が上限（11 MiB）を超えると、Topcoat は、読み取りの途中で `ContentTooLargeError` というエラーを返します。初めの RustNote は、これをそのまま返していたので、ブラウザには、英語の文字だけの返事が届いていました。12 MiB のファイルを curl で送ったときの、実際の結果です（`-w` で状態コードと受け取った大きさを表示）。

```text
huge.jpg: HTTP 413 sent=12009472 recv=17
```

受け取った 17 バイトは、`content too large` という文字だけでした。ほかの「大きすぎる画像」（10 MiB を超え 11 MiB 以下）は、日本語の説明の入った画面になるのに、それより大きいと英語の1行になる、というちぐはぐな動きです。

そこで、テストを先に書いてから（`tests\http.rs` の `bad_uploads_are_refused` に、日本語のメッセージが入っているかを足して、失敗することを確かめた）、次のように直しました。

```rust
/// フォームを読んでいる途中のエラーを、利用者に見せる形に変える。
/// 本文が上限（UPLOAD_BODY_LIMIT）を超えると、Topcoat は ContentTooLargeError を返す。
/// そのままだと「content too large」という英語の文字だけの返事になるので、
/// ほかの「大きすぎる画像」と同じ、日本語の説明の入ったエラーの画面（413）にする
fn too_large_to_image_error(error: Error) -> Error {
    if error.is::<ContentTooLargeError>() {
        AppError::from(ImageError::TooLarge {
            max_mb: MAX_UPLOAD_BYTES / 1024 / 1024,
        })
        .into()
    } else {
        error
    }
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`ContentTooLargeError`**（Topcoat）: 本文が `BodyLimit` の上限を超えたときに、Topcoat が返すエラーの型。
> - **`error.is::<型>()`**（Topcoat の `Error`）: そのエラーの中身が、指定した型のエラーかどうかを調べます。

<!-- /first-use -->

直した後に、同じ 12 MiB のファイルを curl で送った結果です。

```text
huge.jpg: HTTP 413 0.285791s
    413 Payload Too Large 画像のファイルが大きすぎます（10 MB まで） トップページへ戻る
```

（2行目は、返ってきた画面から文字だけを抜き出した物です）

> **注意:** PowerShell の `Invoke-WebRequest` で 12 MiB のファイルを送ると、直した後も `接続が切断されました: 送信時に、予期しないエラーが発生しました。` となり、返事を読めませんでした。サーバーは、上限を超えた所で読むのをやめて返事を返し、接続を閉じます。送る側が、まだ送っている途中で接続が閉じられると、送る道具によっては返事を読めません。ブラウザでどう見えるかは、この教材では試していません。

#### 受け取りで返すエラーの一覧

ログインした状態で、いろいろなファイルを curl で送った、実際の結果です（画面のメッセージは、返ってきた画面から文字だけを抜き出した物）。

| 送った物 | 状態コード | 画面のメッセージ |
|---|---|---|
| 中身が文字の `notimage.jpg`（29 バイト） | 400 | JPEG・PNG・GIF・WebP の画像を選んでください |
| 10.5 MiB のファイル | 413 | 画像のファイルが大きすぎます（10 MB まで） |
| 12 MiB のファイル | 413 | 画像のファイルが大きすぎます（10 MB まで） |
| 13000×10 の PNG | 413 | 画像の縦か横が大きすぎます（12000 ピクセルまで） |
| 12000×12000 の PNG | 413 | 画像の画素が多すぎます（読み取るのに 256 MB より多くのメモリが要ります） |

- 「大きすぎる」は 413（Payload Too Large）、「画像として受け付けられない」は 400（Bad Request）にしています（`src\error.rs` の `status_code`）。

### よくあるエラーと読み方

#### エラー1: 1 つのノートに 11 枚目を付けようとした

1 つのノートに付けられる画像は 10 枚までです（UNIT 06）。11 枚目は 413 になります。ノートの画面では、10 枚付けると、追加のフォームの代わりに「1つのノートに付けられる画像は 10 枚までです。」と表示します（この表示を HTTP で確かめる試しは、この教材ではしていません。上限のことは、`tests\repository.rs` の `too_many_images_are_refused` で確かめています）。

### RustNote ではここで使う

- `tests\http.rs` の `image_upload_is_compressed_and_served`（受け取って、縮めて、見せる）と `bad_uploads_are_refused`（画像でない・大きすぎる・ログインしていない）が、この単元のテストです。

### 練習問題

1. フォームに `enctype="multipart/form-data"` を書き忘れると、どうなりますか。
2. `compress` を `spawn_blocking` に任せずに、そのまま呼ぶと、何が困りますか。
3. `accept="image/jpeg,…"` を書いているのに、サーバーでも形を確かめるのはなぜですか。

### 解答と解説

1. ファイルの中身が送られません（ファイルの名前だけが、ふつうのフォームの値として送られます）。RustNote では、`image` の欄が見つからないか中身が無いので、「画像のファイルを選んでください」になります。
2. 圧縮の間（1 枚 0.4 秒以上）、非同期の仕事をこなすスレッドがふさがり、ほかの人のリクエストの処理が止まってしまいます。
3. `accept` は、ファイルを選ぶ画面の「最初の見せ方」を決めるだけで、ほかのファイルも選べるからです。また、ブラウザを使わずに（curl などで）送ることもできます。サーバーに届いた物は、いつも確かめます。

### まとめ

- ファイルは `multipart/form-data` で送り、Topcoat の `Multipart` で欄ごとに読む。上限は `BodyLimit::max` でページごとに決める。
- 重い圧縮は `spawn_blocking` で別のスレッドへ。本番は必ず `--release` でビルドする（最適化しない版は 1 枚 13 秒かかった）。
- 上限を超えたときも、ほかのエラーと同じ、日本語の説明の画面を返す。

## UNIT 06: しまう

### この単元のゴール

- 画像の表（`note_images`）の列と、`BYTEA` を説明できる
- TOAST と `STORAGE EXTERNAL` の意味を説明し、圧縮し直されていないことを psql で確かめられる
- 1 つのノートの画像を 10 枚までにする仕組み（`FOR UPDATE`）を説明できる

### たとえ話でつかむ

キャビネット（表）の引き出しは、書類の見出し（番号・ファイル名・大きさ）を入れる所で、あまり大きくありません。大きな物（画像の中身）は、**引き出しには「別の箱の何番」という札だけ入れて、中身は隣の大きな箱（TOAST）にしまいます**。PostgreSQL は、これを自動でやってくれます。

また、PostgreSQL は、大きな物をしまうとき、「もっと小さく畳めないか」と試してくれます。でも、画像はもう小さく畳んであります（WebP）。畳もうとしても小さくならず、時間の無駄になるので、「この列は畳まなくていい」（`STORAGE EXTERNAL`）と伝えておきます。

### まず動かす最小コード

画像の表（`migrations\0004_note_images.sql`）です。

```sql
-- 0004: ノートに付ける画像のテーブル
-- 画像は、別のファイル置き場ではなく、この表の中（BYTEA = バイトの並び）にしまう。
-- data は長い辺を 1600 ピクセルまでに縮めた WebP、thumb は長い辺 320 ピクセルまでの WebP。
-- 持ち主は notes.user_id で決まる（画像を探すときは notes と JOIN して持ち主を確かめる）。
CREATE TABLE note_images (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    note_id BIGINT NOT NULL REFERENCES notes(id) ON DELETE CASCADE,
    file_name TEXT NOT NULL CHECK (char_length(file_name) BETWEEN 1 AND 200),
    content_type TEXT NOT NULL,
    width INTEGER NOT NULL CHECK (width > 0),
    height INTEGER NOT NULL CHECK (height > 0),
    original_bytes INTEGER NOT NULL CHECK (original_bytes >= 0),
    data BYTEA NOT NULL,
    thumb BYTEA NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- WebP はすでに圧縮してあるので、PostgreSQL にもう一度圧縮させない（時間の無駄になる）。
-- EXTERNAL は「大きい値は表の外（TOAST）にしまうが、圧縮はしない」という指定。
ALTER TABLE note_images ALTER COLUMN data SET STORAGE EXTERNAL;
ALTER TABLE note_images ALTER COLUMN thumb SET STORAGE EXTERNAL;

-- 「このノートの画像を古い順に」を速くするための索引
CREATE INDEX idx_note_images_note ON note_images (note_id, id);
```

| 列 | 中身 |
|---|---|
| `note_id` | どのノートの画像か。ノートを消すと、画像も一緒に消える（`ON DELETE CASCADE`） |
| `file_name` | 送られてきたファイルの名前（画面に出すだけ） |
| `content_type` | しまった形（いつも `image/webp`） |
| `width`・`height` | しまった画像の縦横 |
| `original_bytes` | 送られてきたファイルの大きさ（どれだけ縮んだかを見るため） |
| `data`・`thumb` | 縮めた画像と、サムネイルの WebP のバイトの並び |

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`ALTER TABLE 表 ALTER COLUMN 列 SET STORAGE EXTERNAL`**（PostgreSQL の SQL）: その列の大きな値の、しまい方を決めます。`EXTERNAL` は「大きい値は表の外（TOAST）にしまうが、圧縮はしない」です。

<!-- /first-use -->

> **用語:** TOAST（トースト：PostgreSQL が、約 2 KB より大きな値を、表の本体とは別の場所に分けてしまう仕組み。The Oversized-Attribute Storage Technique の頭文字）

### もう一歩: 実務に近い形

#### 本当に圧縮し直されていないかを確かめる

画像を2枚しまった後に、psql（管理者のロール）で確かめた、実際の結果です。

```sql
SHOW default_toast_compression;
SELECT id, file_name, original_bytes, octet_length(data) AS data_bytes, pg_column_size(data) AS stored_bytes, octet_length(thumb) AS thumb_bytes, width, height FROM note_images ORDER BY id;
SELECT pg_size_pretty(pg_relation_size('note_images')) AS main_part, pg_size_pretty(pg_total_relation_size('note_images')) AS total;
CREATE TEMP TABLE t AS SELECT id, data FROM note_images;
SELECT attname, attstorage FROM pg_attribute WHERE attrelid = 't'::regclass AND attname = 'data';
SELECT id, octet_length(data) AS data_bytes, pg_column_size(data) AS stored_bytes FROM t ORDER BY id;
```

```text
 default_toast_compression 
---------------------------
 lz4
(1 行)

 id | file_name  | original_bytes | data_bytes | stored_bytes | thumb_bytes | width | height 
----+------------+----------------+------------+--------------+-------------+-------+--------
  1 | img100.jpg |        1033330 |      23048 |        23048 |        2960 |  1600 |    900
  2 | img101.jpg |         833851 |      14818 |        14818 |        1628 |  1600 |   1000
(2 行)

 main_part  | total  
------------+--------
 8192 bytes | 136 kB
(1 行)

SELECT 2
 attname | attstorage 
---------+------------
 data    | x
(1 行)

 id | data_bytes | stored_bytes 
----+------------+--------------
  1 |      23048 |        23048
  2 |      14818 |        14818
(2 行)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`SHOW 設定の名前`**（PostgreSQL の SQL）: 今の設定の値を見ます。
> - **`default_toast_compression`**（PostgreSQL の設定）: TOAST にしまうときに使う圧縮の方法の既定。この PostgreSQL では `lz4` でした。
> - **`octet_length(値)`**（PostgreSQL の関数）: 値のバイト数（中身の大きさ）。
> - **`pg_column_size(値)`**（PostgreSQL の関数）: その値を、PostgreSQL が実際にしまうのに使っているバイト数。圧縮されていれば、`octet_length` より小さくなります。
> - **`pg_relation_size('表')`・`pg_total_relation_size('表')`**（PostgreSQL の関数）: 表の本体の大きさと、TOAST や索引も含めた全体の大きさ。
> - **`pg_size_pretty(バイト数)`**（PostgreSQL の関数）: バイト数を、`136 kB` のような読みやすい形にします。
> - **`CREATE TEMP TABLE 表 AS SELECT …`**（PostgreSQL の SQL）: `SELECT` の結果から、一時的な表を作ります。つなぎを切ると、自動で消えます。
> - **`pg_attribute`・`attstorage`**（PostgreSQL の見るための表）: 列の一覧と、その列のしまい方。`e` は EXTERNAL、`x` は EXTENDED（圧縮もする、ふつうの既定）です。
> - **`'表'::regclass`**（PostgreSQL の書き方）: 表の名前を、PostgreSQL の中の表の番号に変えます。`pg_attribute` で表を指定するときに使います。

<!-- /first-use -->

読み方です。

- `note_images` の `data` は、`data_bytes`（中身）と `stored_bytes`（しまうのに使った大きさ）が同じです。`STORAGE EXTERNAL` なので、圧縮していません。
- `main_part`（表の本体）は 8192 バイト（8 KB）だけで、`total` は 136 kB です。画像の中身は、表の本体ではなく、TOAST の方にしまわれています。
- 比べるために、同じ画像を、ふつうの既定のしまい方（`attstorage` が `x`＝EXTENDED。lz4 で圧縮を試す）の一時的な表 `t` に写しました。それでも、`stored_bytes` は `data_bytes` と同じです。**PostgreSQL が圧縮を試しても、WebP はそれ以上小さくならなかった**ということです。だから、初めから `EXTERNAL` にして、無駄な圧縮の手間を省きます。
- 一時的な表 `t` は、psql を閉じると（つなぎを切ると）消えます。本物の表 `note_images` は変わりません。

> **注意:** `EXTERNAL` にしたことで、どれだけ速くなったかは、この教材では測っていません。

#### 10 枚までにする（`FOR UPDATE`）

画像をしまう `src\repository\images.rs` の `insert` です。

```rust
        let mut client = self.db.client().await?;
        // 「数を数えてから足す」を 1 つのトランザクションにまとめる
        let tx = client.transaction().await?;
        // ノートの行に鍵をかける（FOR UPDATE）。同じノートに同時に 2 枚送られても、
        // 数えるのと足すのが順番に行われ、上限を超えない
        let found = tx
            .query_opt(
                "SELECT id FROM notes WHERE id = $1 AND user_id = $2 FOR UPDATE",
                &[&note.get(), &owner.get()],
            )
            .await?;
        if found.is_none() {
            return Err(RepoError::NotFound);
        }
        let count: i64 = tx
            .query_one("SELECT COUNT(*) FROM note_images WHERE note_id = $1", &[&note.get()])
            .await?
            .try_get(0)?;
        if count >= MAX_IMAGES_PER_NOTE {
            return Err(RepoError::TooMany(MAX_IMAGES_PER_NOTE));
        }
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`SELECT … FOR UPDATE`**（SQL）: 読んだ行に鍵をかけます。同じ行に `FOR UPDATE` しようとするほかのトランザクションは、こちらが確定（または取り消し）するまで待ちます。
> - **`MAX_IMAGES_PER_NOTE`**（RustNote の定数）: 1 つのノートに付けられる画像の数の上限（10）。`src\domain.rs` にあります。

<!-- /first-use -->

- 鍵をかけないと、同じノートに同時に2枚送られたとき、2つの処理が両方とも「今 9 枚」と数えて、両方とも足してしまい、11 枚になることがあります。ノートの行に鍵をかけると、2つ目の処理は1つ目が終わるまで待つので、2つ目は「今 10 枚」と数えて断ります。
- このメソッドは、上限を超えたときに `commit()` せずに抜けます。第19巻 UNIT 07 の「テストが終わらなくなった話」は、このときの取り消しが送られずに残ったのが原因でした。

続きです。画像の行を足し、ノートの更新日時と version を上げて、確定します。

```rust
        let sql = format!(
            "WITH i AS (
                INSERT INTO note_images
                    (note_id, file_name, content_type, width, height, original_bytes, data, thumb)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8)
                RETURNING *
             )
             SELECT {} FROM i",
            image_columns()
        );
        // Vec<u8> は、そのまま BYTEA として渡せる
        let row = tx
            .query_one(
                &sql,
                &[
                    &note.get(),
                    &image.file_name,
                    &CONTENT_TYPE,
                    &width,
                    &height,
                    &original,
                    &image.compressed.data,
                    &image.compressed.thumb,
                ],
            )
            .await?;
        let saved = row_to_image(&row)?;
        // ノートの更新日時も新しくする（一覧で上に来る）。中身が変わったので version も上げる
        tx.execute(
            "UPDATE notes SET updated_at = now(), version = version + 1 WHERE id = $1",
            &[&note.get()],
        )
        .await?;
        tx.commit().await?;
        Ok(saved)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`WITH 名前 AS ( … ) SELECT … FROM 名前`**（SQL）: `( … )` の中の結果に名前を付けて、後の `SELECT` で使います（CTE：共通テーブル式）。ここでは、`INSERT … RETURNING *` で足した行を、一覧と同じ列の形（`image_columns()`。日本時間の日時など）にして受け取るために使っています。
> - **`RETURNING *`**（PostgreSQL の SQL）: 足した行の、すべての列を返します。

<!-- /first-use -->

- 画像の中身（`Vec<u8>`）は、そのまま `BYTEA` の列に渡せます（第19巻 UNIT 06 の型の表）。

### よくあるエラーと読み方

#### エラー1: 縦横を `u32` のまま渡す

`width` の列は `INTEGER`（`i32`）なので、`compress` が返す `u32` のまま渡すと、第19巻 UNIT 06 の「型が合わない」エラー（`error serializing parameter`）になります。だから、`i32::try_from(…)` で `i32` に変えてから渡しています（この表示は取っていません）。

### RustNote ではここで使う

- `tests\repository.rs` の `image_columns_are_not_compressed_again`（`attstorage` が `e` か）・`too_many_images_are_refused`（11 枚目は断る）・`deleting_a_note_deletes_its_images`（ノートを消すと画像も消える）・`images_belong_to_the_owner_of_the_note`（他人の画像は見えない）が、この単元のテストです。

### 練習問題

1. `STORAGE EXTERNAL` にしたのはなぜですか。
2. psql の結果で、`main_part` が 8 KB なのに `total` が 136 kB なのはなぜですか。
3. `FOR UPDATE` を付けないと、どんなときに 11 枚目が入ってしまいますか。

### 解答と解説

1. WebP はすでに圧縮してあり、PostgreSQL が圧縮を試しても小さくならないからです（一時的な表 `t` で確かめたとおり）。無駄な圧縮の手間を省きます。
2. 画像の中身は大きい（約 2 KB を超える）ので、表の本体ではなく TOAST にしまわれているからです。`total` は TOAST と索引も含めた大きさです。
3. 9 枚付いたノートに、同時に2枚送られたときです。2つの処理が両方とも「9 枚」と数えて、両方とも足してしまいます。

### まとめ

- 画像は `BYTEA` の列にしまう。大きな値は、PostgreSQL が自動で TOAST に分けてしまう。
- WebP は圧縮し直しても小さくならないので、`STORAGE EXTERNAL` で圧縮させない（psql で確かめた）。
- 「数えてから足す」はトランザクションにまとめ、ノートの行に `FOR UPDATE` で鍵をかける。

## UNIT 07: 見せる

### この単元のゴール

- 画像を返すページ（`#[route]`）が、ヘッダーと一緒に画像のバイト列を返す仕組みを読める
- `Cache-Control: private, max-age=31536000, immutable` と `X-Content-Type-Options: nosniff` の意味を説明できる
- 他人の画像・無い画像に 404 を返す仕組みと、そこで見つかった問題（500 になっていた）を説明できる

### たとえ話でつかむ

図書館で写真を借りるとき、司書さんは、まず**借りる人のカード**を見て、その人の写真かを確かめてから渡します（持ち主の確かめ）。

写真には「この写真は二度と変わりません。1年間、手元に置いておいてかまいません。ただし、ほかの人に又貸ししないでください」という札を付けて渡します（`Cache-Control`）。そうすれば、同じ人が同じ写真をもう一度見るとき、図書館に来なくても、手元の物を見られます。

### まず動かす最小コード

`src\routes\notes\id\images\image_id.rs` です。

```rust
/// 画像の中身を読んで、ヘッダーと一緒に返す（本体とサムネイルで共通）
pub async fn send_image(cx: &Cx, thumb: bool) -> Result<(ImageHeaders, Vec<u8>)> {
    let user = require_user(cx).await?;
    let note_id = *id(cx)?;
    let image_id = *image_id(cx)?;
    let image = app_state(cx)
        .images
        .bytes(user.id, note_id, image_id, thumb)
        .await
        .map_err(AppError::from)?
        // 画像はページ（#[page]）ではなく #[route] なので、レイアウトのエラー画面を通らない。
        // Topcoat の not_found()（404 の印）で返す。AppError::NotFound のままだと 500 になる
        .ok_or_else(not_found)?;
    let content_type = HeaderValue::from_str(&image.content_type).map_err(AppError::internal)?;
    Ok((
        [
            (header::CONTENT_TYPE, content_type),
            (
                header::CACHE_CONTROL,
                HeaderValue::from_static("private, max-age=31536000, immutable"),
            ),
            // ブラウザに「中身から形を推測しないで、Content-Type のとおりに扱って」と伝える
            (
                header::X_CONTENT_TYPE_OPTIONS,
                HeaderValue::from_static("nosniff"),
            ),
        ],
        image.bytes,
    ))
}

#[route(GET)]
pub async fn show_image(cx: &Cx) -> Result<(ImageHeaders, Vec<u8>)> {
    send_image(cx, false).await
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`(ヘッダーの配列, Vec<u8>)` を返す**（Topcoat）: `#[route]` の関数が、ヘッダーの組と、本文のバイト列を返すと、Topcoat はそれを HTTP の返事にします。
> - **`HeaderValue::from_static("…")`・`HeaderValue::from_str(…)`**（Topcoat が使う http クレート）: ヘッダーの値を作ります。`from_static` はプログラムに書いた決まった文字から、`from_str` は実行中にできた文字から作ります（使えない文字があれば `Err`）。
> - **`header::CACHE_CONTROL`・`header::X_CONTENT_TYPE_OPTIONS`**（http クレート）: ヘッダーの名前の決まった書き方。
> - **`.ok_or_else(not_found)?`**（Rust の標準ライブラリと Topcoat）: `None` なら Topcoat の 404 のエラーにして、関数を抜けます。

<!-- /first-use -->

実際に、ログインした状態で、画像とサムネイルを curl で取ったときの返事の頭（ヘッダー）です（`-D -` で表示）。

```text
HTTP/1.1 200 OK
content-type: image/webp
cache-control: private, max-age=31536000, immutable
x-content-type-options: nosniff
content-length: 23048
date: Sat, 19 Dec 2026 00:25:03 GMT
```

```text
HTTP/1.1 200 OK
content-type: image/webp
cache-control: private, max-age=31536000, immutable
x-content-type-options: nosniff
content-length: 2960
date: Sat, 19 Dec 2026 00:25:03 GMT
```

- `content-length` が、psql で見た `data_bytes`（23048）と `thumb_bytes`（2960）と同じです（UNIT 06）。DB にしまった WebP を、そのまま返しています。
- `date` は、世界の基準の時刻（GMT）です。日本の時刻では 09:25 です。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`curl -D -`**（curl のオプション）: 返事のヘッダーを、画面（`-` は画面の意味）に表示します。
> - **`Cache-Control: private, max-age=31536000, immutable`**（HTTP のヘッダー）: `private` は「この人のブラウザだけが取っておいてよい（途中の共有の置き場所には置かない）」、`max-age=31536000` は「31,536,000 秒（365 日）は取っておいてよい」、`immutable` は「中身は変わらないので、期限内は確かめに来なくてよい」という意味です。
> - **`X-Content-Type-Options: nosniff`**（HTTP のヘッダー）: ブラウザに「中身を見て形を推測せず、`Content-Type` のとおりに扱って」と伝えます。画像のふりをした別の物（HTML など）として扱われるのを防ぎます。

<!-- /first-use -->

> **用語:** キャッシュ（cache：一度取ってきた物を、手元に取っておいて使い回すこと。また、その置き場所）

### もう一歩: 実務に近い形

#### なぜ 1 年も取っておいてよいのか

RustNote の画像は、一度しまったら**中身が変わりません**（変えたいときは、消して足し直します。足し直すと、新しい番号の URL になります）。だから、同じ URL の画像は、いつ取っても同じです。ブラウザに長く取っておいてもらえば、ノートを開くたびに DB から画像を読まずに済みます。

`private` にしているのは、画像はログインした本人だけが見てよい物だからです。会社のネットワークの途中に、共有のキャッシュ（プロキシ）があっても、そこには置かせません。

#### 一覧では、サムネイルを、見える所まで来てから読む

ノートの詳細の画面では、サムネイルを表示し、押すと元の画像（長い辺 1600）を開きます（`src\routes\notes\id.rs`）。

```rust
                            <a href=(href!(images::image_id::show_image, id: id, images::image_id: image.id))>
                                <img
                                    src=(href!(images::image_id::thumb::show_thumb, id: id, images::image_id: image.id))
                                    alt=(image.file_name.clone())
                                    loading="lazy"
                                >
                            </a>
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`loading="lazy"`**（HTML の属性）: 画像を、画面に見えそうな所まで来てから読みます。下の方の画像を、開いてすぐには読まないので、ページが早く表示されます。
> - **`href!(…, images::image_id: image.id)`**（Topcoat 0.12）: URL の中の値のうち、孫の階層のモジュール（`images::image_id`）で決めた値を、モジュールの道筋付きの名前で指定します。

<!-- /first-use -->

#### `#[route]` では、404 の返し方に注意

他人の画像や無い画像は、SQL の条件（ノートの持ち主が自分）に合わないので `None` になり、404 を返します。初めは、ページ（`#[page]`）と同じように `AppError::NotFound` で返していました。ところが、`tests\http.rs` の `other_users_images_are_404` が、次のように失敗しました（実際の出力の一部。ログインの行の名前は伏せています）。

```text
---- other_users_images_are_404 stdout ----
GET /login/windows -> 401 Unauthorized (2.5095ms)
[login] Windows のアカウント MicrosoftAccount\(メールアドレス) でログインしました（user_id=2）
GET /login/windows -> 303 See Other (21.1062ms)
GET /notes/1/images/1 -> error (ページが見つかりません) (6.8745ms)

thread 'other_users_images_are_404' (17376) panicked at tests\http.rs:516:5:
assertion `left == right` failed
  left: 500
 right: 404
```

- 404 のはずが、500 になっていました。
- 画像を返す関数は、画面（HTML）ではなくバイト列を返すので、`#[page]` ではなく `#[route]` にしています。`#[route]` は、レイアウト（`src\routes.rs` のエラーの画面を作る所）を通りません。`AppError::NotFound` を 404 の画面に変えるのはレイアウトの仕事なので、`#[route]` では、ただの「知らないエラー」として 500 になってしまいます。
- そこで、Topcoat 自身の 404 の印（`not_found()`）で返すようにしました。

直した後に、無い画像（999 番）と、番号でない（`abc`）URL を取った結果です。

```text
HTTP/1.1 404 Not Found
content-type: text/plain; charset=utf-8
content-length: 9
date: Sat, 19 Dec 2026 00:25:03 GMT
```

- 本文は `not found`（9 バイト）という文字だけです。画像の URL は `<img>` から読まれるので、画面のデザインは要りません（ブラウザは「画像が表示できない」印を出します）。

### よくあるエラーと読み方

- 上の「404 のはずが 500」が、この単元のよくある間違いです。`#[route]` では、Topcoat のエラー（`not_found()` など）を使います。

### RustNote ではここで使う

- サムネイルは `image_id\thumb.rs` の `show_thumb` で、`send_image(cx, true)` を呼ぶだけです。本体とサムネイルで、持ち主の確かめもヘッダーも共通にしています。

### 練習問題

1. `Cache-Control` を `public` ではなく `private` にしたのはなぜですか。
2. 画像を差し替えたいとき、同じ URL の中身を書き換えないのはなぜですか。
3. `#[route]` の関数で `AppError::NotFound` を返すと、何が返りますか。

### 解答と解説

1. 画像は、ログインした本人だけが見てよい物だからです。`public` にすると、ネットワークの途中の共有のキャッシュに置かれて、ほかの人に見えてしまうおそれがあります。
2. `immutable` で「1 年は確かめに来なくてよい」と伝えているので、書き換えても、ブラウザは古い物を見せ続けるからです。消して足し直すと、新しい番号（新しい URL）になります。
3. 500 です。`AppError::NotFound` を 404 の画面に変えるのはレイアウトの仕事で、`#[route]` はレイアウトを通らないからです。Topcoat の `not_found()` を使います。

### まとめ

- 画像は、持ち主を確かめてから、`Content-Type: image/webp` と一緒に、DB の WebP をそのまま返す。
- 中身が変わらないので `private, max-age=31536000, immutable`。形を推測させないように `nosniff`。
- `#[route]` の 404 は、Topcoat の `not_found()` で返す。

## UNIT 08: 見積もりと運用

### この単元のゴール

- 測った数から、DB が 1 年でどれだけ大きくなるかを見積もれる
- DB と画像の表の大きさを、SQL で見張れる
- 画像の決まり（大きさ・画質）を後から変えるときの注意を説明できる

### たとえ話でつかむ

キャビネットを買うとき、「1 年でどれだけ書類が増えるか」を見積もって、大きさを決めます。見積もりには、**今までの書類の厚さを測った数**を使います。そして、ときどき引き出しを開けて、どれだけ埋まったかを見ます。

### まず動かす最小コード

#### 見積もる

UNIT 02 で測った 10 枚の平均は、縮めた画像とサムネイルを合わせて、1 枚あたり約 42,600 バイト（約 43 KB）でした。

例として、50 人が、1 人 1 日 2 枚、1 年に 240 日、画像を付けるとします。

| 項目 | 計算 | 結果 |
|---|---|---|
| 1 年の枚数 | 50 人 × 2 枚 × 240 日 | 24,000 枚 |
| RustNote がしまう大きさ | 24,000 枚 × 約 42,600 バイト | 約 1.0 GB |
| 元の画像のままなら | 24,000 枚 × 約 1,075,000 バイト | 約 25.8 GB |

- 縮めずにしまうと、1 年で約 26 GB になるところが、約 1 GB で済みます。
- これは、壁紙の写真と書類の画像 10 枚の平均を使った見積もりです。実際に使う画像（スマートフォンの写真・書類など）で `examples\compress.rs` を動かして、平均を測り直すと、見積もりが正確になります。
- バックアップ（第18巻 UNIT 09）も、ほぼ同じだけ大きくなります。WebP は、`pg_dump` の圧縮でも、ほとんど小さくならないからです。バックアップを何世代残すかも、合わせて見積もります。

#### 見張る

```sql
SELECT pg_size_pretty(pg_database_size('rustnote')) AS db_size;
SELECT count(*) AS images, sum(original_bytes) AS original_total, sum(octet_length(data) + octet_length(thumb)) AS stored_total, pg_size_pretty(pg_total_relation_size('note_images')) AS table_total FROM note_images;
```

アプリ専用のロール（rustnote）で流した、実際の結果です（画像 2 枚の練習のデータ）。

```text
 db_size 
---------
 8615 kB
(1 行)

 images | original_total | stored_total | table_total 
--------+----------------+--------------+-------------
      2 |        1867181 |        42454 | 136 kB
(1 行)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_database_size('データベース')`**（PostgreSQL の関数）: そのデータベース全体の大きさ（バイト数）。
> - **`sum(…)`**（SQL の関数）: 列の値の合計。

<!-- /first-use -->

- `db_size` の 8615 kB は、ほとんどが PostgreSQL の決まった表などの分で、空のデータベースでもこのくらいあります。
- 2 枚の元の画像は合わせて 1,867,181 バイト、しまった物（画像＋サムネイル）は 42,454 バイトです（元の 2.3%）。
- この SQL を月に一度流して、増え方が見積もりと合っているかを見ます。自動で流して知らせる仕組みは、第22巻で扱います。

### もう一歩: 実務に近い形

#### 画像の決まりを後から変えるとき

`MAX_SIDE`（長い辺）や `QUALITY`（画質）を変えても、**もうしまった画像は変わりません**。新しく受け取った画像から変わります。

- 大きくする（例: 長い辺 2400）と、それ以降の画像は大きくなります。見積もりもやり直します。
- 元の画像は保存していないので、前の画像を、新しい決まりで作り直すことはできません。

#### 画像を消したとき

画像やノートを消すと、その行は消えますが、PostgreSQL のファイルの大きさは、すぐには小さくなりません。空いた所は、PostgreSQL が自動で片付けて（autovacuum）、次にしまう物に使い回します。ファイルそのものを小さくするには、`VACUUM FULL`（表を作り直す。その間、表を使えなくなる）が要ります。

> **注意:** 画像を消した後の、PostgreSQL のファイルの大きさの変わり方と、`VACUUM FULL` は、この教材では試していません。

> **用語:** VACUUM（バキューム：PostgreSQL の「掃除」。消したり書き換えたりした行の跡を片付けて、空いた所を使い回せるようにする。autovacuum は、これを自動で行う仕組み）

### よくあるエラーと読み方

#### エラー1: ディスクがいっぱいになる

DB を置いたドライブ（第18巻では `D:\PostgreSQL\data`）がいっぱいになると、PostgreSQL は書き込めなくなり、アプリはエラー（500）になります。この表示は、この教材では取っていません。

- **直し方:** 見積もりより速く増えていないかを、上の SQL で見張ります。ドライブの空きは、仮想サーバーの申し込みのとき（第17巻）に、見積もりの数倍を用意します。

### RustNote ではここで使う

- 見積もりに使った平均は、`examples\compress.rs` で測った数です。社内で実際に使う画像で測り直すと、見積もりが正確になります。

### 練習問題

1. 1 枚あたり平均 43 KB で、30 人が 1 日 1 枚、1 年に 240 日付けると、1 年で約何 MB 増えますか。
2. `QUALITY` を 75 から 85 に変えると、もうしまった画像はどうなりますか。
3. 画像をたくさん消したのに、DB のファイルが小さくならないのはなぜですか。

### 解答と解説

1. 30 × 1 × 240 ＝ 7,200 枚。7,200 × 43 KB ＝ 309,600 KB で、約 310 MB（約 0.3 GB）です。
2. 変わりません。新しく受け取った画像から、画質 85 で作られます。
3. 消した行の跡は、PostgreSQL が片付けて、次にしまう物に使い回すだけで、ファイルを小さくはしないからです。ファイルを小さくするには `VACUUM FULL` が要ります。

### まとめ

- 測った平均（1 枚 約 43 KB）で見積もると、24,000 枚で約 1 GB（縮めなければ約 26 GB）。
- `pg_database_size` と `pg_total_relation_size` で、月に一度、増え方を見張る。
- 画像の決まりを変えても、しまった画像は変わらない。消してもファイルはすぐには小さくならない。

## この巻のまとめ

この巻では、ノートに画像を付けて、できるだけ小さく作り直してから、PostgreSQL の中にしまう仕組みを作りました。次のチェックリストで、できるようになったことを確かめてください。

**小さくする**

- ☐ 画像を DB にしまう利点（置き場所が1つ）と注意（大きくなる）を、別の置き場所と比べて説明できる（UNIT 01）
- ☐ 画素・縦横・画質・JPEG・PNG・WebP を説明し、測った数で「長い辺 1600・WebP・画質 75」を説明できる（UNIT 02）
- ☐ `compress` の流れ（形を当てる → 上限 → 向き → 縮める → WebP）と、付属の情報が残らないことを説明できる（UNIT 03）
- ☐ 画像の爆弾と3つの上限を説明でき、`into_decoder` がメモリを確かめない問題を、テストを先に書いて直した手順をたどれる（UNIT 04）

**受け取って、しまって、見せる**

- ☐ `multipart/form-data` を `Multipart` で読み、`BodyLimit` で上限を決め、圧縮を `spawn_blocking` に任せられる（UNIT 05）
- ☐ 上限を超えたときに、`ContentTooLargeError` を日本語のエラーの画面に変えられる（UNIT 05）
- ☐ `BYTEA`・TOAST・`STORAGE EXTERNAL` を説明し、`pg_column_size` で圧縮し直されていないことを確かめられる（UNIT 06）
- ☐ `FOR UPDATE` で、同時に送られても 10 枚を超えないようにする理由を説明できる（UNIT 06）
- ☐ `Cache-Control`・`nosniff` の意味と、`#[route]` で 404 を返す正しい方法を説明できる（UNIT 07）
- ☐ 測った平均で DB の増え方を見積もり、SQL で見張れる（UNIT 08）

次の第21巻では、Windows のアカウントで、そのまま RustNote にログインできるようにします。

## 用語ミニ辞典

この巻で出てきた主な用語です。コマンドやコードの意味は、各単元の「ここで初めて出てくるコード」の箱と、第23巻の一覧にまとめています。

| 用語 | 読み・意味 | 出てくる単元 |
|---|---|---|
| 画素・ピクセル | 画像を作っている、いちばん小さな色の点 | UNIT 02 |
| 非可逆圧縮・可逆圧縮 | 情報を捨てて小さくする（元に戻らない）縮め方と、何も捨てない縮め方 | UNIT 02 |
| 画質（quality） | 非可逆圧縮で、どのくらい捨てるかの目盛り。0〜100 | UNIT 02・03 |
| WebP | ウェッピー。Google が作った画像の形。JPEG より小さくなりやすい | UNIT 02・03 |
| サムネイル | 一覧で見せるための、小さく縮めた画像 | UNIT 02・07 |
| MiB | メビバイト。1024 × 1024 バイト | UNIT 02・04 |
| dpi | 1 インチに並ぶ点の数。スキャンの細かさ | UNIT 02 |
| デコード・エンコード | 画像のファイルを画素の並びに戻すこと・画素の並びをファイルにすること | UNIT 03・04 |
| Exif | 写真に、撮った日時・向き・場所などを書き込む決まり | UNIT 03 |
| RGB・RGBA | 色を赤・緑・青（と透明さ）の明るさで表す方法 | UNIT 03 |
| 画像の爆弾 | ファイルは小さいのに、読み取ると巨大になる画像 | UNIT 04 |
| multipart | フォームを、いくつかの部分に分けて送る形。ファイルを送るときに使う | UNIT 05 |
| BYTEA | PostgreSQL の、バイトの並びをしまう型 | UNIT 06 |
| TOAST | PostgreSQL が、大きな値を表の本体とは別の所にしまう仕組み | UNIT 06 |
| キャッシュ | 一度取ってきた物を、手元に取っておいて使い回すこと | UNIT 07 |
| VACUUM・autovacuum | PostgreSQL の掃除。消した行の跡を片付けて使い回せるようにする | UNIT 08 |
