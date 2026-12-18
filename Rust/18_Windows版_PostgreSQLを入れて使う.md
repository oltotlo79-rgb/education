<div style="page-break-after: always; text-align: center; margin: 0; padding: 0;">
<img src="assets/cover.jpg" alt="表紙" style="width: 100%; max-height: 175mm; object-fit: cover; border-radius: 10px;">
<div style="margin-top: 14px; font-size: 11px; letter-spacing: 0.18em; color: #c2410c; font-weight: 700;">VOLUME 18 / RUST BACKEND MASTERY — WINDOWS SERVER EDITION</div>
<div style="font-size: 26px; font-weight: 800; color: #0f172a; margin-top: 6px; line-height: 1.35;">Windows 版② PostgreSQL を入れて使う</div>
<div style="font-size: 13px; color: #475569; margin-top: 8px;">zip から入れて、データの置き場所を作り、つなぐ・守る・残す・新しくするまでを、手を動かして確かめる</div>
</div>

# 第18巻: Windows 版② PostgreSQL を入れて使う

## この巻で身に付けること

第17巻では、社内の仮想サーバー（Windows Server が入っただけのコンピューター）に RustNote を置く計画を立てました。Fly.io 版では、データは Turso（インターネットの向こうにある DB のサービス）に置いていました。Windows 版では、**同じ仮想サーバーの中に PostgreSQL（ポストグレス・キューエル）を入れて**、そこにデータを置きます。

DB を自分で入れるということは、Turso が代わりにやってくれていたことを、自分でやるということです。

- DB のプログラムを入れ、データの置き場所を作る
- パソコンを起動したら、DB も自動で動くようにする
- アプリだけが DB を使えるように、鍵（パスワード）と、つなげてよい場所を決める
- 毎日バックアップを取り、**本当に元に戻せるか**を試しておく
- 新しい版が出たら、データを失わずに入れ替える

この巻では、これを1つずつ、実際のコマンドと実行結果で確かめます。

### 到達目標

この巻を終えると、次のことができるようになります。

- PostgreSQL の「サーバーのプログラム」「データの置き場所（クラスタ）」「つなぐ道具（psql）」の関係を、図で説明できる
- 公式の配布元から zip 版を取ってきて、ファイルが壊れていないか（SHA-256）を確かめ、決めたフォルダに置ける
- `initdb` で、文字コード UTF-8・パスワード必須（scram-sha-256）のデータの置き場所を作り、`pg_ctl` で起動・停止・状態の確認ができる
- `psql` でつなぎ、アプリ専用のロール（DB の利用者）とデータベースを、必要な権限だけで作れる
- `pg_hba.conf` と `listen_addresses` で、「誰が・どこから」つなげるかを決め、つなげない時のエラーを読んで直せる
- `pg_dump`・`pg_restore` でバックアップと復元ができ、毎日の自動のバックアップの仕組みを説明できる
- マイナー版の更新（19.0 → 19.1 など）と、メジャー版の更新（19 → 20）の違いと手順を説明できる

### 学習地図

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 400" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-001" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="6" y="30" width="708" height="90" rx="12" fill="#eff6ff"/>
<rect x="6" y="140" width="708" height="90" rx="12" fill="#fff7ed"/>
<rect x="6" y="250" width="708" height="90" rx="12" fill="#ecfdf5"/>
<text x="360" y="20" font-size="13" fill="#475569" text-anchor="middle">上の段から順に進みます（各段の中は左から右へ）</text>
<text x="65" y="70" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">入れて</text>
<text x="65" y="90" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">動かす</text>
<text x="65" y="180" font-size="14" font-weight="700" fill="#c2410c" text-anchor="middle">つないで</text>
<text x="65" y="200" font-size="14" font-weight="700" fill="#c2410c" text-anchor="middle">守る</text>
<text x="65" y="290" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">残して</text>
<text x="65" y="310" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">新しく</text>
<rect x="135" y="40" width="130" height="70" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="200" y="60" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 01</text>
<text x="200" y="80" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">DB サーバーとは</text>
<text x="200" y="99" font-size="12" fill="#475569" text-anchor="middle">Turso との違い</text>
<rect x="282" y="40" width="130" height="70" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="347" y="60" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 02</text>
<text x="347" y="80" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">zip 版を置く</text>
<text x="347" y="99" font-size="12" fill="#475569" text-anchor="middle">SHA-256 で確かめる</text>
<rect x="429" y="40" width="130" height="70" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="494" y="60" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 03</text>
<text x="494" y="80" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">initdb</text>
<text x="494" y="99" font-size="12" fill="#475569" text-anchor="middle">データの置き場所</text>
<rect x="576" y="40" width="130" height="70" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="641" y="60" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 04</text>
<text x="641" y="80" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">起動と停止</text>
<text x="641" y="99" font-size="12" fill="#475569" text-anchor="middle">pg_ctl・サービス</text>
<line x1="265" y1="75" x2="280" y2="75" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<line x1="412" y1="75" x2="427" y2="75" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<line x1="559" y1="75" x2="574" y2="75" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<path d="M641,110 V130 H200 V146" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<rect x="135" y="150" width="130" height="70" rx="8" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="200" y="170" font-size="12" font-weight="700" fill="#f97316" text-anchor="middle">UNIT 05</text>
<text x="200" y="190" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">psql でつなぐ</text>
<text x="200" y="209" font-size="12" fill="#475569" text-anchor="middle">見る・打つ・抜ける</text>
<rect x="282" y="150" width="130" height="70" rx="8" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="347" y="170" font-size="12" font-weight="700" fill="#f97316" text-anchor="middle">UNIT 06</text>
<text x="347" y="190" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">ロールと DB</text>
<text x="347" y="209" font-size="12" fill="#475569" text-anchor="middle">アプリ専用の鍵</text>
<rect x="429" y="150" width="130" height="70" rx="8" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="494" y="170" font-size="12" font-weight="700" fill="#f97316" text-anchor="middle">UNIT 07</text>
<text x="494" y="190" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">pg_hba.conf</text>
<text x="494" y="209" font-size="12" fill="#475569" text-anchor="middle">誰がどこから</text>
<rect x="576" y="150" width="130" height="70" rx="8" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="641" y="170" font-size="12" font-weight="700" fill="#f97316" text-anchor="middle">UNIT 08</text>
<text x="641" y="190" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">設定とログ</text>
<text x="641" y="209" font-size="12" fill="#475569" text-anchor="middle">文字化けを防ぐ</text>
<line x1="265" y1="185" x2="280" y2="185" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<line x1="412" y1="185" x2="427" y2="185" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<line x1="559" y1="185" x2="574" y2="185" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<path d="M641,220 V240 H200 V256" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<rect x="135" y="260" width="130" height="70" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="200" y="280" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 09</text>
<text x="200" y="300" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">バックアップ</text>
<text x="200" y="319" font-size="12" fill="#475569" text-anchor="middle">pg_dump・復元</text>
<rect x="282" y="260" width="130" height="70" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="347" y="280" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 10</text>
<text x="347" y="300" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">版の更新</text>
<text x="347" y="319" font-size="12" fill="#475569" text-anchor="middle">マイナー・メジャー</text>
<line x1="265" y1="295" x2="280" y2="295" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-001)"/>
<rect x="429" y="260" width="277" height="70" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-dasharray="5 4"/>
<text x="567" y="284" font-size="12" fill="#475569" text-anchor="middle">RustNote（Windows 版）では</text>
<text x="567" y="304" font-size="12" fill="#475569" text-anchor="middle">ロール rustnote・DB rustnote・毎日の pg_dump</text>
<text x="360" y="372" font-size="13" fill="#475569" text-anchor="middle">各単元の流れ: たとえ話 → 図 → 最小の手順 → 実務の形 → よくあるエラー → 練習問題</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-1: 第18巻の学習地図。入れて動かし、つないで守り、残して新しくする</div>
</div>

| 単元 | テーマ | ひとことで言うと |
|---|---|---|
| UNIT 01 | DB サーバーのしくみと、Turso との違い | 「DB のプログラム」と「データの置き場所」と「つなぐ道具」は別の物 |
| UNIT 02 | zip 版を手に入れて置く | 公式の配布元から取り、指紋（SHA-256）で確かめてから展開する |
| UNIT 03 | `initdb` でデータの置き場所を作る | 文字コード・並べ方・パスワードの方式は、ここで決まる |
| UNIT 04 | 起動・停止・Windows サービス | `pg_ctl` で動かし、本番ではサービスにして自動で起動させる |
| UNIT 05 | `psql` でつなぐ | つなぐ相手の4つの情報と、パスワードの渡し方 |
| UNIT 06 | アプリ専用のロールとデータベース | アプリには、管理者の鍵を渡さない |
| UNIT 07 | `pg_hba.conf` と待ち受けるアドレス | 「誰が・どこから・どの方法で」つなげるかの表 |
| UNIT 08 | 設定とログ | `ALTER SYSTEM` で設定を変え、ログの文字化けを防ぐ |
| UNIT 09 | バックアップと復元 | `pg_dump` で残し、`pg_restore` で戻せることを試しておく |
| UNIT 10 | 版の更新 | 19.0 → 19.1 は入れ替えるだけ。19 → 20 は引っ越しが要る |

### 前提知識（先に読んでおく巻）

- **第1巻（環境構築）:** PowerShell の開き方と、フォルダの移動（`cd`）・一覧（`Get-ChildItem`）。
- **第7巻（Turso・libSQL）:** 表・行・列、`CREATE TABLE`・`SELECT`・`INSERT` などの SQL の基本。この巻でも同じ SQL を使います（PostgreSQL の書き方で違う所は、その都度説明します）。
- **第17巻（Windows 版①）:** 仮想サーバーの申請と、フォルダの設計（`D:\PostgreSQL` など）。

> **注意:** この巻の手順は、**開発用のパソコンで練習してから、仮想サーバーで同じことをする**という順番で書いています。実行結果は、Windows 11（ARM64）の開発用のパソコンで、実際にコマンドを実行して取りました。仮想サーバー（Windows Server）でも、手順は同じです（仮想サーバーでは試していないので、表示が少し違うことがあります）。また、管理者の権限が要る操作（Windows サービスへの登録など）は、このパソコンでは実行していません。そのような所は、本文でそう書いています。

### この巻の進め方

1. **練習用のポートは 5433 番:** PostgreSQL は、ふつう **5432 番**のポート（UNIT 01 で説明します）で待ち受けます。ところが、開発用のパソコンには、ほかの用事で PostgreSQL がすでに入っていて、5432 番を使っていることがあります。この教材を作ったパソコンもそうでした。そこで、この巻の練習では **5433 番**を使います。**仮想サーバーでは 5432 番**のままにします（第22巻）。
2. **パスワードはメモ帳に書かない:** この巻では、管理者（`postgres`）とアプリ（`rustnote`）の2つのパスワードを決めます。会社で決められたパスワードの管理の道具（パスワードの金庫）に入れてください。本文の例のパスワードは、すべて仮の物です。
3. **出てくる版:** この巻の実行結果は、PostgreSQL 19.0 で取りました。

### 使うツールと版

| 項目 | 版・内容 |
|---|---|
| OS | Windows 11（ARM64）の開発用のパソコンで実行。仮想サーバーは Windows Server 2022 / 2025（x64）を想定 |
| PostgreSQL | **19.0**（2026-11-19 に出た、いちばん新しいメジャー版）。EDB が配布している Windows（x64）用の zip 版 `postgresql-19.0-4-windows-x64-binaries.zip`。ARM64 のパソコンでは、Windows の x64 のエミュレーション（まねをして動かすしくみ）で動きます |
| 入れる場所 | プログラム: `D:\PostgreSQL\19`、データ: `D:\PostgreSQL\data`、バックアップ: `D:\PostgreSQL\backup` |
| 練習のポート | 5433（仮想サーバーでは 5432） |
| 版の更新の練習（UNIT 10） | 開発用のパソコンに別の用途で入っていた PostgreSQL 18.3 のプログラムで練習用の置き場所を作り、19.0 へ `pg_upgrade` した |

## UNIT 01: DB サーバーのしくみと、Turso との違い

### この単元のゴール

- PostgreSQL が「サーバーのプログラム（`postgres.exe`）」「データの置き場所（データディレクトリ）」「つなぐ道具（`psql.exe` やアプリ）」の3つでできていることを、図で説明できる
- ポート番号・ロール（利用者）・データベースの3つが、つなぐときに何のために要るのかを説明できる
- Turso（第7巻）から PostgreSQL に変えると、何を自分でしなければならなくなるかを、表で言える

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 250" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-0101" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="250" y="20" width="440" height="210" rx="14" fill="#fefce8" stroke="#ca8a04" stroke-width="2"/>
<text x="470" y="44" font-size="14" font-weight="700" fill="#854d0e" text-anchor="middle">倉庫（仮想サーバーの中の PostgreSQL）</text>
<rect x="275" y="60" width="150" height="80" rx="10" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
<text x="350" y="86" font-size="26" text-anchor="middle">🧑‍💼</text>
<text x="350" y="112" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">受付係</text>
<text x="350" y="130" font-size="11" fill="#475569" text-anchor="middle">postgres.exe</text>
<rect x="450" y="60" width="220" height="150" rx="10" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
<text x="560" y="84" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">棚（データの置き場所）</text>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="560" y="102" font-size="11" fill="#475569" text-anchor="middle">D:\PostgreSQL\data</text>
<rect x="470" y="114" width="85" height="40" rx="6" fill="#ecfeff" stroke="#0891b2"/>
<text x="512" y="138" font-size="11" fill="#0e7490" text-anchor="middle">rustnote</text>
<rect x="565" y="114" width="85" height="40" rx="6" fill="#ecfeff" stroke="#0891b2"/>
<text x="607" y="138" font-size="11" fill="#0e7490" text-anchor="middle">rustnote_test</text>
<text x="560" y="180" font-size="11" fill="#475569" text-anchor="middle">棚の区画 = データベース</text>
<text x="560" y="198" font-size="11" fill="#475569" text-anchor="middle">区画の中の箱 = 表</text>
<rect x="275" y="160" width="150" height="50" rx="8" fill="#f1f5f9" stroke="#64748b"/>
<text x="350" y="182" font-size="11" fill="#0f172a" text-anchor="middle">受付の窓口 5432 番</text>
<text x="350" y="200" font-size="11" fill="#0f172a" text-anchor="middle">（ポート）</text>
<rect x="20" y="70" width="170" height="120" rx="10" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="105" y="100" font-size="26" text-anchor="middle">🚚</text>
<text x="105" y="126" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">配達の人</text>
<text x="105" y="146" font-size="11" fill="#475569" text-anchor="middle">psql・RustNote</text>
<text x="105" y="166" font-size="11" fill="#475569" text-anchor="middle">名札（ロール）と合言葉</text>
<line x1="190" y1="160" x2="271" y2="182" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0101)"/>
<line x1="425" y1="100" x2="446" y2="120" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0101)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-2: たとえ話の絵。倉庫には受付係がいて、名札と合言葉を確かめてから、棚の区画の物を出し入れしてくれる</div>
</div>

PostgreSQL を、会社の**倉庫**にたとえます。

- 倉庫には**受付係**（`postgres.exe`：サーバーのプログラム）が1人いて、**決まった窓口**（ポート 5432 番）で待っています。
- 品物は、**棚**（データの置き場所：`D:\PostgreSQL\data`）に置かれています。棚は**区画**（データベース）に分かれていて、区画の中には**箱**（表）があります。
- 品物を出し入れしたい**配達の人**（`psql` や RustNote）は、窓口に来て、**名札**（ロール）と**合言葉**（パスワード）を見せます。受付係は「この名札の人は、この区画を触ってよいか」を確かめてから、代わりに棚から出し入れします。
- 配達の人が、自分で棚に手を入れることはありません。棚に触れるのは受付係だけです（アプリが `D:\PostgreSQL\data` のファイルを直接読み書きすることはありません）。

| 倉庫 | PostgreSQL |
|---|---|
| 受付係 | サーバーのプログラム `postgres.exe` |
| 窓口の番号 | ポート番号（ふつうは 5432。この巻の練習では 5433） |
| 棚 | データの置き場所（データディレクトリ。「クラスタ」とも言う） |
| 棚の区画 | データベース（`rustnote`・`rustnote_test`） |
| 区画の中の箱 | 表（`users`・`notes` など） |
| 名札 | ロール（DB の利用者。`postgres`・`rustnote`） |
| 合言葉 | パスワード |
| 配達の人 | つなぐ道具（`psql.exe`）や、アプリ（RustNote） |

> **用語:** PostgreSQL（ポストグレス・キューエル：無料で使える、たくさんの会社で使われている DB のプログラム。1つのサーバーのプログラムが、たくさんの利用者からのつなぎを受け付けて、データを出し入れする）

<!-- -->

> **用語:** クラスタ（データベースクラスタ：PostgreSQL の、データの置き場所のフォルダ1つ分のこと。中にいくつもの「データベース」が入る。ふつうの言葉の「集まり」の意味。この巻では「データの置き場所」と呼ぶ）

<!-- -->

> **用語:** ロール（role：PostgreSQL の「利用者」のこと。つなぐときに名乗る名前。パスワードや、できること（権限）が決まっている）

### 図で理解する

Turso（第7巻・第12巻）と、この巻の PostgreSQL の違いです。

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-0102" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<text x="180" y="22" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">Fly.io 版（第12巻）</text>
<rect x="20" y="36" width="140" height="70" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="90" y="64" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="middle">Fly.io のマシン</text>
<text x="90" y="86" font-size="11" fill="#1d4ed8" text-anchor="middle">RustNote</text>
<rect x="200" y="36" width="140" height="70" rx="8" fill="#f5f3ff" stroke="#8b5cf6" stroke-width="2"/>
<text x="270" y="64" font-size="12" font-weight="700" fill="#6d28d9" text-anchor="middle">Turso</text>
<text x="270" y="86" font-size="11" fill="#6d28d9" text-anchor="middle">DB のサービス</text>
<line x1="160" y1="71" x2="196" y2="71" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0102)"/>
<text x="180" y="130" font-size="11" fill="#475569" text-anchor="middle">インターネットの向こうの DB を、トークンで使う</text>
<text x="180" y="150" font-size="11" fill="#475569" text-anchor="middle">入れる・動かす・バックアップは Turso の仕事</text>
<text x="540" y="22" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">Windows 版（この巻）</text>
<rect x="390" y="34" width="310" height="140" rx="10" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>
<text x="545" y="54" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">社内の仮想サーバー（Windows Server）</text>
<rect x="405" y="66" width="120" height="90" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="465" y="100" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="middle">RustNote</text>
<text x="465" y="122" font-size="11" fill="#1d4ed8" text-anchor="middle">rustnote.exe</text>
<rect x="565" y="66" width="120" height="90" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="625" y="94" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">PostgreSQL</text>
<text x="625" y="114" font-size="11" fill="#047857" text-anchor="middle">postgres.exe</text>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="625" y="134" font-size="10" fill="#047857" text-anchor="middle">D:\PostgreSQL\data</text>
<line x1="525" y1="111" x2="561" y2="111" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0102)"/>
<text x="543" y="102" font-size="10" fill="#475569" text-anchor="middle">localhost</text>
<text x="545" y="196" font-size="11" fill="#475569" text-anchor="middle">同じサーバーの中の DB を、ロールとパスワードで使う</text>
<text x="545" y="216" font-size="11" fill="#b91c1c" text-anchor="middle">入れる・動かす・守る・バックアップ・更新は、自分の仕事</text>
<rect x="20" y="236" width="680" height="50" rx="8" fill="#fff7ed" stroke="#f97316"/>
<text x="360" y="258" font-size="12" fill="#9a3412" text-anchor="middle">アプリから見ると、どちらも「SQL を送って、結果を受け取る」相手。変わるのは、つなぎ方（URL・鍵）と、SQL の細かい書き方</text>
<text x="360" y="276" font-size="12" fill="#9a3412" text-anchor="middle">（アプリの側の変更は、第19巻で行います）</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-3: Turso と PostgreSQL の置き場所の違い。Windows 版では、DB はアプリと同じ仮想サーバーの中にある</div>
</div>

| 仕事 | Fly.io 版（Turso） | Windows 版（PostgreSQL） |
|---|---|---|
| DB のプログラムを入れる | Turso が用意している | **自分で入れる**（UNIT 02） |
| データの置き場所を作る | `turso db create` | **`initdb`**（UNIT 03） |
| 起動・止まったときの再起動 | Turso がする | **Windows サービス**にして、Windows に任せる（UNIT 04） |
| つなぐための鍵 | トークン（`DATABASE_AUTH_TOKEN`） | **ロールとパスワード**（UNIT 06） |
| つなげる場所を絞る | トークンを持つ人なら、どこからでも | **`pg_hba.conf`** と待ち受けるアドレス（UNIT 07） |
| バックアップ | Turso が自動で取る（時間を指定して戻せる） | **`pg_dump` を毎日動かす**（UNIT 09） |
| 新しい版にする | Turso がする | **自分で入れ替える**（UNIT 10） |

#### つなぐときに要る4つの情報

PostgreSQL につなぐときは、次の4つを指定します。どれか1つでも違うと、つながりません。

| 情報 | 意味 | この巻の練習の値 | 仮想サーバーの値 |
|---|---|---|---|
| ホスト | PostgreSQL が動いているコンピューター | `localhost`（自分自身） | `localhost` |
| ポート | 受付の窓口の番号 | `5433` | `5432` |
| ロール | 名乗る名前 | `postgres`（管理者）・`rustnote`（アプリ） | 同じ |
| データベース | 使う区画の名前 | `rustnote` | 同じ |

> **用語:** ポート（port：1台のコンピューターの中で、どのプログラムにつなぐかを決める番号。0〜65535。PostgreSQL はふつう 5432 番、HTTPS は 443 番を使う。第6巻で学んだ、Web サーバーの 3000 番と同じしくみ）

<!-- -->

> **用語:** localhost（ローカルホスト：「このコンピューター自身」を指す名前。アドレスで書くと `127.0.0.1`（IPv4）や `::1`（IPv6）。localhost につなぐ通信は、コンピューターの外に出ない）

### まず動かす最小コード

この単元では、まだ何も入れません。代わりに、今のパソコンで、5432 番と 5433 番のポートが空いているかを確かめます。PowerShell で次を実行します。

```powershell
Get-NetTCPConnection -State Listen -LocalPort 5432, 5433 -ErrorAction SilentlyContinue |
    Select-Object LocalAddress, LocalPort, OwningProcess
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Get-NetTCPConnection`**（PowerShell）: このパソコンの、TCP の通信の一覧を表示するコマンド。`-State Listen` で「待ち受けているもの（窓口を開けているもの）」だけに絞ります。
> - **`-LocalPort`**（PowerShell）: `Get-NetTCPConnection -LocalPort 5432, 5433` は、自分の側のポートが 5432 番か 5433 番の物だけに絞る指定です。カンマで区切って、いくつも書けます。
> - **`-ErrorAction SilentlyContinue`**（PowerShell）: エラーが起きても、赤い文字を出さずに先へ進む指定です。ここでは、該当する物が1つも無いときのエラーを出さないために使います。
> - **`OwningProcess`**（PowerShell）: `Get-NetTCPConnection` の結果の列の1つで、そのポートを開けているプログラムの番号（プロセス ID）です。

<!-- /first-use -->

- 何も表示されなければ、どちらのポートも空いています。
- 何か表示されたら、そのポートは、すでにほかのプログラムが使っています。`OwningProcess` の番号を `Get-Process -Id 番号` で調べると、何のプログラムかが分かります。PostgreSQL がすでに入っているパソコンでは、5432 番に `postgres` が表示されます。**それは止めたり消したりしないでください**（ほかの用事で使っている物です）。この巻の練習では 5433 番を使うので、ぶつかりません。

> **ヒント:** 5433 番も使われていたら、5434 番のように、使われていない番号に読み替えてください。この巻のコマンドの `-p 5433` と、`postgresql.conf` の `port`（UNIT 04）を、同じ番号にそろえれば動きます。

### もう一歩: 実務に近い形

#### PostgreSQL の版と、サポートの期間

PostgreSQL は、**1年に1回、メジャー版**（17・18・19 のように、左の数が増える版）が出ます。メジャー版は、出てから**5年間**、直しの版（マイナー版：19.0 → 19.1 → 19.2 のように、右の数が増える版）が出ます。この巻では、2026-11-19 に出た **19.0** を使います。

| 版 | 最初に出た日 | 直しの版が出る最後の日（公式の表） |
|---|---|---|
| 19 | 2026-11-19 | 2031-11-19 |
| 18 | 2025-09-25 | 2030-11-14 |
| 17 | 2024-09-26 | 2029-11-08 |

- 新しく入れるなら、いちばん新しいメジャー版を選びます。いちばん長く直しの版が出るからです。
- マイナー版の更新は、セキュリティの直しを含むので、**出たらなるべく早く**入れます（UNIT 10）。PostgreSQL の公式のサイトの「Versioning Policy（版の決まり）」のページには、マイナー版は**少なくとも2か月に1回**出ること、出る予定の日は「minor release roadmap（マイナー版の予定表）」に載っていることが書かれています（2026-12-19 に確かめました）。

> **用語:** メジャー版・マイナー版（major / minor version：大きな変更を含む版と、直しだけの版。PostgreSQL では、19 がメジャー版、19.1 の「.1」がマイナー版。マイナー版の更新では、データの置き場所はそのまま使える）

#### インストーラー版と zip 版

Windows 用の PostgreSQL には、2つの配り方があります。

| 配り方 | 中身 | 向いている使い方 |
|---|---|---|
| インストーラー版（`.exe`） | 画面の指示に従うだけで、入れる・データの置き場所を作る・Windows サービスに登録する、までを全部してくれる | 手早く入れたいとき |
| **zip 版**（この巻） | プログラムのファイルだけ。データの置き場所とサービスは、自分でコマンドで作る | 何がどこにあるかを分かったうえで入れたいとき。会社の決まりで、インストーラーを使えないとき |

