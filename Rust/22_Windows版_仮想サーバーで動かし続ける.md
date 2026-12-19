<div style="page-break-after: always; text-align: center; margin: 0; padding: 0;">
<img src="assets/cover.jpg" alt="表紙" style="width: 100%; max-height: 175mm; object-fit: cover; border-radius: 10px;">
<div style="margin-top: 14px; font-size: 11px; letter-spacing: 0.18em; color: #c2410c; font-weight: 700;">VOLUME 22 / RUST BACKEND MASTERY — WINDOWS SERVER EDITION</div>
<div style="font-size: 26px; font-weight: 800; color: #0f172a; margin-top: 6px; line-height: 1.35;">Windows 版⑥ 仮想サーバーで動かし続ける</div>
<div style="font-size: 13px; color: #475569; margin-top: 8px;">RustNote を社内の仮想サーバーに置き、Windows のサービスとして動かし、見張り・更新・戻す訓練までを整える</div>
</div>

# 第22巻: Windows 版⑥ 仮想サーバーで動かし続ける

## この巻で身に付けること

第12巻では、`fly deploy` の1つのコマンドで、RustNote をインターネットに公開しました。建物（サーバー）も、電気（起動・再起動）も、警備（HTTPS の証明書）も、Fly.io が用意してくれました。

社内の仮想サーバーでは、それを**自分たちで用意します**。ファイルを置く場所を決め、設定ファイルを書き、Windows の「サービス」として登録し、止まったら起き上がるようにし、動いているかを見張り、新しい版に入れ替え、壊れたときに戻せるかを訓練します。この巻は、その全部の手順です。

### 到達目標

この巻を終えると、次のことができるようになります。

- 仮想サーバーの上の、RustNote のファイルの置き方と、動かすアカウントを説明できる
- x64 の仮想サーバー向けの `rustnote.exe` と CSS の束を作り、まとめて置ける
- `rustnote.env` を書き、`icacls` でフォルダの許可を絞れる
- `sc.exe` で RustNote を Windows のサービスとして登録し、止まったら起き直すようにする手順を説明できる
- サービスのログ（`logs\rustnote.log`）を読み、`/health` を5分ごとに見張るスクリプトを動かせる
- 新しい版への入れ替えと、バックアップから戻す訓練（別のサーバーで RustNote まで動かす）ができる

### 学習地図

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-22-001" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="6" y="30" width="708" height="110" rx="12" fill="#eff6ff"/>
<rect x="6" y="160" width="708" height="110" rx="12" fill="#ecfdf5"/>
<text x="360" y="20" font-size="13" fill="#475569" text-anchor="middle">上の段から順に進みます（各段の中は左から右へ）</text>
<text x="60" y="80" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">置いて</text>
<text x="60" y="100" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">動かす</text>
<text x="60" y="210" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">動かし</text>
<text x="60" y="230" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">続ける</text>
<rect x="120" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="185" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 01</text>
<text x="185" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">本番の形</text>
<text x="185" y="110" font-size="11" fill="#475569" text-anchor="middle">置き場所とアカウント</text>
<rect x="268" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="333" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 02</text>
<text x="333" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">本番用に作る</text>
<text x="333" y="110" font-size="11" fill="#475569" text-anchor="middle">x64 と CSS の束</text>
<rect x="416" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="481" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 03</text>
<text x="481" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">設定と許可</text>
<text x="481" y="110" font-size="11" fill="#475569" text-anchor="middle">rustnote.env・icacls</text>
<rect x="564" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="629" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 04</text>
<text x="629" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">サービスにする</text>
<text x="629" y="110" font-size="11" fill="#475569" text-anchor="middle">sc.exe・ファイアウォール</text>
<line x1="250" y1="85" x2="264" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-001)"/>
<line x1="398" y1="85" x2="412" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-001)"/>
<line x1="546" y1="85" x2="560" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-001)"/>
<rect x="120" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="185" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 05</text>
<text x="185" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">ログを読む</text>
<text x="185" y="240" font-size="11" fill="#475569" text-anchor="middle">rustnote.log</text>
<rect x="268" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="333" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 06</text>
<text x="333" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">見張る</text>
<text x="333" y="240" font-size="11" fill="#475569" text-anchor="middle">/health・DB の大きさ</text>
<rect x="416" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="481" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 07</text>
<text x="481" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">更新と戻す訓練</text>
<text x="481" y="240" font-size="11" fill="#475569" text-anchor="middle">入れ替え・復元</text>
<rect x="564" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="629" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 08</text>
<text x="629" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">運用の決まり</text>
<text x="629" y="240" font-size="11" fill="#475569" text-anchor="middle">毎日・毎月・困ったとき</text>
<line x1="250" y1="215" x2="264" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-001)"/>
<line x1="398" y1="215" x2="412" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-001)"/>
<line x1="546" y1="215" x2="560" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-001)"/>
<path d="M629,125 L629,145 L185,145 L185,171" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-001)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図22-1: この巻の学習地図</div>
</div>

| 単元 | テーマ | ひとことで言うと |
|---|---|---|
| UNIT 01 | 本番の形 | `D:\RustNote` に全部を置き、NETWORK SERVICE で動かす |
| UNIT 02 | 本番用に作る | x64 の `rustnote.exe` と CSS の束を作り、まとめて置く |
| UNIT 03 | 設定と許可 | `rustnote.env` を書き、フォルダの許可を絞る |
| UNIT 04 | サービスにする | `sc.exe` で登録し、止まったら起き直すようにする |
| UNIT 05 | ログを読む | `logs\rustnote.log` は日時付き。10 MiB で回る |
| UNIT 06 | 見張る | `/health` を5分ごとに。DB の大きさを月に一度 |
| UNIT 07 | 更新と戻す訓練 | 入れ替えの手順と、別のサーバーへ戻して動かす訓練 |
| UNIT 08 | 運用の決まり | 毎日・毎月すること、困ったときの見る所 |

### 前提知識（先に読んでおく巻）

- **第18巻（PostgreSQL）:** サービスの登録（`pg_ctl register`）・`icacls`・`sc.exe failure`・バックアップ（`pg_dump`）とタスク スケジューラ。この巻は、同じやり方を RustNote に使います。
- **第19巻〜第21巻（Windows 版③④⑤）:** 設定（`.env`）・`/health`・画像・Windows のログイン・HTTPS。

> **注意:** この教材の開発用のパソコンでは、管理者の権限で実行していません。そのため、**管理者の権限が要る手順（サービスの登録・ファイアウォール・イベント ログの登録・タスクの登録）は、実行していません**。そのつど「試していません」と書きます。それ以外（本番用の作成・設定・許可・ログ・見張り・戻す訓練）は、練習のフォルダと練習用の PostgreSQL で、実際に動かしました。

### 使うツールと版

| 項目 | 版・内容 |
|---|---|
| Rust | 1.100.1（`x86_64-pc-windows-msvc` を足した物） |
| Topcoat | 0.12.1（`topcoat asset bundle`） |
| windows-service | 0.8.1（Windows のサービスとして動かす部品） |
| PostgreSQL | 19.0（練習: 本番役 5433 番・訓練用 5434 番） |
| curl | 8.23.0（Windows に入っている `curl.exe`） |
| 試したパソコン | Windows 11 Home（ARM64）。x64 の `rustnote.exe` は、Windows の働きで、そのまま動きました |

## UNIT 01: 本番の形を決める

### この単元のゴール

- 仮想サーバーの上の、RustNote のファイルの置き場所を説明できる
- RustNote を動かすアカウント（NETWORK SERVICE）と、待ち受けのアドレス・ポートを決められる

### たとえ話でつかむ

お店を出すとき、まず「どの棚に何を置くか」を決めます。商品（`rustnote.exe`）・飾り付け（CSS）・金庫の暗証番号のメモ（`rustnote.env`）・営業許可証（証明書）・日誌（ログ）。金庫のメモは、店長と、店番の人（RustNote を動かすアカウント）だけが見られる引き出しにしまいます。

