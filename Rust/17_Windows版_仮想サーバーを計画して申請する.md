<div style="page-break-after: always; text-align: center; margin: 0; padding: 0;">
<img src="assets/cover.jpg" alt="表紙" style="width: 100%; max-height: 175mm; object-fit: cover; border-radius: 10px;">
<div style="margin-top: 14px; font-size: 11px; letter-spacing: 0.18em; color: #c2410c; font-weight: 700;">VOLUME 17 / RUST BACKEND MASTERY — WINDOWS SERVER EDITION</div>
<div style="font-size: 26px; font-weight: 800; color: #0f172a; margin-top: 6px; line-height: 1.35;">Windows 版① 仮想サーバーを計画して申請する</div>
<div style="font-size: 13px; color: #475569; margin-top: 8px;">Fly.io 版との違いをつかみ、大きさを測って見積もり、申請し、フォルダを決め、ファイルを運び、届いたサーバーを確かめる</div>
</div>

# 第17巻: Windows 版① 仮想サーバーを計画して申請する

## この巻で身に付けること

第12巻までは、RustNote を Fly.io（インターネットの向こうにあるサーバーを借りるサービス）で公開し、データを Turso（インターネットの向こうにある DB のサービス）に置く形で作ってきました。

この巻から第23巻までは、**会社の中に置く形（Windows 版）** を扱います。会社の情報システムの担当に「仮想サーバー」を1台申請し、その中に、RustNote と、DB（PostgreSQL）と、画像（DB の中にしまう）を、全部入れます。ログインは、パスワードではなく、**Windows にログインしている人のアカウント**をそのまま使います。

この巻は、その最初の一歩です。コードは書きません。その代わり、次のことを、実際に測ったり動かしたりしながら決めます。

- Fly.io 版と比べて、何が変わり、何が同じか
- 仮想サーバーに、どれだけの大きさ（CPU・メモリ・ドライブ）が要るか
- 情報システムの担当に、何を、なぜ頼むか
- 仮想サーバーの中の、フォルダの置き方
- インターネットにつながらない仮想サーバーへ、ファイルを運ぶ方法
- 届いた仮想サーバーが、頼んだとおりかを確かめる方法

### 到達目標

この巻を終えると、次のことができるようになります。

- Fly.io 版と Windows 版の違いを、表で説明できる（同じところ・変わるところ）
- RustNote と PostgreSQL が使うメモリとディスクを測り、仮想サーバーの大きさを見積もれる
- 仮想サーバーの申請書に書くことを、理由と一緒に説明できる
- 管理者の権限が要る作業を挙げ、誰が行うかを決められる
- `D:\PostgreSQL` と `D:\RustNote` のフォルダの置き方を説明できる
- zip と SHA-256 の指紋で、ファイルを壊さずに運べたかを確かめられる
- 届いた仮想サーバーの、OS・ドライブ・ドメイン・時刻・ネットワークを、コマンドで確かめられる

### 学習地図

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-17-001" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="6" y="30" width="708" height="110" rx="12" fill="#eff6ff"/>
<rect x="6" y="160" width="708" height="110" rx="12" fill="#ecfdf5"/>
<text x="360" y="20" font-size="13" fill="#475569" text-anchor="middle">上の段から順に進みます（各段の中は左から右へ）</text>
<text x="60" y="80" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">決めて</text>
<text x="60" y="100" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">頼む</text>
<text x="60" y="210" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">受け取って</text>
<text x="60" y="230" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">確かめる</text>
<rect x="125" y="45" width="170" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="210" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 01</text>
<text x="210" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">Fly.io 版との違い</text>
<text x="210" y="110" font-size="11" fill="#475569" text-anchor="middle">同じところ・変わるところ</text>
<rect x="325" y="45" width="170" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="410" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 02</text>
<text x="410" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">大きさを見積もる</text>
<text x="410" y="110" font-size="11" fill="#475569" text-anchor="middle">メモリとディスクを測る</text>
<rect x="525" y="45" width="170" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="610" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 03</text>
<text x="610" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">申請書を書く</text>
<text x="610" y="110" font-size="11" fill="#475569" text-anchor="middle">頼むことと、担当の人</text>
<line x1="295" y1="85" x2="321" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-001)"/>
<line x1="495" y1="85" x2="521" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-001)"/>
<rect x="125" y="175" width="170" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="210" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 04</text>
<text x="210" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">フォルダの設計</text>
<text x="210" y="240" font-size="11" fill="#475569" text-anchor="middle">D:\PostgreSQL・D:\RustNote</text>
<rect x="325" y="175" width="170" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="410" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 05</text>
<text x="410" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">ファイルを運ぶ</text>
<text x="410" y="240" font-size="11" fill="#475569" text-anchor="middle">zip と指紋</text>
<rect x="525" y="175" width="170" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="610" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 06</text>
<text x="610" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">届いたら確かめる</text>
<text x="610" y="240" font-size="11" fill="#475569" text-anchor="middle">OS・ドライブ・時刻</text>
<line x1="295" y1="215" x2="321" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-001)"/>
<line x1="495" y1="215" x2="521" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-001)"/>
<path d="M610,125 L610,145 L210,145 L210,171" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-001)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図17-1: この巻の学習地図</div>
</div>

| 単元 | テーマ | ひとことで言うと |
|---|---|---|
| UNIT 01 | Fly.io 版との違い | アプリの中身はほぼ同じ。置き場所・DB・ログイン・画像が変わる |
| UNIT 02 | 大きさを見積もる | 測ると、アプリと DB はメモリ 0.2 GB ほど。ディスクはバックアップが大きい |
| UNIT 03 | 申請書を書く | OS・大きさ・NTFS・ドメイン・名前・443 番・管理者の権限 |
| UNIT 04 | フォルダの設計 | C: には置かない。`D:\PostgreSQL` と `D:\RustNote` |
| UNIT 05 | ファイルを運ぶ | zip にまとめ、SHA-256 の指紋で、壊れていないかを確かめる |
| UNIT 06 | 届いたら確かめる | 頼んだとおりかを、コマンドで1つずつ確かめる |

### Windows 版の巻の並び

| 巻 | 内容 |
|---|---|
| 第17巻（この巻） | 仮想サーバーの計画・申請・受け取り |
| 第18巻 | PostgreSQL を入れて使う（入れる・守る・残す・新しくする） |
| 第19巻 | RustNote を Turso から PostgreSQL へつなぎ替える |
| 第20巻 | 画像を圧縮して、DB にしまう |
| 第21巻 | Windows のアカウントでログインする（HTTPS も） |
| 第22巻 | 仮想サーバーで動かし続ける（サービス・見張り・更新） |
| 第23巻 | 第17巻〜第22巻で初めて出てきた物の一覧 |

### 前提知識（先に読んでおく巻）

- **第0巻〜第11巻:** Rust・Web・Topcoat・RustNote の作り方。Windows 版でも、そのまま使います。
- **第12巻（Fly.io 公開）:** 読んでいなくても進められますが、比べると違いがよく分かります。

> **注意:** この教材の開発用のパソコンは、会社の仮想サーバーではありません（Windows 11 Home・ARM64・ドメインに入っていない）。そのため、この巻の「届いたら確かめる」の結果は、**開発用のパソコンで動かした実際の結果**です。仮想サーバーでは何が出るはずかは、そのつど、表で並べて書きます。申請そのもの・リモートデスクトップでつなぐこと・ドメインの確かめは、**試していません**。

### 使うツールと版

| 項目 | 版・内容 |
|---|---|
| 申請する OS | Windows Server 2025（2026 年 12 月の時点で、長く使える版（LTSC）のいちばん新しい物。試していません） |
| PowerShell | 5.1（Windows に初めから入っている物。試したパソコンでは 5.1.26100.10248） |
| PostgreSQL | 19.0（第18巻） |
| Rust・Topcoat | 1.100.1・0.12.1 |
| 試したパソコン | Windows 11 Home（ARM64。`10.0.26300.10251`） |