この巻では、zip 版を使います。手間は少し増えますが、**1つずつのコマンドが何をしているか**が分かるので、困ったときに自分で直せるようになるからです。インストーラー版で入れた場合も、UNIT 05 からの内容は同じです。

### よくあるエラーと読み方

#### エラー1: ポートがすでに使われている

すでに PostgreSQL が待ち受けているポートで、2つ目の PostgreSQL を起動しようとすると、起動に失敗します。練習用の PostgreSQL が 5433 番で動いている状態で、別のデータの置き場所から、同じ 5433 番で起動してみた時の、実際の表示です（`postgres.exe` を直接動かしたので、ログが画面に出ています）。

```text
2026-12-19 07:32:18.231 JST [36012] LOG:  PostgreSQL 19.0 on x86_64-windows, compiled by msvc-19.44.35230, 64-bit を起動しています
2026-12-19 07:32:18.305 JST [36012] LOG:  IPv6アドレス"::1"のbindに失敗しました: Only one usage of each socket address (protocol/network address/port) is normally permitted.
	
2026-12-19 07:32:18.305 JST [36012] ヒント:  すでに他にpostmasterがポート5433で稼動していませんか? 稼動していなければ数秒待ってから再試行してください。
2026-12-19 07:32:18.305 JST [36012] LOG:  IPv4アドレス"127.0.0.1"のbindに失敗しました: Only one usage of each socket address (protocol/network address/port) is normally permitted.
	
2026-12-19 07:32:18.305 JST [36012] ヒント:  すでに他にpostmasterがポート5433で稼動していませんか? 稼動していなければ数秒待ってから再試行してください。
2026-12-19 07:32:18.305 JST [36012] WARNING:  "localhost"に関する監視用ソケットを作成できませんでした
2026-12-19 07:32:18.306 JST [36012] FATAL:  TCP/IPソケットを作成できませんでした
2026-12-19 07:32:18.392 JST [36012] LOG:  データベースシステムはシャットダウンしました
```

- `bindに失敗しました` の bind（バインド）は、「この窓口（アドレスとポート）を、自分の物として開ける」操作です。英語の部分 `Only one usage of each socket address … is normally permitted` は、Windows の言葉で「1つの窓口は、ふつう1つのプログラムしか使えません」という意味です。
- `ヒント:` に、PostgreSQL からの案内として「すでに他に postmaster（PostgreSQL のサーバーのプログラム）が、ポート 5433 で動いていませんか？」と出ています。そのとおりの原因です。
- `FATAL:`（致命的）は、「これ以上続けられないので止まります」という意味です。最後の行のとおり、起動をあきらめて止まりました。
- **直し方:** この単元の「まず動かす最小コード」の `Get-NetTCPConnection` で、そのポートを使っているプログラムを調べます。ほかの用事の PostgreSQL なら、そちらは止めずに、自分のほうの `postgresql.conf` の `port`（UNIT 04）を、空いている番号に変えます。

#### エラー2: 「つながらない」の原因は、4つの情報のどれか

PostgreSQL につながらないときは、4つの情報（ホスト・ポート・ロール・データベース）と、パスワードを、1つずつ確かめます。それぞれが違うときのエラーは、UNIT 05・UNIT 07 で実際に出して読みます。

### RustNote ではここで使う

- RustNote（Windows 版）は、環境変数 `DATABASE_URL` に、4つの情報を1行で書きます（第19巻）。
- 書き方は `postgres://ロール@ホスト:ポート/データベース` です。練習では `postgres://rustnote@localhost:5433/rustnote`、仮想サーバーでは `postgres://rustnote@localhost:5432/rustnote` になります。
- パスワードは URL に入れず、別の環境変数 `DATABASE_PASSWORD` で渡します（第19巻・第22巻）。

### 練習問題

1. たとえ話の表を見ないで、「受付係」「窓口の番号」「棚の区画」「名札」が、PostgreSQL の何にあたるかを書いてください。
2. 次の `DATABASE_URL` の、ホスト・ポート・ロール・データベースはそれぞれ何ですか。`postgres://report@db01:6000/sales`
3. Turso から PostgreSQL に変えると、自分でしなければならなくなる仕事を3つ挙げてください。

### 解答と解説

1. 受付係 = サーバーのプログラム（`postgres.exe`）、窓口の番号 = ポート番号、棚の区画 = データベース、名札 = ロール。
2. ホストは `db01`（コンピューターの名前）、ポートは `6000`、ロールは `report`、データベースは `sales` です。`ロール@ホスト:ポート/データベース` の順に並んでいます。
3. たとえば、「DB のプログラムを入れる」「起動したら自動で動くようにする」「バックアップを取る」「新しい版に入れ替える」「つなげる場所を絞る」のうちの3つ。Turso ではサービスの会社がしていた仕事です。

### まとめ

- PostgreSQL は、サーバーのプログラム（`postgres.exe`）・データの置き場所（`D:\PostgreSQL\data`）・つなぐ道具（`psql` やアプリ）の3つでできている。
- つなぐには、ホスト・ポート・ロール・データベースの4つと、パスワードが要る。
- Turso がしてくれていた「入れる・動かす・守る・残す・新しくする」を、Windows 版では自分でする。この巻で、その全部を練習する。

## UNIT 02: zip 版を手に入れて置く

### この単元のゴール

- PostgreSQL の zip 版を、公式の配布元（EDB）から取ってこられる。仮想サーバーがインターネットにつながらないときの運び方を説明できる
- 取ってきたファイルが壊れていないか・すり替えられていないかを、**SHA-256 の指紋**で確かめられる
- zip を展開して `D:\PostgreSQL\19` に置き、`psql` などのコマンドを、フォルダの名前を書かずに呼べるようにできる（PATH）
- zip 版を動かすのに必要な「Visual C++ の部品」が、仮想サーバーに入っているかを確かめられる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 200" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-0201" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="40" width="150" height="110" rx="10" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="95" y="80" font-size="28" text-anchor="middle">🏭</text>
<text x="95" y="108" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">メーカー</text>
<text x="95" y="128" font-size="11" fill="#475569" text-anchor="middle">EDB の配布ページ</text>
<rect x="210" y="40" width="150" height="110" rx="10" fill="#ffffff" stroke="#f97316" stroke-width="2"/>
<text x="285" y="80" font-size="28" text-anchor="middle">📦</text>
<text x="285" y="108" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">届いた荷物</text>
<text x="285" y="128" font-size="11" fill="#475569" text-anchor="middle">zip ファイル</text>
<rect x="400" y="40" width="150" height="110" rx="10" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="475" y="80" font-size="28" text-anchor="middle">🔍</text>
<text x="475" y="108" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">封印の番号を見比べる</text>
<text x="475" y="128" font-size="11" fill="#475569" text-anchor="middle">SHA-256 の指紋</text>
<rect x="590" y="40" width="110" height="110" rx="10" fill="#ffffff" stroke="#64748b" stroke-width="2"/>
<text x="645" y="80" font-size="28" text-anchor="middle">🗄️</text>
<text x="645" y="108" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">棚に並べる</text>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="645" y="128" font-size="11" fill="#475569" text-anchor="middle">D:\PostgreSQL\19</text>
<line x1="170" y1="95" x2="206" y2="95" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0201)"/>
<line x1="360" y1="95" x2="396" y2="95" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0201)"/>
<line x1="550" y1="95" x2="586" y2="95" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0201)"/>
<text x="360" y="182" font-size="12" fill="#475569" text-anchor="middle">番号が1文字でも違ったら、開けずにメーカーへ問い合わせる（ファイルを取り直す）</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-4: たとえ話の絵。荷物の封印の番号を、メーカーが公表している番号と見比べてから開ける</div>
</div>

大事な部品を、メーカーから**宅配便**で取り寄せる場面を考えます。

- メーカーは、荷物ごとに**封印の番号**を公表しています。荷物の封印に書かれた番号と、メーカーが公表している番号が同じなら、途中で開けられたり、すり替えられたりしていないと分かります。
- 番号が1文字でも違ったら、その荷物は開けずに、取り寄せ直します。
- 番号が合ったら、荷物を開けて、決めた**棚**に並べます。

| 宅配便 | この単元 |
|---|---|
| メーカー | EDB（PostgreSQL の Windows 版を配っている会社） |
| 荷物 | `postgresql-19.0-4-windows-x64-binaries.zip` |
| メーカーが公表している封印の番号 | 配布ページにある `.sha256` のファイルの中身 |
| 荷物の封印の番号を読む | `Get-FileHash`（ファイルの SHA-256 の指紋を計算する） |
| 棚に並べる | 展開して `D:\PostgreSQL\19` に置く |

> **用語:** SHA-256（シャー・ニゴロ：ファイルの中身から計算する、64 文字の「指紋」。中身が1バイトでも違うと、まったく別の指紋になる。同じ指紋になる別のファイルを作ることは、事実上できない）

### 図で理解する

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 230" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-0202" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="30" width="200" height="80" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="120" y="56" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="middle">開発用のパソコン</text>
<text x="120" y="76" font-size="11" fill="#1d4ed8" text-anchor="middle">インターネットから取る</text>
<text x="120" y="96" font-size="11" fill="#1d4ed8" text-anchor="middle">zip と .sha256</text>
<rect x="260" y="30" width="200" height="80" rx="8" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="360" y="56" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">運ぶ</text>
<text x="360" y="76" font-size="11" fill="#c2410c" text-anchor="middle">リモートデスクトップの</text>
<text x="360" y="96" font-size="11" fill="#c2410c" text-anchor="middle">コピー・社内の共有フォルダ</text>
<rect x="500" y="30" width="200" height="80" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="600" y="56" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">仮想サーバー</text>
<text x="600" y="76" font-size="11" fill="#047857" text-anchor="middle">指紋を確かめてから</text>
<text x="600" y="96" font-size="11" fill="#047857" text-anchor="middle">展開して置く</text>
<line x1="220" y1="70" x2="256" y2="70" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0202)"/>
<line x1="460" y1="70" x2="496" y2="70" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0202)"/>
<rect x="500" y="130" width="200" height="84" rx="8" fill="#ffffff" stroke="#64748b"/>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="600" y="152" font-size="11" fill="#0f172a" text-anchor="middle">D:\PostgreSQL\</text>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="600" y="170" font-size="11" fill="#0f172a" text-anchor="middle">├ 19\（プログラム）</text>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="600" y="188" font-size="11" fill="#0f172a" text-anchor="middle">├ data\（データ：UNIT 03）</text>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="600" y="206" font-size="11" fill="#0f172a" text-anchor="middle">└ backup\（UNIT 09）</text>
<text x="240" y="160" font-size="11" fill="#475569" text-anchor="middle">仮想サーバーが直接インターネットにつながるなら、</text>
<text x="240" y="178" font-size="11" fill="#475569" text-anchor="middle">仮想サーバーで直接取ってもよい。</text>
<text x="240" y="196" font-size="11" fill="#475569" text-anchor="middle">どちらの場合も、指紋は「置く場所」で確かめる</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-5: 取ってくる・運ぶ・確かめて置く。プログラムとデータは、別のフォルダに分ける</div>
</div>

- **プログラム**（`D:\PostgreSQL\19`）と**データ**（`D:\PostgreSQL\data`）を、別のフォルダに分けるのが大事です。版を上げるとき（UNIT 10）、プログラムのフォルダだけを入れ替えられるからです。
- フォルダの名前に**版の番号（19）**を入れておくと、メジャー版を上げるときに、古い版（`19`）と新しい版（`20`）を並べて置けます。

### まず動かす最小コード

#### 手順1: ファイルを取ってくる

ブラウザで、EDB の「PostgreSQL Binaries（プログラムのファイル）」のページ <https://www.enterprisedb.com/download-postgresql-binaries> を開きます。表の **19.0** の行の **Windows x86-64** の列にある「Download」が zip のファイル、その横の「checksum」が、SHA-256 の指紋を書いた `.sha256` のファイルです。

> **注意:** 仮想サーバーは、ほとんどが x64（x86-64）の CPU です。開発用のパソコンが ARM64（Snapdragon など）でも、**仮想サーバーに置くのは x64 版**です。この教材の開発用のパソコン（ARM64）でも、Windows の x64 のエミュレーション（x64 のプログラムを、まねをして動かすしくみ）で、同じ x64 版が動きました。

PowerShell で取ってくることもできます。Windows には、ファイルを取ってくるコマンド `curl.exe` が最初から入っています。zip（約 65 MB）と `.sha256` を、今いるフォルダに保存します。

```powershell
# 保存するフォルダを作って移る（-Force: すでにあってもエラーにしない）
New-Item -ItemType Directory -Force D:\PostgreSQL\download | Out-Null
cd D:\PostgreSQL\download
curl.exe -L -O https://get.enterprisedb.com/postgresql/postgresql-19.0-4-windows-x64-binaries.zip
curl.exe -L -O https://get.enterprisedb.com/postgresql/postgresql-19.0-4-windows-x64-binaries.zip.sha256
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`curl.exe`**（Windows のコマンド）: インターネットから、ファイルを取ってくる（ダウンロードする）コマンド。Windows 10 から、最初から入っています。PowerShell では `curl` と書くと別のコマンド（`Invoke-WebRequest`）になることがあるので、`.exe` まで書きます。
> - **`curl.exe -L`**（Windows のコマンド）: `-L` は「別の場所へ案内されたら（リダイレクトされたら）、そちらへついていく」指定です。配布ページは、別の場所へ案内することが多いので付けておきます。
> - **`curl.exe -O`**（Windows のコマンド）: `-O`（大文字のオー）は「URL の最後の名前のまま、今いるフォルダに保存する」指定です。
> - **`| Out-Null`**（PowerShell）: コマンドの結果の表示を捨てる指定です。`New-Item` が作ったフォルダの情報を、画面に出さないために使います。

<!-- /first-use -->

`.sha256` を取ってきたときの、実際の表示です。`curl.exe` は、進み具合の表（何バイト受け取ったか）を表示します。zip のときも同じ形で、数字が大きくなります。

```text
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

  0      0   0      0   0      0      0      0                              0
100    109 100    109   0      0    195      0                              0
100    109 100    109   0      0    195      0                              0
100    109 100    109   0      0    194      0                              0
```

- いちばん左の `100` は「100% 受け取った」、次の `109` は「全部で 109 バイト」という意味です。

> **ヒント:** 仮想サーバーが、会社の決まりでインターネットにつながらないことがあります。そのときは、開発用のパソコンで2つのファイルを取ってきて、**リモートデスクトップのコピーと貼り付け**か、**社内の共有フォルダ**で、仮想サーバーへ運びます（第17巻 UNIT 05）。指紋の確かめ（手順2）は、運んだ後に、仮想サーバーで行います。

#### 手順2: 指紋（SHA-256）を見比べる

```powershell
Get-Content .\postgresql-19.0-4-windows-x64-binaries.zip.sha256
Get-FileHash .\postgresql-19.0-4-windows-x64-binaries.zip -Algorithm SHA256
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Get-FileHash`**（PowerShell）: ファイルの中身から「指紋」（ハッシュ）を計算して表示するコマンド。
> - **`-Algorithm SHA256`**（PowerShell）: `Get-FileHash` で使う計算の方法を、SHA-256 にする指定です（何も書かなくても SHA-256 ですが、はっきり書いておきます）。

<!-- /first-use -->

実際の表示です（`Path` の行は、ファイルを置いたフォルダによって変わります）。

```text
f46b3a4e94a932a3627e0ebc88935a13ed61cee9f6c476b6860635a76eb37e80  postgresql-19.0-4-windows-x64-binaries.zip


Algorithm : SHA256
Hash      : F46B3A4E94A932A3627E0EBC88935A13ED61CEE9F6C476B6860635A76EB37E80
Path      : D:\claude-tmp\pgdl\postgresql-19.0-4-windows-x64-binaries.zip
```

- 1行目が、EDB が公表している指紋（`.sha256` の中身）です。
- `Hash` の行が、手元のファイルから計算した指紋です。大文字・小文字の違いはありますが、**64 文字が全部同じ**です。ファイルは壊れていません。

目で64文字を見比べるのは大変なので、PowerShell に比べてもらうこともできます。

```powershell
$expected = (Get-Content .\postgresql-19.0-4-windows-x64-binaries.zip.sha256).Split(" ")[0]
$actual = (Get-FileHash .\postgresql-19.0-4-windows-x64-binaries.zip -Algorithm SHA256).Hash
$actual -eq $expected
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`$変数 = …`**（PowerShell）: `$expected = …` のように、`$` で始まる名前に、値を入れておく（変数）書き方です。
> - **`.Split(" ")[0]`**（PowerShell）: 文字列を、空白のところで切り分けて（`Split`）、いちばん最初の部分（`[0]`）を取り出します。`.sha256` の中身の「指紋 ファイル名」から、指紋だけを取り出しています。
> - **`(…).Hash`**（PowerShell）: かっこの中のコマンドの結果から、`Hash` という項目だけを取り出す書き方です。
> - **`-eq`**（PowerShell）: 左と右が等しいかを比べ、等しければ `True`、違えば `False` を返します。文字列のときは、大文字と小文字を区別しません。

<!-- /first-use -->

```text
True
```

- `True`（正しい）と出れば、指紋は同じです。`False` と出たら、ファイルを消して、取り直します。

#### 手順3: Visual C++ の部品があるかを確かめる

zip 版の PostgreSQL は、マイクロソフトの **Visual C++ 再頒布可能パッケージ**（Visual C++ で作られたプログラムが動くのに要る部品）を使います。この教材の開発用のパソコンで、`postgres.exe` が使う部品（DLL）を調べたところ、`VCRUNTIME140.dll` が含まれていました。zip の中には、この部品は入っていません。

```powershell
Test-Path C:\Windows\System32\vcruntime140.dll
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Test-Path`**（PowerShell）: 指定したファイルやフォルダが、あるかどうかを調べるコマンド。あれば `True`、無ければ `False` を返します。
> - **DLL**（Windows）: いくつものプログラムが共通で使う、部品のファイル（拡張子が `.dll`）。プログラムを起動したときに、Windows が探して読み込みます。

<!-- /first-use -->

- `True` なら、入っています。開発用のパソコンでは `True` でした。
- `False` なら、マイクロソフトの公式のページ「最新の Microsoft Visual C++ 再頒布可能パッケージ」から、**x64 用**の `vc_redist.x64.exe` を取ってきて入れます（管理者の権限が要るので、第17巻で決めた担当の人に頼みます）。入っていないと、`postgres.exe` を起動したときに「VCRUNTIME140.dll が見つからない」という意味の画面が出て、動きません。

> **注意:** インストーラー版の PostgreSQL は、この部品も一緒に入れてくれます。zip 版では、自分で確かめる必要があります。

#### 手順4: 展開して、決めた場所に置く

```powershell
# zip を展開する。中に pgsql というフォルダが1つ入っている
Expand-Archive -Path .\postgresql-19.0-4-windows-x64-binaries.zip -DestinationPath D:\PostgreSQL\tmp
# pgsql を、版の番号の名前（19）に変えて、D:\PostgreSQL の下に移す
Move-Item D:\PostgreSQL\tmp\pgsql D:\PostgreSQL\19
Remove-Item D:\PostgreSQL\tmp
Get-ChildItem D:\PostgreSQL\19
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Expand-Archive`**（PowerShell）: zip ファイルを展開する（中のファイルを取り出す）コマンド。`-Path` に zip を、`-DestinationPath` に取り出す先のフォルダを書きます。
> - **`Move-Item`**（PowerShell）: ファイルやフォルダを、別の場所（別の名前）へ移すコマンド。`Move-Item 元 先` の順に書きます。
> - **`Remove-Item`**（PowerShell）: ファイルやフォルダを消すコマンド。ここでは、空になった `tmp` フォルダを消しています。

<!-- /first-use -->

展開には時間がかかります。この教材の開発用のパソコンでは、`Expand-Archive` に **5分以上**かかりました（zip の中に、ファイルが 4491 個あるためです）。終わるまで、PowerShell の窓を閉じずに待ちます。

`Get-ChildItem` の実際の表示です。

```text
    ディレクトリ: D:\PostgreSQL\19

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        2026/12/19      6:37                StackBuilder
d-----        2026/12/19      6:37                bin
d-----        2026/12/19      6:38                doc
d-----        2026/12/19      6:39                include
d-----        2026/12/19      6:40                lib
d-----        2026/12/19      6:41                share
-a----        2026/12/09     11:34          29552 commandlinetools_3rd_party_licenses.txt
-a----        2026/12/09     11:34           1388 server_license.txt
-a----        2026/12/09     11:34           4178 StackBuilder_3rd_party_licenses.txt
```

| フォルダ | 中身 |
|---|---|
| `bin` | コマンドのプログラム（`postgres.exe`・`initdb.exe`・`pg_ctl.exe`・`psql.exe`・`pg_dump.exe` など）と、それが使う部品（DLL） |
| `lib` | 追加の機能の部品 |
| `share` | 文字の決まり（ロケール）や、時刻の地域の表、メッセージの日本語訳など |
| `doc` | 説明書 |
| `include` | C 言語で PostgreSQL の機能を作るときに使うファイル（この教材では使わない） |
| `StackBuilder` | 追加の道具を入れる道具（この教材では使わない） |

#### 手順5: コマンドの場所を PATH に足す

このままでは、`psql` と打っても、Windows は `D:\PostgreSQL\19\bin` の中を探してくれません。実際に試すと、次のエラーになります。

```text
用語 'psql' は、コマンドレット、関数、スクリプト ファイル、または操作可能なプログラムの名前として認識されません。名前が正しく記述されていることを確認し、パスが含まれている場合はそのパスが正しいことを確認してから、再試行してください。
```

コマンドを探す場所の一覧（**PATH**）に、`D:\PostgreSQL\19\bin` を足します。まずは、**今開いている PowerShell の窓の中だけ**で足して、試します。

```powershell
$env:Path = "D:\PostgreSQL\19\bin;" + $env:Path
Get-Command psql, pg_ctl, initdb | Select-Object Name, Source
psql --version
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`$env:Path`**（PowerShell）: 環境変数 `Path`（コマンドを探すフォルダの一覧。`;` で区切る）を読んだり書いたりする書き方。ここで書きかえた物は、この PowerShell の窓を閉じると元に戻ります。
> - **`Get-Command`**（PowerShell）: コマンドが、どこにあるプログラムなのかを調べるコマンド。`Source` の列に、プログラムのファイルの場所が出ます。
> - **`psql --version`**（PostgreSQL のコマンド）: `psql` の版を表示します。入れた版のプログラムが呼ばれているかを確かめるのに使います。

<!-- /first-use -->

```text
Name       Source
----       ------
psql.exe   D:\PostgreSQL\19\bin\psql.exe
pg_ctl.exe D:\PostgreSQL\19\bin\pg_ctl.exe
initdb.exe D:\PostgreSQL\19\bin\initdb.exe

psql (PostgreSQL) 19.0
```

- `Source` が、すべて `D:\PostgreSQL\19\bin` の中を指しています。ほかの場所に古い PostgreSQL が入っていても、先に足した `D:\PostgreSQL\19\bin` が先に見つかります。

### もう一歩: 実務に近い形

#### 仮想サーバーでは、PATH をずっと有効にする

`$env:Path` で足した物は、窓を閉じると消えます。仮想サーバーでは、**すべての利用者・すべての窓**で有効になるように、Windows の設定に書き込みます。管理者の権限が要るので、「管理者として実行」した PowerShell で行います（この教材の開発用のパソコンでは実行していません）。

```powershell
# 今の、コンピューター全体（Machine）の Path を読む
$machinePath = [Environment]::GetEnvironmentVariable("Path", "Machine")
# 最後に D:\PostgreSQL\19\bin を足して、書き戻す（管理者の権限が要る）
[Environment]::SetEnvironmentVariable("Path", $machinePath + ";D:\PostgreSQL\19\bin", "Machine")
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`[Environment]::GetEnvironmentVariable()`**（PowerShell）: Windows に保存されている環境変数を読みます。2つ目の引数が `"Machine"` ならコンピューター全体の物、`"User"` なら今の利用者の物を読みます。
> - **`[Environment]::SetEnvironmentVariable()`**（PowerShell）: Windows に環境変数を保存します。`"Machine"` に書くには、管理者の権限が要ります。書いた後に**新しく開いた**窓から有効になります。

<!-- /first-use -->

- 書いた後に開いた PowerShell の窓で、`psql --version` が `psql (PostgreSQL) 19.0` と表示されれば成功です。
- 画面で設定するときは、「システムのプロパティ」→「環境変数」→「システム環境変数」の `Path` に、`D:\PostgreSQL\19\bin` を足します。

> **注意:** RustNote（第19巻〜）は、PATH を使いません。PATH は、人が `psql` などのコマンドを打つときの手間を減らすためだけの物です。

### よくあるエラーと読み方

#### エラー1: 指紋が合わない（`False`）

ダウンロードの途中で通信が切れて、ファイルが途中までしか無いときによく起きます。`(Get-Item ファイル).Length` でファイルの大きさを調べると、正しいファイル（`68540492` バイト）より小さくなっています。

- **直し方:** ファイルを消して、取り直します。何度取り直しても合わないときは、取ってきた URL（版の番号）と、`.sha256` の版の番号が同じかを確かめます。

#### エラー2: `Move-Item` で「既に存在します」

`D:\PostgreSQL\19` が、すでにあるときに起きます（前に一度展開したときなど）。

- **直し方:** 中身を確かめてから、古いほうを消すか、別の名前に変えてから、もう一度 `Move-Item` します。データの置き場所（`D:\PostgreSQL\data`）は、絶対に消さないでください。

### RustNote ではここで使う

- RustNote 自体は、PostgreSQL のプログラムのフォルダを使いません。RustNote は、ネットワーク（localhost）越しに PostgreSQL につなぐだけです（第19巻）。
- バックアップ（UNIT 09）の自動の仕組みで、`D:\PostgreSQL\19\bin\pg_dump.exe` を、フォルダの名前つきで呼びます。