### 図で理解する

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 270" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-22-0101" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="10" y="10" width="700" height="250" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="30" y="36" font-size="13" font-weight="700" fill="#0f172a">社内の仮想サーバー（Windows Server・x64）</text>
<rect x="30" y="50" width="300" height="195" rx="10" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="180" y="72" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle"><tspan font-family="Consolas, monospace">D:\RustNote</tspan>（サービス: RustNote）</text>
<text x="50" y="98" font-size="12" fill="#0f172a" font-family="Consolas, monospace">rustnote.exe</text>
<text x="50" y="120" font-size="12" fill="#0f172a" font-family="Consolas, monospace">assets\（CSS の束）</text>
<text x="50" y="142" font-size="12" fill="#0f172a" font-family="Consolas, monospace">rustnote.env（秘密）</text>
<text x="50" y="164" font-size="12" fill="#0f172a" font-family="Consolas, monospace">cert\rustnote.pfx（秘密）</text>
<text x="50" y="186" font-size="12" fill="#0f172a" font-family="Consolas, monospace">logs\（ログ・見張りの記録）</text>
<text x="50" y="208" font-size="12" fill="#0f172a" font-family="Consolas, monospace">tools\（見張りのスクリプト）</text>
<text x="50" y="232" font-size="11" fill="#475569">動かすアカウント: NETWORK SERVICE</text>
<rect x="390" y="50" width="300" height="110" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="540" y="72" font-size="13" font-weight="700" fill="#047857" text-anchor="middle"><tspan font-family="Consolas, monospace">D:\PostgreSQL</tspan>（第18巻）</text>
<text x="410" y="98" font-size="12" fill="#0f172a" font-family="Consolas, monospace">19\bin・data\</text>
<text x="410" y="120" font-size="12" fill="#0f172a" font-family="Consolas, monospace">backup\（毎晩の写し）</text>
<text x="410" y="144" font-size="11" fill="#475569">サービス: postgresql-19・5432 番</text>
<line x1="330" y1="110" x2="386" y2="110" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-0101)"/>
<text x="358" y="102" font-size="10" fill="#475569" text-anchor="middle">つなぐ</text>
<rect x="390" y="180" width="300" height="65" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="540" y="204" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">社内のパソコンのブラウザ</text>
<text x="540" y="226" font-size="11" fill="#0f172a" text-anchor="middle">https://rustnote.corp.example.co.jp/（443 番）</text>
<line x1="386" y1="212" x2="334" y2="190" stroke="#475569" stroke-width="2" marker-end="url(#ar-22-0101)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図22-2: 本番の形。RustNote と PostgreSQL は、同じ仮想サーバーの中でつながる</div>
</div>

| 決めること | この教材の決め方 | わけ |
|---|---|---|
| 置き場所 | `D:\RustNote`（データ用のドライブ） | Windows の入った C: と分けると、入れ替えやバックアップが分かりやすい |
| 動かすアカウント | `NT AUTHORITY\NetworkService` | パスワードが無く、できることが少ない。ネットワークの上ではコンピューターのアカウントとして振る舞うので、第21巻の SPN をコンピューターのアカウントに登録すれば合う（ドメインがないので試していません） |
| 待ち受け | `HOST=0.0.0.0`・`PORT=443` | ほかのパソコンから、`https://名前/` で開けるようにする |
| 起動の順番 | PostgreSQL の後 | RustNote は、起動のときに DB につながらないと止まる（第19巻） |

> **用語:** 0.0.0.0（「このサーバーの、どのネットワークの入口からでも受け付ける」という意味のアドレス）

### もう一歩: 実務に近い形

#### 443 番は、管理者でなくても使える

Windows には、「1024 より小さいポートを使うには管理者が要る」という決まりがありません。練習のパソコンで、管理者でない窓から `PORT=443` で動かした、実際の結果です（ほかのパソコンからは受け付けない `127.0.0.1` で試しました）。

```text
設定ファイル: Some("D:\\claude-tmp\\deploy\\RustNote\\rustnote.env")
使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）
RustNote を起動しました: https://127.0.0.1:443
```

- このとき、`curl.exe -k https://localhost:443/health` は 200 を返しました。
- ただし、同じポートを、ほかのプログラム（IIS など）が使っていると、起動できません。RustNote を2つ、同じポート（3443 番）で動かしたときの、2つ目の表示です。

```text
設定ファイル: Some(".env")
使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）
Error: 127.0.0.1:3443 で待ち受けられません（ほかのプログラムが使っていないか、確かめてください）

Caused by:
    通常、各ソケット アドレスに対してプロトコル、ネットワーク アドレス、またはポートのどれか 1 つのみを使用できます。 (os error 10048)
```

- `os error 10048` は、Windows の「そのアドレスとポートは、もう使われています」という番号です。仮想サーバーを申請するときに、443 番を RustNote に使うことを伝えておきます（第17巻）。

#### NETWORK SERVICE の注意

- PostgreSQL（第18巻）も NETWORK SERVICE で動いています。同じアカウントなので、PostgreSQL のサービスからも、`rustnote.env` を読めることになります。同じサーバーの中の、信頼できるサービスどうしなので、この教材では許します。
- もっと細かく分けたいときは、サービスごとのアカウント（仮想サービス アカウント。`NT SERVICE\RustNote`）を使う方法もあります。そのときは、Windows のログインと SPN の関係を、情報システムの担当と確かめてください（この教材では試していません）。

### RustNote ではここで使う

- 起動のとき、`rustnote.exe` は、自分と同じフォルダの `rustnote.env` を、最初に探します（`src\app.rs` の `load_env_file`）。

### 練習問題

1. RustNote のファイルを、C: ではなく D: に置くのはなぜですか。
2. RustNote を、PostgreSQL の後に起動させる必要があるのはなぜですか。

### 解答と解説

1. Windows の入ったドライブと分けると、RustNote のファイルの入れ替えやバックアップの範囲が分かりやすく、Windows の更新とも混ざらないからです。
2. RustNote は、起動のときに PostgreSQL につながらないと、エラーで止まるからです（第19巻）。

### まとめ

- `D:\RustNote` に、実行ファイル・CSS の束・設定・証明書・ログ・見張りのスクリプトをまとめる。
- NETWORK SERVICE で動かし、`0.0.0.0:443` で待ち受け、PostgreSQL の後に起動する。

## UNIT 02: 本番用に作る

### この単元のゴール

- x64 の仮想サーバー向けの `rustnote.exe` と、CSS の束（`assets\`）を作れる
- `robocopy` で、変わったファイルだけを置き場所へ写せる

### たとえ話でつかむ

お店に並べる商品は、試作品（`cargo run` の最適化しない版）ではなく、工場で仕上げた物（`--release`）にします。そして、お店の棚の形（x64）に合う箱に入れて、飾り付け（CSS）と一緒に運び込みます。

### まず動かす最小コード

開発用のパソコンで、x64 の Windows 向けに作ります（README の「本番（仮想サーバー）向けのビルド」と同じ手順です）。

```powershell
rustup target add x86_64-pc-windows-msvc   # 最初の1回だけ
cargo build --release --target x86_64-pc-windows-msvc --bin rustnote
topcoat asset bundle --release --bin rustnote --out target\x86_64-pc-windows-msvc\release\assets
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`cargo build --target x86_64-pc-windows-msvc`**（cargo のオプション）: 今のパソコンとは別の種類のパソコン（ここでは x64 の Windows）向けに作ります。できた物は `target\x86_64-pc-windows-msvc\release\` に入ります。
> - **`topcoat asset bundle --release --out フォルダ`**（Topcoat のコマンド）: CSS などを、名前に指紋の付いた束にして、決めたフォルダに書き出します。`rustnote.exe` は、自分の隣の `assets\` から読みます。

<!-- /first-use -->

実際の結果の、最後の行です。

```text
    Finished `release` profile [optimized] target(s) in 3m 01s
```

```text
bundled assets into target\x86_64-pc-windows-msvc\release\assets
```

- 最初のビルド（部品を全部作る）は 3 分 1 秒でした。コードを少し変えた後は、39 秒ほどでした。
- 開発用のパソコンが ARM64 でも、x64 用を作れます。Visual Studio Build Tools の x64 用の C/C++ コンパイラーが要ります（画像の部品 webp が C 言語のコードを含むため）。

### もう一歩: 実務に近い形

#### 置き場所へ写す: `robocopy`

できた物を、仮想サーバーの `D:\RustNote` へ写します。ここでは、練習のフォルダへ写しました。CSS の束を写した、実際の結果です（一部）。

```powershell
robocopy target\x86_64-pc-windows-msvc\release\assets D:\RustNote\assets /MIR /NP
```

```text
  オプション: *.* /S /E /DCOPY:DA /COPY:DAT /PURGE /MIR /NP /R:1000000 /W:30

	新しいディレクトリ       2	D:\claude-tmp\rnwin\target\x86_64-pc-windows-msvc\release\assets\
	  新しいファイル		     184	manifest.toml
	  新しいファイル		    5410	style-76e92e19dfaea1bd.css

                  合計     コピー済み      スキップ       不一致        失敗    Extras
   ディレクトリ:         1         1         0         0         0         0
     ファイル:         2         2         0         0         0         0
```

同じコマンドを、もう一度打った結果です（一部）。

```text
                  合計     コピー済み      スキップ       不一致        失敗    Extras
   ディレクトリ:         1         0         1         0         0         0
     ファイル:         2         0         2         0         0         0
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`robocopy コピー元 コピー先 [ファイル名]`**（Windows のコマンド）: フォルダを写します。変わっていないファイルは飛ばします（スキップ）。
> - **`/MIR`**（`robocopy` のオプション）: コピー先を、コピー元と同じにします（コピー元に無いファイルは、コピー先から**消します**）。古い CSS の束を残さないために使います。
> - **`/NP`**（`robocopy` のオプション）: 何 % 写したかの表示を出しません。ログを読みやすくします。
> - **`/R:回数 /W:秒`**（`robocopy` のオプション）: 写せなかったときに、何回・何秒ごとにやり直すか。

<!-- /first-use -->