## UNIT 01: Fly.io 版との違い

### この単元のゴール

- Fly.io 版と Windows 版で、同じところと変わるところを説明できる
- Windows 版の全体の形（だれが・どこで・何を動かすか）を、図で説明できる

### たとえ話でつかむ

Fly.io 版は、**ショッピングモールの中のお店**です。建物・電気・警備・倉庫（DB）は、モールが用意してくれて、お店は商品を並べるだけでした。

Windows 版は、**会社の敷地の中に、自分たちの小さなお店を建てる**ことです。建物（仮想サーバー）は会社が貸してくれますが、倉庫（PostgreSQL）を建てるのも、鍵の管理も、見回りも、自分たちで行います。その代わり、お客さん（社員）は、社員証（Windows のアカウント）を見せるだけで入れます。

### 図で理解する

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 330" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-17-0101" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<text x="10" y="22" font-size="14" font-weight="700" fill="#0f172a">Fly.io 版（第12巻まで）</text>
<rect x="10" y="34" width="150" height="70" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="85" y="64" font-size="13" font-weight="700" fill="#1e40af" text-anchor="middle">だれかのブラウザ</text>
<text x="85" y="84" font-size="11" fill="#475569" text-anchor="middle">メールとパスワード</text>
<rect x="250" y="34" width="200" height="70" rx="10" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="350" y="64" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">Fly.io のサーバー</text>
<text x="350" y="84" font-size="11" fill="#475569" text-anchor="middle">rustnote（Linux・Docker）</text>
<rect x="540" y="34" width="170" height="70" rx="10" fill="#f5f3ff" stroke="#8b5cf6" stroke-width="2"/>
<text x="625" y="64" font-size="13" font-weight="700" fill="#6d28d9" text-anchor="middle">Turso</text>
<text x="625" y="84" font-size="11" fill="#475569" text-anchor="middle">DB（インターネットの先）</text>
<line x1="160" y1="69" x2="246" y2="69" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-0101)"/>
<text x="203" y="60" font-size="11" fill="#475569" text-anchor="middle">インターネット</text>
<line x1="450" y1="69" x2="536" y2="69" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-0101)"/>
<text x="10" y="148" font-size="14" font-weight="700" fill="#0f172a">Windows 版（第17巻から）</text>
<rect x="10" y="160" width="150" height="80" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="85" y="192" font-size="13" font-weight="700" fill="#1e40af" text-anchor="middle">社員のパソコン</text>
<text x="85" y="212" font-size="11" fill="#475569" text-anchor="middle">Windows のログインのまま</text>
<rect x="250" y="155" width="460" height="100" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="480" y="176" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">社内の仮想サーバー（Windows Server・x64）</text>
<rect x="270" y="188" width="200" height="54" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.5"/>
<text x="370" y="210" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">RustNote（サービス）</text>
<text x="370" y="228" font-size="11" fill="#475569" text-anchor="middle">rustnote.exe・443 番</text>
<rect x="500" y="188" width="190" height="54" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="1.5"/>
<text x="595" y="210" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">PostgreSQL（サービス）</text>
<text x="595" y="228" font-size="11" fill="#475569" text-anchor="middle">ノート・画像も中に</text>
<line x1="470" y1="215" x2="496" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-0101)"/>
<line x1="160" y1="200" x2="266" y2="210" stroke="#475569" stroke-width="2" marker-end="url(#ar-17-0101)"/>
<text x="200" y="186" font-size="11" fill="#475569" text-anchor="middle">社内のネットワーク</text>
<rect x="250" y="275" width="250" height="46" rx="10" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>
<text x="375" y="296" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">ドメインコントローラー（会社）</text>
<text x="375" y="313" font-size="11" fill="#475569" text-anchor="middle">だれのアカウントかを確かめる</text>
<line x1="370" y1="242" x2="370" y2="271" stroke="#475569" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ar-17-0101)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図17-2: Fly.io 版と Windows 版の形。Windows 版では、全部が会社の中にある</div>
</div>

<!-- first-use -->

> **▶ ここで初めて出てくる言葉**
>
> - **仮想サーバー**: 大きなコンピューターの中に、ソフトウェアで作った「1台のコンピューターのような物」。会社の情報システムの担当が、申請に応じて作って貸してくれます。中身は、ふつうの Windows のコンピューターと同じように使えます。
> - **Windows Server**: サーバー用の Windows。ふつうの Windows（Windows 11 など）と、使い方はほとんど同じです。
> - **ドメインコントローラー**: 会社の Windows のアカウントとグループをまとめて管理しているコンピューター。社員が Windows にログインするとき、このコンピューターが「本人か」を確かめます。
> - **ドメイン**: ドメインコントローラーが管理している、会社のコンピューターとアカウントのまとまり。「ドメインに入っている」コンピューターは、会社のアカウントでログインできます。

<!-- /first-use -->

### もう一歩: 実務に近い形

#### 同じところ・変わるところ

| 項目 | Fly.io 版（第12巻まで） | Windows 版（第17巻から） | 巻 |
|---|---|---|---|
| Rust・Topcoat・画面・ノートの CRUD | 第2巻〜第11巻 | **同じ** | — |
| 動かす場所 | Fly.io のサーバー（Linux・Docker） | 社内の仮想サーバー（Windows Server） | この巻 |
| DB | Turso（libSQL。インターネットの先） | PostgreSQL（同じ仮想サーバーの中） | 第18巻・第19巻 |
| 画像 | （扱わない） | 縮めて、DB の中にしまう | 第20巻 |
| ログイン | メールとパスワード（Argon2） | Windows のアカウント（パスワードを打たない） | 第21巻 |
| HTTPS の証明書 | Fly.io が自動で用意 | 会社の証明書を自分で置く | 第21巻 |
| 秘密の設定 | `fly secrets set` | `rustnote.env`（許可を絞ったフォルダ） | 第22巻 |
| 公開・入れ替え | `fly deploy` | `robocopy` で写し、サービスを起動し直す | 第22巻 |
| 止まったら起き直す | Fly.io が行う | Windows のサービスの設定で行う | 第22巻 |
| ログ | `fly logs` | `D:\RustNote\logs\rustnote.log` | 第22巻 |
| バックアップ | Turso の機能 | `pg_dump` を毎晩、自分で | 第18巻 |
| 使う人 | インターネットのだれでも | 社内の決められたグループの人だけ | 第21巻 |

- アプリの中身（第2巻〜第11巻）は、ほとんどそのまま使えます。変わるのは、**外側（置き場所・DB・ログイン）** です。
- Fly.io 版では、サービスの会社が代わりにやってくれていたこと（起動し直す・証明書・バックアップ・見張り）を、Windows 版では、自分たちで行います。その分、この巻から第22巻までの手順は多くなります。

#### 開発用のパソコンと仮想サーバーの役目

| | 開発用のパソコン | 仮想サーバー |
|---|---|---|
| すること | コードを書く・テストする・本番用の `rustnote.exe` を作る | `rustnote.exe` と PostgreSQL を動かし続ける |
| 入れる物 | Rust・Visual Studio Build Tools・Topcoat・PostgreSQL（練習用） | PostgreSQL・`rustnote.exe`（Rust は入れない） |
| インターネット | つながる | つながらないことが多い（UNIT 05） |

- 仮想サーバーには、Rust もコンパイラーも入れません。開発用のパソコンで作った `rustnote.exe`（1つのファイル）と CSS の束を運ぶだけです（第22巻 UNIT 02）。入れる物が少ないほど、守る物も少なくなります。

### よくあるエラーと読み方

この単元では、コマンドを動かしません。よくある**考え違い**を挙げます。