### 練習問題

1. 指紋（SHA-256）を確かめる目的を、2つ書いてください。
2. プログラム（`D:\PostgreSQL\19`）とデータ（`D:\PostgreSQL\data`）を、別のフォルダに分ける理由は何ですか。
3. `$env:Path = "D:\PostgreSQL\19\bin;" + $env:Path` と、`[Environment]::SetEnvironmentVariable("Path", …, "Machine")` の違いを説明してください。

### 解答と解説

1. 「ダウンロードの途中で壊れていないか」と、「途中で、悪い人の作った別のファイルにすり替えられていないか」を確かめるためです。どちらの場合も、指紋が変わります。
2. 版を上げるときに、プログラムのフォルダだけを入れ替えられるからです（UNIT 10）。データのフォルダは、版を上げても残します。
3. `$env:Path` は、今の PowerShell の窓の中だけの変更で、窓を閉じると消えます。`SetEnvironmentVariable(…, "Machine")` は Windows の設定に保存するので、その後に開いた、すべての利用者の窓で有効です（管理者の権限が要ります）。

### まとめ

- zip 版は、EDB の配布ページから取る。仮想サーバーには x64 版を置く。
- `.sha256` と `Get-FileHash` で、指紋が同じかを確かめてから展開する。
- `postgres.exe` は Visual C++ の部品（`VCRUNTIME140.dll`）を使う。無ければ `vc_redist.x64.exe` を入れる。
- `D:\PostgreSQL\19` にプログラムを置き、`bin` を PATH に足す。

## UNIT 03: `initdb` でデータの置き場所を作る

### この単元のゴール

- `initdb` が何をするコマンドかを説明でき、自分で決めたオプション（文字コード・並べ方・パスワードの方式）で、データの置き場所を作れる
- `initdb` の表示を1行ずつ読み、できたフォルダとファイルの役割を説明できる
- 管理者（`postgres`）のパスワードを、画面にもコマンドの履歴にも残さずに渡せる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 190" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<rect x="20" y="20" width="680" height="150" rx="12" fill="#fefce8" stroke="#ca8a04" stroke-width="2"/>
<text x="360" y="46" font-size="14" font-weight="700" fill="#854d0e" text-anchor="middle">新しい倉庫を建てるときに、最初に決めること（後から変えにくい）</text>
<rect x="40" y="64" width="150" height="88" rx="8" fill="#ffffff" stroke="#ca8a04"/>
<text x="115" y="92" font-size="24" text-anchor="middle">🔤</text>
<text x="115" y="118" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">ラベルの文字</text>
<text x="115" y="138" font-size="11" fill="#475569" text-anchor="middle">-E UTF8</text>
<rect x="205" y="64" width="150" height="88" rx="8" fill="#ffffff" stroke="#ca8a04"/>
<text x="280" y="92" font-size="24" text-anchor="middle">🔢</text>
<text x="280" y="118" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">並べる順番の決まり</text>
<text x="280" y="138" font-size="11" fill="#475569" text-anchor="middle">--locale-provider</text>
<rect x="370" y="64" width="150" height="88" rx="8" fill="#ffffff" stroke="#ca8a04"/>
<text x="445" y="92" font-size="24" text-anchor="middle">🔑</text>
<text x="445" y="118" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">合言葉の確かめ方</text>
<text x="445" y="138" font-size="11" fill="#475569" text-anchor="middle">-A scram-sha-256</text>
<rect x="535" y="64" width="150" height="88" rx="8" fill="#ffffff" stroke="#ca8a04"/>
<text x="610" y="92" font-size="24" text-anchor="middle">🧑‍💼</text>
<text x="610" y="118" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">倉庫長の名札</text>
<text x="610" y="138" font-size="11" fill="#475569" text-anchor="middle">-U postgres</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-6: たとえ話の絵。倉庫を建てるときに決めたことは、建てた後には変えにくい</div>
</div>

UNIT 01 の倉庫のたとえの続きです。`initdb` は、**空き地に新しい倉庫を建てる**ことにあたります。建てるときに、次のことを決めます。

- 棚のラベルに、どの**文字**を使うか（日本語も絵文字も書ける文字にするか）
- 品物を名前で並べるときの**順番の決まり**
- 配達の人の**合言葉**を、どうやって確かめるか
- 倉庫長（何でもできる管理者）の**名札**と合言葉

建てた後で、ラベルの文字や順番の決まりを変えるのは大変です（全部の品物を、別の倉庫へ移し替えることになります）。だから、**最初によく考えて**決めます。

### 図で理解する

この巻で使う `initdb` のコマンドと、それぞれのオプションの意味です。

```powershell
initdb -D D:\PostgreSQL\data -U postgres -E UTF8 --locale-provider=builtin --builtin-locale=C.UTF-8 -A scram-sha-256 --pwfile=D:\PostgreSQL\pw.txt
```

| オプション | 意味 | この巻で選んだ理由 |
|---|---|---|
| `-D D:\PostgreSQL\data` | データの置き場所のフォルダ。無ければ作る | 第17巻で決めたフォルダ |
| `-U postgres` | 管理者のロールの名前 | いちばんよく使われる名前。説明書やエラーの説明を探しやすい |
| `-E UTF8` | 文字コード（文字を数で表す決まり） | 日本語・絵文字を含む、世界中の文字を入れられる。Rust の文字列も UTF-8 |
| `--locale-provider=builtin` | 並べる順番や、大文字・小文字の決まりを、PostgreSQL に入っている物（builtin）で決める | Windows の設定に左右されず、どのコンピューターでも同じになる |
| `--builtin-locale=C.UTF-8` | builtin の中の、どの決まりを使うか | 文字コードの番号の順で並べる。速く、版を上げても順番が変わらない |
| `-A scram-sha-256` | パスワードの確かめ方 | パスワードそのものを通信に流さない、今いちばん安全な方式 |
| `--pwfile=…` | 管理者のパスワードを、ファイルから読む | 画面にもコマンドの履歴にも、パスワードを残さない |

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`initdb`**（PostgreSQL のコマンド）: PostgreSQL の、データの置き場所（クラスタ）を新しく作るコマンド。最初に1回だけ使います。
> - **`initdb -D`**（PostgreSQL のコマンド）: 作るフォルダを指定します。フォルダが無ければ作り、あっても空でなければ止まります（大事なデータを上書きしないため）。
> - **`initdb -U`**（PostgreSQL のコマンド）: 管理者（スーパーユーザー）のロールの名前を決めます。
> - **`initdb -E`**（PostgreSQL のコマンド）: データベースの文字コードを決めます。`UTF8` にします。
> - **`--locale-provider=builtin`**（PostgreSQL のコマンド）: 文字の並べ方・大文字と小文字の決まり（ロケール）を、PostgreSQL に組み込まれた物から選ぶ指定です。PostgreSQL 17 からある方式です。
> - **`--builtin-locale=C.UTF-8`**（PostgreSQL のコマンド）: builtin の中から、`C.UTF-8`（文字の番号の順に並べる。大文字・小文字の変換は Unicode の決まりどおり）を選びます。
> - **`initdb -A`**（PostgreSQL のコマンド）: つないで来た人を、どの方法で確かめるかの既定を決めます（`pg_hba.conf` に書かれる。UNIT 07）。
> - **`--pwfile`**（PostgreSQL のコマンド）: 管理者のパスワードを、指定したファイルの1行目から読みます。

<!-- /first-use -->

> **用語:** 文字コード（エンコーディング：文字を、コンピューターが扱える数に置きかえる決まり。UTF-8 は、世界中の文字を表せる決まりで、今いちばん広く使われている。Windows の日本語の古い決まりは Shift_JIS（CP932））

<!-- -->

> **用語:** ロケール（locale：言語や地域ごとの決まり。文字を並べる順番、大文字・小文字の変え方、数や日付の書き方など）

<!-- -->

> **用語:** scram-sha-256（スクラム・シャー・ニゴロ：パスワードを確かめる方式の1つ。パスワードそのものではなく、パスワードから計算した値をやりとりするので、通信を盗み見られても、パスワードは分からない。保存も、パスワードそのものではなく計算した値で行う）

### まず動かす最小コード

#### 手順1: 管理者のパスワードを、一時的なファイルに書く

管理者（`postgres`）のパスワードは、長く、推測されにくい物にします。ここでは、PowerShell に、ランダムな 32 文字を作ってもらいます。

```powershell
# ランダムな 32 文字（英小文字と数字）を作る
$pw = [guid]::NewGuid().ToString("N")
# 一時的なファイルに書く（initdb が読んだら、すぐ消す）
[System.IO.File]::WriteAllText("D:\PostgreSQL\pw.txt", $pw + "`n")
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`[guid]::NewGuid()`**（PowerShell）: 世界中でほぼ重ならない、ランダムな番号（GUID）を作ります。`.ToString("N")` で、区切りの `-` が無い 32 文字（0〜9 と a〜f）にします。
> - **`[System.IO.File]::WriteAllText()`**（PowerShell）: 文字列を、そのままファイルに書き込みます。PowerShell の `Set-Content` と違い、文字コードを UTF-8（BOM（ファイルの先頭の目印）なし）で書くので、PowerShell 以外のプログラムでも読みやすい形になります。
> - **`` `n ``**（PowerShell）: PowerShell の文字列の中で、改行を表す書き方です（`` ` ``（バッククォート）と `n`）。

<!-- /first-use -->

> **注意:** このパスワードは、**会社のパスワードの管理の道具（パスワードの金庫）に、必ず保存してください**。`$pw` と打つと表示されます。表示したら、画面を閉じる前に保存し、だれかに見られないようにします。管理者のパスワードを忘れると、データベースの管理ができなくなります（直す方法はありますが、手間がかかります）。

#### 手順2: `initdb` を動かす

```powershell
initdb -D D:\PostgreSQL\data -U postgres -E UTF8 --locale-provider=builtin --builtin-locale=C.UTF-8 -A scram-sha-256 --pwfile=D:\PostgreSQL\pw.txt
# 読み終わったので、パスワードを書いたファイルを消す
Remove-Item D:\PostgreSQL\pw.txt
```

実際の表示です（パソコンの利用者の名前は「ユーザー名」に置き換えています）。

```text
データベースシステム内のファイルの所有者はユーザー"ユーザー名"となります。
このユーザーをサーバープロセスの所有者とする必要があります。

データベースクラスタは以下のロケール構成で初期化されます。
  ロケールプロバイダ:builtin
  デフォルト照合順序:C.UTF-8
  LC_COLLATE:  Japanese_Japan.932
  LC_CTYPE:    Japanese_Japan.932
  LC_MESSAGES: Japanese_Japan.932
  LC_MONETARY: Japanese_Japan.932
  LC_NUMERIC:  Japanese_Japan.932
  LC_TIME:     Japanese_Japan.932
initdb: ロケール"Japanese_Japan.932"用の適切なテキスト検索設定が見つかりませんでした
デフォルトのテキスト検索構成は simple に設定されます。

データページのチェックサムは有効です。

ディレクトリD:/PostgreSQL/dataを作成しています ... ok
サブディレクトリを作成しています ... ok
動的共有メモリの実装を選択しています ... windows
デフォルトの"max_connections"を選択しています ... 100
デフォルトの"shared_buffers"を選択しています ... 128MB
デフォルトの時間帯を選択しています ... Asia/Tokyo
設定ファイルを作成しています ... ok
ブートストラップスクリプトを実行しています ... ok
ブートストラップ後の初期化を実行しています ... ok
データをディスクに同期しています ... ok

成功しました。以下のようにしてデータベースサーバーを起動できます:

    ^"D^:^\PostgreSQL^\19^\bin^\pg^_ctl^" -D ^"D^:^\PostgreSQL^\data^" -l ログファイル start
```

#### ▼ 表示を1行ずつ分解して解説

##### 解説1: ファイルの持ち主

- 「ファイルの所有者はユーザー"ユーザー名"となります。このユーザーをサーバープロセスの所有者とする必要があります」は、「データのファイルは、今 `initdb` を動かしている Windows の利用者の物になります。PostgreSQL のサーバーも、この利用者（か、同じファイルを読み書きできる利用者）で動かしてください」という意味です。
- 開発用のパソコンでは、自分の利用者のまま動かすので、このままで大丈夫です。仮想サーバーで Windows サービスにするとき（UNIT 04）は、サービスの利用者（`NETWORK SERVICE`）に、このフォルダを読み書きする許可を与えます。

##### 解説2: ロケール

- `ロケールプロバイダ:builtin`・`デフォルト照合順序:C.UTF-8` は、オプションで指定したとおりです。**並べる順番**（照合順序）は、Windows の設定ではなく、PostgreSQL に入っている `C.UTF-8` で決まります。
- その下の `LC_COLLATE: Japanese_Japan.932` などの6行は、Windows の「日本語（日本）」の設定から、そのまま決まった物です。`LC_MESSAGES`（メッセージの言葉）が日本語なので、このあとの表示やエラーも日本語で出ます（UNIT 08 で、ログのために変えます）。
- 「適切なテキスト検索設定が見つかりませんでした」「simple に設定されます」は、全文検索（文章の中から単語を探す機能）の言葉の設定が、日本語向けには無いので、いちばん簡単な設定にした、という知らせです。RustNote は全文検索の機能を使わないので、気にしなくて大丈夫です（RustNote の検索は `ILIKE` を使います。第19巻）。

##### 解説3: チェックサムと、作られた物

- 「データページのチェックサムは有効です」は、データを書き込むときに小さな指紋（チェックサム）も一緒に書き、読むときに確かめる機能が ON になった、という意味です。ディスクの故障などでデータが壊れたら、気づけます。PostgreSQL 18 から、既定で ON です。
- `max_connections`（同時につなげる数の上限）は 100、`shared_buffers`（データを置いておくメモリの大きさ）は 128MB に決まりました。どちらも、あとで変えられます（UNIT 08）。
- `デフォルトの時間帯 … Asia/Tokyo` は、Windows の時刻の地域の設定から決まりました。日時は日本の時刻で表示されます。

##### 解説4: 最後の行の `^`

- 最後の行は「こう打てば起動できます」という案内です。`^"D^:^\…` のように `^` がたくさん付いているのは、昔からある「コマンドプロンプト」（`cmd.exe`）で、記号をそのままの意味で使うための書き方です。PowerShell では `^` は要りません。PowerShell で打つときは、UNIT 04 の書き方を使います。

#### 作られたフォルダとファイル

```powershell
Get-ChildItem D:\PostgreSQL\data | Select-Object Mode, Name
```

```text
Mode   Name
----   ----
d----- pg_wal
d----- global
d----- pg_commit_ts
d----- pg_dynshmem
d----- pg_notify
d----- pg_serial
d----- pg_snapshots
d----- pg_subtrans
d----- pg_twophase
d----- pg_multixact
d----- base
d----- pg_replslot
d----- pg_tblspc
d----- pg_stat
d----- pg_stat_tmp
d----- pg_xact
d----- pg_logical
-a---- PG_VERSION
-a---- postgresql.conf
-a---- postgresql.auto.conf
-a---- pg_hba.conf
-a---- pg_ident.conf
-a---- pg_hosts.conf
```

たくさんありますが、人が触るのは、次の3つのファイルだけです。

| ファイル | 役割 | 出てくる単元 |
|---|---|---|
| `postgresql.conf` | サーバーの設定（ポート・メモリ・ログなど） | UNIT 04・08 |
| `postgresql.auto.conf` | `ALTER SYSTEM` で変えた設定が書かれる（手で書きかえない） | UNIT 08 |
| `pg_hba.conf` | 「誰が・どこから・どの方法で」つなげるかの表 | UNIT 07 |

- `base` の中に、データベースごとの表のデータが入ります。`pg_wal` には、変更の記録（WAL：書きこむ前に残す日記のような物）が入ります。**これらのフォルダの中のファイルは、絶対に手で消したり、書きかえたりしてはいけません。** PostgreSQL が壊れて、起動できなくなります。
- `pg_ident.conf`（Windows の利用者の名前と、ロールを結びつける表）と `pg_hosts.conf`（PostgreSQL 19 から増えた、暗号の通信の証明書を名前ごとに使い分ける表）は、この教材では使いません。

### もう一歩: 実務に近い形

#### なぜ builtin の C.UTF-8 にするのか

並べる順番（照合順序）を、Windows の `Japanese_Japan.932` にすることもできます。この教材で builtin を選んだ理由は2つです。

1. **版を上げても、順番が変わらない:** Windows や外部の部品の決まりを使うと、Windows や部品の版が上がったときに、並べる順番が少し変わることがあります。そうなると、並べる順番を使って作った索引（インデックス）を、作り直さなければならなくなります。builtin は PostgreSQL の中にあるので、その心配がありません。
2. **開発用のパソコンと仮想サーバーで、同じになる:** Windows の言語の設定が違っても、同じ並べ方になります。

`C.UTF-8` の並べ方は、「文字の番号の順」です。日本語の場合、ひらがな → カタカナ → 漢字（漢字は番号の順）のように並びます。辞書の順（あいうえお順）ではありませんが、RustNote は、ノートを日時の順に並べ、名前の順には並べないので困りません。

#### パスワードを渡す、ほかの方法

`initdb` には、パスワードを画面で聞いてもらう `-W`（`--pwprompt`）もあります。打った文字は表示されず、2回聞かれます。手で打つならこちらでも構いません。この巻で `--pwfile` を使ったのは、ランダムな長いパスワードを、打ち間違えずに渡すためです。

### よくあるエラーと読み方

#### エラー1: フォルダが空ではない

`D:\PostgreSQL\data` に、すでに何か入っていると、`initdb` は止まります。前に作ったデータを上書きしないための守りです。

- **直し方:** フォルダの中を確かめます。前の練習で作った物で、要らないと**はっきり分かっている**ときだけ、フォルダごと消して、やり直します。仮想サーバーで、本番のデータが入っているかもしれないときは、消さずに、担当の人に確かめます。

#### エラー2: パスワードのファイルが空

```text
initdb: エラー: パスワードファイル"D:\claude-tmp\pgpw.txt"が空です
```

この教材を作るときに、実際に出たエラーです。パスワードを作る命令がうまく動かず、空のファイルを渡してしまいました。`initdb` は、ここで止まり、何も作りません。

- **直し方:** `Get-Content D:\PostgreSQL\pw.txt` で、中身が空でないかを確かめてから、もう一度 `initdb` を実行します。

### RustNote ではここで使う

- RustNote の表は、すべて UTF-8 のデータベースに作ります。ノートの題名や本文の日本語・絵文字を、そのまま保存できます。
- 第19巻の検索（`ILIKE`：大文字・小文字を区別しない検索）は、builtin の `C.UTF-8` の決まりで、アルファベットの大文字・小文字を同じ物として扱います。

### 練習問題

1. `initdb` のオプション `-E UTF8` と `-A scram-sha-256` は、それぞれ何を決めていますか。
2. `initdb` の表示の「ファイルの所有者はユーザー"…"となります」は、何に気をつけなさいという意味ですか。
3. `D:\PostgreSQL\data\base` の中のファイルを、エクスプローラーで消してはいけないのはなぜですか。

### 解答と解説

1. `-E UTF8` はデータベースの文字コード（UTF-8 にする）、`-A scram-sha-256` はつないで来た人のパスワードの確かめ方（scram-sha-256 にする）を決めています。
2. PostgreSQL のサーバーを、このファイルを読み書きできる利用者で動かしなさい、という意味です。Windows サービスにするときは、サービスの利用者に、フォルダの読み書きの許可を与えます（UNIT 04）。
3. `base` には表のデータが入っていて、PostgreSQL が管理しています。手で消すと、データが失われるだけでなく、PostgreSQL が「あるはずのファイルが無い」と判断して、起動や読み書きに失敗します。データを消すときは、SQL（`DROP TABLE` など）か、PostgreSQL のコマンドを使います。

### まとめ

- `initdb` は、データの置き場所（クラスタ）を最初に1回だけ作るコマンド。
- 文字コードは UTF-8、並べ方は builtin の `C.UTF-8`、パスワードの確かめ方は scram-sha-256 にした。
- 管理者のパスワードは `--pwfile` で渡し、ファイルはすぐ消す。パスワードは、会社のパスワードの金庫に保存する。
- 人が触るのは `postgresql.conf`・`postgresql.auto.conf`（直接は書かない）・`pg_hba.conf` の3つだけ。ほかのファイルは触らない。

## UNIT 04: 起動・停止・Windows サービス

### この単元のゴール

- `postgresql.conf` のポートを変え、`pg_ctl` で起動・状態の確認・停止・再起動ができる
- `pg_isready` で、PostgreSQL がつなぎを受け付けているかを確かめられる
- 本番の仮想サーバーでは、PostgreSQL を **Windows サービス**にして、Windows の起動と同時に動くようにする手順を説明できる（管理者の権限が要るので、この教材では実行していない）

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 200" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<rect x="20" y="20" width="330" height="160" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="185" y="46" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">練習（pg_ctl で手で動かす）</text>
<text x="185" y="88" font-size="30" text-anchor="middle">🧑‍💻🔑</text>
<text x="185" y="122" font-size="12" fill="#0f172a" text-anchor="middle">自分で鍵を開けて、受付係を呼ぶ</text>
<text x="185" y="144" font-size="12" fill="#0f172a" text-anchor="middle">帰るときは、自分で閉める</text>
<text x="185" y="166" font-size="11" fill="#b91c1c" text-anchor="middle">自分がいないと、倉庫は開かない</text>
<rect x="370" y="20" width="330" height="160" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="535" y="46" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">本番（Windows サービス）</text>
<text x="535" y="88" font-size="30" text-anchor="middle">🏢⏰</text>
<text x="535" y="122" font-size="12" fill="#0f172a" text-anchor="middle">ビルの管理会社が、毎朝自動で開ける</text>
<text x="535" y="144" font-size="12" fill="#0f172a" text-anchor="middle">止まったら、管理会社が気づいて開け直す</text>
<text x="535" y="166" font-size="11" fill="#047857" text-anchor="middle">だれもログインしていなくても動く</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-7: たとえ話の絵。練習では自分で開け閉めし、本番ではビルの管理会社（Windows）に任せる</div>
</div>

- **練習**では、自分で倉庫の鍵を開けて（`pg_ctl start`）、帰るときに閉めます（`pg_ctl stop`）。自分がいない時間は、倉庫は閉まったままです。
- **本番**では、ビルの**管理会社**（Windows の「サービス」のしくみ）に、開け閉めを任せます。管理会社は、毎朝（Windows の起動のとき）自動で開け、何かあって閉まってしまったら、開け直してくれます。だれもログインしていなくても動きます。

> **用語:** Windows サービス（Windows service：画面を持たず、だれもログインしていなくても、Windows が起動したときから裏で動き続けるプログラム。Windows の「サービス」の画面や `Get-Service` で、動いているか・自動で起動するかを見られる）

### 図で理解する

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 210" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-0401" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="30" y="80" width="140" height="56" rx="28" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/>
<text x="100" y="113" font-size="13" font-weight="700" fill="#334155" text-anchor="middle">止まっている</text>
<rect x="290" y="80" width="140" height="56" rx="28" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="360" y="113" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">動いている</text>
<path d="M170,96 C210,60 250,60 290,96" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0401)"/>
<text x="230" y="58" font-size="11" fill="#0f172a" text-anchor="middle">pg_ctl start</text>
<path d="M290,122 C250,158 210,158 170,122" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0401)"/>
<text x="230" y="174" font-size="11" fill="#0f172a" text-anchor="middle">pg_ctl stop</text>
<path d="M430,96 C480,50 520,90 434,112" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0401)"/>
<text x="520" y="62" font-size="11" fill="#0f172a">pg_ctl restart（止めて起動）</text>
<path d="M430,124 C480,170 520,130 434,120" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0401)"/>
<text x="520" y="168" font-size="11" fill="#0f172a">pg_ctl reload（止めずに設定を読み直す）</text>
<text x="360" y="200" font-size="11" fill="#475569" text-anchor="middle">状態を見る: pg_ctl status（動いているか） / pg_isready（つなぎを受け付けているか）</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-8: pg_ctl の4つの操作。reload は止めないので、つないでいるアプリは切れない</div>
</div>

### まず動かす最小コード

#### 手順1: ポートを 5433 番にする（練習のときだけ）

`D:\PostgreSQL\data\postgresql.conf` をメモ帳で開き、`#port = 5432` の行を探します。

```powershell
notepad D:\PostgreSQL\data\postgresql.conf
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`notepad`**（Windows のコマンド）: メモ帳で、ファイルを開くコマンド。`notepad ファイル名` と書きます。

<!-- /first-use -->

変える前（66 行目）と、変えた後です。

```ini
#port = 5432                            # (change requires restart)
```

```ini
port = 5433                             # (change requires restart)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`port =`**（設定ファイル（PostgreSQL））: `postgresql.conf` の、PostgreSQL が待ち受けるポートの番号の設定です。変えたら、再起動が要ります（`change requires restart` と書かれています）。
> - **`#`（postgresql.conf）**（設定ファイル（PostgreSQL））: 行の先頭の `#` は「この行は使わない（説明だけ）」という印です。`#port = 5432` のままだと、既定の 5432 が使われます。`#` を消すと、その行の設定が使われます。

<!-- /first-use -->

- 先頭の `#` を消し、`5432` を `5433` に書きかえて、保存します。
- **仮想サーバーでは、この手順は飛ばします**（5432 番のまま使います）。

#### 手順2: 起動する

```powershell
pg_ctl -D D:\PostgreSQL\data -l D:\PostgreSQL\pg_ctl.log start
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_ctl`**（PostgreSQL のコマンド）: PostgreSQL のサーバーを、起動（`start`）・停止（`stop`）・再起動（`restart`）・設定の読み直し（`reload`）・状態の確認（`status`）するコマンド。
> - **`pg_ctl -D`**（PostgreSQL のコマンド）: どのデータの置き場所のサーバーを操作するかを指定します。
> - **`pg_ctl -l`**（PostgreSQL のコマンド）: サーバーのログを書き出すファイルを指定します。UNIT 08 でログの集め役（ログ収集）を ON にするまでは、ログはこのファイルに書かれます。