- 1回目は 2 つのファイルを写し、2回目は「変わっていない」ので 2 つとも飛ばしました。
- **終了コードに注意:** `robocopy` の終了コードは、1回目が 1、2回目が 0 でした。**1 は「写した」という成功**です。8 以上が失敗です。スクリプトで「0 以外は失敗」と決めつけると、間違えます。
- **やり直しの既定に注意:** 何も決めないと `/R:1000000 /W:30`（30 秒ごとに 100 万回やり直す）になります。ファイルが使用中で写せないと、何日も待ち続けます。スクリプトでは `/R:2 /W:5` のように決めます。
- `/MIR` は、コピー先の余分なファイルを消します。`D:\RustNote` そのものに `/MIR` を使うと、`rustnote.env` や `logs\` まで消えます。`/MIR` は、`assets\` だけに使います。

#### 置いたフォルダから動かしてみる

置き場所にできたファイルです（練習のフォルダ。ログは除く）。

```text
D:\RustNote\rustnote.exe                         10,348,032
D:\RustNote\rustnote.env                                332
D:\RustNote\cert\rustnote.pfx                         2,654
D:\RustNote\tools\check-rustnote.ps1                  1,671
D:\RustNote\tools\size-report.ps1                     1,317
D:\RustNote\assets\style-76e92e19dfaea1bd.css         5,410
D:\RustNote\assets\manifest.toml                        184
```

サービスにする前に、手で動かして確かめます。別のフォルダ（`D:\claude-tmp`）にいるまま、置き場所の `rustnote.exe` を動かした、実際の表示です。

```text
設定ファイル: Some("D:\\claude-tmp\\deploy\\RustNote\\rustnote.env")
使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）
RustNote を起動しました: https://127.0.0.1:3444
```

- 今いるフォルダではなく、**実行ファイルの隣の `rustnote.env`** を読みました（`\\` は、Rust の `{:?}` が `\` を2つに書いて見せる表し方です）。
- 練習では、x64 の `rustnote.exe` を、ARM64 のパソコンでそのまま動かせました（Windows が x64 の命令を読み替えて動かす働きがあるためです）。
- 仮想サーバーでは、続けて `rustnote.exe selftest`（第21巻 UNIT 04）を動かし、Windows の認証の窓口が使えることを確かめます。

### よくあるエラーと読み方

#### エラー1: `assets\` が無い

`rustnote.exe` だけを写して、`assets\` を写し忘れると、起動のときに止まります（`src\app.rs`）。

```text
アセットの束（実行ファイルの隣の assets\）がありません。`topcoat asset bundle --release` で作り、実行ファイルと一緒に置いてください
```

- この文は、コードの中の文です。この教材では、この失敗は起こしていません。

### RustNote ではここで使う

- 新しい版に入れ替えるときも、この単元の `cargo build`・`topcoat asset bundle`・`robocopy` を使います（UNIT 07）。

### 練習問題

1. `robocopy` の終了コードが 1 でした。成功ですか、失敗ですか。
2. `D:\RustNote` そのものに `/MIR` を使ってはいけないのはなぜですか。

### 解答と解説

1. 成功です。1 は「ファイルを写した」という意味です。`robocopy` では、8 以上が失敗です。
2. `/MIR` は、コピー元に無いファイルをコピー先から消すので、仮想サーバーにしか無い `rustnote.env`・`cert\`・`logs\` が消えてしまうからです。

### まとめ

- `cargo build --release --target x86_64-pc-windows-msvc` と `topcoat asset bundle --release --out …` で、本番用を作る。
- `robocopy` で写す。終了コードは 1 が成功、8 以上が失敗。`/MIR` は `assets\` だけ。

## UNIT 03: 設定と許可

### この単元のゴール

- 本番の `rustnote.env` を書ける
- `icacls` で、`D:\RustNote` の許可を、SYSTEM・管理者・NETWORK SERVICE だけに絞れる

### たとえ話でつかむ

金庫の暗証番号のメモ（`rustnote.env`）を、誰でも開けられる棚に置いてはいけません。鍵の掛かる引き出しに入れ、鍵は店長（管理者）と店番（NETWORK SERVICE）だけが持ちます。

### まず動かす最小コード

#### `rustnote.env`（本番）

`D:\RustNote\rustnote.env` に、次のように書きます（値は例です）。

```text
HOST=0.0.0.0
PORT=443
DATABASE_URL=postgres://rustnote@localhost:5432/rustnote
DATABASE_PASSWORD=（第18巻 UNIT 06 で決めた、アプリのパスワード）
TLS_PFX_PATH='D:\RustNote\cert\rustnote.pfx'
TLS_PFX_PASSWORD=（証明書のパスワード）
ALLOWED_GROUP='CORP\RustNote-Users'
```

- `\` を含む値は `'` で囲みます（第21巻 UNIT 06）。
- `TEST_DATABASE_URL`（テスト用）は、本番には書きません。
- 練習では、同じ形で、ポートと DB の番号だけを練習用にした `rustnote.env` を使いました（UNIT 02 の起動の表示）。

#### フォルダの許可を絞る

管理者として実行した PowerShell で、次の2つを打ちます。

```powershell
icacls D:\RustNote /inheritance:r /grant:r "SYSTEM:(OI)(CI)F" "BUILTIN\Administrators:(OI)(CI)F" "NT AUTHORITY\NetworkService:(OI)(CI)RX"
icacls D:\RustNote\logs /grant "NT AUTHORITY\NetworkService:(OI)(CI)M"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`icacls フォルダ /inheritance:r`**（Windows のコマンド）: 親のフォルダから引き継いでいる許可（`(I)` の付いた行）を、全部外します。
> - **`/grant:r 利用者:許可`**（`icacls` のオプション）: その利用者の許可を、書いた物に**置き換えます**（`:r` が無いと、今の許可に足します）。
> - **`RX`・`M`**（`icacls` の許可の書き方）: `RX` は読むと動かす（実行する）、`M` は変更（読む・書く・消す）。`F`（フル コントロール）は第18巻で出てきました。

<!-- /first-use -->

- 1行目: `D:\RustNote` の中は、SYSTEM と管理者が全部、NETWORK SERVICE は読むと動かすだけにします。
- 2行目: ログのフォルダだけは、NETWORK SERVICE が書けるようにします。

### もう一歩: 実務に近い形

#### 実際に試した（そして、わかったこと）

練習のフォルダで試しました。まず、ドライブの形を見ました。

```text
> Get-Volume -DriveLetter C,D | Select-Object DriveLetter, FileSystemType, Size, SizeRemaining

DriveLetter FileSystemType          Size SizeRemaining
----------- --------------          ---- -------------
          C NTFS           1021771247616    6537928704
          D exFAT           127867551744   67834609664
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Get-Volume -DriveLetter C,D`**（PowerShell）: ドライブの形（`FileSystemType`）・大きさ・空き（バイト）を出します。
> - **NTFS・exFAT**（ドライブの形）: NTFS は Windows のふつうの形で、ファイルごとの許可を持てます。exFAT は USB メモリなどに使う形で、**許可を持てません**。

<!-- /first-use -->

- 練習のパソコンの D: は exFAT でした。exFAT の `D:\RustNote` に `icacls` を打つと、「アクセス許可が設定されていません。すべてのユーザーがフル コントロールを保持しています。」と出て、何も変わりませんでした。
- **仮想サーバーのデータ用のドライブは、NTFS にしてもらいます**（申請のときに確かめる。第17巻）。

そこで、NTFS の C: に、秘密の入っていない練習用のフォルダを作って試しました。結果は、次のとおりです（フォルダの名前は `D:\RustNote` に、利用者の名前は伏せて置き換えています）。

**前:** 親のフォルダから引き継いだ許可が並んでいました（一部）。

```text
D:\RustNote NT AUTHORITY\SYSTEM:(I)(OI)(CI)(F)
            BUILTIN\Administrators:(I)(OI)(CI)(F)
            PC名\ユーザー名:(I)(OI)(CI)(F)
```

**1行目の `icacls` の後:**

```text
D:\RustNote NT AUTHORITY\NETWORK SERVICE:(OI)(CI)(RX)
            BUILTIN\Administrators:(OI)(CI)(F)
            NT AUTHORITY\SYSTEM:(OI)(CI)(F)
```

- 自分の名前の行が消え、3つだけになりました。

**ところが、2行目の `icacls` は、失敗しました。**

```text
icacls : D:\RustNote\logs: アクセスが拒否されました。
0 個のファイルが正常に処理されました。1 個のファイルを処理できませんでした
```

- 管理者として実行して**いない**窓で試したからです。1行目で、自分の名前の許可が消えたので、もう `logs` に入れません。管理者のグループの許可（`F`）は、管理者として実行した窓でしか使えません（第21巻 UNIT 06 の `deny only`）。
- 同じ窓で `rustnote.env` を開くと、「アクセスが拒否されました。」でした。秘密が守られている、ということでもあります。
- **どうするか:** この2行は、必ず**管理者として実行した PowerShell** で打ちます。練習では、フォルダの持ち主は許可をいつでも書き換えられるので、`icacls D:\RustNote /grant 自分:(OI)(CI)F` で元に戻してから、練習のフォルダを消しました。

### よくあるエラーと読み方

#### エラー1: サービスが「アクセスが拒否されました」で止まる

`logs` に NETWORK SERVICE の書く許可（2行目）を付け忘れると、サービスはログのファイルを開けずに止まります（`ログのファイルを開けません`。この教材では起こしていません）。

### RustNote ではここで使う

- `rustnote.env` と `cert\rustnote.pfx` は秘密です。Git にも入れません（`.gitignore`）。仮想サーバーの中だけに置き、パスワードは会社のパスワードの金庫にも控えます。

### 練習問題

1. `icacls D:\RustNote /inheritance:r …` の後、管理者として実行していない窓から `rustnote.env` を開けませんでした。これは良いことですか。
2. 練習のパソコンの D: で、`icacls` が効かなかったのはなぜですか。

### 解答と解説

1. 良いことです。ふつうの利用者のままでは秘密を読めない、という形になっています。設定を変えるときは、管理者として実行した窓で開きます。
2. D: が exFAT で、ファイルごとの許可を持てない形だったからです。仮想サーバーのデータ用のドライブは NTFS にします。

### まとめ

- 本番の `rustnote.env` は `0.0.0.0:443`・5432 番・証明書・グループ。`\` は `'` で囲む。
- `icacls` で、SYSTEM・管理者・NETWORK SERVICE（読むと動かす。`logs` だけ書く）に絞る。管理者として実行した窓で打つ。NTFS のドライブでしか効かない。