| 考え違い | 本当は |
|---|---|
| 「仮想サーバーに Rust を入れて、そこで作ればいい」 | 作るのは開発用のパソコン。仮想サーバーには、できた物だけを置く |
| 「社内だから HTTPS は要らない」 | Windows のログインのクッキーは `Secure`（HTTPS のときだけ送る）にしてある。社内でも HTTPS にする（第21巻） |
| 「画像は共有フォルダに置けばいい」 | この教材では、置き場所を増やさず、DB の中にしまう。バックアップが1つで済む（第20巻） |

### RustNote ではここで使う

- この表が、第18巻〜第22巻の「何を、どの巻で行うか」の地図になります。迷ったら、ここに戻ります。

### 練習問題

1. Fly.io 版から Windows 版にしても、変わらないのはどこですか。
2. 仮想サーバーに Rust を入れないのは、なぜですか。

### 解答と解説

1. Rust と Topcoat で書いたアプリの中身（画面・ノートの CRUD など。第2巻〜第11巻）です。変わるのは、置き場所・DB・画像・ログイン・証明書・公開の手順です。
2. 仮想サーバーでは、できた `rustnote.exe` を動かすだけでよいからです。入れる物が少ないほど、更新や守る手間が減ります。

### まとめ

- Windows 版は、仮想サーバーの中に、RustNote と PostgreSQL（画像も中）を置き、Windows のアカウントでログインする形。
- アプリの中身は同じ。サービスの会社がしてくれていたことを、自分たちで行う。

## UNIT 02: 大きさを見積もる

### この単元のゴール

- RustNote と PostgreSQL が使うメモリとディスクを、実際に測れる
- 測った数から、仮想サーバーのメモリとドライブの大きさを見積もれる

### たとえ話でつかむ

引っ越しのトラックを頼むとき、「家具はいくつか」「段ボールは何箱か」を数えてから、大きさを決めます。目分量で頼むと、小さすぎて積めなかったり、大きすぎてお金がかかったりします。**先に測ってから頼みます。**

### まず動かす最小コード

開発用のパソコンで、x64 の `rustnote.exe`（第22巻 UNIT 02 と同じ作り方）と、練習用の PostgreSQL を動かし、ログインした後、ノートの一覧・ノート・画像を、合わせて 250 回開きました。その直後に、使っているメモリと、フォルダの大きさを測りました。測った部分のコマンドです。

```powershell
$app = Get-Process rustnote
"rustnote.exe  working set MB: {0:N1}  private MB: {1:N1}" -f ($app.WorkingSet64/1MB), ($app.PrivateMemorySize64/1MB)
$pg = @(Get-Process postgres | Where-Object { $_.Path -like 'D:\PostgreSQL\19\*' })
"postgres.exe  count: {0}  working set MB (sum): {1:N1}  private MB (sum): {2:N1}" -f $pg.Count, (($pg | Measure-Object WorkingSet64 -Sum).Sum/1MB), (($pg | Measure-Object PrivateMemorySize64 -Sum).Sum/1MB)
foreach ($d in 'D:\PostgreSQL\19', 'D:\PostgreSQL\data') {
  $m = Get-ChildItem -Recurse -File $d -ErrorAction SilentlyContinue | Measure-Object Length -Sum
  "{0,-22} files: {1,6}  MB: {2,8:N1}" -f $d, $m.Count, ($m.Sum/1MB)
}
```

実際の結果です。