<!-- /first-use -->

```text
サーバーの起動完了を待っています......完了
サーバー起動完了
```

- `pg_ctl` は、サーバーのプログラム（`postgres.exe`）を裏で起動し、つなぎを受け付けられるようになるまで待ってから、「サーバー起動完了」と表示して戻ってきます。`.` は、待っている間に1秒ごとに増えます。

#### 手順3: 状態を見る

```powershell
pg_ctl -D D:\PostgreSQL\data status
pg_isready -h localhost -p 5433
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_ctl status`**（PostgreSQL のコマンド）: サーバーが動いているかと、動いているならプログラムの番号（PID）と、起動したときのコマンドを表示します。
> - **`pg_isready`**（PostgreSQL のコマンド）: 指定したホストとポートの PostgreSQL が、つなぎを受け付けているかを調べます。ロールやパスワードは要りません。見張りの仕組みや、起動を待つときに使います。
> - **`pg_isready -h`・`-p`**（PostgreSQL のコマンド）: 調べる相手のホスト（`-h`）とポート（`-p`）です。

<!-- /first-use -->

```text
pg_ctl: サーバーが動作中です(PID: 36564)
D:/PostgreSQL/19/bin/postgres.exe "-D" "D:/PostgreSQL/data"
localhost:5433 - 接続を受け付けています
```

- `PID: 36564` は、動いている `postgres.exe` のプログラムの番号です（起動するたびに変わります）。
- `pg_isready` の「接続を受け付けています」は、5433 番の窓口が開いていて、つなぎに来れば受け付けられる、という意味です。

#### 手順4: 止める

```powershell
pg_ctl -D D:\PostgreSQL\data stop
pg_ctl -D D:\PostgreSQL\data status
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_ctl stop`**（PostgreSQL のコマンド）: サーバーを止めます。既定は `fast`（つないでいる人の作業を取り消して、すぐに安全に止める）です。

<!-- /first-use -->

```text
サーバー停止処理の完了を待っています....完了
サーバーは停止しました
pg_ctl: サーバーが動作していません
```

- 止めたあとの `status` は「サーバーが動作していません」になりました。
- 練習が終わったら止めて、次に練習するときに、手順2で起動します。

#### 手順5: 再起動と、設定の読み直し

設定を変えたときは、変えた設定によって、**再起動**（`restart`）が要る物と、**読み直し**（`reload`）で済む物があります。`postgresql.conf` の説明に `(change requires restart)` と書かれている物は、再起動が要ります。

```powershell
pg_ctl -D D:\PostgreSQL\data -l D:\PostgreSQL\pg_ctl.log restart
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_ctl restart`**（PostgreSQL のコマンド）: サーバーを止めてから、もう一度起動します。つないでいたアプリは、いったん切れます。
> - **`pg_ctl reload`**（PostgreSQL のコマンド）: サーバーを止めずに、設定ファイルを読み直させます。つないでいるアプリは切れません。

<!-- /first-use -->

この教材を作ったときの、実際の表示です（つないでいる人がいたので、止まるまで少し待っています）。

```text
サーバー停止処理の完了を待っています..........................完了
サーバーは停止しました
サーバーの起動完了を待っています....完了
サーバー起動完了
```

### もう一歩: 実務に近い形

#### 仮想サーバーでは Windows サービスにする

本番の仮想サーバーでは、PostgreSQL を **Windows サービス**として登録します。登録には、**管理者として実行した PowerShell** が要ります。この教材の開発用のパソコンでは、管理者の権限で実行していないので、ここの手順は実行していません（実行結果は載せていません）。

```powershell
# (1) 手で起動していたら、先に止める（同じデータの置き場所を、2つのサーバーで使うことはできない）
pg_ctl -D D:\PostgreSQL\data stop

# (2) サービスの利用者（NETWORK SERVICE）に、データの置き場所を読み書きする許可を与える
icacls D:\PostgreSQL\data /grant "NT AUTHORITY\NetworkService:(OI)(CI)F"

# (3) サービスとして登録する（名前: postgresql-19、利用者: NETWORK SERVICE、自動で起動）
pg_ctl register -N postgresql-19 -U "NT AUTHORITY\NetworkService" -D D:\PostgreSQL\data -S auto

# (4) 起動して、状態を見る
Start-Service postgresql-19
Get-Service postgresql-19
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`icacls`**（Windows のコマンド）: ファイルやフォルダの、読み書きの許可（アクセス許可）を見たり変えたりするコマンド。`/grant 利用者:(許可)` で許可を与えます。
> - **`(OI)(CI)F`**（Windows のコマンド）: `icacls` の許可の書き方。`OI`（中のファイルにも）・`CI`（中のフォルダにも）同じ許可を引き継がせ、`F`（フル コントロール：読む・書く・消すなど全部）を与えます。
> - **`NT AUTHORITY\NetworkService`**（Windows）: Windows に最初からある、サービス用の利用者「NETWORK SERVICE」。パスワードが無く、画面からはログインできません。できることが少ないので、サービスを動かすのに向いています。
> - **`pg_ctl register`**（PostgreSQL のコマンド）: PostgreSQL を Windows サービスとして登録します。`-N` でサービスの名前、`-U` で動かす利用者、`-D` でデータの置き場所、`-S auto` で「Windows の起動のときに自動で起動する」を指定します。
> - **`Start-Service`**（PowerShell）: Windows サービスを起動するコマンド。止めるのは `Stop-Service`、再起動は `Restart-Service` です。
> - **`Get-Service`**（PowerShell）: Windows サービスの状態（動いているか：`Status`）を表示するコマンド。

<!-- /first-use -->

管理者として実行して**いない** PowerShell で `pg_ctl register` を打つと、何も変えずに止まります。開発用のパソコンで、実際に試したときの表示です。

```text
pg_ctl: サービスマネージャのオープンに失敗しました
```

- 「サービスマネージャ」は、Windows のサービスをまとめて管理している仕組みです。管理者の権限が無いので、サービスを登録するための入り口を開けられなかった、という意味です。Windows の `sc.exe`（サービスを操作するコマンド）で同じことをしても、`[SC] OpenSCManager FAILED 5: アクセスが拒否されました。` と表示されます（`5` は Windows の「アクセスが拒否された」の番号です）。
- **直し方:** スタートメニューで PowerShell を右クリックし、「管理者として実行」で開いた窓で、もう一度実行します。会社の仮想サーバーで、自分に管理者の権限が無いときは、担当の人に頼みます（第17巻）。

#### サービスの、止まったときの動き

サービスが何かの理由で止まったときに、Windows が自動で起動し直すように設定できます（管理者の権限が要ります。この教材では実行していません）。

```powershell
# 1回目・2回目・3回目に止まったら、それぞれ1分（60000 ミリ秒）待って起動し直す。止まった回数は1日（86400 秒）で数え直す
sc.exe failure postgresql-19 reset= 86400 actions= restart/60000/restart/60000/restart/60000
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`sc.exe failure`**（Windows のコマンド）: サービスが止まったときに、Windows が何をするか（起動し直す・何もしない など）を決めるコマンド。`reset=` と `actions=` の後ろには、**空白を1つ**入れて値を書く決まりです（`reset= 86400`）。

<!-- /first-use -->

- 画面で設定するときは、「サービス」（`services.msc`）で `postgresql-19` を開き、「回復」のタブで同じことを選べます。

### よくあるエラーと読み方

#### エラー1: サービスが起動しない（「アクセスが拒否されました」）

サービスの利用者（`NETWORK SERVICE`）に、`D:\PostgreSQL\data` を読み書きする許可が無いと、サービスは起動してもすぐ止まります。上の手順の (2) の `icacls` を忘れたときに起きます。

- **直し方:** `icacls D:\PostgreSQL\data` で、`NT AUTHORITY\NETWORK SERVICE:(OI)(CI)(F)` の行があるかを確かめます。無ければ、(2) を実行します。止まった理由は、サーバーのログ（UNIT 08 で作る `D:\PostgreSQL\data\log` の中のファイル）と、「イベント ビューアー」の「Windows ログ」→「アプリケーション」（Windows がサービスの起動の失敗を書く場所。`pg_ctl` が書く行は、発生元が `PostgreSQL` になる）で調べます。

#### エラー2: 手で起動したサーバーが動いたまま、サービスを起動した

同じデータの置き場所を使うサーバーは、1つしか動かせません。PostgreSQL は、データの置き場所に `postmaster.pid`（動いているサーバーの番号を書いたファイル）を置いて、2つ目の起動を防ぎます。

- **直し方:** `pg_ctl -D D:\PostgreSQL\data status` で、手で起動したサーバーが動いていないかを確かめ、動いていれば `pg_ctl stop` で止めてから、サービスを起動します。

### RustNote ではここで使う

- RustNote も、第22巻で Windows サービスにします。そのとき、RustNote のサービスが**PostgreSQL のサービスの後に起動する**ように、依存関係（先に起動しておいてほしいサービス）を設定します。
- RustNote は、起動のときに PostgreSQL につながらないと、エラーで止まります（第19巻）。そのため、上の「止まったときの動き」で、RustNote も起動し直すように設定します（第22巻）。

### 練習問題

1. 次の設定を変えたとき、`restart` と `reload` のどちらが要りますか。`postgresql.conf` の `port`
2. `pg_ctl status` と `pg_isready` は、何が違いますか。
3. PostgreSQL を Windows サービスにすると、手で `pg_ctl start` するのと比べて、何がよくなりますか。2つ書いてください。

### 解答と解説

1. `restart` です。`port` の説明に `(change requires restart)` と書かれています。
2. `pg_ctl status` は「データの置き場所を使うサーバーのプログラムが、このコンピューターで動いているか」を、`postmaster.pid` などから調べます。`pg_isready` は「指定したホストとポートで、つなぎを受け付けているか」を、実際につないで調べます。起動の途中など、プログラムは動いていても、まだつなげない時があります。
3. 「Windows の起動と同時に、自動で動く（だれもログインしていなくてよい）」「止まったときに、Windows が起動し直してくれる」「ほかのサービス（RustNote）の起動の順番を決められる」のうち2つ。

### まとめ

- 練習では、`postgresql.conf` の `port` を 5433 にし、`pg_ctl start`・`status`・`stop`・`restart` で動かす。
- `pg_isready` で、つなぎを受け付けているかを確かめる。
- 本番では、管理者の PowerShell で `icacls` と `pg_ctl register` を行い、Windows サービス（`postgresql-19`）として自動で動かす。止まったときの動きも `sc.exe failure` で決めておく。

## UNIT 05: `psql` でつなぐ

### この単元のゴール

- `psql` に、つなぐ相手の4つの情報（ホスト・ポート・ロール・データベース）を渡してつなぎ、SQL を打って結果を見られる
- `\l`・`\du`・`\conninfo`・`\q` などの、`psql` の「`\` で始まる命令」を使える
- パスワードを、毎回打たずに・画面やコマンドに残さずに渡す方法（`pgpass.conf`）を説明できる
- つながらないときのエラー（パスワード違い・データベースが無い・サーバーが動いていない）を読んで、原因を言える

### たとえ話でつかむ

`psql` は、倉庫の受付の**窓口に置いてある内線電話**のような物です。受話器を取って（つないで）、名札と合言葉を伝えると、受付係が「どの区画の、どの品物ですか？」と聞いてくれます。品物の注文は SQL で伝え、受付係の返事が画面に出ます。電話を切るときは `\q` です。

| 内線電話 | psql |
|---|---|
| 受話器を取る | `psql -h … -p … -U … -d …` |
| 名札と合言葉を伝える | ロールとパスワード |
| 品物の注文 | SQL（`SELECT …;`） |
| 電話の機能のボタン（保留・転送など） | `\` で始まる命令（`\l`・`\du` など） |
| 電話を切る | `\q` |

> **用語:** psql（ピー・エス・キュー・エル：PostgreSQL に付いてくる、文字で操作する道具。SQL を打って送り、結果を表で表示する。PostgreSQL の管理の作業は、ほとんど psql で行う）

### 図で理解する

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 220" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-0501" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="20" width="680" height="54" rx="8" fill="#0f172a"/>
<text x="36" y="52" font-size="14" fill="#e2e8f0" font-family="Consolas, monospace">psql  -h localhost  -p 5433  -U rustnote  -d rustnote</text>
<line x1="138" y1="74" x2="100" y2="116" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0501)"/>
<line x1="262" y1="74" x2="260" y2="116" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0501)"/>
<line x1="378" y1="74" x2="420" y2="116" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0501)"/>
<line x1="520" y1="74" x2="580" y2="116" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0501)"/>
<rect x="30" y="120" width="140" height="80" rx="8" fill="#eff6ff" stroke="#3b82f6"/>
<text x="100" y="148" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="middle">-h ホスト</text>
<text x="100" y="170" font-size="11" fill="#1d4ed8" text-anchor="middle">どのコンピューター</text>
<text x="100" y="188" font-size="11" fill="#1d4ed8" text-anchor="middle">（省くと localhost）</text>
<rect x="190" y="120" width="140" height="80" rx="8" fill="#fff7ed" stroke="#f97316"/>
<text x="260" y="148" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">-p ポート</text>
<text x="260" y="170" font-size="11" fill="#c2410c" text-anchor="middle">どの窓口</text>
<text x="260" y="188" font-size="11" fill="#c2410c" text-anchor="middle">（省くと 5432）</text>
<rect x="350" y="120" width="140" height="80" rx="8" fill="#ecfdf5" stroke="#10b981"/>
<text x="420" y="148" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">-U ロール</text>
<text x="420" y="170" font-size="11" fill="#047857" text-anchor="middle">だれとして</text>
<text x="420" y="188" font-size="11" fill="#047857" text-anchor="middle">（省くと Windows の名前）</text>
<rect x="510" y="120" width="140" height="80" rx="8" fill="#f5f3ff" stroke="#8b5cf6"/>
<text x="580" y="148" font-size="12" font-weight="700" fill="#6d28d9" text-anchor="middle">-d データベース</text>
<text x="580" y="170" font-size="11" fill="#6d28d9" text-anchor="middle">どの区画</text>
<text x="580" y="188" font-size="11" fill="#6d28d9" text-anchor="middle">（省くとロールと同じ名前）</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-9: psql に渡す4つの情報。省いたときに使われる値も覚えておく</div>
</div>

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`psql`**（PostgreSQL のコマンド）: PostgreSQL につないで、SQL や `\` で始まる命令を打つ道具。
> - **`psql -h`**（PostgreSQL のコマンド）: つなぐ相手のホスト（コンピューターの名前やアドレス）。
> - **`psql -p`**（PostgreSQL のコマンド）: つなぐ相手のポートの番号。
> - **`psql -U`**（PostgreSQL のコマンド）: 名乗るロールの名前。
> - **`psql -d`**（PostgreSQL のコマンド）: 使うデータベースの名前。

<!-- /first-use -->

### まず動かす最小コード

#### 手順1: 管理者としてつなぐ

```powershell
psql -h localhost -p 5433 -U postgres -d postgres
```

- `ユーザー postgres のパスワード: ` と聞かれるので、UNIT 03 で決めた管理者のパスワードを打って `Enter` を押します。**打った文字は画面に出ません**（`*` も出ません）。打ち間違えたら、`Backspace` で消せますが、見えないので、全部消して打ち直すほうが確実です。
- つながると、`"help"でヘルプを表示します。` と表示され、行の先頭が `postgres=#` に変わります。`postgres` は今使っているデータベースの名前、`#` は「管理者（スーパーユーザー）としてつないでいる」という印です。ふつうのロールでつなぐと `=>` になります。
- ここからは、PowerShell ではなく psql に打ちます。SQL は、最後に `;`（セミコロン）を付けると送られます。

> **注意:** この教材の実行結果は、画面でパスワードを打つ代わりに、psql に `-c`（1つの命令だけ実行して終わる）を付けて取りました。表示される表は、画面で打ったときと同じです。

#### 手順2: SQL を打つ

```sql
SELECT version();
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`version()`**（SQL）: PostgreSQL の版と、作られた環境を文字列で返す関数です。

<!-- /first-use -->

```text
                                 version
-------------------------------------------------------------------------
 PostgreSQL 19.0 on x86_64-windows, compiled by msvc-19.44.35230, 64-bit
(1 行)
```

- `x86_64-windows` は、x64 の Windows 用に作られたプログラムだ、という意味です。
- `(1 行)` は、結果が1行だったことを表します。

#### 手順3: `\` で始まる命令で、中を見る

```text
\l
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`\l`**（psql の命令）: データベースの一覧（list）を表示します。名前・持ち主・文字コード・ロケール・アクセス権限が出ます。
> - **`\du`**（psql の命令）: ロールの一覧（describe users）を表示します。
> - **`\conninfo`**（psql の命令）: 今つないでいる相手（データベース・ロール・ホスト・ポートなど）を表示します。
> - **`\q`**（psql の命令）: psql を終わります（quit）。PowerShell に戻ります。
> - **`\?`**（psql の命令）: `\` で始まる命令の一覧（説明つき）を表示します。SQL の書き方の説明は `\h`（例: `\h CREATE ROLE`）です。

<!-- /first-use -->

```text
                                                                     データベース一覧
   名前    |  所有者  | エンコーディング | ロケールプロバイダー |      照合順序      | Ctype(変換演算子)  | ロケール | ICUルール: |     アクセス権限
-----------+----------+------------------+----------------------+--------------------+--------------------+----------+------------+-----------------------
 postgres  | postgres | UTF8             | builtin              | Japanese_Japan.932 | Japanese_Japan.932 | C.UTF-8  |            |
 template0 | postgres | UTF8             | builtin              | Japanese_Japan.932 | Japanese_Japan.932 | C.UTF-8  |            | =c/postgres          +
           |          |                  |                      |                    |                    |          |            | postgres=CTc/postgres
 template1 | postgres | UTF8             | builtin              | Japanese_Japan.932 | Japanese_Japan.932 | C.UTF-8  |            | =c/postgres          +
           |          |                  |                      |                    |                    |          |            | postgres=CTc/postgres
(3 行)
```

- `initdb` が作った、3つのデータベースがあります。`postgres` は、管理の作業でつなぐための区画です。`template0`・`template1` は、新しいデータベースを作るときの**ひな形**（コピーの元）です。どれも消さないでください。
- 横に長い表は、PowerShell の窓の幅に収まらないと、折り返して読みにくくなります。窓を広げるか、`\x`（縦に並べて表示する切り替え）を使います。

#### 手順4: 終わる

```text
\q
```

### もう一歩: 実務に近い形

#### パスワードを毎回打たない: `pgpass.conf`

毎回パスワードを打つのは大変です。また、バックアップ（UNIT 09）のように、人がいない時間に自動で psql や `pg_dump` を動かすときは、パスワードを打てません。そこで、**パスワードのファイル**（`pgpass.conf`）を使います。

- 場所: `%APPDATA%\postgresql\pgpass.conf`（Windows の利用者ごとのフォルダ。例: `C:\Users\ユーザー名\AppData\Roaming\postgresql\pgpass.conf`）
- 書き方: 1行に1つ、`ホスト:ポート:データベース:ロール:パスワード`

```text
localhost:5433:rustnote:rustnote:ここにrustnoteのパスワード
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pgpass.conf`**（設定ファイル（PostgreSQL））: psql や `pg_dump` が、パスワードを自動で読むファイル。Windows では `%APPDATA%\postgresql\pgpass.conf` に置きます。`ホスト:ポート:データベース:ロール:パスワード` の形で書き、どれかを `*` にすると「何でもよい」になります。
> - **`%APPDATA%`**（Windows）: 利用者ごとの、アプリの設定を置くフォルダ（`C:\Users\利用者\AppData\Roaming`）を表す環境変数です。PowerShell では `$env:APPDATA` と書きます。

<!-- /first-use -->

この教材では、本物の `%APPDATA%` に作る代わりに、確かめ用のファイルを作り、環境変数 `PGPASSFILE`（パスワードのファイルの場所を変える）で指定して試しました。ファイルがあるときは、パスワードを聞かれずにつながりました。

```text
 current_user
--------------
 rustnote
(1 行)
```

ファイルを消して、`-w`（パスワードを聞かない）を付けると、パスワードが無いのでつながりません。

```text
psql: エラー: "localhost"(::1)、ポート5433のサーバーへの接続に失敗しました: fe_sendauth: no password supplied
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`psql -w`**（PostgreSQL のコマンド）: パスワードを画面で聞かない指定。パスワードのファイルなどで渡せないときは、聞かずにエラーで止まります。自動で動かすときに、画面で止まって待ち続けるのを防げます。
> - **`current_user`**（SQL）: 今つないでいるロールの名前を返します。

<!-- /first-use -->

- `fe_sendauth: no password supplied` は、「psql の側（fe：front end）から、パスワードを送れなかった」という意味です。

> **注意:** `pgpass.conf` には、パスワードがそのまま書かれます。**その利用者だけが読めるフォルダ**（`%APPDATA%` の下は、ふつうはその利用者と管理者だけが読めます）に置き、共有のフォルダには置かないでください。環境変数 `PGPASSWORD` にパスワードを入れる方法もありますが、ほかのプログラムからも見えてしまうことがあるので、この教材では使いません。

#### つながっている相手を確かめる: `\conninfo`

アプリのロール `rustnote` でつないで、`\conninfo` を打ったときの表示です。

```text
             接続情報
      パラメータ      |    値
----------------------+-----------
 データベース         | rustnote
 クライアントユーザー | rustnote
 ホスト               | localhost
 ソケットディレクトリ | ::1
 サーバーポート       | 5433
 オプション           |
 プロトコルバージョン | 3.0
 パスワード使用       | true
 GSSAPI認証           | false
 バックエンドPID      | 4256
 SSL接続              | false
 Superuser            | off
 Hot Standby          | off
(13 行)
```

- `Superuser | off` は、管理者の権限を持たないロールでつないでいる、という意味です。アプリは、こちらでつなぎます（UNIT 06）。
- `SSL接続 | false` は、通信が暗号化されていないという意味です。RustNote と PostgreSQL は同じ仮想サーバーの中で、`localhost` でつなぐので、通信はコンピューターの外に出ません。別のコンピューターからつなぐ場合は、暗号化（SSL）を考えます（UNIT 07）。

### よくあるエラーと読み方

この教材の開発用のパソコンで、実際に出したエラーです。

#### エラー1: パスワードが違う

```text
psql: エラー: "localhost"(::1)、ポート5433のサーバーへの接続に失敗しました: FATAL:  ユーザー"rustnote"のパスワード認証に失敗しました
```

- 「パスワード認証に失敗しました」は、ロールの名前は合っているが、パスワードが違う（または、そのロールが無い）という意味です。**ロールが無いときも、同じ表示**になります。悪い人に「このロールはある・無い」を知られないためです。
- **直し方:** パスワードを打ち直します。忘れたときは、管理者でつないで `\password ロール名`（UNIT 06）で決め直します。

#### エラー2: データベースが無い

```text
psql: エラー: "localhost"(::1)、ポート5433のサーバーへの接続に失敗しました: FATAL:  データベース"nosuchdb"は存在しません
```

- **直し方:** `-d` のデータベースの名前を確かめます。管理者でつないで `\l` で一覧を見ます。

#### エラー3: サーバーが動いていない（ポートが違う）

```text
psql: エラー: "localhost"(::1)、ポート5499のサーバーへの接続に失敗しました: Connection refused (0x0000274D/10061)
	サーバーはそのホスト上で稼働していてTCP/IP接続を受け付けていますか?
"localhost"(127.0.0.1)、ポート5499のサーバーへの接続に失敗しました: Connection refused (0x0000274D/10061)
	サーバーはそのホスト上で稼働していてTCP/IP接続を受け付けていますか?
```

- `Connection refused`（つなぎを断られた）は、そのポートで待ち受けているプログラムが無い、という意味です。`10061` は、Windows の「つなぎを断られた」の番号です。
- `localhost` には `::1`（IPv6）と `127.0.0.1`（IPv4）の2つのアドレスがあるので、psql は両方を試し、両方とも断られました。
- **直し方:** `pg_ctl status` でサーバーが動いているかを、`postgresql.conf` の `port` で番号が合っているかを確かめます。

### RustNote ではここで使う

- RustNote は psql を使わず、Rust の部品（`tokio-postgres`）で、psql と同じ4つの情報とパスワードを渡してつなぎます（第19巻）。
- RustNote がつながらないときは、まず **同じ4つの情報で psql がつながるか**を試します。psql でもつながらなければ、原因はアプリではなく、PostgreSQL の側（動いていない・パスワード・`pg_hba.conf`）にあると分かります。

### 練習問題

1. `psql` に `-p` を書かないと、どのポートにつなぎますか。
2. `postgres=#` と `rustnote=>` の、`#` と `>` の違いは何ですか。
3. 「パスワード認証に失敗しました」と出たとき、考えられる原因を2つ書いてください。

### 解答と解説

1. 5432 番です（環境変数 `PGPORT` を決めていなければ）。この巻の練習では 5433 番なので、`-p 5433` が要ります。
2. `#` は管理者（スーパーユーザー）としてつないでいる印、`>` はふつうのロールでつないでいる印です。`#` のときは何でもできてしまうので、打つ前によく確かめます。
3. 「パスワードが違う」と「そのロールが無い（ロールの名前の打ち間違い）」。どちらも同じ表示になります。

### まとめ

- `psql -h -p -U -d` で、4つの情報を渡してつなぐ。パスワードは画面で打つ（表示されない）。
- `\l`・`\du`・`\conninfo`・`\?`・`\q` を覚える。SQL は `;` で送る。
- 自動で動かすときは、パスワードを `pgpass.conf` に書き、`-w` で聞かないようにする。
- つながらないときは、エラーの文から「パスワード」「データベース」「サーバー・ポート」のどれが原因かを見分ける。