## UNIT 04: サービスにする

### この単元のゴール

- `sc.exe` で RustNote を Windows のサービスとして登録する手順を説明できる
- 止まったときに、Windows が起動し直すように設定できる（`failure`・`failureflag`）
- ファイアウォールとイベント ログの準備を説明できる

> **注意:** この単元の登録の手順は、管理者の権限が要るため、**どれも実行していません**。実際に動かしたのは、`rustnote.exe service` を手で打ったときの動き（と、それを直した話）だけです。

### たとえ話でつかむ

店番の人を雇う（サービスとして登録する）ときは、「どの店で（`binPath`）」「誰として（`obj`）」「開店の何時から（`start`）」「隣の倉庫（PostgreSQL）が開いてから（`depend`）」を決めて、名簿に書きます。倒れたら、1分休んで、また店に立ってもらいます（`failure`）。

### まず動かす最小コード

管理者として実行した PowerShell で、次のように登録します（**試していません**）。

```powershell
sc.exe create RustNote binPath= "D:\RustNote\rustnote.exe service" start= delayed-auto obj= "NT AUTHORITY\NetworkService" password= "" depend= postgresql-19 DisplayName= "RustNote"
sc.exe description RustNote "社内のノートのアプリ（RustNote）"
sc.exe failure RustNote reset= 86400 actions= restart/60000/restart/60000/restart/60000
sc.exe failureflag RustNote 1
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`sc.exe create 名前 binPath= "…"`**（Windows のコマンド）: サービスを登録します。`binPath=` は動かすコマンド（ここでは `rustnote.exe service`）。`=` の後ろに**空白を1つ**入れる決まりです（第18巻の `sc.exe failure` と同じ）。
> - **`start= delayed-auto`**（`sc.exe create` のオプション）: Windows の起動の後、少し遅れて自動で起動します（ほかの大事なサービスが先に起動できるように）。
> - **`obj= "NT AUTHORITY\NetworkService" password= ""`**（`sc.exe create` のオプション）: サービスを動かすアカウント。NETWORK SERVICE にはパスワードが無いので、空にします。
> - **`depend= postgresql-19`**（`sc.exe create` のオプション）: 先に起動しておいてほしいサービス。PostgreSQL のサービス（第18巻）が起動してから、RustNote を起動します。
> - **`sc.exe description 名前 "説明"`**（Windows のコマンド）: サービスの画面に出る説明を決めます。
> - **`sc.exe failureflag 名前 1`**（Windows のコマンド）: 「エラーで止まったと、サービス自身が報告したとき」にも、`sc.exe failure` の動き（起動し直す）を使う、という指定です。

<!-- /first-use -->

- **`failureflag` が要るわけ:** `sc.exe failure` の「起動し直す」は、そのままでは、プロセスが**突然落ちたとき**にしか使われません。RustNote は、DB につながらないなどで止まるとき、Windows に「エラー（終了コード 1）で止まりました」と**きちんと報告してから**終わります（`src\service.rs`）。この「報告した止まり方」でも起動し直すには、`failureflag` を 1 にします。
- 登録の後は、第18巻と同じ `Start-Service RustNote`・`Get-Service RustNote`・`Stop-Service RustNote` で、起動・確かめ・停止をします。

#### ファイアウォールとイベント ログ（試していません）

```powershell
New-NetFirewallRule -DisplayName "RustNote (HTTPS)" -Direction Inbound -Protocol TCP -LocalPort 443 -Action Allow -Profile Domain
New-EventLog -LogName Application -Source RustNote
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`New-NetFirewallRule`**（PowerShell）: Windows のファイアウォール（外からの接続を通すか止めるかを決める仕組み）に、決まりを足します。`-Direction Inbound`（外から入ってくる）・`-LocalPort 443`・`-Action Allow`（通す）・`-Profile Domain`（会社のネットワークにつながっているときだけ）。
> - **`New-EventLog -LogName Application -Source RustNote`**（PowerShell）: Windows のイベント ログの「Application」に、`RustNote` という名前（ソース）で書けるように登録します。UNIT 06 の見張りのスクリプトが使います。最初の1回だけ、管理者で行います。

<!-- /first-use -->

- 会社によっては、ファイアウォールの決まりを、情報システムの担当がまとめて配っています。その場合は、443 番を開けてもらうように頼みます。

### もう一歩: 実務に近い形

#### `rustnote.exe service` を手で打つと、どうなるか

`service` は、Windows のサービスの仕組み（SCM）から起動されたときだけ使えます。練習のフォルダで、`rustnote.exe service` と手で打ってみました。**初めの RustNote** では、画面には何も出ず、終了コードは 1 でした（失敗）。代わりに、`logs\rustnote.log` が作られていて、次のように書かれていました。

```text
2026-12-19 09:59:55.490 [service] 起動します（設定ファイル: None）
2026-12-19 09:59:55.490 Error: サービスとして起動できません（sc.exe から起動されたときだけ使えます）
2026-12-19 09:59:55.490
2026-12-19 09:59:55.490 Caused by:
2026-12-19 09:59:55.490     0: IO error in winapi call
2026-12-19 09:59:55.490     1: サービス プロセスをサービス コントローラーに接続できませんでした。 (os error 1063)
```

- 初めの RustNote は、SCM につなぐ**前に**、エラーの書き先をログのファイルに替えていました。そのため、手で打った人には、何も見えませんでした。仮想サーバーで「サービスが起動しない」と調べている人が、これに出会うと、とても迷います。
- そこで、**先に SCM につなぎ、本当にサービスとして起動されたときだけ**、ログのファイルと設定の準備をするように直しました（`src\main.rs`・`src\service.rs` の `prepare`）。先に、手で打ったときに画面に理由が出ることを確かめるテスト（`tests\cli.rs`）を書き、失敗する（画面の文が空）ことを確かめてから直しました。

```rust
        "service" => {
            // まず、Windows のサービスの仕組み（SCM）につなぐ。ログのファイルの準備は、
            // SCM から本当に起動されたときだけ、service.rs の中で行う。
            // 手で `rustnote.exe service` と打ったときは、ここですぐ失敗し、理由がこの画面に出る
            service::run().context(
                "サービスとして起動できません（sc.exe から起動されたときだけ使えます。手で動かすときは、引数なしの rustnote.exe を使います）",
            )?;
            Ok(())
        }
```

直した後の、手で打ったときの表示です。`logs` のフォルダも作られません。