```text
login: 200
requests: 250  seconds: 0.8  status: 200=250
rustnote.exe  working set MB: 30.6  private MB: 20.8
postgres.exe  count: 10  working set MB (sum): 268.8  private MB (sum): 133.0
D:\PostgreSQL\19       files:   4491  MB:    195.2
D:\PostgreSQL\data     files:   1638  MB:     75.5
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`(Get-Process 名前).WorkingSet64`・`.PrivateMemorySize64`**（PowerShell）: そのプログラムが使っているメモリ（バイト）。ワーキング セットは「今、実際のメモリに載っている分」、プライベートは「そのプログラムだけが使っている分」です。`Get-Process` そのものは第0巻で出てきました。
> - **`/1MB`**（PowerShell）: `1MB` は 1,048,576 を表します。バイトを MB に直すために割ります。
> - **`Measure-Object 項目 -Sum`**（PowerShell）: 流れてきた物の、決めた項目（ここでは大きさ）を合計します。`.Sum` で合計、`.Count` で数を取り出します。
> - **`"{0:N1}" -f 値`**（PowerShell）: 値を、3けたごとの `,` と、小数 1 けたで表します。`{0,-22}` は「22 文字の幅で、左に寄せる」です。

<!-- /first-use -->

- `rustnote.exe` は 30.6 MB（そのうち、自分だけの分が 20.8 MB）でした。
- PostgreSQL は、**10 個の `postgres.exe`** が動いていました（つなぎ1本ごと・裏の仕事ごとに分かれる作りのため）。ワーキング セットの合計は 268.8 MB ですが、これは、みんなで使う部分（共有メモリ）を、何回も数えた数です。自分だけの分の合計は 133.0 MB でした。
- 250 回の表示は、0.8 秒で終わり、全部 200（成功）でした。
- 測ったのは、x64 の `rustnote.exe` を ARM64 のパソコンで動かしたときの数です。本物の x64 の仮想サーバーでは、少し違う数になります。おおよその大きさとして使います。

### もう一歩: 実務に近い形

#### メモリの見積もり

| 使う物 | 大きさ | 根拠 |
|---|---|---|
| RustNote（ふだん） | 約 30 MB | 上で測った |
| PostgreSQL（ふだん） | 約 130〜270 MB | 上で測った |
| 画像を縮めている間 | 1 枚につき最大 256 MiB | 第20巻 UNIT 04 で決めた、読み取りの上限 |
| Windows Server そのもの | マイクロソフトの「ハードウェアの要件」のページで確かめる | 最低限の値で、おすすめの値ではない、とそのページにも書かれている |

- ふだんは、アプリと DB を合わせても 0.3 GB ほどです。
- ただし、大きな写真を、4 人が同時に送ると、縮めている間だけ、最大で約 1 GB（256 MiB × 4）増えます（上限から計算した数で、測ってはいません）。
- この教材の目安は、**メモリ 8 GB** です。Windows Server そのもの・Windows の更新・リモートデスクトップ・ウイルス対策のソフトの分に、余裕を持たせた数です。会社に標準の大きさがあれば、それと比べて相談します。

#### ディスクの見積もり

第20巻 UNIT 08 の例（50 人が、1 人 1 日 2 枚、1 年に 240 日、画像を付ける。1 枚あたり約 42,600 バイト）と、第18巻 UNIT 09 のバックアップ（毎晩の写しを 14 日分残す）を使って、データ用のドライブ（D:）を見積もります。

| 項目 | 1 年後 | 5 年後 | 根拠 |
|---|---|---|---|
| PostgreSQL のプログラム | 0.2 GB | 0.4 GB | 上で測った 195.2 MB。メジャー版の更新のときは、新旧の2つが並ぶ |
| DB（画像を含む） | 約 1.1 GB | 約 5.2 GB | 1 年に約 1.0 GB（第20巻）＋ 測った 75.5 MB |
| バックアップ（14 日分） | 約 15 GB | 約 73 GB | DB の大きさ × 14（WebP は、`pg_dump` でほとんど小さくならない） |
| メジャー版の更新の作業の場所 | 約 1.1 GB | 約 5.2 GB | 更新のとき、DB の写しをもう1つ作る（第18巻 UNIT 10） |
| RustNote（古い版も） | 0.1 GB 未満 | 0.1 GB 未満 | `rustnote.exe` は約 10 MB |
| 合計 | 約 17 GB | 約 84 GB | |

- いちばん大きいのは、**バックアップ**です。DB が大きくなるほど、14 日分の写しが効いてきます。
- この教材の目安は、**D: を 150 GB**（5 年後の見積もりの、約 2 倍）です。足りなくなりそうなら、ドライブを大きくしてもらうか、仮想サーバーの中に残すバックアップの日数を減らし、外（共有フォルダなど）へ写す分を増やします（第18巻 UNIT 09）。
- 見積もりは、使う人数と画像の数で、大きく変わります。自分の会社の数で、計算し直します。

### よくあるエラーと読み方

#### エラー1: `Get-Process` の `Path` が空になる

PostgreSQL を、別のアカウントのサービスとして動かしていると、ふつうの権限の窓からは、その `postgres.exe` の `Path`（どこにあるファイルか）が読めず、空になります。上のコマンドは `Path` で、練習用の PostgreSQL（`D:\PostgreSQL\19`）だけを選んでいるので、ほかの PostgreSQL は数えません。仮想サーバーでサービスの分を測るときは、管理者として実行した窓で動かします（試していません）。

### RustNote ではここで使う

- ここで決めた数（メモリ 8 GB・D: 150 GB）を、UNIT 03 の申請書に書きます。
- 動かし始めたら、第22巻 UNIT 06 の `size-report.ps1` で、DB の大きさを月に一度記録し、見積もりと比べます。

### 練習問題

1. `postgres.exe` のワーキング セットの合計（268.8 MB）が、実際に使っているメモリより多めなのはなぜですか。
2. ディスクの見積もりで、いちばん大きいのは何ですか。減らすには、どうしますか。

### 解答と解説

1. 10 個の `postgres.exe` が、みんなで使うメモリ（共有メモリ）を、それぞれのワーキング セットに数えているからです。合計すると、同じ部分を何回も足すことになります。
2. バックアップ（DB の大きさ × 14 日分）です。仮想サーバーの中に残す日数を減らし、外へ写す分を増やします。

### まとめ

- 測ると、RustNote は約 30 MB、PostgreSQL は約 130〜270 MB。画像を縮める間は、1 枚につき最大 256 MiB 増える。
- ディスクは、バックアップが大部分。この教材の目安は、メモリ 8 GB・D: 150 GB。

## UNIT 03: 申請書を書く

### この単元のゴール

- 仮想サーバーの申請書に書くことを、理由と一緒に説明できる
- 管理者の権限が要る作業を挙げ、だれが行うかを決められる

### たとえ話でつかむ

お店を建てるとき、大家さん（情報システムの担当）に「広さ」「電気の容量」「入口の場所」「看板の名前」「合鍵を持つ人」を伝えます。後から「やっぱり入口をもう1つ」と頼むと、時間がかかります。**最初に、まとめて伝えます。**

### まず動かす最小コード

申請書（会社の決まった様式があれば、それに）に書くことです。値は、この教材の例です。

| 項目 | 書く値（例） | 理由・使う巻 |
|---|---|---|
| 用途 | 社内のノートのアプリ（RustNote）と、その DB | — |
| OS | Windows Server 2025 Standard（日本語・デスクトップ エクスペリエンス） | 画面のある版。リモートデスクトップで画面を見ながら作業できる |
| CPU | x64・2〜4 個 | 画像を縮める間（1 枚 0.4〜0.6 秒。第20巻）は CPU を使う |
| メモリ | 8 GB | UNIT 02 |
| C: ドライブ | 会社の標準 | Windows だけを置く |
| D: ドライブ | 150 GB・**NTFS** | UNIT 02。許可（`icacls`）は NTFS でしか効かない（UNIT 06・第22巻 UNIT 03） |
| ドメイン | 会社のドメインに入れる（例: `CORP`） | Windows のアカウントでログインするため（第21巻） |
| コンピューターの名前 | 例: `RUSTNOTE01` | 会社の名付けの決まりに合わせる |
| 使う名前（DNS） | 例: `rustnote.corp.example.co.jp` | 社員がブラウザで打つ名前。証明書と SPN もこの名前（第21巻 UNIT 07・08） |
| IP アドレス | 固定 | 名前（DNS）が、いつも同じサーバーを指すように |
| 社内からの入口 | 443 番（HTTPS）を、社内のネットワークから | RustNote を開くため（第22巻 UNIT 01・04） |
| 管理の入口 | 3389 番（リモートデスクトップ）を、管理する人のパソコンから | 作業のため |
| インターネット | 原則つながなくてよい | 必要な物は運ぶ（UNIT 05） |
| 管理者の権限 | 自分に付けてもらうか、作業を頼む（下の表） | サービスの登録など |
| 時刻 | 日本の時刻（UTC+09:00）・ドメインコントローラーに合わせる | ログの時刻・Windows のログインの確かめ（第21巻） |

<!-- first-use -->

> **▶ ここで初めて出てくる言葉**
>
> - **デスクトップ エクスペリエンス**: Windows Server の、画面（デスクトップ）のある入れ方。もう1つの「Server Core」は画面が無く、コマンドだけで操作します。初めてなら、画面のある版が分かりやすいです。
> - **x64**: パソコンの頭脳（CPU）の種類の1つ。会社のサーバーのほとんどがこれです。開発用のパソコンが ARM64（別の種類）でも、x64 用の `rustnote.exe` を作れます（第22巻 UNIT 02）。
> - **DNS**: 名前（`rustnote.corp.example.co.jp`）を、コンピューターの番号（IP アドレス）に直す仕組み。会社の DNS に、名前を登録してもらいます。
> - **固定の IP アドレス**: 変わらないコンピューターの番号。変わると、名前が別の番号を指してしまうので、サーバーは固定にします。
> - **リモートデスクトップ**: 自分のパソコンから、ネットワークの先のコンピューターの画面を見て、操作する仕組み。3389 番を使います。

<!-- /first-use -->

### もう一歩: 実務に近い形

#### 管理者の権限が要る作業と、だれが行うか

この教材の手順のうち、**管理者の権限が要る作業**を集めました。自分に管理者の権限を付けてもらえないときは、この表を見せて、担当の人に頼みます。**この表の作業を、だれが行うかを、申請のときに決めておきます**（第18巻・第22巻で「担当の人」と書いているのは、ここで決めた人です）。

| 作業 | 巻 | 仮想サーバーの管理者 | 会社のドメインの管理者 |
|---|---|---|---|
| Visual C++ 再頒布可能パッケージを入れる | 第18巻 UNIT 02 | ○ | |
| PostgreSQL をサービスに登録する（`pg_ctl register`） | 第18巻 UNIT 04 | ○ | |
| フォルダの許可を絞る（`icacls`） | 第18巻 UNIT 04・第22巻 UNIT 03 | ○ | |
| バックアップのタスクを登録する | 第18巻 UNIT 09 | ○ | |
| RustNote をサービスに登録する（`sc.exe create`） | 第22巻 UNIT 04 | ○ | |
| ファイアウォールで 443 番を開ける | 第22巻 UNIT 04 | ○（会社がまとめて決めることも） | |
| イベント ログの名前（ソース）を登録する | 第22巻 UNIT 04 | ○ | |
| 見張りのタスクを登録する | 第22巻 UNIT 06 | ○ | |
| 仮想サーバーを、会社のドメインに入れる | 第21巻 UNIT 08 | | ○ |
| 使う名前（DNS）を登録する | この巻 | | ○ |
| SPN を登録する | 第21巻 UNIT 08 | | ○ |
| 使ってよい人のグループを作る | 第21巻 UNIT 06 | | ○ |
| その名前の証明書（`.pfx`）を発行する | 第21巻 UNIT 07 | | ○ |
| ブラウザの設定を配る | 第21巻 UNIT 08 | | ○ |

- 「仮想サーバーの管理者」の作業は、仮想サーバーの中だけで済みます。自分に権限を付けてもらえることが多い作業です。
- 「会社のドメインの管理者」の作業は、会社全体に関わるので、ふつうは情報システムの担当が行います。
- 証明書は、RustNote が `.pfx` のファイルから読むので（第21巻 UNIT 07）、Windows に入れる作業は要りません。`D:\RustNote\cert\` に置き、許可を絞ります（第22巻 UNIT 03）。

#### 申請のときに、合わせて聞いておくこと

- Windows の更新は、いつ・だれが行い、いつ再起動するか（第22巻 UNIT 08 の毎週の確かめに関わる）
- バックアップを、仮想サーバーの外へ写す場所はあるか（第18巻 UNIT 09）
- 会社の見張りの仕組みは、イベント ログを拾えるか（第22巻 UNIT 06）
- 仮想サーバーそのもののバックアップ（スナップショット）はあるか。あるなら、どれくらいの間隔で、何日分か
- インターネットにつながらないなら、ファイルを運ぶ方法（共有フォルダ・リモートデスクトップのコピー）は使えるか（UNIT 05）

### よくあるエラーと読み方

#### エラー1: 届いた D: ドライブが NTFS ではない

練習のパソコンの D: は exFAT で、`icacls` が効きませんでした（第22巻 UNIT 03）。仮想サーバーで同じことが起きると、`rustnote.env`（パスワード入り）をだれでも読めてしまいます。申請書に **NTFS** と書き、届いたら UNIT 06 で確かめます。

#### エラー2: 名前が決まらないまま、証明書を頼んでしまう

証明書は、使う名前（`rustnote.corp.example.co.jp`）に対して作られます。名前が後で変わると、証明書を作り直すことになります。**名前 → DNS → 証明書・SPN** の順に決めます。

### RustNote ではここで使う

- 申請書に書いた名前（DNS）・グループ・443 番は、第21巻と第22巻の設定（`rustnote.env`・SPN・証明書・ファイアウォール）で、そのまま使います。

### 練習問題

1. D: ドライブを NTFS にしてもらうのは、なぜですか。
2. SPN の登録と、使ってよい人のグループを作るのは、だれに頼みますか。

### 解答と解説

1. ファイルごとの許可（`icacls`）は NTFS でしか効かないからです。exFAT では、`rustnote.env` や DB のデータを、だれでも読めてしまいます。
2. 会社のドメインの管理者（ふつうは情報システムの担当）です。会社全体のアカウントに関わる作業だからです。

### まとめ

- 申請書には、OS・CPU・メモリ・D:（NTFS）・ドメイン・名前・固定の IP・443 番・管理者の権限・時刻を書く。
- 管理者の権限が要る作業の表を見せて、だれが行うかを、申請のときに決める。
- 名前 → DNS → 証明書・SPN の順に決める。

## UNIT 04: フォルダの設計

### この単元のゴール

- 仮想サーバーの中の、PostgreSQL と RustNote のフォルダの置き方を説明できる
- フォルダごとに、だれが読めて、だれが書けるかを説明できる

### たとえ話でつかむ

倉庫の中を、「商品の棚」「事務所」「金庫」「古い在庫の置き場」に分けておくと、どこに何があるか迷いません。金庫だけ鍵を掛ければよく、棚を入れ替えるときも、事務所の書類を動かさずに済みます。

### 図で理解する

この教材では、次のように置きます。第18巻〜第22巻は、全部この置き方で書いています。

```text
C:\                         Windows だけ（会社の標準のまま。ここには置かない）
D:\
├─ Install\                 運んできた zip と、指紋のメモ（UNIT 05）
├─ PostgreSQL\
│   ├─ 19\                  PostgreSQL のプログラム（第18巻 UNIT 02）。版の番号の名前
│   ├─ data\                データの置き場所。中に log\（第18巻 UNIT 03・08）
│   └─ backup\              毎晩の写しと、その記録（第18巻 UNIT 09）
├─ RustNote\
│   ├─ rustnote.exe         アプリ（第22巻 UNIT 02）
│   ├─ assets\              CSS の束
│   ├─ rustnote.env         設定（秘密）
│   ├─ cert\                証明書（秘密）
│   ├─ logs\                ログと見張りの記録（第22巻 UNIT 05・06）
│   └─ tools\               見張りのスクリプト
└─ RustNote-old\
    └─ 20261219\            入れ替える前の版（第22巻 UNIT 07）