## UNIT 06: アプリ専用のロールとデータベース

### この単元のゴール

- アプリに管理者（`postgres`）の鍵を渡してはいけない理由を、起こり得る事故で説明できる
- アプリ専用のロール `rustnote` と、データベース `rustnote`・`rustnote_test` を作れる
- 「つないでよいデータベース」を絞り（`REVOKE CONNECT`）、アプリのロールにできないことを、実際のエラーで確かめられる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 200" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<rect x="20" y="20" width="330" height="160" rx="12" fill="#fef2f2" stroke="#ef4444" stroke-width="2"/>
<text x="185" y="46" font-size="13" font-weight="700" fill="#b91c1c" text-anchor="middle">まちがい: 配達の人に、倉庫長の合鍵</text>
<text x="185" y="92" font-size="30" text-anchor="middle">🚚🗝️</text>
<text x="185" y="126" font-size="12" fill="#0f172a" text-anchor="middle">全部の区画・全部の棚を開けられる</text>
<text x="185" y="148" font-size="12" fill="#0f172a" text-anchor="middle">合鍵を落としたら、倉庫ごと危ない</text>
<rect x="370" y="20" width="330" height="160" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="535" y="46" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">正しい: 自分の区画だけの鍵</text>
<text x="535" y="92" font-size="30" text-anchor="middle">🚚🔑</text>
<text x="535" y="126" font-size="12" fill="#0f172a" text-anchor="middle">rustnote の区画だけを開けられる</text>
<text x="535" y="148" font-size="12" fill="#0f172a" text-anchor="middle">落としても、ほかの区画は守られる</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-10: たとえ話の絵。配達の人には、自分の区画だけの鍵を渡す</div>
</div>

倉庫の配達の人（アプリ）に、**倉庫長の合鍵**（管理者のロール `postgres`）を渡すと、どの区画でも開けられ、新しい区画を作ったり、ほかの人の名札を作ったりもできてしまいます。合鍵を落としたら（アプリの設定ファイルが漏れたら）、倉庫全体が危なくなります。

そこで、配達の人には**自分の区画だけの鍵**（アプリ専用のロール `rustnote`）を渡します。落としても、被害はその区画だけで済みます。これを「**最小の権限**」と言います。

> **用語:** 最小の権限（least privilege：仕事に要る権限だけを与え、それ以上は与えないという考え方。事故や悪用が起きても、被害を小さくできる）

### 図で理解する

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 240" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<rect x="20" y="20" width="200" height="200" rx="10" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="120" y="46" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">postgres（管理者）</text>
<text x="120" y="76" font-size="11" fill="#0f172a" text-anchor="middle">・スーパーユーザー</text>
<text x="120" y="98" font-size="11" fill="#0f172a" text-anchor="middle">・DB・ロールを作れる</text>
<text x="120" y="120" font-size="11" fill="#0f172a" text-anchor="middle">・どの DB にもつなげる</text>
<text x="120" y="150" font-size="11" fill="#b91c1c" text-anchor="middle">使うのは人（管理の作業）</text>
<text x="120" y="172" font-size="11" fill="#b91c1c" text-anchor="middle">パスワードは金庫へ</text>
<rect x="260" y="20" width="200" height="200" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="360" y="46" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">rustnote（アプリ）</text>
<text x="360" y="76" font-size="11" fill="#0f172a" text-anchor="middle">・LOGIN（つなげる）だけ</text>
<text x="360" y="98" font-size="11" fill="#0f172a" text-anchor="middle">・DB rustnote の持ち主</text>
<text x="360" y="120" font-size="11" fill="#0f172a" text-anchor="middle">・その中の表は自由に作れる</text>
<text x="360" y="150" font-size="11" fill="#1d4ed8" text-anchor="middle">使うのは RustNote</text>
<text x="360" y="172" font-size="11" fill="#1d4ed8" text-anchor="middle">DB やロールは作れない</text>
<rect x="500" y="20" width="200" height="95" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="600" y="46" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">DB: rustnote</text>
<text x="600" y="70" font-size="11" fill="#0f172a" text-anchor="middle">本番のデータ</text>
<text x="600" y="92" font-size="11" fill="#0f172a" text-anchor="middle">つなげる: rustnote・管理者</text>
<rect x="500" y="125" width="200" height="95" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="600" y="151" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">DB: rustnote_test</text>
<text x="600" y="175" font-size="11" fill="#0f172a" text-anchor="middle">テスト用（開発のパソコン）</text>
<text x="600" y="197" font-size="11" fill="#0f172a" text-anchor="middle">つなげる: rustnote・管理者</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-11: 2つのロールと2つのデータベース。アプリのロールは、自分のデータベースの中だけで仕事をする</div>
</div>

- `rustnote_test` は、第19巻の自動テスト（`cargo test`）が使うデータベースです。**開発用のパソコンにだけ**作ります。仮想サーバー（本番）には作りません。

### まず動かす最小コード

管理者でつないでから（UNIT 05 の手順1）、次の SQL を1行ずつ打ちます。

```sql
-- アプリ専用のロールを作る（LOGIN: つなげる。ほかの権限は何も無い）
CREATE ROLE rustnote LOGIN;
-- パスワードを決める（画面で2回聞かれる）
\password rustnote
-- データベースを作り、持ち主を rustnote にする
CREATE DATABASE rustnote OWNER rustnote;
CREATE DATABASE rustnote_test OWNER rustnote;
-- だれでも（PUBLIC）つなげる、という既定の許可を外す
REVOKE CONNECT ON DATABASE rustnote FROM PUBLIC;
REVOKE CONNECT ON DATABASE rustnote_test FROM PUBLIC;
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`--`**（SQL）: 行の中の、`--` から後ろは説明（コメント）で、PostgreSQL は読み飛ばします。
> - **`CREATE ROLE`**（SQL）: ロール（DB の利用者）を作ります。`LOGIN` を付けると、そのロールでつなげるようになります。付けないと、権限をまとめるための「グループ」になります。
> - **`\password`**（psql の命令）: ロールのパスワードを、画面で2回聞いて決めます。打った文字は表示されず、パスワードは psql の中で scram-sha-256 の形に計算してから送られるので、ログにも残りません。
> - **`CREATE DATABASE … OWNER …`**（SQL）: データベースを作り、持ち主（OWNER）を決めます。持ち主は、その中で表を作ったり消したりできます。
> - **`REVOKE CONNECT ON DATABASE … FROM PUBLIC`**（SQL）: 「だれでも（`PUBLIC`）このデータベースにつなげる」という許可を取り消します。持ち主と管理者は、取り消した後もつなげます。

<!-- /first-use -->

`\password rustnote` を打つと、psql は次のように2回聞きます（psql の日本語の表示の文です）。

```text
ユーザー"rustnote"の新しいパスワードを入力してください:
もう一度入力してください:
```

- アプリのパスワードも、UNIT 03 と同じように長いランダムな物にして、会社のパスワードの金庫に保存します。このパスワードは、第22巻で RustNote の設定ファイル（`rustnote.env`）に書きます。
- 打った2つが違うと、`Passwords didn't match.`（2つが合いません）と出て、パスワードは変わりません。もう一度 `\password rustnote` を打ちます。

> **注意:** この教材では、画面でパスワードを打つ代わりに、psql の変数（次の「もう一歩」）でパスワードを渡して、同じロールとデータベースを作りました。ロールとデータベースを作った時の表示は、次のとおりです。

```text
CREATE ROLE
CREATE DATABASE
CREATE DATABASE
REVOKE
REVOKE
```

- 1つの SQL ごとに、何をしたかが1行ずつ表示されます。エラーが無ければ成功です。

#### できたかを確かめる

```text
\du
\l rustnote*
```

```text
                                       ロール一覧
 ロール名 |                                     属性
----------+------------------------------------------------------------------------------
 postgres | スーパーユーザー, ロール作成可, DB作成可, レプリケーション可, RLS のバイパス
 rustnote |
```

```text
                                                                       データベース一覧
     名前      |  所有者  | エンコーディング | ロケールプロバイダー |      照合順序      | Ctype(変換演算子)  | ロケール | ICUルール: |     アクセス権限
---------------+----------+------------------+----------------------+--------------------+--------------------+----------+------------+-----------------------
 rustnote      | rustnote | UTF8             | builtin              | Japanese_Japan.932 | Japanese_Japan.932 | C.UTF-8  |            | =T/rustnote          +
               |          |                  |                      |                    |                    |          |            | rustnote=CTc/rustnote
 rustnote_test | rustnote | UTF8             | builtin              | Japanese_Japan.932 | Japanese_Japan.932 | C.UTF-8  |            | =T/rustnote          +
               |          |                  |                      |                    |                    |          |            | rustnote=CTc/rustnote
(2 行)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`\l rustnote*`**（psql の命令）: `\l` の後ろに名前を書くと、その名前のデータベースだけを表示します。`*` は「後ろに何が続いてもよい」という意味です。

<!-- /first-use -->

- `rustnote` の属性は空です。つなげる（LOGIN）だけで、管理者・ロールを作る・DB を作るなどの権限は、何もありません。
- アクセス権限の `=T/rustnote` は「だれでも（`=` の左が空）、一時的な表（`T`）を作れる」、`rustnote=CTc/rustnote` は「rustnote は、作る（`C`）・一時的な表（`T`）・つなぐ（`c`）ができる」という意味です。`REVOKE` したので、だれでもの側から `c`（つなぐ）が消えています。

### もう一歩: 実務に近い形

#### アプリのロールに、できないことを確かめる

`rustnote` でつないで、データベースとロールを作ろうとしたときの、実際の表示です。

```text
ERROR:  データベースを作成する権限がありません
ERROR:  ロールを作成する権限がありません
DETAIL:  CREATEROLE属性を持つロールのみがロールを作成できます。
```

- アプリのロールでは、データベースもロールも作れません。万一、RustNote の設定ファイルが漏れても、DB の中に新しい利用者を作られる心配はありません。

#### 管理の作業用の `postgres` データベースも閉じる

管理の作業用の `postgres` データベースも、既定では、だれでもつなげます。アプリのロールがつなぐ必要は無いので、閉じておきます（管理者でつないで実行します）。

```sql
REVOKE CONNECT ON DATABASE postgres FROM PUBLIC;
```

閉じた後に、`rustnote` で `postgres` データベースにつなごうとしたときの表示です。

```text
psql: エラー: "localhost"(::1)、ポート5433のサーバーへの接続に失敗しました: FATAL:  データベース"postgres"へのアクセスが拒否されました
DETAIL:  ユーザーはCONNECT権限を持ちません。
```

- 管理者（`postgres`）は、スーパーユーザーなので、この後もつなげます。

#### パスワードを、psql の変数で渡す

画面で打たずに、ロールを作る手順をファイルにまとめて、何度でも同じように作れるようにしたいことがあります（新しい仮想サーバーを作り直すときなど）。そのときは、SQL のファイルの中に **psql の変数** `:'pw'` を書き、パスワードは psql の `-v` で渡します。この教材のロールとデータベースは、この方法で作りました。

`create_rustnote.sql`:

```sql
CREATE ROLE rustnote LOGIN PASSWORD :'pw';
CREATE DATABASE rustnote OWNER rustnote;
CREATE DATABASE rustnote_test OWNER rustnote;
REVOKE CONNECT ON DATABASE rustnote FROM PUBLIC;
REVOKE CONNECT ON DATABASE rustnote_test FROM PUBLIC;
```

```powershell
# パスワードを画面で聞く（打った文字は * になる）
$sec = Read-Host -AsSecureString "rustnote のパスワード"
$pw = [System.Net.NetworkCredential]::new("", $sec).Password
psql -h localhost -p 5433 -U postgres -d postgres -v pw=$pw -f create_rustnote.sql
Remove-Variable pw
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`:'pw'`**（psql の命令）: SQL のファイルの中に書く、psql の変数の書き方。`-v pw=値` で渡した値が、`'値'`（文字列）として入ります。値の中の `'` なども、正しく書き直してくれます。
> - **`psql -v`**（PostgreSQL のコマンド）: psql の変数に値を入れます（`-v 名前=値`）。
> - **`psql -f`**（PostgreSQL のコマンド）: SQL を書いたファイルを読んで、上から順に実行します。
> - **`CREATE ROLE … PASSWORD`**（SQL）: ロールを作るときに、パスワードも決めます。
> - **`Read-Host -AsSecureString`**（PowerShell）: 画面で文字を打ってもらい、打った文字は `*` で表示します。結果は、そのままでは読めない形（SecureString）で返ります。
> - **`[System.Net.NetworkCredential]::new("", …).Password`**（PowerShell）: SecureString から、ふつうの文字列を取り出す書き方です。取り出した後は、`Remove-Variable` で消しておきます。
> - **`Remove-Variable`**（PowerShell）: PowerShell の変数を消します。

<!-- /first-use -->

> **注意:** この方法では、psql が動いている間、パスワードがコマンドの引数（`-v pw=…`）として、同じコンピューターのほかのプログラムから見える場合があります。共有のサーバーでは、画面で打つ `\password` のほうが安全です。

### よくあるエラーと読み方

#### エラー1: `role "rustnote" already exists`（すでにある）

同じ名前のロールを2回作ろうとすると、エラーで止まります。PostgreSQL の日本語のメッセージの表では、この時の文は `ロール"%s"はすでに存在します`（`%s` にロールの名前が入る）です。データベースも同じで、`データベース"%s"はすでに存在します` になります。

- **直し方:** すでに作ってあるので、作り直す必要はありません。パスワードだけ変えたいときは `\password rustnote` を打ちます。

#### エラー2: アプリが「アクセスが拒否されました」でつながらない

`REVOKE CONNECT … FROM PUBLIC` をした後に、データベースの持ち主ではない別のロールでつなごうとすると、上の「`postgres` データベースも閉じる」と同じエラーになります。

- **直し方:** アプリが使うロールが、データベースの持ち主（`OWNER`）になっているかを `\l` で確かめます。持ち主でないロールに許可を与えるときは、`GRANT CONNECT ON DATABASE rustnote TO ロール名;` を管理者で実行します。

### RustNote ではここで使う

- RustNote は、ロール `rustnote` でデータベース `rustnote` につなぎます。表（`users`・`notes` など）は、RustNote が起動のときに、自分で作ります（マイグレーション。第19巻）。持ち主なので、表を作る許可は要りません。
- 第19巻の自動テストは、`rustnote_test` の中に、テストごとに別の「スキーマ」（表を入れる小さな箱）を作って使います。テストが終わると、そのスキーマごと消します。

### 練習問題

1. アプリに管理者のロールを使わせてはいけない理由を、1つ書いてください。
2. `CREATE ROLE rustnote LOGIN;` の `LOGIN` を付け忘れると、どうなりますか。
3. `REVOKE CONNECT ON DATABASE rustnote FROM PUBLIC;` をした後、`rustnote` ロールでデータベース `rustnote` につなげるのはなぜですか。

### 解答と解説

1. たとえば「アプリの設定ファイルが漏れたら、すべてのデータベースを読まれたり、消されたり、新しいロールを作られたりする」「アプリの不具合（間違った SQL）で、ほかのデータベースや PostgreSQL の設定まで壊してしまう」。
2. そのロールでは、つなげません。つなごうとすると、`ロール"rustnote"はログインが許可されません` という意味のエラー（PostgreSQL の日本語のメッセージの表の文）になります。`ALTER ROLE rustnote LOGIN;` で、後から付けられます。
3. `rustnote` は、そのデータベースの持ち主（`OWNER`）だからです。持ち主には、`PUBLIC` とは別に、つなぐ許可（`c`）があります（`\l` の `rustnote=CTc/rustnote`）。

### まとめ

- アプリには、管理者の鍵を渡さない。アプリ専用のロール `rustnote`（LOGIN だけ）を作り、データベース `rustnote` の持ち主にする。
- パスワードは `\password` で、画面で打って決める（ログに残らない）。
- `REVOKE CONNECT … FROM PUBLIC` で、つなげるロールを絞る。`postgres` データベースも閉じておく。
- テスト用の `rustnote_test` は、開発用のパソコンにだけ作る。

## UNIT 07: `pg_hba.conf` と待ち受けるアドレス

### この単元のゴール

- `listen_addresses`（どの窓口を開けるか）と `pg_hba.conf`（来た人を通してよいか）の、2段の守りを説明できる
- `pg_hba.conf` の1行を、「種類・データベース・ロール・アドレス・確かめ方」に分けて読める
- RustNote の仮想サーバー向けに、「管理者とアプリが、このコンピューターの中からだけつなげる」表を書き、`pg_ctl reload` で反映できる
- `no pg_hba.conf entry`（表に当てはまる行が無い）のエラーを読んで直せる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 210" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-0701" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="60" width="120" height="90" rx="10" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="80" y="98" font-size="26" text-anchor="middle">🚚</text>
<text x="80" y="126" font-size="12" fill="#0f172a" text-anchor="middle">来た人</text>
<rect x="190" y="40" width="170" height="130" rx="10" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="275" y="66" font-size="12" font-weight="700" fill="#c2410c" text-anchor="middle">① 門（listen_addresses）</text>
<text x="275" y="98" font-size="26" text-anchor="middle">🚪</text>
<text x="275" y="128" font-size="11" fill="#0f172a" text-anchor="middle">どの道に面した門を開けるか</text>
<text x="275" y="148" font-size="11" fill="#0f172a" text-anchor="middle">localhost = 敷地の中の門だけ</text>
<rect x="410" y="40" width="170" height="130" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="495" y="66" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">② 受付の名簿（pg_hba.conf）</text>
<text x="495" y="98" font-size="26" text-anchor="middle">📋</text>
<text x="495" y="128" font-size="11" fill="#0f172a" text-anchor="middle">だれが・どこから・どの区画へ</text>
<text x="495" y="148" font-size="11" fill="#0f172a" text-anchor="middle">上から順に見て、最初の行で決める</text>
<rect x="620" y="60" width="80" height="90" rx="10" fill="#ffffff" stroke="#64748b" stroke-width="2"/>
<text x="660" y="98" font-size="26" text-anchor="middle">🗄️</text>
<text x="660" y="126" font-size="12" fill="#0f172a" text-anchor="middle">棚</text>
<line x1="140" y1="105" x2="186" y2="105" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0701)"/>
<line x1="360" y1="105" x2="406" y2="105" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0701)"/>
<line x1="580" y1="105" x2="616" y2="105" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0701)"/>
<text x="360" y="196" font-size="11" fill="#475569" text-anchor="middle">名簿で通ったら、最後に合言葉（パスワード）を確かめる</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-12: たとえ話の絵。門で道を絞り、受付の名簿で人と行き先を絞り、最後に合言葉を確かめる</div>
</div>

倉庫の守りには、2つの段があります。

1. **門**（`listen_addresses`）: 倉庫の敷地には、いくつもの道が面しています。どの道に面した門を開けるかを決めます。`localhost` だけにすると、**敷地の中の門だけ**が開いて、外の道からは入れません。
2. **受付の名簿**（`pg_hba.conf`）: 門を通って来た人を、名簿と照らし合わせます。名簿には「この名札の人は、この道から来たなら、この区画へ行ってよい。合言葉はこの方法で確かめる」と1行ずつ書いてあります。受付係は**上から順に**名簿を見て、最初に当てはまった行で決めます。どの行にも当てはまらなければ、追い返します。

> **用語:** pg_hba.conf（ピージー・エイチビーエー・コンフ：PostgreSQL の、つないで来た人を通すかどうかを決める表のファイル。hba は host-based authentication（どこから来たかで決める認証）の略）

### 図で理解する

`pg_hba.conf` の1行の読み方です。

```text
# TYPE  DATABASE        USER            ADDRESS                 METHOD
host    rustnote        rustnote        127.0.0.1/32            scram-sha-256
```

| 列 | 例 | 意味 |
|---|---|---|
| TYPE（種類） | `host` | ネットワーク（TCP/IP）で来た人。`local` は、このコンピューターの中の、ネットワークを使わない道（Unix ドメインソケット）で来た人 |
| DATABASE | `rustnote` | 行き先のデータベース。`all` は全部。`,` で区切っていくつも書ける |
| USER | `rustnote` | 名乗ったロール。`all` は全部 |
| ADDRESS | `127.0.0.1/32` | 来た場所（IP アドレスの範囲）。`/32` は「この1つのアドレスだけ」。IPv6 の `::1/128` も同じ意味（自分自身） |
| METHOD | `scram-sha-256` | 合言葉の確かめ方。`reject` は「必ず追い返す」 |

> **用語:** IP アドレス（ネットワークの中で、コンピューターを見分ける番号。`192.168.1.10` のような IPv4 と、`::1` のような IPv6 がある。`/32` や `/24` は、何個のアドレスをまとめて指すかを表す書き方）

### まず動かす最小コード

#### 手順1: 今の設定を見る

`initdb` が作った `pg_hba.conf` の、説明（`#` の行）を除いた中身です。

```powershell
Select-String -Path D:\PostgreSQL\data\pg_hba.conf -NotMatch '^\s*(#|$)' | ForEach-Object { $_.Line }
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Select-String`**（PowerShell）: ファイルの中から、決まった形の行を探すコマンド。`-NotMatch` を付けると、形に**合わない**行を探します。
> - **`'^\s*(#|$)'`**（正規表現）: 「行の始め（`^`）に空白（`\s*`）があってもよく、その後が `#` か、行の終わり（`$`）」という形。説明の行と空の行に合います。`-NotMatch` と組み合わせて、それ以外（設定の行）を取り出しています。
> - **`ForEach-Object { $_.Line }`**（PowerShell）: 見つかった物を1つずつ取り出し（`$_`）、行の文字（`.Line`）だけを表示します。

<!-- /first-use -->

```text
local   all             all                                     scram-sha-256
host    all             all             127.0.0.1/32            scram-sha-256
host    all             all             ::1/128                 scram-sha-256
local   replication     all                                     scram-sha-256
host    replication     all             127.0.0.1/32            scram-sha-256
host    replication     all             ::1/128                 scram-sha-256
```

- どの行も、アドレスは自分自身（`127.0.0.1`・`::1`）だけです。だれでも（`all`）、どのデータベースにも（`all`）、パスワード（`scram-sha-256`）でつなげます。`initdb -A scram-sha-256` の指定が、ここに書かれました。
- `replication` は、別のサーバーにデータを写す（レプリケーション）ための特別な行き先です。この教材では使いません。

`listen_addresses`（開ける門）も見ておきます（管理者でつないで `SHOW` を打ちます）。

```sql
SHOW listen_addresses;
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`SHOW`**（SQL）: PostgreSQL の設定の、今の値を表示します（`SHOW 設定の名前;`）。

<!-- /first-use -->

```text
 listen_addresses
------------------
 localhost
(1 行)
```

- 既定は `localhost` です。**このコンピューターの中からしか、つなげません。** RustNote は同じ仮想サーバーの中で動くので、このままで十分です。

#### 手順2: RustNote 用に、名簿を絞る

`pg_hba.conf` をメモ帳で開き、`# TYPE  DATABASE` の行から下を、次のように書きかえて保存します（`#` の説明の行は、残しておいて構いません）。

```text
# TYPE  DATABASE        USER            ADDRESS                 METHOD

# 管理者（postgres）は、このコンピューターの中からだけ
local   all             postgres                                scram-sha-256
host    all             postgres        127.0.0.1/32            scram-sha-256
host    all             postgres        ::1/128                 scram-sha-256
# アプリ（rustnote）は、自分のデータベースにだけ、このコンピューターの中からだけ
host    rustnote,rustnote_test  rustnote  127.0.0.1/32          scram-sha-256
host    rustnote,rustnote_test  rustnote  ::1/128               scram-sha-256
```

- 管理者は、このコンピューターの中から、どのデータベースにもつなげます。
- アプリのロール `rustnote` は、`rustnote` と `rustnote_test` にだけ、つなげます。仮想サーバー（本番）では `rustnote_test` は作らないので、`rustnote` だけを書きます。
- 列の間は、空白をいくつ入れても構いません（見やすくそろえているだけです）。

#### 手順3: 読み直させて、確かめる

`pg_hba.conf` の変更は、再起動しなくても、読み直し（`reload`）で反映されます。

```powershell
pg_ctl -D D:\PostgreSQL\data reload
```

```text
サーバーにシグナルを送信しました
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **シグナル**（PostgreSQL）: 動いているプログラムに送る「合図」。`pg_ctl reload` は、サーバーに「設定ファイルを読み直して」という合図を送ります。合図を送るだけなので、すぐに戻ってきます。

<!-- /first-use -->

PostgreSQL が、名簿をどう読んだかは、`pg_hba_file_rules` という表で確かめられます（管理者でつなぎます）。

```sql
SELECT rule_number, type, database, user_name, address, auth_method, error FROM pg_hba_file_rules;
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_hba_file_rules`**（SQL）: `pg_hba.conf` を PostgreSQL がどう読んだかを、1行ずつ見せてくれる表（ビュー）。書き間違いがあると、`error` の列に理由が出ます。

<!-- /first-use -->

```text
 rule_number | type  |         database         | user_name  |  address  |  auth_method  | error
-------------+-------+--------------------------+------------+-----------+---------------+-------
           1 | local | {all}                    | {postgres} |           | scram-sha-256 |
           2 | host  | {all}                    | {postgres} | 127.0.0.1 | scram-sha-256 |
           3 | host  | {all}                    | {postgres} | ::1       | scram-sha-256 |
           4 | host  | {rustnote,rustnote_test} | {rustnote} | 127.0.0.1 | scram-sha-256 |
           5 | host  | {rustnote,rustnote_test} | {rustnote} | ::1       | scram-sha-256 |
(5 行)
```

- `error` の列が全部空なので、書き間違いはありません。

`rustnote` で、自分のデータベースと、`postgres` データベースにつないだときの表示です。

```text
 current_user | current_database