```text
Error: サービスとして起動できません（sc.exe から起動されたときだけ使えます。手で動かすときは、引数なしの rustnote.exe を使います）

Caused by:
    0: IO error in winapi call
    1: サービス プロセスをサービス コントローラーに接続できませんでした。 (os error 1063)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`env!("CARGO_BIN_EXE_rustnote")`**（Rust・cargo）: `tests\` のテストの中で、このプロジェクトの `rustnote.exe` の場所を表します。cargo が、テストの前に作っておいてくれます。
> - **`Command::new(…).arg(…).output()`**（Rust の標準ライブラリ）: ほかのプログラムを動かし、終わるまで待って、終了コードと、画面に出した文（標準出力・標準エラー出力）を受け取ります。

<!-- /first-use -->

- サービスとして起動されたときは、`prepare` が実行ファイルのフォルダに移り（サービスは `C:\Windows\System32` で起動されるため）、ログのファイルを開き、`rustnote.env` を読みます。準備に失敗しても、SCM に「止まりました」を伝えてから終わるので、`failure` の設定で起動し直されます。

### よくあるエラーと読み方

| 様子 | 考えられるわけ | 見る所 |
|---|---|---|
| `Start-Service` で「サービスを開始できません」 | `logs` に書けない・`rustnote.env` が読めない | `logs\rustnote.log`・UNIT 03 の許可 |
| 起動してすぐ止まる | PostgreSQL につながらない・証明書を開けない | `logs\rustnote.log` の `Error:` の行 |
| 手で `rustnote.exe service` と打つと 1063 | サービスの仕組みから起動されていない（正しい動き） | 手で動かすときは、引数なしの `rustnote.exe` |

- この表の上の2行は、コードの中のエラーの文から作りました。サービスとしては起こしていません。

### RustNote ではここで使う

- サービスとして動いている RustNote の様子は、UNIT 05 のログと、UNIT 06 の見張りで見ます。

### 練習問題

1. `sc.exe create` の `depend= postgresql-19` は、何のためですか。
2. `sc.exe failureflag RustNote 1` を付けないと、DB につながらずに RustNote が止まったとき、どうなりますか。

### 解答と解説

1. PostgreSQL のサービスが起動してから、RustNote を起動するためです。RustNote は、起動のときに DB につながらないと止まります。
2. RustNote は「エラーで止まりました」と Windows に報告してから終わるので、そのままでは「突然落ちた」とは見なされず、起動し直されません。止まったままになります。

### まとめ

- `sc.exe create` で、`binPath`・`start= delayed-auto`・NETWORK SERVICE・`depend= postgresql-19` を決めて登録する。`failure` と `failureflag 1` で、止まったら起き直す。
- `rustnote.exe service` を手で打つと、理由を画面に出して止まる（直した）。サービスのときだけ、ログと設定を準備する。

## UNIT 05: ログを読む

### この単元のゴール

- サービスのログ（`logs\rustnote.log`）が、どう作られるかを説明できる
- ログの行の種類を知り、`Select-String` でエラーの行を探せる

### たとえ話でつかむ

店番の人は、気付いたことを日誌に書きます。でも、店番には机（画面）がありません。そこで、話したことを、隣の書記（ログのスレッド）が聞き取り、時刻を付けて日誌（ファイル）に書き写します。日誌が厚くなりすぎたら、新しい冊子に替えます。

### まず動かす最小コード

`src\logfile.rs` の中心です。`eprintln!` の書き先（標準エラー出力）を、パイプ（管）につなぎかえ、反対側を別のスレッドが読んで、1行ずつ日時を付けてファイルに書きます。

```rust
    let (reader, writer) = io::pipe()?;
    // SAFETY: writer はこのプロセスが終わるまで開いたままにする（下の forget）ので、
    // 標準エラー出力の行き先として渡してよい
    let ok = unsafe { SetStdHandle(STD_ERROR_HANDLE, writer.as_raw_handle()) };
    if ok == 0 {
        return Err(io::Error::last_os_error());
    }
    // writer を片付けると、パイプの書き込み口が閉じてしまうので、わざと片付けない
    std::mem::forget(writer);

    std::thread::Builder::new()
        .name("log-writer".to_string())
        .spawn(move || {
            for line in BufReader::new(reader).lines() {
                let line = line.unwrap_or_else(|e| format!("（ログの行を読めません: {e}）"));
                let _ = writeln!(file, "{} {line}", now_local());
            }
        })?;
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`io::pipe()`**（Rust の標準ライブラリ）: パイプ（片方の口に書いた物が、もう片方の口から読める管）を作り、読む口と書く口を返します。
> - **`SetStdHandle(STD_ERROR_HANDLE, …)`**（Windows の関数）: このプログラムの「標準エラー出力」の行き先を、渡した物（ここではパイプの書く口）に替えます。
> - **`std::mem::forget(値)`**（Rust の標準ライブラリ）: 値を、片付けずに手放します（`Drop` を呼ばない）。ここでは、パイプの書く口を閉じないために、わざと使います。
> - **`std::thread::Builder::new().name(…).spawn(…)`**（Rust の標準ライブラリ）: 名前を付けて、新しいスレッドを作ります。

<!-- /first-use -->

#### サービスにしないで試す

サービスの登録は試せないので、同じ `logfile.rs` を使う、試しのプログラム（`examples\logfile_demo.rs`）を作りました。練習のフォルダに、ログを書かせた結果です。

```text
> .\target\debug\examples\logfile_demo.exe D:\claude-tmp\deploy\logdemo
ここから先の eprintln! は、D:\claude-tmp\deploy\logdemo\rustnote.log に書かれます
書き終わりました
```

```text
2026-12-19 10:03:39.007 [demo] 1 行目
2026-12-19 10:03:39.007 [demo] 2 行目（複数行のエラーは、行ごとに日時が付きます）
2026-12-19 10:03:39.007   続きの行
```

- 画面（標準出力）の2行は `println!` なので、画面に出ました。`eprintln!` の3行は、画面には出ず、ファイルに日時付きで残りました。

#### 10 MiB で、古いほうへ回す

ログのファイルが 10 MiB を超えていたら、起動のときに `rustnote.1.log` に名前を変え、新しい `rustnote.log` に書き始めます。わざと 10 MiB を超えるファイルを置いて、もう一度動かした結果です（大きさはバイト）。

```text
前:  rustnote.log    10485946
後:  rustnote.1.log  10485946
     rustnote.log         185
```

- 前の `rustnote.1.log` は、上書きされて消えます。残るのは、今と1つ前の2つだけです（ディスクがログで埋まらないように）。

### もう一歩: 実務に近い形

#### ログの行の種類

| 行の始まり | 意味 | 出てくる巻 |
|---|---|---|
| `[service] 起動します` | サービスとして起動し、設定ファイルを読んだ | この巻 |
| `マイグレーションを適用しました: …` | DB の形を新しくした（新しい版の最初の起動） | 第19巻 |
| `RustNote を起動しました: https://…` | 待ち受けを始めた | 第19巻 |
| `GET /notes -> 200 OK (18.5ms)` | 1つのリクエストと、その結果・かかった時間 | 第19巻 |
| `[login] …` | Windows のログイン・グループで断った | 第21巻 |
| `[error] …` | 困ったこと（DB につながらないなど） | この巻 |
| `[tls] …` | 暗号の握手（HTTPS）に失敗した | 第21巻 |
| `Error: …` と `Caused by:` | 起動できずに止まった理由 | 第19巻 |

- `[login]` の行には、利用者の Windows のアカウントの名前が入ります。ログは、社内の決まりに従って、関係者だけが見られる所に置き、決めた期間で消します。

#### エラーの行を探す

```powershell
Select-String -Path D:\RustNote\logs\rustnote.log -Pattern '\[error\]'
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Select-String -Path ファイル -Pattern '探す形'`**（PowerShell）: ファイルの中から、形（正規表現）に合う行を探して、行の番号と一緒に出します。`\[` は「`[` という文字そのもの」という意味です。
> - **`Get-Content ファイル -Tail 20 -Wait`**（PowerShell）: ファイルの最後の 20 行を出し、その後も、書き足された行を出し続けます（Ctrl+C で終わる）。動いているサービスのログを見張るときに使います。

<!-- /first-use -->

練習で、コンソールで動かした RustNote の出力（ファイルに書いた物）から探した、実際の結果です。

```text
4: [error] ヘルスチェックで DB に接続できません: DB への接続を借りられません: Error occurred while creating a new object: error connecting to server: 対象のコンピューターによって拒否されたため、接続できませんでした。 (os error 10061)
```

- 先頭の `4:` は、ファイルの中の行の番号です。
- この行が、原因（10061: DB のサーバーが待ち受けていない）まで書いてあるのは、UNIT 06 の見張りを試しているときに直したからです。

### よくあるエラーと読み方

#### エラー1: ログが文字化けする

`logs\rustnote.log` は UTF-8 で書かれます。VS Code なら、そのまま読めます。PowerShell 5.1 の `Get-Content` では、`-Encoding UTF8` を付けないと、日本語が化けることがあります（第18巻 UNIT 08 と同じ）。

### RustNote ではここで使う

- サービスが起動しないときは、まず `logs\rustnote.log` の最後の `Error:` と `Caused by:` を読みます。

### 練習問題

1. サービスとして動いている RustNote の `eprintln!` の文は、どこに残りますか。
2. ログのファイルが、ディスクを埋め尽くさないのはなぜですか。

### 解答と解説

1. `D:\RustNote\logs\rustnote.log` に、行ごとに日時が付いて残ります。サービスには画面が無いので、`logfile.rs` がファイルへつなぎかえています。
2. 起動のときに 10 MiB を超えていたら `rustnote.1.log` に名前を変え、前の `rustnote.1.log` は消えるので、多くても 2 つのファイル（20 MiB ほど）までだからです。ただし、ずっと起動したままだと、1つのファイルが 10 MiB を超えて大きくなり続けるので、ときどき大きさを見ます（UNIT 08）。

### まとめ

- サービスのログは `logs\rustnote.log`。行ごとに日時が付く。起動のときに 10 MiB を超えていたら回す。
- `Select-String` で `[error]` を探す。`[login]` の行には名前が入るので、ログの扱いに気を付ける。

## UNIT 06: 見張る

### この単元のゴール

- `/health` を5分ごとに確かめ、続けて失敗したら知らせるスクリプトを動かせる
- DB の大きさを、月に一度、記録できる

### たとえ話でつかむ

警備員が5分ごとにお店を見回り、「異常なし」を日誌に書きます。3回続けて異常があったら、本部（会社の見張りの仕組み）に連絡します。1回だけなら、たまたまかもしれないので、すぐには連絡しません。

### まず動かす最小コード