```

### まず動かす最小コード

このフォルダを作るのは、それぞれの巻の手順の中で行います（第18巻 UNIT 02 の `New-Item -ItemType Directory` など）。この単元では、置き方の**決まり**を確かめます。

| 決まり | わけ |
|---|---|
| C: には、アプリもデータも置かない | Windows の更新や作り直しの影響を受けない。データが増えて C: が埋まっても、Windows は止まらない |
| プログラムとデータを分ける（`19\` と `data\`） | 版を新しくするとき、プログラムだけを入れ替えられる（第18巻 UNIT 10） |
| プログラムのフォルダは、版の番号の名前（`19`） | メジャー版の更新のとき、`20\` を隣に置ける |
| 秘密（`rustnote.env`・`cert\`）は `D:\RustNote` の中 | 許可を1か所で絞れる（第22巻 UNIT 03） |
| 古い版は `RustNote-old\日付\` | 何かあったとき、すぐに戻せる |
| 名前に空白や日本語を使わない | コマンドで打つとき、`"` で囲み忘れて失敗するのを防ぐ |

### もう一歩: 実務に近い形

#### だれが読めて、だれが書けるか

| フォルダ・ファイル | 決める許可 | 設定する巻 |
|---|---|---|
| `D:\PostgreSQL\data` | NETWORK SERVICE に全部（PostgreSQL が書く） | 第18巻 UNIT 04 |
| `D:\PostgreSQL\backup\pgpass.conf` | 管理者は全部、SYSTEM は読むだけ。ほかの人は外す | 第18巻 UNIT 09 |
| `D:\RustNote` | SYSTEM・管理者は全部、NETWORK SERVICE は読む・動かす。ほかの人は外す | 第22巻 UNIT 03 |
| `D:\RustNote\logs` | 上に加えて、NETWORK SERVICE が書ける | 第22巻 UNIT 03 |

- サービスは、どちらも NETWORK SERVICE（Windows に初めからある、サービス用のアカウント）で動かします（第18巻 UNIT 04・第22巻 UNIT 01）。
- 表に無いフォルダは、ドライブの初めの許可を、そのまま引き継ぎます。ふつうの社員は、仮想サーバーにログインしません。リモートデスクトップで入れる人を、管理する人だけにしてもらいます（UNIT 03 の「管理の入口」）。社員は、RustNote の画面だけを使います。

### よくあるエラーと読み方

#### エラー1: 空白の入ったフォルダの名前

たとえば `D:\Rust Note` のように空白を入れると、`sc.exe create` の `binPath=` などで、`"` の囲み方を間違えやすくなります（第22巻 UNIT 04）。この教材では、空白の無い名前にしています。

### RustNote ではここで使う

- 第18巻〜第22巻のコマンドは、全部このフォルダの名前で書いてあります。別の名前にするときは、全部の巻のコマンドを読み替えます。

### 練習問題

1. PostgreSQL のプログラムを、`D:\PostgreSQL\19` のように、版の番号の名前のフォルダに置くのはなぜですか。
2. C: にデータを置かないのはなぜですか。

### 解答と解説

1. メジャー版を新しくするとき（19 → 20）、新しい版を `D:\PostgreSQL\20` として隣に置き、古い版と新しい版を並べて作業できるからです（第18巻 UNIT 10）。
2. データが増えて C: が埋まると、Windows そのものが動かなくなることがあるからです。また、Windows の作り直しのときに、データを巻き込まずに済みます。

### まとめ

- C: は Windows だけ。`D:\PostgreSQL`（プログラム・データ・バックアップ）と `D:\RustNote`（アプリ・設定・ログ）に分ける。
- 秘密は `D:\RustNote` の中にまとめ、許可を1か所で絞る。

## UNIT 05: ファイルを運ぶ

### この単元のゴール

- インターネットにつながらない仮想サーバーへ、ファイルを運ぶ方法を説明できる
- zip にまとめ、SHA-256 の指紋で、壊れずに運べたかを確かめられる