--------------+------------------
 rustnote     | rustnote
(1 行)
```

```text
psql: エラー: "localhost"(::1)、ポート5433のサーバーへの接続に失敗しました: FATAL:  pg_hba.conf にホスト"::1"、ユーザー"rustnote"、データベース"postgres, 暗号化なし用のエントリがありません
```

- 自分のデータベースには、つなげました。
- `postgres` データベースへは、名簿に当てはまる行が無いので、パスワードを確かめる前に追い返されました。「ホスト"::1"（自分自身の IPv6 のアドレス）から、ユーザー"rustnote" が、データベース"postgres" へ、暗号化なしで来た場合の行がありません」という意味です（日本語の訳の `"postgres` の後ろの `"` が抜けているのは、PostgreSQL の訳の文のままです）。UNIT 06 の `REVOKE` と、この名簿の、**2重の守り**になっています。

### もう一歩: 実務に近い形

#### 別のパソコンから管理したいとき

管理の作業を、自分のパソコンから（例えば、画面で操作できる道具の pgAdmin で）したくなることがあります。そのためには、門（`listen_addresses`）を社内のネットワークに開け、名簿に自分のパソコンのアドレスを足し、Windows のファイアウォール（第22巻）で 5432 番を開ける、の3つが要ります。

この教材では、**おすすめしません**。代わりに、リモートデスクトップで仮想サーバーに入り、その中で psql を使います。開ける窓口が少ないほど、守りやすいからです。どうしても必要なときは、次のことを、会社の担当の人と決めてから行います。

- 名簿の ADDRESS は、管理するパソコンのアドレス1つ（`/32`）だけにする
- METHOD は `scram-sha-256` にし、通信の暗号化（SSL）も ON にする（`hostssl` の行を使う）
- アプリのロール（`rustnote`）は、外からつなげる行に入れない

### よくあるエラーと読み方

#### エラー1: `no pg_hba.conf entry`（当てはまる行が無い）

上の「手順3」で出したエラーです。

- **直し方:** エラーの文の「ホスト・ユーザー・データベース」が、名簿のどの行にも当てはまっていないので、行を足すか、つなぐときの値（`-d` など）を直します。アドレスが `::1` のように IPv6 で来ることもあるので、`127.0.0.1/32` と `::1/128` の両方を書いておきます。

#### エラー2: 書き換えたのに変わらない

`pg_hba.conf` を保存しただけでは、反映されません。

- **直し方:** `pg_ctl reload`（またはサービスの再起動）をします。`pg_hba_file_rules` で、新しい内容になっているかを確かめます。

#### エラー3: 名簿の順番を間違えた

名簿は上から順に見て、**最初に当てはまった行**で決まります。例えば、いちばん上に `host all all 127.0.0.1/32 trust`（パスワードを確かめずに通す）と書くと、その下にどんな行を書いても、自分自身から来た人は、パスワード無しで通ってしまいます。

- **直し方:** `trust` は使いません。特別な行（絞った行）を上に、広い行を下に書きます。

### RustNote ではここで使う

- RustNote は、`DATABASE_URL` の `localhost` でつなぐので、名簿の `127.0.0.1/32` か `::1/128` の行に当てはまります（どちらで来るかは、Windows が決めます）。
- RustNote の設定を間違えて、別のデータベース（`postgres` など）を指定しても、名簿で追い返されるので、気づけます。

### 練習問題

1. `listen_addresses` を `localhost` にしたまま、別のパソコンから psql でつなごうとすると、どんなエラーになると考えられますか（UNIT 05 のエラーから選んでください）。
2. `host  rustnote  rustnote  ::1/128  scram-sha-256` の行は、どんな人を通しますか。
3. `pg_hba.conf` の先頭に `host all all 127.0.0.1/32 trust` を書いてはいけないのはなぜですか。

### 解答と解説

1. UNIT 05 のエラー3（`Connection refused`）です。門が開いていないので、名簿を見る前に、つなぎ自体を断られます。
2. このコンピューター自身（IPv6 の `::1`）から、ロール `rustnote` を名乗って、データベース `rustnote` へ来た人を、scram-sha-256 のパスワードで確かめて通します。
3. 名簿は上から順に見て、最初の行で決まるからです。この行に当てはまる人（自分自身から来た、だれでも）は、パスワードを確かめずに通ってしまいます（`trust` は「信じて通す」という意味）。仮想サーバーに入れる人なら、だれでも管理者になれてしまいます。

### まとめ

- 守りは2段。門（`listen_addresses`）を `localhost` にし、名簿（`pg_hba.conf`）で「だれが・どこから・どこへ」を絞る。
- RustNote 用には、管理者は全部の DB、アプリのロールは自分の DB にだけ、どちらも自分自身からだけ、と書く。
- `pg_hba.conf` は上から順に見る。`trust` は使わない。変えたら `pg_ctl reload` し、`pg_hba_file_rules` で確かめる。

## UNIT 08: 設定とログ

### この単元のゴール

- 設定の変え方（`postgresql.conf` を書く／`ALTER SYSTEM`）と、反映のさせ方（`reload`／`restart`）を、設定ごとに選べる
- ログの集め役（`logging_collector`）を ON にし、ログを `D:\PostgreSQL\data\log` に、曜日ごとのファイルで1週間分残せる
- Windows の日本語の設定で、**ログが文字化けする理由**を説明し、`lc_messages` で防げる
- 仮想サーバーのメモリに合わせた、`shared_buffers` などの考え方を説明できる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 200" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<rect x="20" y="20" width="330" height="160" rx="12" fill="#fef2f2" stroke="#ef4444" stroke-width="2"/>
<text x="185" y="46" font-size="13" font-weight="700" fill="#b91c1c" text-anchor="middle">2つの言葉が混ざった業務日誌</text>
<text x="185" y="90" font-size="30" text-anchor="middle">📓❓</text>
<text x="185" y="124" font-size="12" fill="#0f172a" text-anchor="middle">ページによって、書き方の決まりが違う</text>
<text x="185" y="146" font-size="12" fill="#0f172a" text-anchor="middle">どちらの決まりで読んでも、どこかが読めない</text>
<rect x="370" y="20" width="330" height="160" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="535" y="46" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">決まりをそろえた業務日誌</text>
<text x="535" y="90" font-size="30" text-anchor="middle">📗✅</text>
<text x="535" y="124" font-size="12" fill="#0f172a" text-anchor="middle">受付係の言葉を英語（どの決まりでも同じ字）に</text>
<text x="535" y="146" font-size="12" fill="#0f172a" text-anchor="middle">日誌全体が UTF-8 で読める</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-13: たとえ話の絵。日誌の書き方の決まりをそろえると、全部のページが読める</div>
</div>

倉庫の受付係は、**業務日誌**（ログ）をつけています。ところが、この受付係は、自分のメモは「古い日本語の決まり（CP932）」で、お客さんの言葉は「新しい決まり（UTF-8）」で書き写してしまいます。1冊の日誌に2つの決まりが混ざるので、どちらの決まりで読んでも、どこかのページが文字化けします。

そこで、受付係のメモを**英語**で書いてもらいます。英語のアルファベットは、どちらの決まりでも同じ字なので、日誌全体が UTF-8 で読めるようになります。

> **用語:** ログ（log：プログラムが、いつ・何をしたか・何が起きたかを書き残した記録。PostgreSQL のログには、起動・停止・エラー・つないで来た人などが書かれる）

### 図で理解する

| 設定の変え方 | どこに書かれるか | 向いている時 |
|---|---|---|
| `postgresql.conf` をメモ帳で書く | `postgresql.conf` | 起動する前に決めておきたい物（ポートなど）。説明つきで残せる |
| **`ALTER SYSTEM SET 名前 = 値;`**（この単元） | `postgresql.auto.conf` | 動いているサーバーに、psql から設定したいとき。書き間違いを PostgreSQL が確かめてくれる |

| 反映のさせ方 | 例 |
|---|---|
| `reload`（止めずに読み直す。`SELECT pg_reload_conf();` でも同じ） | `pg_hba.conf`、`lc_messages`、`log_filename` などのログの設定の多く |
| `restart`（止めて起動し直す） | `port`、`listen_addresses`、`shared_buffers`、`max_connections`、`logging_collector` |

- どちらが要るかは、`postgresql.conf` の説明の `(change requires restart)` か、`SELECT name, context FROM pg_settings;` の `context` の列（`postmaster` なら再起動が要る）で分かります。
- 同じ設定が両方に書かれていたら、`postgresql.auto.conf`（`ALTER SYSTEM`）のほうが勝ちます。

### まず動かす最小コード

#### 手順1: ログの集め役を ON にする

管理者でつないで、次を打ちます。

```sql
ALTER SYSTEM SET logging_collector = on;
ALTER SYSTEM SET log_line_prefix = '%m [%p] %u@%d ';
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`ALTER SYSTEM SET`**（SQL）: サーバーの設定を変えて、`postgresql.auto.conf` に書き込みます。反映には、設定によって `reload` か `restart` が要ります。管理者だけが使えます。
> - **`logging_collector`**（設定（PostgreSQL））: ログの集め役（ログを、ファイルに書き出す専用のプログラム）を動かすかどうか。`on` にすると、データの置き場所の `log` フォルダにログのファイルができます。変えたら再起動が要ります。
> - **`log_line_prefix`**（設定（PostgreSQL））: ログの各行の先頭に付ける情報。`%m` は時刻（ミリ秒まで）、`%p` はプログラムの番号、`%u` はロール、`%d` はデータベースです。

<!-- /first-use -->

```text
ALTER SYSTEM
ALTER SYSTEM
```

`logging_collector` は再起動が要るので、`pg_ctl restart`（UNIT 04）をします。再起動の後に、わざと無い表を読んで、エラーをログに出してみます。

```sql
SHOW logging_collector;
SELECT * FROM 日本語の表;
```

```text
 logging_collector
-------------------
 on
(1 行)

ERROR:  リレーション"日本語の表"は存在しません
行 1: SELECT * FROM 日本語の表;
                    ^
```

- `リレーション` は、表のことです（PostgreSQL の言葉では、表を relation と呼びます）。

#### 手順2: ログのファイルを読む → 文字化けする

ログのファイルは、`D:\PostgreSQL\data\log` に、`postgresql-日付_時刻.log` という名前でできます。中身を、文字の決まりを1行ずつ調べながら読んだ結果です（行の先頭に、その行がどちらの決まりで読めたかを書いています）。

```text
cp932  2026-12-19 07:21:06.120 JST [32056] @ LOG:  PostgreSQL 19.0 on x86_64-windows, compiled by msvc-19.44.35230, 64-bit を起動しています
cp932  2026-12-19 07:21:06.129 JST [32056] @ LOG:  IPv6アドレス"::1"、ポート5433で待ち受けています
cp932  2026-12-19 07:21:06.129 JST [32056] @ LOG:  IPv4アドレス"127.0.0.1"、ポート5433で待ち受けています
cp932  2026-12-19 07:21:06.292 JST [26544] @ LOG:  データベースシステムは 2026-12-19 07:21:05 JST にシャットダウンしました
cp932  2026-12-19 07:21:06.364 JST [32056] @ LOG:  データベースシステムの接続受け付け準備が整いました
utf-8  2026-12-19 07:21:25.989 JST [25084] postgres@postgres ERROR:  リレーション"日本語の表"は存在しません(15文字目)
utf-8  2026-12-19 07:21:25.989 JST [25084] postgres@postgres 文:  SELECT * FROM 日本語の表;
```

- 起動のときの行（だれもつないでいない時の行）は **CP932**（Windows の古い日本語の決まり）で、つないで来た人の作業の行は **UTF-8** で書かれています。**1つのファイルに、2つの決まりが混ざっています。**
- メモ帳などで開くと、どちらかの決まりで読むので、もう片方の行が文字化けします。障害のときにログが読めないのは、とても困ります。

#### 手順3: メッセージを英語にして、決まりをそろえる

```sql
ALTER SYSTEM SET lc_messages = 'C';
SELECT pg_reload_conf();
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`lc_messages`**（設定（PostgreSQL））: PostgreSQL のメッセージ（ログやエラーの文）の言葉。`'C'` にすると英語になります。`initdb` は、Windows の設定から `Japanese_Japan.932`（日本語）にします。
> - **`pg_reload_conf()`**（SQL）: `pg_ctl reload` と同じく、設定ファイルを読み直させる関数です。psql の中から使えます。成功すると `t`（true）を返します。

<!-- /first-use -->

```text
ALTER SYSTEM
 pg_reload_conf
----------------
 t
(1 行)
```

同じエラーを出したときの、画面とログです。

```text
ERROR:  relation "日本語の表" does not exist
行 1: SELECT * FROM 日本語の表;
                    ^
```

```text
cp932  2026-12-19 07:21:53.317 JST [32056] @ LOG:  SIGHUPを受け取りました。設定ファイルをリロードしています
utf-8  2026-12-19 07:21:53.336 JST [32056] @ LOG:  parameter "lc_messages" changed to "C"
utf-8  2026-12-19 07:22:01.220 JST [17692] postgres@postgres ERROR:  relation "日本語の表" does not exist at character 15
utf-8  2026-12-19 07:22:01.220 JST [17692] postgres@postgres STATEMENT:  SELECT * FROM 日本語の表;
```

- 設定を変えた行より後は、メッセージが英語になり、すべての行が UTF-8 で読めるようになりました（1行目は、設定を読み直す前に書かれた行です）。
- 画面のエラーの `行 1:` が日本語のままなのは、これは psql（つなぐ道具）が自分で付ける言葉で、サーバーの設定とは別だからです。

> **ヒント:** 英語のメッセージは、エラーの文でインターネットを検索するときにも、たくさんの情報が見つかるという利点があります。この教材では、**本番の仮想サーバーでは `lc_messages = 'C'` にする**ことをおすすめします。この巻の UNIT 05〜07 のエラーが日本語なのは、この設定をする前に取ったからです。

#### 手順4: ログを、曜日ごとのファイルで1週間分残す

既定では、ログのファイルは起動のたびに新しい名前で作られ、古いファイルは消えずに増え続けます。そこで、**曜日の名前のファイル**（`postgresql-Mon.log` など）に書き、1週間たったら同じ名前のファイルを上書きするようにします。

```sql
ALTER SYSTEM SET log_filename = 'postgresql-%a.log';
ALTER SYSTEM SET log_truncate_on_rotation = on;
ALTER SYSTEM SET log_rotation_age = '1d';
ALTER SYSTEM SET log_rotation_size = 0;
SELECT pg_reload_conf();
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`log_filename`**（設定（PostgreSQL））: ログのファイルの名前。`%a` は曜日の短い英語の名前（`Mon`・`Tue` など）に置き換わります。
> - **`log_truncate_on_rotation`**（設定（PostgreSQL））: 新しいファイルに切り替えるとき、同じ名前のファイルがあったら、中身を消してから書くかどうか。`on` で、1週間前の同じ曜日のファイルを上書きします。
> - **`log_rotation_age`**（設定（PostgreSQL））: 何時間たったら、新しいファイルに切り替えるか。`'1d'` は1日です。
> - **`log_rotation_size`**（設定（PostgreSQL））: ファイルが何バイトになったら切り替えるか。`0` は「大きさでは切り替えない」です（大きさで切り替えると、同じ曜日の中で上書きしてしまうため）。

<!-- /first-use -->

設定の今の値を、`pg_settings` という表で確かめます。

```sql
SELECT name, setting FROM pg_settings WHERE name IN ('logging_collector','log_directory','log_filename','log_truncate_on_rotation','log_rotation_age','log_rotation_size','log_line_prefix','lc_messages') ORDER BY name;
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_settings`**（SQL）: PostgreSQL のすべての設定と、今の値・単位・反映のしかた（`context`）などを見られる表（ビュー）。
> - **`IN (…)`**（SQL）: 「かっこの中のどれかに等しい」という条件。`name IN ('a', 'b')` は `name = 'a' OR name = 'b'` と同じです。

<!-- /first-use -->

```text
           name           |      setting
--------------------------+-------------------
 lc_messages              | C
 log_directory            | log
 log_filename             | postgresql-%a.log
 log_line_prefix          | %m [%p] %u@%d
 log_rotation_age         | 1440
 log_rotation_size        | 0
 log_truncate_on_rotation | on
 logging_collector        | on
(8 行)
```

- `log_rotation_age` の `1440` は、分の単位です（1440 分 = 1日）。
- `log_directory` の `log` は、データの置き場所の中の `log` フォルダ、という意味です。

すぐに新しいファイルに切り替えたいときは、`SELECT pg_rotate_logfile();` を打ちます。切り替えた後の `log` フォルダです（この日は土曜日でした）。

```text
Name                             Length
----                             ------
postgresql-2026-12-19_072106.log   2382
postgresql-2026-12-19_073708.log   3722
postgresql-Sat.log                    0
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_rotate_logfile()`**（SQL）: ログの集め役に、今すぐ新しいファイルに切り替えさせる関数です。

<!-- /first-use -->

- 上の2つは、設定を変える前の名前のファイルです。要らなくなったら、手で消して構いません（ログのファイルは、消しても PostgreSQL は困りません）。

`ALTER SYSTEM` で変えた設定は、`postgresql.auto.conf` に書かれています。

```text
# Do not edit this file manually!
# It will be overwritten by the ALTER SYSTEM command.
logging_collector = 'on'
log_line_prefix = '%m [%p] %u@%d '
lc_messages = 'C'
log_filename = 'postgresql-%a.log'
log_truncate_on_rotation = 'on'
log_rotation_age = '1d'
log_rotation_size = '0'
```

- 先頭の2行は「このファイルは手で書きかえないでください。`ALTER SYSTEM` が上書きします」という意味です。

### もう一歩: 実務に近い形

#### メモリの設定の考え方

`initdb` が決めた `shared_buffers`（PostgreSQL が、よく使うデータを置いておくメモリ）は 128MB で、少なめです。PostgreSQL の説明書（Resource Consumption の章）には、DB 専用のサーバーなら、メモリの 25% くらいから始めるのが目安だと書かれています。

RustNote の仮想サーバーでは、PostgreSQL と RustNote が1台のメモリを分け合うので、それより控えめにします。

| 仮想サーバーのメモリ | `shared_buffers` の目安 | 変え方 |
|---|---|---|
| 4 GB | 512MB | `ALTER SYSTEM SET shared_buffers = '512MB';` の後に再起動 |
| 8 GB | 1GB | `ALTER SYSTEM SET shared_buffers = '1GB';` の後に再起動 |

- `max_connections`（同時につなげる数）は 100 のままで足ります。RustNote は、つなぎを最大 16 本まで使い回します（第19巻）。
- この教材の開発用のパソコンでは、`shared_buffers` は変えていません。

#### 時刻の設定

`initdb` は、Windows の設定から `timezone = 'Asia/Tokyo'` にしました。PostgreSQL の中では、日時を「世界で共通の時刻」で保存し、表示するときに日本の時刻に直します。仮想サーバーの Windows の時刻の地域が日本になっているか、第17巻の確認の手順で確かめておきます。

### よくあるエラーと読み方

#### エラー1: `ALTER SYSTEM` で、存在しない設定の名前を書いた

この教材を作るときに、TOAST（大きな値をしまうしくみ。第20巻）の圧縮の設定を、名前を間違えて読もうとしたときの表示です。

```text
ERROR:  設定パラメータ"toast_compression"は不明です
```

- 正しい名前は `default_toast_compression` でした。名前を間違えると、PostgreSQL が教えてくれます。`ALTER SYSTEM` も同じで、知らない名前や、範囲の外の値は、書き込む前に断られます。だから、`postgresql.conf` を手で書くより安全です。

#### エラー2: 再起動が要る設定を、reload で済ませた

`shared_buffers` などを `ALTER SYSTEM` で変えて、`reload` だけをすると、値は変わりません。ログに、`parameter "shared_buffers" cannot be changed without restarting the server`（再起動しないと変えられません）という意味の行が書かれます。

- **直し方:** 再起動します（本番では、アプリを使う人が少ない時間に）。`SELECT name, setting, pending_restart FROM pg_settings WHERE pending_restart;` で、再起動を待っている設定を一覧にできます。

### RustNote ではここで使う

- RustNote の不具合を調べるとき、RustNote のログ（第22巻）と、PostgreSQL のログ（`D:\PostgreSQL\data\log`）を、**時刻で突き合わせて**読みます。`log_line_prefix` の `%m`（ミリ秒までの時刻）が、そのために役立ちます。
- RustNote の SQL がエラーになると、PostgreSQL のログに `ERROR:` と、その SQL（`STATEMENT:`）が書かれます。ノートの本文などが SQL の中に直接書かれることは無い（RustNote は値を `$1` のような印で別に渡す。第19巻）ので、ログに利用者の書いた内容が残ることは、ふつうはありません。

### 練習問題

1. `ALTER SYSTEM SET port = 5434;` の後、`SELECT pg_reload_conf();` だけをしました。ポートは変わりますか。
2. Windows の日本語の設定で、PostgreSQL のログが文字化けするのはなぜですか。
3. `log_filename = 'postgresql-%a.log'` と `log_truncate_on_rotation = on` にすると、ログは何日分残りますか。

### 解答と解説

1. 変わりません。`port` は再起動が要る設定です（`pg_settings` の `context` が `postmaster`）。
2. サーバーのメッセージ（`lc_messages` が日本語）は CP932 で、つないで来た人の作業に関わる行は UTF-8 で書かれ、1つのファイルに2つの文字の決まりが混ざるからです。`lc_messages = 'C'` にして、メッセージを英語にすると、そろいます。
3. 7日分です。曜日ごとのファイルが7つでき、次の週の同じ曜日に、中身を消して書き直します。

### まとめ

- 設定は `ALTER SYSTEM SET` で変え、設定ごとに `reload` か `restart` で反映する。
- `logging_collector = on` で、ログを `D:\PostgreSQL\data\log` にファイルで残す。曜日ごとのファイルで1週間分にする。
- 本番では `lc_messages = 'C'` にして、ログの文字化けを防ぐ。
- `shared_buffers` は、仮想サーバーのメモリに合わせて控えめに増やす（8 GB なら 1GB が目安）。

## UNIT 09: バックアップと復元

### この単元のゴール

- `pg_dump` で、動いたままのデータベースの写し（バックアップ）を取れる
- `pg_restore` で、写しを**別のデータベース**に戻し、中身を確かめられる（「戻せることを試す」までがバックアップ）
- 毎晩のバックアップを PowerShell のスクリプトにして、失敗したときにログで分かるようにできる
- ロール（利用者）の写しを `pg_dumpall --globals-only` で取る理由を説明できる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 210" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-0901" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="40" width="190" height="130" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="115" y="66" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">倉庫（rustnote）</text>
<text x="115" y="110" font-size="34" text-anchor="middle">🏬</text>
<text x="115" y="150" font-size="11" fill="#0f172a" text-anchor="middle">営業中のまま</text>
<rect x="265" y="40" width="190" height="130" rx="12" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="360" y="66" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">棚卸しの記録（.dump）</text>
<text x="360" y="110" font-size="34" text-anchor="middle">📦</text>
<text x="360" y="150" font-size="11" fill="#0f172a" text-anchor="middle">ある時点の全部の品物と棚</text>
<rect x="510" y="40" width="190" height="130" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="605" y="66" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">別の倉庫で組み立て</text>
<text x="605" y="110" font-size="34" text-anchor="middle">🏗️</text>
<text x="605" y="150" font-size="11" fill="#0f172a" text-anchor="middle">本当に戻せるか試す</text>
<line x1="210" y1="105" x2="261" y2="105" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0901)"/>
<text x="236" y="96" font-size="10" fill="#475569" text-anchor="middle">pg_dump</text>
<line x1="455" y1="105" x2="506" y2="105" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-0901)"/>
<text x="481" y="96" font-size="10" fill="#475569" text-anchor="middle">pg_restore</text>
<text x="360" y="198" font-size="11" fill="#475569" text-anchor="middle">記録を取るだけでなく、別の場所で組み立て直せることを確かめて、初めて安心できる</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-14: たとえ話の絵。棚卸しの記録を取り、別の倉庫で組み立て直せるかを試す</div>
</div>

倉庫が火事になっても困らないように、毎晩、**棚卸しの記録**を取ります。営業中（アプリが動いたまま）でも、ある一瞬の、全部の棚と品物の状態を書き写せるのが `pg_dump` です。

ただし、記録を取っただけでは安心できません。いざという時に「記録の文字がにじんで読めなかった」では困ります。そこで、ときどき**別の倉庫で、記録から組み立て直してみる**（`pg_restore`）練習をします。

> **用語:** バックアップ（backup：もしもの時に戻せるように取っておく、データの写し）／リストア（restore：写しから、データを元に戻すこと。「復元」とも言う）

### 図で理解する

| 道具 | 何をするか | この巻での使い方 |
|---|---|---|
| `pg_dump` | 1つのデータベースの、表の形と中身を、1つのファイルに書き出す | `-Fc`（カスタム形式）で、毎晩 `D:\PostgreSQL\backup` へ |
| `pg_restore` | `pg_dump -Fc` のファイルを読んで、データベースに戻す | 別のデータベースに戻して、確かめる |
| `pg_dumpall --globals-only` | ロール（利用者）など、データベースの外にある物を書き出す | 仮想サーバーを作り直すとき用に、ときどき |

- `pg_dump` は、データベースの中の物（表・中身・索引・制約）だけを書き出します。**ロールは入りません。** 新しいサーバーに戻すときは、先にロールを作っておく（UNIT 06）か、`pg_dumpall --globals-only` の写しを使います。
- 画像も、DB の中（`note_images` の表）に入っているので、`pg_dump` のファイル1つに全部入ります。ファイルの置き場所を別に考えなくてよいのが、画像を DB に入れる利点の1つです（第20巻）。

### まず動かす最小コード

この単元の実行結果は、RustNote（第19巻〜第21巻で作る物）を一度動かして、ノート1件と画像2枚を入れた状態で取りました。