`D:\RustNote\tools\check-rustnote.ps1` です（RustNote のプロジェクトの `tools\` に入っています）。

```powershell
# RustNote が動いているかを確かめ、結果を check.log に 1 行ずつ足す（タスク スケジューラで 5 分ごとに動かす）
# - /health が 200 なら ok、それ以外（503・つながらない・10 秒で返事が無い）なら NG
# - NG が 3 回続いたら（15 分）、Windows のイベント ログに「エラー」を 1 回書く（会社の見張りの仕組みが拾う）
param(
    [string]$Url = 'https://rustnote.corp.example.co.jp/health',
    [string]$LogDir = 'D:\RustNote\logs',
    [switch]$Practice   # 練習用の自己署名の証明書のときだけ付ける（curl の -k）。本番では付けない
)
$ErrorActionPreference = 'Stop'
$logFile   = Join-Path $LogDir 'check.log'
$stateFile = Join-Path $LogDir 'check.state'   # 続けて NG になった回数を覚えておくファイル

$curlArgs = @('-s', '-o', 'NUL', '-w', '%{http_code} %{time_total}', '--max-time', '10', $Url)
if ($Practice) { $curlArgs = @('-k') + $curlArgs }
$out = & curl.exe @curlArgs
$code, $seconds = "$out".Split(' ')

$fails = 0
if (Test-Path $stateFile) { $fails = [int](Get-Content $stateFile) }
if ($code -eq '200') { $fails = 0; $result = 'ok' } else { $fails += 1; $result = 'NG' }

$now = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
Add-Content -Path $logFile -Encoding UTF8 -Value "$now $result http=$code 秒=$seconds 続けてNG=$fails"
Set-Content -Path $stateFile -Value $fails