### たとえ話でつかむ

大事な荷物を送るときは、箱にまとめ（zip）、送る前に重さを量って伝票に書き（指紋）、届いた先でもう一度量ります。重さが同じなら、途中で中身が抜けたり、壊れたりしていないと分かります。

### まず動かす最小コード

#### 運ぶ道

会社の仮想サーバーは、インターネットにつながらないことがあります。そのときは、開発用のパソコンで取ってきたファイルを、次のどちらかで運びます（どちらが使えるかは、UNIT 03 で聞いておきます）。

1. **社内の共有フォルダ**: 開発用のパソコンから共有フォルダに置き、仮想サーバーから取ってきます。
2. **リモートデスクトップのコピーと貼り付け**: リモートデスクトップでつないだ画面に、ファイルをコピーして貼り付けます（会社の決まりで、止められていることがあります）。

リモートデスクトップは、次のコマンドで開きます（**試していません**）。

```powershell
mstsc /v:rustnote01.corp.example.co.jp
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`mstsc /v:コンピューターの名前`**（Windows のコマンド）: リモートデスクトップの画面を開き、そのコンピューターにつなぎます。ユーザー名は、会社のアカウント（`CORP\ユーザー名` など）を入れます。

<!-- /first-use -->

#### zip にまとめて、指紋を取る

練習のパソコンの中に、`dev`（開発用のパソコンの役）・`share`（共有フォルダの役）・`vm`（仮想サーバーの役）の3つのフォルダを作り、第22巻 UNIT 02 の `rustnote.exe` と CSS の束を運んでみました。まず、`dev` で zip にまとめ、指紋（SHA-256）を取ります。

```powershell
Compress-Archive -Path rustnote.exe, assets -DestinationPath rustnote-20261219.zip
Get-FileHash rustnote-20261219.zip -Algorithm SHA256 | Format-List Algorithm, Hash
```

```text
Name                   Length
----                   ------
rustnote-20261219.zip 4004257

Algorithm : SHA256
Hash      : DEEF41F0933621FA3B6EBBBE3E1C5638925F33AD6FC1EA5113FA7102D8041EDA
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Compress-Archive -Path ファイル, フォルダ -DestinationPath 名前.zip`**（PowerShell）: ファイルやフォルダを、1つの zip にまとめます。`,` で区切って、いくつでも入れられます。
> - **`Format-List 項目, 項目`**（PowerShell）: 結果を、「項目 : 値」の形で、1行に1つずつ出します。長い値（指紋など）が切れずに読めます。

<!-- /first-use -->

- 10 MB ほどの `rustnote.exe` と CSS の束が、4,004,257 バイト（約 4 MB）の zip になりました。
- 指紋（`Hash`）は、メモ帳などに控えて、zip と一緒に送ります。`Get-FileHash` は第1巻と第18巻で出てきました。

#### 運んで、もう一度指紋を取る

`dev` → `share` → `vm` と写した後、`vm` で指紋を取り、控えと比べました。

```powershell
$expected = 'DEEF41F0933621FA3B6EBBBE3E1C5638925F33AD6FC1EA5113FA7102D8041EDA'
(Get-FileHash rustnote-20261219.zip -Algorithm SHA256).Hash -eq $expected
```

```text
True
```

- `True` なら、1バイトも変わらずに届いています。
- PowerShell の `-eq` は、英字の大文字と小文字を区別しません。控えが小文字で書かれていても、そのまま比べられます。

#### 取り出す

```powershell
Expand-Archive rustnote-20261219.zip -DestinationPath D:\claude-tmp\xfer\vm\RustNote-new
```

取り出した物です（練習のフォルダ。`vm` から先だけを表示）。

```text
RustNote-new\rustnote.exe                  10,348,032
RustNote-new\assets\style-76e92e19dfaea1bd.css        5,410
RustNote-new\assets\manifest.toml                 184
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Expand-Archive`**（PowerShell）: zip ファイルを展開する（中のファイルを取り出す）コマンド。`-Path` に zip を、`-DestinationPath` に取り出す先のフォルダを書きます（`-Path` は書かなくても、最初の値が zip だと分かります）。

<!-- /first-use -->

- 大きさが、元の `rustnote.exe`（10,348,032 バイト）と同じです。この後、第22巻 UNIT 02 の `robocopy` で、`D:\RustNote` へ写します。

### もう一歩: 実務に近い形

#### 秘密は、共有フォルダで運ばない

`rustnote.env`（パスワード入り）と `cert\rustnote.pfx`（証明書）は、共有フォルダに置きません。共有フォルダは、ほかの人も見られることがあるからです。

- パスワードは、仮想サーバーで直接打ちます（第18巻 UNIT 06 の `Read-Host -AsSecureString`）。
- 証明書の `.pfx` は、発行した情報システムの担当と、渡し方を決めます（第21巻 UNIT 07）。

#### 運ぶ物の一覧

| 運ぶ物 | 取ってくる所 | 巻 |
|---|---|---|
| PostgreSQL の zip（x64） | EDB の配布のページ | 第18巻 UNIT 02 |
| Visual C++ 再頒布可能パッケージ（x64） | マイクロソフトの公式のページ | 第18巻 UNIT 02 |
| `rustnote.exe` と `assets\` | 開発用のパソコンで作る | 第22巻 UNIT 02 |
| 見張りのスクリプト（`tools\`） | RustNote のプロジェクト | 第22巻 UNIT 06 |

### よくあるエラーと読み方

#### エラー1: 途中で壊れた zip

わざと、最後の 1000 バイトを欠かした写し（`broken.zip`）を作って試しました。指紋は、控えと合いません。

```text
False
```

そのまま取り出そうとすると、次のエラーになりました（一部）。

```text
New-Object : "3" 個の引数を指定して ".ctor" を呼び出し中に例外が発生しました: "中央ディレクトリの終わりレコードが見つかりません。"
```

- 「中央ディレクトリ」は、zip の最後にある、中のファイルの目次です。最後が欠けたので、目次が見つかりませんでした。
- **直し方:** もう一度、運び直します。指紋が `True` になってから取り出します。指紋を先に比べれば、このエラーに出会う前に気付けます。

#### エラー2: 同じ場所に、2回取り出す

同じ `-DestinationPath` に、もう一度 `Expand-Archive` を打つと、ファイル1つごとに、次のエラーが出ました（1つ目の一部）。

```text
ExpandArchiveHelper : ファイル 'D:\claude-tmp\xfer\vm\RustNote-new\assets\style-76e92e19dfaea1bd.css' は既に存在するため、アーカイブ ファイル 'D:\claude-tmp\xfer\vm\rustnote-20261219.zip' の展開中にファイル 'D:\claude-tmp\xfer\vm\RustNote-new\assets\style-76e92e19dfaea1bd.css' を作成できませんでした。アーカイブ ファイルを展開する際に、既存のディレクトリ 'D:\claude-tmp\xfer\vm\RustNote-new\assets\style-76e92e19dfaea1bd.css' の内容を上書きする場合は、-Force パラメーターを使用してください。
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Expand-Archive … -Force`**（PowerShell のオプション）: 取り出す先に同じ名前のファイルがあっても、上書きします。

<!-- /first-use -->

- 上書きしてよいかを考えてから `-Force` を付けます。この教材では、版ごとに新しいフォルダ（日付の名前）に取り出すので、上書きは起きません。

### RustNote ではここで使う

- 第18巻 UNIT 02（PostgreSQL の zip）と、第22巻 UNIT 07（新しい版への入れ替え）で、この運び方を使います。

### 練習問題

1. 指紋を比べた結果が `False` でした。どうしますか。
2. `rustnote.env` を共有フォルダで運ばないのはなぜですか。

### 解答と解説

1. 取り出さずに、もう一度運び直します。途中で壊れたか、別のファイルを運んでしまった可能性があります。
2. パスワードが書いてあるからです。共有フォルダは、ほかの人も見られることがあります。パスワードは、仮想サーバーで直接打ちます。

### まとめ

- 共有フォルダか、リモートデスクトップのコピーで運ぶ。
- `Compress-Archive` でまとめ、`Get-FileHash` の指紋を控え、届いた先で比べてから `Expand-Archive` で取り出す。
- 秘密は運ばない。仮想サーバーで直接打つか、担当と渡し方を決める。

## UNIT 06: 届いたら確かめる

### この単元のゴール

- 届いた仮想サーバーが、申請したとおりかを、コマンドで確かめられる
- 練習のパソコンの結果と比べて、仮想サーバーでは何が出るべきかを説明できる

### たとえ話でつかむ

注文した家具が届いたら、伝票と見比べて、色・大きさ・数を確かめます。組み立ててから「色が違う」と気付くと、やり直しが大変です。**使い始める前に、確かめます。**

### まず動かす最小コード

仮想サーバーにリモートデスクトップでつなぎ、PowerShell を開いて、次の順に打ちます。ここでは、練習のパソコンで動かした実際の結果を載せます（コンピューターの名前・アカウントの名前・アドレスの一部は伏せています）。

#### 1. OS と、CPU・メモリ

```powershell
cmd /c ver
Get-ComputerInfo -Property OsName, OsVersion, OsArchitecture, CsNumberOfLogicalProcessors, CsTotalPhysicalMemory, TimeZone
```

```text
Microsoft Windows [Version 10.0.26300.10251]