#### 手順1: 今のデータベースの中を見る

```powershell
psql -h localhost -p 5433 -U rustnote -d rustnote -c "\dt+"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`psql -c`**（PostgreSQL のコマンド）: 1つの命令（SQL か `\` の命令）を実行して、すぐ終わります。PowerShell から、結果だけを見たいときに便利です。
> - **`\dt+`**（psql の命令）: 表（table）の一覧を、大きさなどの詳しい情報（`+`）つきで表示します。

<!-- /first-use -->

```text
                                          テーブル一覧
 スキーマ |       名前        |  タイプ  |  所有者  | 永続性 | アクセスメソッド | サイズ | 説明
----------+-------------------+----------+----------+--------+------------------+--------+------
 public   | note_images       | テーブル | rustnote | 永続   | heap             | 96 kB  |
 public   | notes             | テーブル | rustnote | 永続   | heap             | 16 kB  |
 public   | schema_migrations | テーブル | rustnote | 永続   | heap             | 16 kB  |
 public   | sessions          | テーブル | rustnote | 永続   | heap             | 16 kB  |
 public   | users             | テーブル | rustnote | 永続   | heap             | 16 kB  |
(5 行)
```

- RustNote が起動のときに作った5つの表です（第19巻のマイグレーション）。持ち主は、すべて `rustnote` です。
- `public` は、表を入れる箱（スキーマ）の名前です。何も指定しないと、ここに作られます。

#### 手順2: `pg_dump` で写しを取る

```powershell
mkdir D:\PostgreSQL\backup
pg_dump -h localhost -p 5433 -U rustnote -d rustnote -Fc -f D:\PostgreSQL\backup\rustnote-20261219-0900.dump
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_dump`**（PostgreSQL のコマンド）: 1つのデータベースを、ファイルに書き出す（バックアップする）道具。データベースを止めずに、ある一瞬の状態を書き出せます。
> - **`pg_dump -Fc`**（PostgreSQL のコマンド）: 「カスタム形式」（PostgreSQL 専用の、圧縮された形）で書き出します。`pg_restore` で、表を選んで戻すなどができます。何も付けないと、SQL の文の並び（テキスト）になります。
> - **`pg_dump -f`**（PostgreSQL のコマンド）: 書き出すファイルの名前。

<!-- /first-use -->

- 成功したときは、何も表示されません。この時は 0.8 秒で終わりました。
- ファイルの名前に、日付と時刻（`20261219-0900`）を入れます。何日分も残すとき、いつの写しかが一目で分かります。

```powershell
Get-Item D:\PostgreSQL\backup\rustnote-20261219-0900.dump | Format-Table Name, Length -AutoSize
```

```text
Name                        Length
----                        ------
rustnote-20261219-0900.dump  60502
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Get-Item`**（PowerShell）: ファイルやフォルダの情報（名前・大きさ・更新日時など）を取り出します。
> - **`Format-Table … -AutoSize`**（PowerShell）: 結果を、指定した列だけの表にして表示します。`-AutoSize` は、列の幅を中身に合わせます。

<!-- /first-use -->

- 60,502 バイト（約 59 KB）です。画像2枚（圧縮した後の合計 37,866 バイト。第20巻）も含めて、これだけの大きさです。

#### 手順3: 写しの中身の目次を見る

```powershell
pg_restore --list D:\PostgreSQL\backup\rustnote-20261219-0900.dump
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_restore --list`**（PostgreSQL のコマンド）: カスタム形式の写しに入っている物の一覧（目次）を表示します。データベースには何もしません。写しが壊れていないかの、簡単な確かめにもなります。

<!-- /first-use -->

```text
;
; Archive created at 2026-12-19 08:31:04
;     dbname: rustnote
;     TOC Entries: 34
;     Compression: gzip
;     Dump Version: 1.16-0
;     Format: CUSTOM
;     Integer: 4 bytes
;     Offset: 8 bytes
;     Dumped from database version: 19.0
;     Dumped by pg_dump version: 19.0
;
;
; Selected TOC Entries:
;
232; 1259 24674 TABLE public note_images rustnote
231; 1259 24673 SEQUENCE public note_images_id_seq rustnote
229; 1259 24626 TABLE public notes rustnote
（中略）
5114; 0 24674 TABLE DATA public note_images rustnote
5111; 0 24626 TABLE DATA public notes rustnote
（中略）
4953; 2606 24696 FK CONSTRAINT public note_images note_images_note_id_fkey rustnote
4951; 2606 24647 FK CONSTRAINT public notes notes_user_id_fkey rustnote
4952; 2606 24666 FK CONSTRAINT public sessions sessions_user_id_fkey rustnote
```

- 上の `;` の行は、写しの情報です。`Archive created at` が写しを取った日時、`Compression: gzip` は「圧縮して書いた」という意味です。
- 下の行が目次です。`TABLE` は表の形、`TABLE DATA` は表の中身、`CONSTRAINT`・`INDEX`・`FK CONSTRAINT` は、約束（制約）と索引です。`SEQUENCE` は、`id` の番号を1つずつ増やして配る係です。
- 長いので、途中を「（中略）」にしました。全部で 34 個の物が入っています（`TOC Entries: 34`）。

#### 手順4: 別のデータベースに戻して、確かめる

戻す練習は、本物の `rustnote` ではなく、**新しく作った別のデータベース**で行います。戻すのは管理の作業なので、管理者で行います。

```powershell
psql -h localhost -p 5433 -U postgres -d postgres -c "CREATE DATABASE rustnote_restore OWNER rustnote;"
pg_restore -h localhost -p 5433 -U postgres -d rustnote_restore --no-owner --role=rustnote D:\PostgreSQL\backup\rustnote-20261219-0900.dump
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_restore`**（PostgreSQL のコマンド）: `pg_dump -Fc` の写しを読んで、`-d` のデータベースに戻します。
> - **`pg_restore --no-owner`**（PostgreSQL のコマンド）: 写しに書かれた「持ち主」をそのまま使わないという指定。
> - **`pg_restore --role=rustnote`**（PostgreSQL のコマンド）: 戻すときに、`rustnote` として作業します。`--no-owner` と組み合わせると、戻した表の持ち主が `rustnote` になります（管理者の物にならない）。

<!-- /first-use -->

```text
CREATE DATABASE
```

- `pg_restore` は、成功したときは何も表示しません。この時は 1.1 秒で終わりました。

戻したデータベースの中を確かめます。

```sql
SELECT (SELECT count(*) FROM users) AS users,
       (SELECT count(*) FROM notes) AS notes,
       (SELECT count(*) FROM note_images) AS images,
       (SELECT sum(length(data)) FROM note_images) AS image_bytes;
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`count(*)`**（SQL）: 行の数を数えます。
> - **`sum(length(data))`**（SQL）: `length` は、bytea（バイトの並び）の列なら、バイト数を返します。`sum` で、全部の行の合計にします。
> - **`AS 名前`**（SQL）: 結果の列に、名前を付けます。
> - **`(SELECT …)`**（SQL）: SQL の中に、かっこで別の `SELECT` を入れられます（副問い合わせ）。ここでは、4つの数を1行に並べるために使っています。

<!-- /first-use -->

```text
 users | notes | images | image_bytes
-------+-------+--------+-------------
     1 |     1 |      2 |       37866
(1 行)
```

```text
                    テーブル一覧
 スキーマ |       名前        |  タイプ  |  所有者
----------+-------------------+----------+----------
 public   | note_images       | テーブル | rustnote
 public   | notes             | テーブル | rustnote
 public   | schema_migrations | テーブル | rustnote
 public   | sessions          | テーブル | rustnote
 public   | users             | テーブル | rustnote
(5 行)
```

- 元のデータベースと同じ件数で、画像の中身（37,866 バイト）も戻っています。表の持ち主も `rustnote` です。
- 確かめたら、練習のデータベースは消しておきます。

```powershell
psql -h localhost -p 5433 -U postgres -d postgres -c "DROP DATABASE rustnote_restore;"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`DROP DATABASE`**（SQL）: データベースを、中身ごと消します。取り消せないので、名前をよく確かめてから打ちます。つながっている人がいると消せません。

<!-- /first-use -->

```text
DROP DATABASE
```

### もう一歩: 実務に近い形

#### 毎晩のバックアップを、スクリプトにする

毎晩、人の手を使わずにバックアップを取るために、PowerShell のスクリプトを作り、Windows の「タスク スケジューラ」（決まった時刻にプログラムを動かす Windows の機能）から動かします。

`D:\PostgreSQL\backup-rustnote.ps1`（メモ帳で作り、文字コードは「UTF-8 (BOM 付き)」で保存します）:

```powershell
# RustNote のデータベースを、毎晩バックアップするスクリプト（タスク スケジューラから動かす）
# - pg_dump の「カスタム形式」（-Fc）で、日付と時刻の入った名前のファイルに書く
# - 書いている途中は .partial という名前にし、成功したときだけ .dump に名前を変える
#   （失敗したときに、空や途中までのファイルがバックアップのふりをして残らないように）
# - 14 日より古いバックアップは消す
# - 結果を backup.log に 1 行ずつ足す
$ErrorActionPreference = 'Stop'

$PgBin     = 'D:\PostgreSQL\19\bin'
$BackupDir = 'D:\PostgreSQL\backup'
$KeepDays  = 14
$Port      = 5432
# パスワードのファイル（管理者と SYSTEM だけが読めるようにしておく）
$env:PGPASSFILE = Join-Path $BackupDir 'pgpass.conf'

$stamp   = Get-Date -Format 'yyyyMMdd-HHmmss'
$file    = Join-Path $BackupDir "rustnote-$stamp.dump"
$partial = "$file.partial"
$log     = Join-Path $BackupDir 'backup.log'

function Write-Log($message) {
    $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $message"
    Add-Content -Path $log -Value $line -Encoding UTF8
    Write-Output $line
}

try {
    # pg_dump のエラーの文（標準エラー出力）も受け取って、ログに書けるようにする。
    # Windows PowerShell 5.1 では、この間だけ 'Continue' にしないと、1 行目で止まってしまう
    $ErrorActionPreference = 'Continue'
    $output = & "$PgBin\pg_dump.exe" -h localhost -p $Port -U rustnote -d rustnote -w -Fc -f $partial 2>&1 |
        ForEach-Object { "$_" }
    $code = $LASTEXITCODE
    $ErrorActionPreference = 'Stop'
    if ($code -ne 0) { throw "pg_dump が失敗しました（終了コード $code）: $($output -join ' ')" }

    Rename-Item -Path $partial -NewName (Split-Path $file -Leaf)
    $size = (Get-Item $file).Length
    Write-Log "成功: $file（$size バイト）"

    # 古いバックアップを消す
    $limit = (Get-Date).AddDays(-$KeepDays)
    Get-ChildItem $BackupDir -Filter 'rustnote-*.dump' |
        Where-Object { $_.LastWriteTime -lt $limit } |
        ForEach-Object {
            Remove-Item $_.FullName
            Write-Log "古いバックアップを消しました: $($_.Name)"
        }
    exit 0
} catch {
    Remove-Item -Path $partial -ErrorAction SilentlyContinue
    Write-Log "失敗: $($_.Exception.Message)"
    exit 1
}
```

> **▼ このスクリプトがやること（日本語で）:** パスワードのファイルの場所を決め、`pg_dump` で `rustnote-日付-時刻.dump.partial` に書き出します。成功したら名前の `.partial` を外し、ログに「成功」と大きさを書きます。それから、14 日より前に作ったバックアップを消します。途中で失敗したら、書きかけのファイルを消して、ログに「失敗」と理由を書きます。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`$ErrorActionPreference = 'Stop'`**（PowerShell）: コマンドでエラーが起きたら、そこで止めて `catch` へ進む、という指定。既定（`'Continue'`）では、エラーを表示して次の行へ進んでしまいます。
> - **`$変数 = 値`**（PowerShell）: 変数（値に付ける名札）を作ります。PowerShell の変数は `$` で始めます。
> - **`$env:PGPASSFILE`**（PowerShell）: 環境変数 `PGPASSFILE`（パスワードのファイルの場所）を、このスクリプトの中だけ決めます。
> - **`Join-Path`**（PowerShell）: フォルダの名前とファイルの名前を、`\` でつなぎます。
> - **`Get-Date -Format 'yyyyMMdd-HHmmss'`**（PowerShell）: 今の日時を、決まった形の文字にします。`yyyy` は年、`MM` は月、`dd` は日、`HH` は時（24時間）、`mm` は分、`ss` は秒です。
> - **`"…$変数…"`**（PowerShell）: `"`（ダブルクォート）で囲んだ文字の中の `$変数` は、変数の中身に置き換わります。`$(…)` と書くと、かっこの中の式の結果が入ります。`'`（シングルクォート）の中では置き換わりません。
> - **`function 名前($引数) { … }`**（PowerShell）: 何度も使う手順に名前を付けます（関数）。
> - **`Add-Content -Encoding UTF8`**（PowerShell）: ファイルの最後に、1行足します。
> - **`Write-Output`**（PowerShell）: 結果を出力します（画面に出る）。
> - **`try { … } catch { … }`**（PowerShell）: `try` の中でエラーが起きたら、`catch` の中を実行します。`$_.Exception.Message` で、エラーの文を読めます。
> - **`& "パス\pg_dump.exe" …`**（PowerShell）: `&` は「この場所のプログラムを実行する」という印です。パスを `"` で囲んだときに要ります。
> - **`2>&1`**（PowerShell）: エラーの出力（2番）を、ふつうの出力（1番）に合流させて、変数で受け取れるようにします。
> - **`ForEach-Object { "$_" }`**（PowerShell）: 1行ずつ、ふつうの文字に変えます。
> - **`$LASTEXITCODE`**（PowerShell）: 直前に動かしたプログラムの「終了コード」（0 なら成功、それ以外は失敗）が入っています。
> - **`throw "…"`**（PowerShell）: わざとエラーを起こして、`catch` へ進みます。
> - **`-join ' '`**（PowerShell）: 何行かの文字を、空白でつないで1行にします。
> - **`-ne`**（PowerShell）: 「等しくない」を比べる演算子です（not equal）。`-lt` は「より小さい」（less than）です。
> - **`Rename-Item -NewName`**（PowerShell）: ファイルの名前を変えます。
> - **`Split-Path -Leaf`**（PowerShell）: パスの、最後の部分（ファイルの名前）だけを取り出します。
> - **`(Get-Date).AddDays(-14)`**（PowerShell）: 今から14日前の日時です。
> - **`Get-ChildItem -Filter`**（PowerShell）: フォルダの中のファイルの一覧を、名前の形（`rustnote-*.dump`。`*` は何でもよい）で絞って取り出します。
> - **`Where-Object { … }`**（PowerShell）: 条件に合う物だけを残します。`$_` は、今見ている1つです。`LastWriteTime` は、最後に書いた日時です。
> - **`-ErrorAction SilentlyContinue`**（PowerShell）: コマンドに付けると、エラーが起きても表示せず、止まらずに進みます。ここでは「消す物（`.partial`）が無くてもエラーにしない」ために使っています。
> - **`exit 0`・`exit 1`**（PowerShell）: スクリプトを終わり、終了コードを返します。タスク スケジューラは、この数で成功（0）と失敗を見分けます。

<!-- /first-use -->

パスワードのファイル `D:\PostgreSQL\backup\pgpass.conf` には、UNIT 05 と同じ形で1行書きます。

```text
localhost:5432:rustnote:rustnote:ここにrustnoteのパスワード
```

> **注意:** このファイルは、**管理者と SYSTEM（タスク スケジューラが使う、Windows 自身の利用者）だけが読める**ようにします。管理者の PowerShell で、次のように許可を絞ります（`/inheritance:r` は親のフォルダの許可を引き継がない、`/grant:r` は今の許可を置き換えて与える、という意味です）。この教材の開発用のパソコンの D: ドライブは exFAT（アクセス許可のしくみが無い形式）だったため、`icacls` はこの教材では試していません。仮想サーバーのディスクは、ふつう NTFS（アクセス許可のしくみがある形式）です。

```powershell
icacls D:\PostgreSQL\backup\pgpass.conf /inheritance:r /grant:r "BUILTIN\Administrators:F" "NT AUTHORITY\SYSTEM:R"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`icacls /inheritance:r`**（Windows のコマンド）: 親のフォルダから引き継いだ許可を外します。
> - **`icacls /grant:r`**（Windows のコマンド）: 許可を「足す」のではなく「置き換えて」与えます。`F` はフル コントロール、`R` は読むだけです。

<!-- /first-use -->

この教材では、練習のサーバー（5433 番）に向けた写しのスクリプトで、2回試しました。1回目は成功、2回目はパスワードのファイルを消して、わざと失敗させました。あらかじめ、20日前の日付のバックアップのファイル（`rustnote-20261129-0200.dump`）を置いておき、古い物が消えるかも確かめました。

```text
2026-12-19 08:32:38 成功: D:\PostgreSQL\backup\rustnote-20261219-083238.dump（60516 バイト）
2026-12-19 08:32:38 古いバックアップを消しました: rustnote-20261129-0200.dump
```

```text
2026-12-19 08:32:40 失敗: pg_dump が失敗しました（終了コード 1）: pg_dump: エラー: "localhost"(::1)、ポート5433のサーバーへの接続に失敗しました: fe_sendauth: no password supplied
```

- 失敗したときは、ログに理由まで書かれます。`.partial` のファイルも残っていませんでした。

> **ヒント:** 最初に作ったスクリプトは、`.partial` を使わず、いきなり `.dump` に書いていました。すると、失敗したときに **0 バイトのファイル**が残り、しかも同じ分に取った成功のファイルを上書きしてしまいました（名前の時刻が分までだったため）。今の形（`.partial` に書いて、成功したら名前を変える・時刻は秒まで入れる）は、その失敗から直した物です。「失敗したときに何が残るか」も、必ず試しておきましょう。

#### タスク スケジューラに登録する（この教材では実行していない）

管理者の PowerShell で、毎晩 2 時に SYSTEM として動かすように登録します。**この教材では、管理者の権限が要るため実行していません。**

```powershell
$action  = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -ExecutionPolicy Bypass -File D:\PostgreSQL\backup-rustnote.ps1'
$trigger = New-ScheduledTaskTrigger -Daily -At 2:00
Register-ScheduledTask -TaskName 'RustNote DB バックアップ' -Action $action -Trigger $trigger -User 'NT AUTHORITY\SYSTEM' -RunLevel Highest
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`New-ScheduledTaskAction`**（PowerShell）: タスク スケジューラで「何を動かすか」を作ります。`-Execute` がプログラム、`-Argument` がそれに渡す引数です。
> - **`New-ScheduledTaskTrigger -Daily -At 2:00`**（PowerShell）: 「いつ動かすか」を作ります。毎日 2 時です。
> - **`Register-ScheduledTask`**（PowerShell）: タスクを登録します。`-User 'NT AUTHORITY\SYSTEM'` で、だれもログインしていなくても動きます。
> - **`powershell.exe -NoProfile -ExecutionPolicy Bypass -File`**（PowerShell）: PowerShell を、個人の設定を読まずに（`-NoProfile`）、スクリプトの実行の制限を、この1回だけ外して（`-ExecutionPolicy Bypass`）、ファイルのスクリプトを動かします。

<!-- /first-use -->

- 登録した後は、「タスク スケジューラ」の画面で、そのタスクを右クリックして「実行する」を選ぶと、すぐに試せます。`backup.log` に「成功」の行が増えるかを確かめます。
- バックアップのファイルは、**仮想サーバーの外**にも写します（仮想サーバーごと壊れたときのため）。どこに写すか（会社のファイルサーバーなど）は、仮想サーバーを申請するときに、担当の人と決めます（第22巻）。

#### ロール（利用者）の写し

`pg_dump` には、ロールが入りません。仮想サーバーを作り直すときのために、ロールの写しも取っておきます（管理者で）。

```powershell
pg_dumpall -h localhost -p 5433 -U postgres --globals-only -f D:\PostgreSQL\backup\globals-20261219.sql
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_dumpall --globals-only`**（PostgreSQL のコマンド）: サーバー全体のうち、ロールなど「どのデータベースにも属さない物」だけを、SQL の文の形で書き出します。

<!-- /first-use -->

書き出されたファイルの中身です（パスワードの部分と、毎回変わるランダムな文字は、ここでは省略しています）。

```text
--
-- PostgreSQL database cluster dump
--

\restrict （毎回違うランダムな文字）

SET default_transaction_read_only = off;

SET client_encoding = 'SJIS';
SET standard_conforming_strings = on;

--
-- Roles
--

CREATE ROLE postgres;
ALTER ROLE postgres WITH SUPERUSER INHERIT CREATEROLE CREATEDB LOGIN REPLICATION BYPASSRLS PASSWORD 'SCRAM-SHA-256$（省略）';
CREATE ROLE rustnote;
ALTER ROLE rustnote WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS PASSWORD 'SCRAM-SHA-256$（省略）';
```

- `PASSWORD 'SCRAM-SHA-256$…'` は、パスワードそのものではなく、確かめるための計算の結果（ハッシュ）です。それでも、**このファイルは秘密として扱います**（パスワードを当てる手がかりになるため）。
- `\restrict` は、このファイルを戻すときに、途中に紛れ込んだ別の命令が動かないようにするための印です（PostgreSQL の新しい版で入りました）。
- `SET client_encoding = 'SJIS'` は、書き出したときの PowerShell の文字の決まり（CP932）が、そのまま書かれた物です。ロールの名前に日本語を使っていなければ、影響はありません。

### よくあるエラーと読み方

#### エラー1: 新しいデータベースに戻せない（`no pg_hba.conf entry`）

最初、戻す練習を、アプリのロール `rustnote` で行おうとしたときの表示です。

```text
pg_restore: エラー: "localhost"(::1)、ポート5433のサーバーへの接続に失敗しました: FATAL:  no pg_hba.conf entry for host "::1", user "rustnote", database "rustnote_restore", no encryption
```

- UNIT 07 で、`rustnote` は `rustnote` と `rustnote_test` にしかつなげないように絞ったので、新しい `rustnote_restore` には入れません。守りが、ちゃんと働いています（メッセージが英語なのは、UNIT 08 で `lc_messages = 'C'` にしたからです）。
- **直し方:** 戻す作業は管理者（`postgres`）で行い、`--no-owner --role=rustnote` で、表の持ち主を `rustnote` にします（手順4の形）。

#### エラー2: 同じデータベースに、もう一度戻そうとした

手順4の後に、同じ `rustnote_restore` へ、もう一度 `pg_restore` をしたときの表示です（長いので、最初と最後だけ）。

```text
pg_restore: エラー: could not execute query: ERROR:  relation "note_images" already exists
コマンド: CREATE TABLE public.note_images (
    id bigint NOT NULL,
（中略）
pg_restore: 警告: リストア中に無視されたエラー数: 26
```

- 「表 `note_images` はすでにある」ので、作れませんでした。`pg_restore` は、エラーがあっても最後まで進み、最後に「無視したエラーの数」を表示します。**この数が 0 でなければ、戻し方を見直します。**
- **直し方:** 空のデータベースに戻します。本物の `rustnote` を戻すときは、RustNote を止めてから、`DROP DATABASE rustnote;` → `CREATE DATABASE rustnote OWNER rustnote;` → `REVOKE CONNECT …`（UNIT 06）→ `pg_restore` の順にします。消す前に、**今の状態のバックアップも取っておきます**（戻し方を間違えたときに、やり直せるように）。

#### エラー3: 日本語の入った SQL のファイルを `-f` で流すと、文字のエラー

練習の SQL のファイル（UTF-8 で保存した物）を、`psql -f` で流したときの表示です（ファイルの場所の部分は短くしています）。

```text
psql:seed.sql:6: ERROR:  符号化方式"SJIS"においてバイト列0x84 0xe3である文字は符号化方式"UTF8"で等価な文字を持ちません
```

- psql は、PowerShell の画面の文字の決まり（日本語の Windows では CP932、PostgreSQL の名前では SJIS）に合わせて、文字を読みます。ファイルは UTF-8 なのに、SJIS として読んだので、日本語の文字が壊れました。
- **直し方:** SQL のファイルの1行目に `\encoding UTF8` を書きます（「このファイルは UTF-8 です」と psql に伝える）。この教材では、これで正しく入りました。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`\encoding UTF8`**（psql の命令）: psql が送り受けする文字の決まりを、UTF-8 にします。SQL のファイルの先頭に書くと、そのファイルを UTF-8 として読みます。

<!-- /first-use -->

### RustNote ではここで使う

- RustNote のデータは、ノートも画像も、全部 PostgreSQL の中にあります。だから、**`pg_dump` のファイル1つ**が、RustNote のバックアップのすべてです。
- 戻したら、RustNote を起動して、ノートと画像が見えるかを、画面でも確かめます（第22巻の「戻す訓練」）。

### 練習問題

1. バックアップを取ったら、なぜ「別のデータベースに戻してみる」ところまでするのですか。
2. `pg_dump` だけでは足りず、`pg_dumpall --globals-only` も取っておくのは、どんな時のためですか。
3. バックアップのスクリプトで、いきなり `.dump` の名前に書かずに、`.partial` に書いてから名前を変えるのはなぜですか。

### 解答と解説

1. 写しが壊れていないか、戻し方が正しいかは、実際に戻してみないと分からないからです。いざという時に初めて試すと、手順が分からなかったり、写しが使えなかったりします。
2. 仮想サーバーを新しく作り直すときなど、ロールがまだ無いサーバーに戻すときのためです。`pg_dump` の写しにはロールが入っていないので、先にロールを作る必要があります。
3. 失敗したときに、空や途中までのファイルが `.dump` の名前で残ると、「バックアップがある」と勘違いしてしまうからです。成功したときだけ `.dump` の名前にすれば、`.dump` のファイルは、どれも最後まで書けた物だと分かります。

### まとめ