if ($fails -eq 3) {
    Write-EventLog -LogName Application -Source 'RustNote' -EventId 1001 -EntryType Error `
        -Message "RustNote の /health が 3 回続けて失敗しました（$Url、http=$code）"
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`param([string]$Url = '…', [switch]$Practice)`**（PowerShell）: スクリプトが受け取る引数と、その既定値。`[switch]` は、付けたか付けないかだけの引数です。
> - **`& curl.exe @curlArgs`**（PowerShell）: `@配列` は、配列の中身を、1つずつの引数にして渡す書き方（スプラッティング）です。
> - **`curl.exe -o NUL`**（curl のオプション）: 返事の中身を捨てます（`NUL` は Windows の「どこにも書かない」場所）。
> - **`curl.exe --max-time 10`**（curl のオプション）: 10 秒で返事が終わらなければ、あきらめます。
> - **`%{time_total}`**（curl の `-w` の書式）: 全部にかかった秒数。
> - **`$code, $seconds = "…".Split(' ')`**（PowerShell）: 空白で区切った2つの値を、2つの変数に一度に入れます。
> - **`Write-EventLog`**（PowerShell）: Windows のイベント ログに1件書きます。`-Source` は、UNIT 04 の `New-EventLog` で登録した名前です。

<!-- /first-use -->

- `Test-Path`（第1巻）・`Join-Path`（第18巻）・`Add-Content`（第14巻）・`Set-Content`（第0巻）は、前の巻で出てきたコマンドです。
- 状態コードだけでなく、かかった秒数も残します。遅くなってきたことに、早く気付けます。
- 続けて失敗した回数を、`check.state` というファイルに覚えておきます。スクリプトは、毎回新しく動くので、前の回の結果を、ファイルに残しておく必要があります。

### もう一歩: 実務に近い形

#### 3つの場合を、実際に動かした

練習のフォルダで、①動いている、②DB（訓練用の PostgreSQL）を止めた（3回）、③RustNote も止めた、の順に動かしました。`check.log` は、次のようになりました。

```text
2026-12-19 10:17:15 ok http=200 秒=0.243503 続けてNG=0
2026-12-19 10:17:22 NG http=503 秒=4.343356 続けてNG=1
2026-12-19 10:17:28 NG http=503 秒=4.364067 続けてNG=2
2026-12-19 10:17:34 NG http=503 秒=4.366070 続けてNG=3
2026-12-19 10:17:39 NG http=000 秒=2.237942 続けてNG=4
```

- ②の 503 は、RustNote は動いているが DB につながらない、という返事です（第19巻）。返事までに 4 秒ほどかかりました。
- ③の `000` は、curl が返事を1つも受け取れなかった（つながらなかった）という意味です。
- 3回目の NG のとき、イベント ログに書こうとして、次のエラーになりました。

```text
Write-EventLog : ソースが見つかりませんでしたが、いくつかまたはすべてのログを検索できませんでした。アクセス不可能なログ: Security, State
```

- `RustNote` というソースを、まだ登録していなかったからです。UNIT 04 の `New-EventLog -LogName Application -Source RustNote` を、管理者で一度打っておきます（試していません）。

#### 見張りで見つけた、ログの足りない所

②のとき、RustNote のログには、最初、次の行が出ていました。

```text
[error] ヘルスチェックで DB に接続できません: DB への接続を借りられません
```

- これでは、DB が止まっているのか、パスワードが違うのか、分かりません。原因（`source`）の文も、つなげて書くように直しました（`src\error.rs` の `with_causes`）。

```rust
/// エラーの文に、その原因（source）の文を「: 」でつなげて 1 行にする（ログ用）。
/// 部品によっては、自分の文の中に原因の文も入れているので、もう入っている文はつなげない
pub fn with_causes(error: &(dyn std::error::Error + 'static)) -> String {
    let mut text = error.to_string();
    let mut source = error.source();
    while let Some(cause) = source {
        let cause_text = cause.to_string();
        if !text.contains(&cause_text) {
            text.push_str(": ");
            text.push_str(&cause_text);
        }
        source = cause.source();
    }
    text
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`error.source()`**（Rust の `Error` トレイト）: そのエラーの原因になった、1つ下のエラーを返します（無ければ `None`）。たどっていくと、いちばん元の原因まで行けます。
> - **`&(dyn std::error::Error + 'static)`**（Rust の型）: 「どんな種類のエラーでもよい」という受け取り方。`dyn` は、型を決めずに、トレイトで受け取る印です。
> - **`text.contains(&文字列)`**（Rust の文字列）: その文字列が、中に含まれているかを返します。

<!-- /first-use -->

直した後の、同じ場合のログです。

```text
[error] ヘルスチェックで DB に接続できません: DB への接続を借りられません: Error occurred while creating a new object: error connecting to server: 対象のコンピューターによって拒否されたため、接続できませんでした。 (os error 10061)
```

- 最後の `10061` は「相手のコンピューターが、そのポートで待ち受けていない」という Windows の番号です。PostgreSQL のサービスが止まっている、と分かります。
- 先にテスト（`with_causes_shows_the_reason_behind_the_message` など2つ）を書き、関数が無くてコンパイルできないことを確かめてから作りました。

#### タスク スケジューラに登録する（試していません）

```powershell
$action  = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -ExecutionPolicy Bypass -File D:\RustNote\tools\check-rustnote.ps1'
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
Register-ScheduledTask -TaskName 'RustNote 見張り' -Action $action -Trigger $trigger -User 'NT AUTHORITY\SYSTEM'
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)`**（PowerShell）: 「今から始めて、5分ごとにくり返す」という、いつ動かすかの決まりを作ります。

<!-- /first-use -->

#### DB の大きさを、月に一度残す

`D:\RustNote\tools\size-report.ps1` は、第20巻 UNIT 08 の SQL と同じ数を、`size.csv` に1行足します。中心の部分です。

```powershell
$line = & "$PgBin\psql.exe" -h localhost -p $Port -U rustnote -d rustnote -At -F ',' -c $sql
if ($LASTEXITCODE -ne 0) { throw "psql が失敗しました（終了コード $LASTEXITCODE）" }
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`psql -At -F ','`**（psql のオプション）: `-A` は列をそろえない、`-t` は見出しと件数の行を出さない、`-F ','` は列の区切りを `,` にする、という指定です。結果が、CSV の1行の形になります。
> - **`coalesce(値, 0)`**（SQL）: 値が NULL（何も無い）なら 0 を使います。画像が1枚も無いとき、`sum` は NULL になるためです。

<!-- /first-use -->

練習の本番役の DB（5433 番）で動かした結果の `size.csv` です。

```text
date,db_bytes,images,original_bytes,stored_bytes,table_bytes
2026-12-19,8821279,2,1867181,42454,139264
```

- 練習では、パスワードを環境変数で渡して動かしました。本番では、第18巻 UNIT 09 のバックアップと同じ `pgpass.conf` を使います。
- 表計算ソフトで開くと、月ごとの増え方を、グラフにできます。第20巻の見積もり（1 枚あたり約 42,600 バイト）と比べます。

### よくあるエラーと読み方

| 様子 | わけ | どうするか |
|---|---|---|
| `check.log` が `http=000` | RustNote が止まっている・名前を引けない | `Get-Service RustNote`・`logs\rustnote.log` |
| `check.log` が `http=503` | RustNote は動いているが DB につながらない | `Get-Service postgresql-19`・`[error]` の行 |
| `Write-EventLog` の「ソースが見つかりません」 | `New-EventLog` をしていない | UNIT 04 |

### RustNote ではここで使う

- 第19巻で作った `/health`（DB に `SELECT 1` を問い合わせる）を、ここで見張りに使います。

### 練習問題

1. 1回の NG で、すぐにイベント ログへ書かないのはなぜですか。
2. `http=000` と `http=503` は、それぞれ何が起きていると考えられますか。

### 解答と解説

1. たまたま1回だけ遅れたり、再起動の途中だったりすることがあるからです。3回（15分）続いたら、本当に困っていると判断します。
2. `000` は RustNote に返事をもらえなかった（止まっている・つながらない）、`503` は RustNote は動いているが DB につながらない、です。

### まとめ

- `check-rustnote.ps1` を5分ごとに動かし、`check.log` に残す。3回続けて NG ならイベント ログへ（ソースの登録が要る）。
- `size-report.ps1` を月に一度動かし、`size.csv` で増え方を見る。
- ログには原因まで書く（`with_causes`）。見張りを試して、足りない所に気付けた。

## UNIT 07: 更新と、戻す訓練

### この単元のゴール

- 新しい版に入れ替える手順と、元に戻す手順を説明できる
- バックアップを別のサーバーに戻し、RustNote まで動かして確かめる訓練ができる

### たとえ話でつかむ

避難訓練は、本当に火事が起きる前にします。バックアップ（避難の計画）も、**実際に戻して、お店が開けるところまで**試しておかないと、いざというときに使えるか分かりません。

### まず動かす最小コード

#### 新しい版に入れ替える（サービスとしては試していません）

1. 開発用のパソコンで、新しい版を作る（UNIT 02）。
2. 使う人に、止める時間を知らせる。
3. 第18巻 UNIT 09 のバックアップのスクリプトを、手で動かす（入れ替えの直前の写し）。
4. 管理者の PowerShell で `Stop-Service RustNote`。
5. 今の `rustnote.exe` と `assets\` を、`D:\RustNote-old\日付\` に写しておく（戻すため）。
6. 新しい `rustnote.exe` と `assets\` を写す（`robocopy`。UNIT 02）。
7. `Start-Service RustNote`。
8. `logs\rustnote.log` で、`マイグレーションを適用しました`（あれば）と `RustNote を起動しました` を確かめ、`/health` が 200 か、画面でログインとノートが見えるかを確かめる。

- **戻すとき:** `Stop-Service` → `D:\RustNote-old\日付\` から写し戻す → `Start-Service`。ただし、新しい版で**マイグレーションが入った**ときは、DB の形も新しくなっています。古い版は新しい形を知らないので、3. のバックアップから DB も戻します（下の訓練の手順）。
- そのため、新しい版を入れる前に、`migrations\` に新しいファイルがあるかを確かめておきます。

### もう一歩: 実務に近い形

#### 戻す訓練: 別のサーバーで、RustNote まで動かす

第18巻 UNIT 09 では、同じサーバーの別のデータベースに戻し、件数を確かめました。ここでは、もう一歩進めて、**別の PostgreSQL（訓練用のサーバー）に戻し、本番用の `rustnote.exe` をつないで、画面と画像まで**確かめました。練習では、同じパソコンに2つ目の PostgreSQL（5434 番）を作り、訓練用のサーバーの代わりにしました。

**手順1: 写しを取る（本番役の 5433 番）**

```powershell
pg_dump -h localhost -p 5433 -U rustnote -d rustnote -Fc -f D:\PostgreSQL\backup\rustnote-drill.dump
pg_dumpall -h localhost -p 5433 -U postgres --globals-only -f globals.sql
```

```text
pg_dump seconds: 1.2
Name   : rustnote-drill.dump
Length : 60990
```

- ノートも画像も入って、61 KB ほどでした（画像は縮めてあるため。第20巻）。

**手順2: 訓練用のサーバーを作る**

第18巻 UNIT 03・04 と同じ `initdb` で、`D:\PostgreSQL\drill` に作り、ポートを 5434 番にして起動しました。

**手順3: ロールを戻す → 落とし穴**

```powershell
psql -h localhost -p 5434 -U postgres -d postgres -f globals.sql
```

```text
SET
SET
SET
psql:D:/claude-tmp/drill/globals.sql:16: ERROR:  role "postgres" already exists
ALTER ROLE
CREATE ROLE
ALTER ROLE
```

- `postgres` は `initdb` で作られているので、`CREATE ROLE postgres` はエラーになりました。これは気にしなくてよいエラーです。
- **落とし穴:** 続く `ALTER ROLE postgres … PASSWORD '…'` は成功しました。つまり、**訓練用のサーバーの `postgres` のパスワードが、本番のパスワードに置き換わりました**。次の `psql` を、`initdb` のときに決めたパスワードで打つと、こうなりました。

```text
psql: エラー: "localhost"(::1)、ポート5434のサーバーへの接続に失敗しました: FATAL:  password authentication failed for user "postgres"
```

- 訓練のときは、これを覚えておき、本番の管理者のパスワードで続けます。訓練用のサーバーを、ほかの人と共有するなら、訓練の後に `postgres` のパスワードを変えます。
- `rustnote` のロールも、本番と同じパスワードで作られます。だから、本番と同じ `rustnote.env` のパスワードで、RustNote がつなげます。

**手順4: データベースを作り、写しを戻す**

```powershell
psql -h localhost -p 5434 -U postgres -d postgres -c "CREATE DATABASE rustnote OWNER rustnote;"
pg_restore -h localhost -p 5434 -U postgres -d rustnote --no-owner --role=rustnote D:\PostgreSQL\backup\rustnote-drill.dump
```

```text
CREATE DATABASE
pg_restore exit=0 seconds: 1.01
```

**手順5: 件数を比べる**

本番役と訓練用で、同じ SQL を打った結果です。

```text
--- 本番役（5433）
 users | notes | images | image_bytes |    migration
-------+-------+--------+-------------+------------------
     1 |     1 |      2 |       37866 | 0004_note_images
(1 行)
--- 訓練用（5434）
 users | notes | images | image_bytes |    migration
-------+-------+--------+-------------+------------------
     1 |     1 |      2 |       37866 | 0004_note_images
(1 行)
```

- `migration` は、`schema_migrations` の最後の版（`max(version)`）です。DB の形も同じだと分かります。

**手順6: 本番用の `rustnote.exe` をつないで、画面と画像まで確かめる**

UNIT 02 の置き場所の `rustnote.env` を、訓練用のサーバー（5434 番）につなぐように書いて起動しました。

```text
設定ファイル: Some("D:\\claude-tmp\\deploy\\RustNote\\rustnote.env")
使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）
RustNote を起動しました: https://127.0.0.1:3444
GET /login/windows -> 401 Unauthorized (13.3223ms)
GET /login/windows -> 401 Unauthorized (4.1557ms)
[login] Windows のアカウント MicrosoftAccount\(メールアドレス) でログインしました（user_id=1）
GET /login/windows -> 303 See Other (63.3696ms)
GET /notes -> 200 OK (33.8089ms)
GET /notes/1 -> 200 OK (22.3761ms)
```

- `マイグレーションを適用しました` の行がありません。戻した DB の形が、もう最新だったからです。
- 戻した DB の `user_id=1` の人として、ログインできました（Windows のアカウントの名前が、戻した `users` の表の物と一致した）。

PowerShell でログインし、ノートのページと、そこにある画像を、全部開いた結果です。

```text
GET /health -> 200 {"status":"ok"}
GET /login/windows -> 200（最後に開いたページ: /notes）
GET /notes/1 -> 200
GET /notes/1/images/1 -> 200 image/webp 23048 バイト
GET /notes/1/images/1/thumb -> 200 image/webp 2960 バイト
GET /notes/1/images/2 -> 200 image/webp 14818 バイト
GET /notes/1/images/2/thumb -> 200 image/webp 1628 バイト
```

- 2 枚の画像の大きさの合計（23,048 ＋ 14,818 ＝ 37,866）が、手順5の `image_bytes` と一致しました。画像も、ちゃんと戻っています。
- 訓練が終わったら、訓練用のサーバーを止めて（`pg_ctl stop`）、フォルダを消します。

### よくあるエラーと読み方

#### エラー1: 戻した DB に、アプリのロールでつなげない

第18巻 UNIT 07 で、本番の `pg_hba.conf` は、`rustnote` が `rustnote` と `rustnote_test` にしかつなげないように絞りました。同じサーバーの**別の名前の**データベース（`rustnote_restore` など）に戻しても、RustNote はつなげません（第18巻 UNIT 09 のエラー1）。RustNote まで動かす訓練は、この単元のように、**別のサーバーに、同じ名前（`rustnote`）で**戻して行います。

### RustNote ではここで使う

- 戻す訓練は、3か月に一度など、日を決めて行います（UNIT 08）。

### 練習問題

1. 新しい版にマイグレーションが入っていたとき、古い版に戻すには、何が要りますか。
2. 訓練用のサーバーで `globals.sql` を流した後、`postgres` のパスワードはどうなっていましたか。

### 解答と解説

1. 古い版の `rustnote.exe` と `assets\` に加えて、入れ替えの直前に取った DB のバックアップです。DB の形が新しくなっているので、DB も戻します。
2. 本番の `postgres` のパスワードに置き換わっていました。`globals.sql` の `ALTER ROLE postgres … PASSWORD` が成功したからです。

### まとめ

- 入れ替え: バックアップ → 止める → 古い版を取っておく → 写す → 起動 → ログと `/health` と画面で確かめる。
- 戻す訓練は、別のサーバーに同じ名前で戻し、本番用の `rustnote.exe` で画面と画像まで確かめる。`globals.sql` は `postgres` のパスワードも本番と同じにする。

## UNIT 08: 運用の決まりごと

### この単元のゴール

- 毎日・毎週・毎月・3か月ごとにすることを、一覧で説明できる
- 困ったときに、どこを見ればよいかを説明できる

### たとえ話でつかむ

お店には、開店・閉店のチェックリストと、「こんなときはここに電話」という連絡表が貼ってあります。新しい店番の人でも、それを見れば、同じように店を回せます。

### まず動かす最小コード

#### 証明書の期限を見る

HTTPS の証明書には、期限があります。期限が切れると、ブラウザが警告を出し、Windows のログインもできなくなります。`certutil` で期限を見られます。練習用の証明書で動かした、実際の結果です（一部）。

```powershell
certutil -p （証明書のパスワード） -dump D:\RustNote\cert\rustnote.pfx
```

```text
================ 証明書 0 ================
発行者: CN=localhost
 この日以降: 2026/12/19 8:17
 この日以前: 2027/12/19 8:27
サブジェクト: CN=localhost
CertUtil: -dump コマンドは正常に完了しました。
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`certutil -p パスワード -dump ファイル.pfx`**（Windows のコマンド）: `.pfx` の中の証明書の中身（発行者・期限など）を出します。「この日以前」が期限です。

<!-- /first-use -->

- 練習用の証明書は、1年後の 2027/12/19 が期限でした。本番の証明書の期限は、情報システムの担当に聞いて、1か月前に更新を頼む予定を入れておきます。
- コマンドにパスワードを書くと、画面とコマンドの履歴に残ります。人に見られない所で打つか、`-p` を付けずに打って、聞かれたときに入れます。

### もう一歩: 実務に近い形

#### 運用のチェックリスト

| いつ | すること | 見る所・道具 |
|---|---|---|
| 毎日（自動） | `/health` を5分ごとに確かめる | `check.log`・イベント ログ（UNIT 06） |
| 毎日（自動） | DB のバックアップ | `D:\PostgreSQL\backup\backup.log`（第18巻） |
| 毎週 | バックアップの「成功」の行と、エラーのログを見る | `backup.log`・`Select-String '\[error\]'`（UNIT 05） |
| 毎週 | Windows の更新と再起動の後、RustNote が起き上がったかを見る | `Get-Service RustNote`・`check.log` |
| 毎月 | DB の大きさを記録する | `size.csv`（UNIT 06） |
| 毎月 | ディスクの空きを見る | `Get-Volume`（UNIT 03） |
| 毎月 | 証明書の期限を見る | `certutil -dump`（この単元） |
| 3か月ごと | 戻す訓練 | UNIT 07 |
| 版を入れ替えるとき | 入れ替えの手順 | UNIT 07 |

#### 困ったときの見る所

| 様子 | まず見る所 | 関係する巻 |
|---|---|---|
| 画面が開かない（つながらない） | `Get-Service RustNote`・`logs\rustnote.log` の最後・ファイアウォール | この巻 |
| 「ユーザー名とパスワード」を聞かれる | ブラウザのイントラネットの設定 | 第21巻 UNIT 08 |
| 403 になる | `ALLOWED_GROUP` のグループ・`whoami /groups` | 第21巻 UNIT 06 |
| `/health` が 503 | `Get-Service postgresql-19`・PostgreSQL のログ | 第18巻 UNIT 08 |
| 画像を付けられない | 画面のエラーの文（大きすぎる・形が違う） | 第20巻 UNIT 05 |
| 証明書の警告が出る | 証明書の期限・名前 | この単元・第21巻 UNIT 07 |
| ディスクが足りない | `size.csv`・`D:\PostgreSQL\backup` の古いファイル | 第18巻 UNIT 09・第20巻 UNIT 08 |

#### 情報システムの担当に頼むことのまとめ

第21巻 UNIT 08 の一覧に、この巻の分を足すと、次のとおりです。

- 仮想サーバー（Windows Server・x64）。データ用のドライブは **NTFS**（UNIT 03）
- 会社のドメインに入れる・DNS の名前・SPN・グループ・証明書・ブラウザの設定（第21巻）
- ファイアウォールで 443 番を、会社のネットワークから開ける（UNIT 04）
- 自分の管理者の権限（サービスの登録・タスクの登録・`New-EventLog` のため）
- バックアップを、仮想サーバーの外に写す先（第18巻 UNIT 09）
- イベント ログの「RustNote」のエラーを、会社の見張りの仕組みで拾ってもらう（UNIT 06）

### よくあるエラーと読み方

#### エラー1: Windows の更新の再起動の後、RustNote だけが止まっている

`start= delayed-auto` と `depend= postgresql-19` があれば、PostgreSQL の後に起動します。それでも止まっていたら、`logs\rustnote.log` の最後の `Error:` を見ます。`failureflag` を付け忘れていると、1回の失敗で止まったままになります（UNIT 04）。この教材では起こしていません。

### RustNote ではここで使う

- この巻のチェックリストを、仮想サーバーの運用の手順書として、社内の共有の場所に置きます。

### 練習問題

1. 証明書の期限が切れると、RustNote のどの機能に影響がありますか。
2. 「戻す訓練」を3か月ごとに行うのはなぜですか。

### 解答と解説

1. HTTPS で開けなくなる（ブラウザが警告を出す）ので、ログインのクッキー（`Secure`）も、Windows のログインも使えなくなります。実質、RustNote 全体が使えなくなります。
2. バックアップが本当に戻せるか、手順が今の環境で通るか（版や設定が変わっていないか）を、困る前に確かめるためです。

### まとめ

- 毎日（自動）・毎週・毎月・3か月ごとのチェックリストで回す。
- 困ったときは、まず `logs\rustnote.log`・`check.log`・`Get-Service`。
- 証明書の期限は `certutil -dump` で見て、1か月前に更新を頼む。

## この巻のまとめ

この巻では、RustNote を社内の仮想サーバーに置き、Windows のサービスとして動かし続けるための手順を整えました。次のチェックリストで、できるようになったことを確かめてください。

**置いて動かす**

- ☐ `D:\RustNote` の置き方と、NETWORK SERVICE・`0.0.0.0:443`・PostgreSQL の後に起動、を説明できる（UNIT 01）
- ☐ x64 の `rustnote.exe` と CSS の束を作り、`robocopy` で写せる。終了コードの読み方が分かる（UNIT 02）
- ☐ 本番の `rustnote.env` を書き、`icacls` で許可を絞れる。NTFS でしか効かないことと、管理者の窓で打つ理由を説明できる（UNIT 03）
- ☐ `sc.exe create`・`failure`・`failureflag` で、サービスにして、止まったら起き直す手順を説明できる（UNIT 04）

**動かし続ける**

- ☐ `logs\rustnote.log` の作られ方と行の種類が分かり、`Select-String` でエラーを探せる（UNIT 05）
- ☐ `check-rustnote.ps1` と `size-report.ps1` で見張れる（UNIT 06）
- ☐ 入れ替えの手順と、別のサーバーで RustNote まで動かす戻す訓練ができる（UNIT 07）
- ☐ 運用のチェックリストと、困ったときの見る所を説明できる（UNIT 08）

次の第23巻では、第17巻〜第22巻の Windows 版で初めて出てきたコマンドやコードを、内容別の一覧にまとめます。

## 用語ミニ辞典

この巻で出てきた主な用語です。コマンドやコードの意味は、各単元の「ここで初めて出てくるコード」の箱と、第23巻の一覧にまとめています。

| 用語 | 読み・意味 | 出てくる単元 |
|---|---|---|
| サービス | だれもログインしていなくても、Windows と一緒に動くプログラム | UNIT 01・04 |
| SCM | サービス コントロール マネージャー。サービスの起動・停止を指示する Windows の仕組み | UNIT 04 |
| NETWORK SERVICE | Windows に初めからある、サービス用のアカウント。パスワードが無い | UNIT 01・03・04 |
| 0.0.0.0 | 「このサーバーの、どの入口からでも受け付ける」という意味のアドレス | UNIT 01 |
| NTFS・exFAT | ドライブの形。NTFS はファイルごとの許可を持てる。exFAT は持てない | UNIT 03 |
| 継承（inheritance） | 親のフォルダの許可を、中のファイルやフォルダが引き継ぐこと | UNIT 03 |
| ファイアウォール | 外からの接続を、通すか止めるかを決める仕組み | UNIT 04 |
| イベント ログ | Windows が、起きたことを記録する場所。「Application」はアプリ用 | UNIT 04・06 |
| パイプ | 片方の口に書いた物が、もう片方の口から読める管 | UNIT 05 |
| ログのローテーション | ログのファイルが大きくなったら、名前を変えて新しいファイルにすること | UNIT 05 |
| ヘルスチェック | 動いているかを、決まった URL（`/health`）で確かめること | UNIT 06 |
| CSV | 値を `,` で区切って並べた、表計算ソフトで開ける文字のファイル | UNIT 06 |
| 戻す訓練 | バックアップを実際に戻して、使えるかを確かめる練習 | UNIT 07 |
| 証明書の期限 | 証明書が使える最後の日。過ぎるとブラウザが警告を出す | UNIT 08 |