OsName                      : Microsoft Windows 11 Home
OsVersion                   : 10.0.26300
OsArchitecture              : ARM 64 ビット プロセッサ
CsNumberOfLogicalProcessors : 12
CsTotalPhysicalMemory       : 33888956416
TimeZone                    : (UTC+09:00) 大阪、札幌、東京
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`cmd /c ver`**（Windows のコマンド）: 昔からある「コマンド プロンプト」に `ver`（Windows の版を出す）を打たせて、すぐ終わらせます。最後の数（ここでは `10251`）まで出るので、更新がどこまで入っているかも分かります。
> - **`Get-ComputerInfo -Property 項目, 項目`**（PowerShell）: このコンピューターの情報（OS・CPU・メモリなど）のうち、決めた項目だけを出します。`CsTotalPhysicalMemory` はメモリの大きさ（バイト）です。

<!-- /first-use -->

#### 2. ドライブ

```powershell
Get-Volume | Where-Object DriveLetter | Sort-Object DriveLetter | Format-Table DriveLetter, FileSystemLabel, FileSystem, @{n='Size(GB)';e={[math]::Round($_.Size/1GB)}}, @{n='Free(GB)';e={[math]::Round($_.SizeRemaining/1GB)}} -AutoSize
```

```text
DriveLetter FileSystemLabel FileSystem Size(GB) Free(GB)
----------- --------------- ---------- -------- --------
          C Local Disk      NTFS            952        6
          D                 exFAT           119       96
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Get-Volume`**（PowerShell）: ドライブの一覧を、形（`FileSystem`）・大きさ・空き（バイト）と一緒に出します。
> - **NTFS・exFAT**（ドライブの形）: NTFS は Windows のふつうの形で、ファイルごとの許可を持てます。exFAT は USB メモリなどに使う形で、**許可を持てません**。
> - **`Where-Object 項目`**（PowerShell）: その項目に値があるものだけを残します。ここでは、ドライブ文字（C・D など）の無い、隠れた区画を外しています。
> - **`Sort-Object 項目`**（PowerShell）: 決めた項目の順に並べ替えます。
> - **`@{n='見出し';e={式}}`**（PowerShell）: `Format-Table` などで、計算した値の列を作ります。`n` は列の見出し、`e` は値の計算です。
> - **`[math]::Round(値)`**（PowerShell・.NET）: 小数を四捨五入して、整数にします。

<!-- /first-use -->

#### 3. ドメインと、自分の権限

```powershell
Get-CimInstance Win32_ComputerSystem | Format-List Name, Domain, PartOfDomain
whoami /groups /fo csv
```

```text
Name         : PC名
Domain       : WORKGROUP
PartOfDomain : False
```

```text
"グループ名","種類","SID","属性"
"Mandatory Label\Medium Mandatory Level","ラベル","S-1-16-8192",""
"Everyone","よく知られたグループ","S-1-1-0","固定グループ, 既定で有効, 有効なグループ"
"BUILTIN\Administrators","エイリアス","S-1-5-32-544","拒否のみに使用するグループ"
"BUILTIN\Users","エイリアス","S-1-5-32-545","固定グループ, 既定で有効, 有効なグループ"
"NT AUTHORITY\INTERACTIVE","よく知られたグループ","S-1-5-4","固定グループ, 既定で有効, 有効なグループ"
"MicrosoftAccount\(メールアドレス)","ユーザー","S-1-11-96-(伏せる)","固定グループ, 既定で有効, 有効なグループ"
```