- `pg_dump -Fc` で、動いたまま、データベースを1つのファイルに書き出す。画像も入る。
- `pg_restore --list` で目次を見る。別のデータベースに `--no-owner --role=rustnote` で戻し、件数で確かめる。
- 毎晩のバックアップは PowerShell のスクリプトにし、`.partial` → 名前を変える、古い物を消す、ログを書く。タスク スケジューラで SYSTEM として動かす。
- ロールは `pg_dumpall --globals-only` で別に取る。どのバックアップのファイルも、秘密として扱い、仮想サーバーの外にも写す。

## UNIT 10: 版の更新（マイナー版とメジャー版）

### この単元のゴール

- マイナー版の更新（例: 19.0 → 19.1）と、メジャー版の更新（例: 19 → 20）の違いを説明できる
- マイナー版の更新を、「止める → プログラムのフォルダを入れ替える → 起動する」の手順でできる
- メジャー版の更新を、`pg_upgrade` の練習（この教材では 18 → 19 で実際に行った）で、手順と注意を説明できる

### たとえ話でつかむ

| 倉庫 | PostgreSQL |
|---|---|
| 同じ型のフォークリフトの、部品の取り替え（ブレーキの直しなど） | **マイナー版の更新**（19.0 → 19.1）: 直しだけ。棚（データの置き場所）はそのまま使える |
| 新しい型のフォークリフトに替える。棚の並べ方の決まりも変わるので、品物を新しい棚に移し替える | **メジャー版の更新**（19 → 20）: データの置き場所の形が変わる。`pg_upgrade` で移す |

> **用語:** マイナー版（minor version：19.0 → 19.1 のように、点の後ろが増える版。不具合やセキュリティの直しだけで、データの形は変わらない）／メジャー版（major version：19 → 20 のように、点の前が増える版。新しい機能が入り、データの置き場所の形も変わる。1年に1回出る）

### 図で理解する

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 250" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-18-1001" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<text x="180" y="26" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">マイナー版（19.0 → 19.1）</text>
<rect x="30" y="44" width="120" height="50" rx="8" fill="#eff6ff" stroke="#3b82f6"/>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="90" y="74" font-size="12" fill="#1d4ed8" text-anchor="middle">19\（19.0）</text>
<rect x="210" y="44" width="120" height="50" rx="8" fill="#eff6ff" stroke="#3b82f6"/>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="270" y="74" font-size="12" fill="#1d4ed8" text-anchor="middle">19\（19.1）</text>
<line x1="150" y1="69" x2="206" y2="69" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-1001)"/>
<text x="178" y="60" font-size="10" fill="#475569" text-anchor="middle">入れ替え</text>
<rect x="100" y="140" width="160" height="60" rx="8" fill="#ecfdf5" stroke="#10b981"/>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="180" y="168" font-size="12" fill="#047857" text-anchor="middle">data\</text>
<text x="180" y="188" font-size="11" fill="#047857" text-anchor="middle">そのまま使う</text>
<line x1="90" y1="94" x2="150" y2="138" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/>
<line x1="270" y1="94" x2="210" y2="138" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/>
<line x1="360" y1="20" x2="360" y2="230" stroke="#cbd5e1" stroke-width="1"/>
<text x="540" y="26" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">メジャー版（19 → 20）</text>
<rect x="390" y="44" width="120" height="50" rx="8" fill="#fff7ed" stroke="#f97316"/>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="450" y="74" font-size="12" fill="#c2410c" text-anchor="middle">19\</text>
<rect x="570" y="44" width="120" height="50" rx="8" fill="#fff7ed" stroke="#f97316"/>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="630" y="74" font-size="12" fill="#c2410c" text-anchor="middle">20\</text>
<rect x="390" y="140" width="120" height="60" rx="8" fill="#ecfdf5" stroke="#10b981"/>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="450" y="168" font-size="12" fill="#047857" text-anchor="middle">data\（古い形）</text>
<text x="450" y="188" font-size="11" fill="#047857" text-anchor="middle">確かめた後に消す</text>
<rect x="570" y="140" width="120" height="60" rx="8" fill="#ecfdf5" stroke="#10b981"/>
<text font-family="Cascadia Mono, Consolas, Yu Gothic UI, monospace" x="630" y="168" font-size="12" fill="#047857" text-anchor="middle">data20\（新しい形）</text>
<text x="630" y="188" font-size="11" fill="#047857" text-anchor="middle">initdb で作る</text>
<line x1="510" y1="170" x2="566" y2="170" stroke="#475569" stroke-width="2" marker-end="url(#ar-18-1001)"/>
<text x="538" y="160" font-size="10" fill="#475569" text-anchor="middle">pg_upgrade</text>
<line x1="450" y1="94" x2="450" y2="138" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/>
<line x1="630" y1="94" x2="630" y2="138" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図18-15: マイナー版はプログラムだけを入れ替える。メジャー版は、新しいデータの置き場所を作って移す</div>
</div>

### まず動かす最小コード（マイナー版の更新）

2026-12-19 の時点で、19 の新しいマイナー版（19.1）は、まだ出ていません。そのため、**この手順は、この教材では実行していません。** 手順は、UNIT 02 で zip を置いたときと同じ考え方です。

1. 新しい版の zip を、UNIT 02 と同じ手順でダウンロードし、ハッシュを確かめ、`D:\PostgreSQL\download\` で展開する（まだ入れ替えない）
2. RustNote のサービスを止める（第22巻）。続けて、管理者の PowerShell で PostgreSQL のサービスを止める

```powershell
Stop-Service postgresql-19
```

3. 今のプログラムのフォルダを、名前を変えて残す（戻せるように）。新しい版のフォルダを置く

```powershell
Rename-Item D:\PostgreSQL\19 19-old
Move-Item D:\PostgreSQL\download\pgsql D:\PostgreSQL\19
```

4. PostgreSQL のサービスを起動して、版を確かめる。RustNote のサービスも起動する

```powershell
Start-Service postgresql-19
psql -h localhost -U postgres -d postgres -c "SELECT version();"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Stop-Service`**（PowerShell）: Windows のサービスを止めます（管理者の権限が要ります）。

<!-- /first-use -->

- プログラムのフォルダとデータのフォルダを分けておいた（UNIT 02）ので、入れ替えはこれだけで済みます。サービスの登録（UNIT 04）は、フォルダの名前（`D:\PostgreSQL\19`）が同じなので、そのまま使えます。
- 動きを確かめたら、`D:\PostgreSQL\19-old` は消して構いません。
- 新しい版の「Release Notes（変更の説明）」に、「更新の後に、この作業をしてください」と書かれていることがあります（例: 索引の作り直し）。入れ替える前に、必ず読みます。

### もう一歩: 実務に近い形（メジャー版の更新を練習する）

メジャー版の更新は、年に1回の大きな作業です。本番の前に、**練習用の場所で、手順と時間を確かめておきます。**

この教材の開発用のパソコンには、別の用途で PostgreSQL 18（18.3）のプログラムが入っていました。そこで、そのプログラムを使って**練習用のデータの置き場所を新しく作り**、18 → 19 の更新を試しました（入っていた 18 のサーバーとデータには、触れていません）。将来の 19 → 20 も、フォルダの名前が変わるだけで、同じ手順です。

#### 手順1: 古い版の置き場所と、新しい版の空の置き場所を用意する

練習の置き場所: 古い版（18）は `D:\claude-tmp\upg\data18`（ポート 5440）、新しい版（19）は `D:\claude-tmp\upg\data19`（ポート 5441）。

- 古い版の置き場所に、ロール `rustnote`、データベース `rustnote`、表 `memo`（2行）を作りました。
- 新しい版の置き場所は、**古い版と同じ設定**（`-E UTF8 --locale-provider=builtin --builtin-locale=C.UTF-8`）で `initdb` しておきます。設定が違うと、`pg_upgrade` は止まります。
- 両方とも、**止めておきます**（`pg_upgrade` が自分で起動と停止をします）。

#### 手順2: `--check` で、移せるかだけを確かめる

`pg_upgrade` は、作業用のファイル（ログなど）を「今いるフォルダ」に書くので、書き込めるフォルダに移ってから動かします。管理者のパスワードは、UNIT 05 の `pgpass.conf` で渡します（何度もつなぎ直すため）。

```powershell
cd D:\claude-tmp\upg\work
D:\PostgreSQL\19\bin\pg_upgrade.exe -b "C:\Program Files\PostgreSQL\18\bin" -B D:\PostgreSQL\19\bin -d D:\claude-tmp\upg\data18 -D D:\claude-tmp\upg\data19 -U postgres -p 5440 -P 5441 --check
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_upgrade`**（PostgreSQL のコマンド）: メジャー版を上げるときに、古い版のデータの置き場所から、新しい版の置き場所へ、データを移す道具。**新しい版の** `pg_upgrade.exe` を使います。
> - **`pg_upgrade -b`・`-B`**（PostgreSQL のコマンド）: 古い版（`-b`）と新しい版（`-B`）の、プログラムのフォルダ（`bin`）。
> - **`pg_upgrade -d`・`-D`**（PostgreSQL のコマンド）: 古い版（`-d`）と新しい版（`-D`）の、データの置き場所。
> - **`pg_upgrade -p`・`-P`**（PostgreSQL のコマンド）: 作業の間だけ、古い版（`-p`）と新しい版（`-P`）を起動するときのポート。ほかと重ならない番号にします。
> - **`pg_upgrade --check`**（PostgreSQL のコマンド）: 移せるかどうかを確かめるだけで、何も変えません。

<!-- /first-use -->

```text
整合性チェックを実行しています。
-----------------------------
Checking cluster versions                                     ok
Checking database connection settings                         ok
Checking for unsupported encodings                            ok
Checking names of databases, roles, and tablespaces           ok
Checking database user is the install user                    ok
Checking for prepared transactions                            ok
Checking oldestXID and oldestMultiXid consistency             ok
Checking for contrib/isn with bigint-passing mismatch         ok
Checking logical replication slots                            ok
Checking subscription state                                   ok
Checking data type usage                                      ok
Checking for objects affected by Unicode update               ok
Checking for not-null constraint inconsistencies              ok
Checking for uses of gist_inet_ops/gist_cidr_ops              ok
Checking for presence of required libraries                   ok
Checking database user is the install user                    ok
Checking for prepared transactions                            ok
Checking new cluster tablespace directories                   ok

* クラスタは互換性があります *
```

- 全部 `ok` で、最後に「クラスタは互換性があります」（移せます）と出ました。この確かめは 12 秒でした。
- 「クラスタ」は、1つのデータの置き場所（とそれを動かすサーバー）のことです。

#### 手順3: 本当に移す

`--check` を外して、同じコマンドを動かします。

```text
（前半の「整合性チェック」は手順2と同じなので省略）

この後pg_upgradeが失敗した場合は、続ける前に新しいクラスタを
initdbで再作成する必要があります。

アップグレードを実行しています。
------------------
Setting locale and encoding for new cluster                   ok
Analyzing all rows in the new cluster                         ok
Freezing all rows in the new cluster                          ok
Deleting files from new pg_xact                               ok
Copying old pg_xact to new server                             ok
Setting oldest XID for new cluster                            ok
Setting next transaction ID and epoch for new cluster         ok
Deleting files from new pg_multixact/members                  ok
Deleting files from new pg_multixact/offsets                  ok
Converting pg_multixact files                                 ok
Setting next multixact ID and offset for new cluster          ok
Resetting WAL archives                                        ok
Setting frozenxid and minmxid counters in new cluster         ok
Restoring global objects in the new cluster                   ok
Restoring database schemas in the new cluster                 ok
Copying user relation files                                   ok
Setting next OID for new cluster                              ok
Sync data directory to disk                                   ok
Creating script to delete old cluster                         ok
Checking for extension updates                                ok

アップグレードが完了しました
----------------
統計情報の一部は pg_upgrade では転送されません。
新しいサーバーを起動した後、次の2つのコマンドの実行を検討してください。
    D:/PostgreSQL/19/bin/vacuumdb -U postgres --all --analyze-in-stages --missing-stats-only
    D:/PostgreSQL/19/bin/vacuumdb -U postgres --all --analyze-only
このスクリプトを実行すると、旧クラスタのデータファイルが削除されます:
    delete_old_cluster.bat
```

- 全部 `ok` で、「アップグレードが完了しました」と出ました。この練習では 140 秒かかりました（中身は小さいので、ほとんどは決まった手順の時間です）。本番では、データの量に応じて長くなるので、**練習で測った時間をもとに、止める時間を決めます**。
- 最後に、2つのことを勧めています。①新しいサーバーを起動したら `vacuumdb` を動かす、②古い置き場所は `delete_old_cluster.bat` で消せる。

#### 手順4: 新しい版で起動して、確かめる

```powershell
pg_ctl -D D:\claude-tmp\upg\data19 -o "-p 5441" -l D:\claude-tmp\upg\pg19.log -w start
psql -h localhost -p 5441 -U postgres -d rustnote -c "SELECT version();" -c "SELECT * FROM memo;" -c "\du"
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`pg_ctl -o "-p 5441"`**（PostgreSQL のコマンド）: `-o` の後ろの `"…"` は、サーバーに渡す追加の指定です。ここでは、ポートを 5441 にして起動しています。

<!-- /first-use -->

```text
                                 version
-------------------------------------------------------------------------
 PostgreSQL 19.0 on x86_64-windows, compiled by msvc-19.44.35230, 64-bit
(1 行)

 id |         body
----+----------------------
  1 | 18 で書いたメモ
  2 | アップグレードの練習
(2 行)

                                       ロール一覧
 ロール名 |                                     属性
----------+------------------------------------------------------------------------------
 postgres | スーパーユーザー, ロール作成可, DB作成可, レプリケーション可, RLS のバイパス
 rustnote |
```

- 版は 19.0 になり、18 で書いたデータもロールも、そのまま入っています。

続けて、`pg_upgrade` が勧めた `vacuumdb` を動かします（ポートの指定を足しています）。

```powershell
vacuumdb -h localhost -p 5441 -U postgres --all --analyze-in-stages --missing-stats-only
vacuumdb -h localhost -p 5441 -U postgres --all --analyze-only
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`vacuumdb --analyze-only`**（PostgreSQL のコマンド）: 表の中身の「傾向」（どんな値が多いかなど。統計情報）を調べ直します。PostgreSQL は、この情報を使って、速い読み方（索引を使うかなど）を選びます。`pg_upgrade` は、この情報の一部を移さないので、移した後に作り直します。
> - **`vacuumdb --all`**（PostgreSQL のコマンド）: 全部のデータベースに対して行います。
> - **`vacuumdb --analyze-in-stages --missing-stats-only`**（PostgreSQL のコマンド）: 統計情報が無い所だけを、まず大まかに、次に細かく、の段階に分けて作ります。大まかな物が早くできるので、早めにアプリを動かし始められます。

<!-- /first-use -->

```text
vacuumdb: データベース"postgres"の処理中です: 最適化のための情報を最小限生成します(1対象)
vacuumdb: データベース"rustnote"の処理中です: 最適化のための情報を最小限生成します(1対象)
vacuumdb: データベース"template1"の処理中です: 最適化のための情報を最小限生成します(1対象)
vacuumdb: データベース"postgres"の処理中です: 最適化のための情報を複数生成します(10対象)
vacuumdb: データベース"rustnote"の処理中です: 最適化のための情報を複数生成します(10対象)
vacuumdb: データベース"template1"の処理中です: 最適化のための情報を複数生成します(10対象)
vacuumdb: データベース"postgres"の処理中です: 最適化のための情報をデフォルト数(全て)生成します
vacuumdb: データベース"rustnote"の処理中です: 最適化のための情報をデフォルト数(全て)生成します
vacuumdb: データベース"template1"の処理中です: 最適化のための情報をデフォルト数(全て)生成します
```

```text
vacuumdb: データベース"postgres"をVACUUMしています
vacuumdb: データベース"rustnote"をVACUUMしています
vacuumdb: データベース"template1"をVACUUMしています
```

- 2つ目の表示は「VACUUMしています」ですが、`--analyze-only` なので、実際には統計情報を作り直しているだけです（表示の文が、そうなっています）。

#### 手順5: 設定ファイルを移し、古い置き場所を片付ける

**`pg_upgrade` は、設定ファイルを移しません。** 新しい置き場所の `pg_hba.conf`・`postgresql.conf`・`postgresql.auto.conf` は、`initdb` が作った初めの状態のままです。UNIT 04・07・08 で変えた設定（ポート・名簿・ログ・`lc_messages`・`shared_buffers` など）を、新しい置き場所に、もう一度行います。古いファイルを丸ごと写すのではなく、**変えた所だけを1つずつ**移します（新しい版で、設定の名前や既定値が変わっていることがあるため）。

動きを確かめたら、`pg_upgrade` が作った `delete_old_cluster.bat` で、古い置き場所を消せます。中身は、次の1行でした。

```text
@RMDIR /s/q "D:\claude-tmp\upg\data18"
```

- 古いデータの置き場所を、確かめずに丸ごと消す命令です。**新しい版で RustNote が正しく動くことを確かめ、新しい版でのバックアップ（UNIT 09）も取ってから**、実行します。

#### 仮想サーバーでのメジャー版の更新の流れ（この教材では実行していない）

1. 新しい版が出ても、すぐには上げなくてよい（最初のマイナー版で直しが入るのを待つ、という考え方もある）。サポートの期限（UNIT 01）までに計画する
2. 練習用の置き場所で、本番のバックアップを戻し（UNIT 09）、`pg_upgrade` を試して、時間を測る
3. 本番: RustNote を止める → バックアップを取る → PostgreSQL のサービスを止める → 新しい版の zip を `D:\PostgreSQL\20` に置き、`D:\PostgreSQL\data20` を `initdb` → `pg_upgrade` → 設定を移す
4. サービスの登録を、新しい版に替える（`pg_ctl unregister` で古いサービスを外し、`pg_ctl register` で新しい版を登録。UNIT 04）
5. 起動 → `vacuumdb` → RustNote を起動して確かめる → 新しい版でバックアップ → 落ち着いたら古い置き場所を消す

### よくあるエラーと読み方

#### エラー1: 古い版と新しい版で、初めの設定が違う

新しい版の置き場所を `initdb` するときに、文字の決まりやロケールを古い版と違う物にすると、`pg_upgrade` は「合わない」ことを知らせて止まります。

- **直し方:** 新しい版の置き場所を消して、古い版と同じ設定で `initdb` し直します（`pg_upgrade` が「失敗したら initdb で作り直す」と言っているとおりです）。どの設定で作ったかは、UNIT 03 の `initdb` のコマンドを残しておけば分かります。

#### エラー2: 古い版のサーバーが動いたまま

`pg_upgrade` は、両方のサーバーが止まっていることを前提にしています。動いたままだと、最初の確かめで止まります。

- **直し方:** サービス（または `pg_ctl stop`）で、両方を止めてから、もう一度動かします。

> **注意:** この2つのエラーは、この教材では出していません（練習は、正しい設定で1回で通りました）。表示の文は、PostgreSQL の版によって変わります。止まったときは、`pg_upgrade` が作業用のフォルダに作るログのファイル（`pg_upgrade_output.d` の中）も読みます。

### RustNote ではここで使う

- RustNote は、PostgreSQL の特別な機能をほとんど使っていない（ふつうの表・索引・bytea）ので、メジャー版を上げても、RustNote のコードを変える必要は、ふつうはありません。
- それでも、上げた後には、RustNote の自動テスト（第19巻の `cargo test`）を、新しい版の PostgreSQL に向けて流してから、本番を上げると安心です。

### 練習問題

1. マイナー版の更新で、データの置き場所（`D:\PostgreSQL\data`）をそのまま使えるのはなぜですか。
2. `pg_upgrade` の後に、`pg_hba.conf` をもう一度直さなければならないのはなぜですか。
3. `delete_old_cluster.bat` を、`pg_upgrade` が終わってすぐに実行してはいけないのはなぜですか。

### 解答と解説

1. マイナー版は直しだけで、データの置き場所の形は変わらないからです（PostgreSQL の版の決まり）。
2. `pg_upgrade` は、表やロールなどのデータは移しますが、設定ファイルは移さないからです。新しい置き場所の `pg_hba.conf` は、`initdb` が作った初めの状態のままです。
3. 新しい版で、本当に正しく動くかを確かめる前に古い置き場所を消すと、問題が見つかったときに、古い版に戻れなくなるからです。

### まとめ

- マイナー版（19.0 → 19.1）は、止めて、プログラムのフォルダを入れ替えて、起動するだけ。出たら早めに入れる。
- メジャー版（19 → 20）は、新しい置き場所を同じ設定で `initdb` し、`pg_upgrade --check` → `pg_upgrade` → 起動 → `vacuumdb` → 設定を移す → 確かめる → 古い置き場所を消す。
- 本番の前に、練習用の置き場所で、手順と時間を確かめる。

## この巻のまとめ

この巻では、仮想サーバーの中で RustNote のデータを預かる PostgreSQL を、自分の手で入れて、守り、残し、新しくする方法を学びました。次のチェックリストで、できるようになったことを確かめてください。自信がない項目は、括弧の中の単元に戻って、コマンドを動かし直しましょう。

**入れて動かす**

- ☐ DB サーバーの考え方（別のプログラムに、ポートでつなぐ）と、Turso との違いを、倉庫のたとえで説明できる（UNIT 01）
- ☐ zip 版をダウンロードし、SHA-256 のハッシュを確かめ、プログラムとデータを別のフォルダに置ける（UNIT 02）
- ☐ `initdb` で、UTF-8・builtin のロケール・scram-sha-256・管理者のパスワードを決めて、データの置き場所を作れる（UNIT 03）
- ☐ `pg_ctl` で起動・停止・再起動・読み直しができ、本番では Windows のサービスとして自動で動かす手順を説明できる（UNIT 04）

**つないで、守る**

- ☐ `psql -h -p -U -d` でつなぎ、`\l`・`\du`・`\conninfo`・`\q` を使える。`pgpass.conf` と `-w` で、パスワードを打たずに動かせる（UNIT 05）
- ☐ アプリ専用のロール `rustnote` とデータベースを作り、`REVOKE CONNECT` で、つなげる人を絞れる（UNIT 06）
- ☐ `listen_addresses` と `pg_hba.conf` の2段の守りを説明し、RustNote 用の名簿を書いて `pg_hba_file_rules` で確かめられる（UNIT 07）
- ☐ `ALTER SYSTEM` で設定を変え、`reload` と `restart` を使い分けられる。ログを曜日ごとのファイルにし、`lc_messages = 'C'` で文字化けを防げる（UNIT 08）

**残して、新しくする**

- ☐ `pg_dump -Fc` で写しを取り、別のデータベースに `pg_restore` で戻して確かめられる（UNIT 09）
- ☐ 毎晩のバックアップのスクリプトを読み、失敗したときにログで分かること、`.partial` を使う理由を説明できる（UNIT 09）
- ☐ マイナー版とメジャー版の違いを説明し、`pg_upgrade` の手順と、設定ファイルを移し直す必要を説明できる（UNIT 10）

次の第19巻では、RustNote を、この巻で用意した PostgreSQL につなぎ替えます。Turso（libSQL）の SQL と Rust のコードを、PostgreSQL 用に書き直します。

## 用語ミニ辞典

この巻で出てきた主な用語です。コマンドやコードの意味は、各単元の「ここで初めて出てくるコード」の箱と、第23巻の一覧にまとめています。

| 用語 | 読み・意味 | 出てくる単元 |
|---|---|---|
| DB サーバー | データベースを預かり、ほかのプログラムからの注文（SQL）を受け付ける、ずっと動いているプログラム | UNIT 01 |
| PostgreSQL | ポストグレス・キュー・エル。無料で使える DB サーバー。この巻では 19 を使う | UNIT 01 |
| ポート | 1台のコンピューターの中の「窓口の番号」。PostgreSQL の既定は 5432 | UNIT 01 |
| マイナー版・メジャー版 | 19.0 → 19.1（直しだけ）と、19 → 20（形が変わる）の違い | UNIT 01・10 |
| ハッシュ（SHA-256） | ファイルの中身から計算する、指紋のような文字の並び。1バイトでも違うと、全く違う値になる | UNIT 02 |
| 環境変数 | プログラムに、外から設定を渡すための「名前と値」の組。`PATH` など | UNIT 02 |
| PATH | コマンドの名前だけで実行できるように、プログラムを探すフォルダを並べた環境変数 | UNIT 02 |
| データの置き場所（クラスタ） | `initdb` で作る、PostgreSQL のデータを全部入れるフォルダ | UNIT 03・10 |
| ロケール | 言語や国による決まり（文字の並べ順など）。この巻では builtin の C.UTF-8 | UNIT 03 |
| scram-sha-256 | パスワードを、そのまま送らずに確かめる方法 | UNIT 03 |
| Windows サービス | ログインしていなくても、Windows が起動すると自動で動くプログラム | UNIT 04 |
| psql | PostgreSQL に文字でつないで、SQL を打つ道具 | UNIT 05 |
| ロール | PostgreSQL の利用者（とグループ） | UNIT 03・06 |
| 最小の権限 | 仕事に要る権限だけを与える考え方 | UNIT 06 |
| pg_hba.conf | つないで来た人を通すかを決める名簿のファイル | UNIT 07 |
| IP アドレス | ネットワークの中でコンピューターを見分ける番号。`127.0.0.1`・`::1` は自分自身 | UNIT 07 |
| ログ | プログラムが何をしたかの記録 | UNIT 08 |
| CP932・UTF-8 | 日本語の文字をバイトにする決まり。Windows の古い決まりが CP932 | UNIT 08 |
| バックアップ・リストア | 写しを取ること・写しから戻すこと | UNIT 09 |
| タスク スケジューラ | 決まった時刻にプログラムを動かす Windows の機能 | UNIT 09 |
| 統計情報 | 表の中身の傾向。PostgreSQL が速い読み方を選ぶのに使う | UNIT 10 |