（`whoami` の結果は、一部の行だけを載せています）

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Win32_ComputerSystem`**（Windows の情報の種類）: `Get-CimInstance`（第1巻）に渡すと、コンピューターの名前・ドメイン・ドメインに入っているか（`PartOfDomain`）を出します。
> - **`whoami /groups`**（Windows のコマンド）: 今ログインしている人が入っているグループを、名前・種類・SID・状態の表で出します。
> - **`/fo csv`**（`whoami` のオプション）: 結果を、`,` で区切った形（CSV）で出します。長い名前でも、列がずれません。

<!-- /first-use -->

- 練習のパソコンは、ドメインに入っていません（`WORKGROUP`・`False`）。
- `BUILTIN\Administrators` が「拒否のみに使用するグループ」になっています。管理者のグループに入っていても、管理者として実行していない窓では、管理者の権限は使えない、という意味です（第22巻 UNIT 03 で、これが原因の失敗を見ます）。

#### 4. 時刻

```powershell
Get-TimeZone | Format-List Id, DisplayName
w32tm /query /status
```

```text
Id          : Tokyo Standard Time
DisplayName : (UTC+09:00) 大阪、札幌、東京
```

```text
閏インジケーター: 3 (同期未実行)
階層: 0 (未指定)
精度: -23 (ティックごとに 119.209ns)
ルート遅延: 0.0000000s
ルート分散: 0.0000000s
参照 ID: 0x00000000 (未指定)
最終正常同期時刻: 未指定
ソース: Local CMOS Clock
ポーリング間隔: 10 (1024s)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Get-TimeZone`**（PowerShell）: Windows の時刻の地域（タイムゾーン）を出します。日本なら `Tokyo Standard Time` です。
> - **`w32tm /query /status`**（Windows のコマンド）: Windows の時刻合わせの様子（どこに合わせているか・最後に合わせた時刻）を出します。

<!-- /first-use -->

- 練習のパソコンでは、時刻合わせの記録がなく、`ソース` は `Local CMOS Clock`（パソコンの中の時計）でした。

#### 5. ネットワーク

```powershell
Get-NetIPAddress -AddressFamily IPv4 | Format-Table InterfaceAlias, IPAddress, PrefixLength -AutoSize
Test-NetConnection -ComputerName localhost -Port 5433
```

```text
InterfaceAlias                     IPAddress       PrefixLength
--------------                     ---------       ------------
Wi-Fi                              192.168.（伏せる）          24
Loopback Pseudo-Interface 1        127.0.0.1                  8
```

（`Get-NetIPAddress` の結果は、一部の行だけを載せ、アドレスの一部を伏せています）

```text
ComputerName     : localhost
RemoteAddress    : ::1
RemotePort       : 5433
InterfaceAlias   : Loopback Pseudo-Interface 1
SourceAddress    : ::1
TcpTestSucceeded : True
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Get-NetIPAddress -AddressFamily IPv4`**（PowerShell）: このコンピューターの IP アドレス（IPv4 の形）を、つなぎ口（`InterfaceAlias`）ごとに出します。`127.0.0.1` は、自分自身を表す決まった番号です。
> - **`Test-NetConnection -ComputerName 名前 -Port 番号`**（PowerShell）: その名前のコンピューターの、その番号の入口に、つなげるかを試します。`TcpTestSucceeded : True` なら、つながりました。

<!-- /first-use -->

- 練習では、練習用の PostgreSQL（5433 番）につながることを確かめました。

### もう一歩: 実務に近い形

#### 練習のパソコンと、仮想サーバーで期待すること

| 確かめる物 | 練習のパソコン（実際の結果） | 仮想サーバーで期待すること |
|---|---|---|
| OS（`OsName`） | Windows 11 Home | Windows Server 2025 Standard |
| CPU の種類（`OsArchitecture`） | ARM 64 ビット | 64 ビット（x64） |
| CPU の数・メモリ | 12・約 34 GB | 申請した数（例: 2〜4・約 8 GB） |
| D: の形（`FileSystem`） | **exFAT**（許可を持てない） | **NTFS** |
| D: の大きさ | 119 GB | 申請した大きさ（例: 150 GB） |
| ドメイン（`PartOfDomain`） | `False`（WORKGROUP） | `True`（会社のドメイン） |
| 時刻の地域 | Tokyo Standard Time | Tokyo Standard Time |
| 時刻合わせ（`ソース`） | Local CMOS Clock | 会社のドメインコントローラーの名前 |
| IP アドレス | 家のネットワーク | 申請した固定のアドレス |
| PowerShell の版 | 5.1 | 5.1（第1巻の `$PSVersionTable.PSVersion` で確かめる） |

- 練習のパソコンは、D: が exFAT で、ドメインにも入っていません。仮想サーバーで同じ結果が出たら、**使い始める前に**、情報システムの担当に直してもらいます。
- 仮想サーバーの「期待すること」の列は、この教材では確かめていません。

#### 自分のパソコンから、仮想サーバーに届くか

仮想サーバーの準備ができたら、**自分のパソコン**から、名前と入口を確かめます（試していません）。

```powershell
Test-NetConnection -ComputerName rustnote.corp.example.co.jp -Port 3389
```

- 3389 番（リモートデスクトップ）が `True` なら、名前（DNS）と管理の入口が使えます。
- 443 番は、RustNote を動かした後（第22巻）に確かめます。まだ何も待ち受けていないので、今は `False` になります。

### よくあるエラーと読み方

#### エラー1: `TcpTestSucceeded : False`

何も待ち受けていない番号（5499 番）で試した、実際の結果です。

```text
TCP connect to (::1 : 5499) failed
TCP connect to (127.0.0.1 : 5499) failed
ComputerName           : localhost
RemoteAddress          : ::1
RemotePort             : 5499
InterfaceAlias         : Loopback Pseudo-Interface 1
SourceAddress          : ::1
PingSucceeded          : True
PingReplyDetails (RTT) : 0 ms
TcpTestSucceeded       : False
```

- 最初の2行は、警告として出ます（IPv6 の `::1` と IPv4 の `127.0.0.1` の、両方で試して失敗した）。
- `PingSucceeded : True` は、コンピューターそのものには届いている、という意味です。届いているのに `TcpTestSucceeded` が `False` なら、その番号の入口で何も待ち受けていないか、ファイアウォールで止められています。
- まず、仮想サーバーの中で、そのサービスが動いているかを確かめ、次に、ファイアウォール（第22巻 UNIT 04）を確かめます。

### RustNote ではここで使う

- この確かめで、D: が NTFS で、ドメインに入っていて、時刻が合っていれば、第18巻（PostgreSQL を入れる）に進めます。
- 時刻がずれていると、Windows のログイン（Kerberos）が失敗することがあります（第21巻 UNIT 08）。

### 練習問題

1. `Get-Volume` で、D: の `FileSystem` が `exFAT` でした。どうしますか。
2. `whoami /groups` で、`BUILTIN\Administrators` が「拒否のみに使用するグループ」と出ました。どういう意味ですか。

### 解答と解説

1. 使い始める前に、情報システムの担当に、NTFS にしてもらいます。exFAT では、フォルダの許可（`icacls`）が効かず、パスワードや DB のデータを守れません。
2. 管理者のグループには入っているが、今の窓は管理者として実行していないので、管理者の権限は使えない、という意味です。管理者の作業は、「管理者として実行」で開いた窓で行います。

### まとめ

- `cmd /c ver`・`Get-ComputerInfo`・`Get-Volume`・`Get-CimInstance Win32_ComputerSystem`・`whoami /groups`・`Get-TimeZone`・`w32tm`・`Get-NetIPAddress`・`Test-NetConnection` で、頼んだとおりかを確かめる。
- D: が NTFS・ドメインに入っている・時刻が合っている、の3つは、使い始める前に必ず確かめる。

## この巻のまとめ

この巻では、RustNote を社内の仮想サーバーに置くための、計画・申請・受け取りを行いました。次のチェックリストで、できるようになったことを確かめてください。

**決めて頼む**

- ☐ Fly.io 版と Windows 版の、同じところと変わるところを説明できる（UNIT 01）
- ☐ RustNote と PostgreSQL のメモリとディスクを測り、仮想サーバーの大きさを見積もれる（UNIT 02）
- ☐ 申請書に書くことと、管理者の権限が要る作業を、だれが行うかを説明できる（UNIT 03）

**受け取って確かめる**

- ☐ `D:\PostgreSQL` と `D:\RustNote` のフォルダの置き方と、許可を説明できる（UNIT 04）
- ☐ zip と SHA-256 の指紋で、ファイルを壊さずに運べたかを確かめられる（UNIT 05）
- ☐ 届いた仮想サーバーの OS・ドライブ・ドメイン・時刻・ネットワークを、コマンドで確かめられる（UNIT 06）

次の第18巻では、この仮想サーバーに、PostgreSQL を入れて使えるようにします。

## 用語ミニ辞典

この巻で出てきた主な用語です。コマンドやコードの意味は、各単元の「ここで初めて出てくるコード」の箱と、第23巻の一覧にまとめています。

| 用語 | 読み・意味 | 出てくる単元 |
|---|---|---|
| 仮想サーバー | 大きなコンピューターの中に、ソフトウェアで作った、1台のコンピューターのような物 | UNIT 01 |
| Windows Server | サーバー用の Windows | UNIT 01・03 |
| ドメイン・ドメインコントローラー | 会社のアカウントのまとまりと、それを管理するコンピューター | UNIT 01・06 |
| LTSC | 長く（何年も）直しの版が出る、Windows Server の出し方 | 使うツールと版 |
| ワーキング セット | プログラムが、今、実際のメモリに載せている分 | UNIT 02 |
| 共有メモリ | いくつかのプログラムが、一緒に使うメモリ | UNIT 02 |
| デスクトップ エクスペリエンス | Windows Server の、画面のある入れ方 | UNIT 03 |
| x64・ARM64 | CPU の種類。会社のサーバーの多くは x64 | UNIT 03・06 |
| DNS | 名前を、コンピューターの番号（IP アドレス）に直す仕組み | UNIT 03 |
| 固定の IP アドレス | 変わらない、コンピューターの番号 | UNIT 03・06 |
| リモートデスクトップ | ネットワークの先のコンピューターの画面を見て、操作する仕組み（3389 番） | UNIT 03・05 |
| zip | いくつかのファイルを、1つにまとめて小さくした物 | UNIT 05 |
| 指紋（SHA-256） | ファイルの中身から計算した、決まった長さの文字。1バイト違っても変わる | UNIT 05 |
| NTFS・exFAT | ドライブの形。NTFS は許可を持てる。exFAT は持てない | UNIT 06 |
| タイムゾーン | 時刻の地域。日本は UTC+09:00 | UNIT 06 |
