<div style="page-break-after: always; text-align: center; margin: 0; padding: 0;">
<img src="assets/cover.jpg" alt="表紙" style="width: 100%; max-height: 175mm; object-fit: cover; border-radius: 10px;">
<div style="margin-top: 14px; font-size: 11px; letter-spacing: 0.18em; color: #c2410c; font-weight: 700;">VOLUME 21 / RUST BACKEND MASTERY — WINDOWS SERVER EDITION</div>
<div style="font-size: 26px; font-weight: 800; color: #0f172a; margin-top: 6px; line-height: 1.35;">Windows 版⑤ Windows のアカウントでログインする</div>
<div style="font-size: 13px; color: #475569; margin-top: 8px;">パスワードの画面を作らずに、パソコンにログインしている Windows のアカウントのまま RustNote を使えるようにする</div>
</div>

# 第21巻: Windows 版⑤ Windows のアカウントでログインする

## この巻で身に付けること

第8巻では、RustNote に、メールアドレスとパスワードでログインする仕組み（Argon2 でパスワードを守る）を作りました。社内で使う Windows 版では、**パスワードの画面を作りません**。社員は、朝パソコンを起動するときに、もう Windows にログインしています。RustNote は、その「Windows にログインしている人」を、そのまま RustNote の利用者として受け入れます。

この仕組みを、**統合 Windows 認証**（Integrated Windows Authentication）と言います。パスワードを確かめるのは Windows（会社では、ドメインコントローラーという、社員のアカウントをまとめて管理するサーバー）の仕事です。RustNote は、パスワードを見ることも、しまうこともありません。

### 到達目標

この巻を終えると、次のことができるようになります。

- 統合 Windows 認証の考え方と、Negotiate・Kerberos・NTLM の関係を説明できる
- ブラウザと RustNote が、401 と `WWW-Authenticate`・`Authorization` のヘッダーで何往復かやり取りする流れを、実際の記録で説明できる
- Rust から Windows の SSPI（認証の窓口）を呼ぶコードを読み、`unsafe` を小さく閉じ込める考え方を説明できる
- 動作確認のコマンド（`rustnote.exe selftest`）で、このパソコンで Windows の認証が動くかを確かめられる
- `ALLOWED_GROUP` で、決めた Windows のグループの人だけが使えるようにし、書き間違いを起動のときに見つけられる
- Windows のログインを使うときに HTTPS が要る理由を説明し、練習用の証明書で試せる
- 社内で使うときのブラウザ・サーバーの名前（SPN）・時計の設定で、何に気を付けるかを説明できる

### 学習地図

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 300" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-21-001" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="6" y="30" width="708" height="110" rx="12" fill="#eff6ff"/>
<rect x="6" y="160" width="708" height="110" rx="12" fill="#ecfdf5"/>
<text x="360" y="20" font-size="13" fill="#475569" text-anchor="middle">上の段から順に進みます（各段の中は左から右へ）</text>
<text x="60" y="80" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">しくみ</text>
<text x="60" y="100" font-size="14" font-weight="700" fill="#1e40af" text-anchor="middle">を知る</text>
<text x="60" y="210" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">守って</text>
<text x="60" y="230" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">社内へ</text>
<rect x="120" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="185" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 01</text>
<text x="185" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">統合 Windows 認証</text>
<text x="185" y="110" font-size="11" fill="#475569" text-anchor="middle">誰が確かめるか</text>
<rect x="268" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="333" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 02</text>
<text x="333" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">やり取りの流れ</text>
<text x="333" y="110" font-size="11" fill="#475569" text-anchor="middle">401 と Negotiate</text>
<rect x="416" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="481" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 03</text>
<text x="481" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">SSPI を呼ぶ</text>
<text x="481" y="110" font-size="11" fill="#475569" text-anchor="middle">unsafe を閉じ込める</text>
<rect x="564" y="45" width="130" height="80" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
<text x="629" y="68" font-size="12" font-weight="700" fill="#3b82f6" text-anchor="middle">UNIT 04</text>
<text x="629" y="90" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">selftest</text>
<text x="629" y="110" font-size="11" fill="#475569" text-anchor="middle">自分に名乗ってみる</text>
<line x1="250" y1="85" x2="264" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-001)"/>
<line x1="398" y1="85" x2="412" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-001)"/>
<line x1="546" y1="85" x2="560" y2="85" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-001)"/>
<rect x="120" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="185" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 05</text>
<text x="185" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">ログインのページ</text>
<text x="185" y="240" font-size="11" fill="#475569" text-anchor="middle">利用者とセッション</text>
<rect x="268" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="333" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 06</text>
<text x="333" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">グループで絞る</text>
<text x="333" y="240" font-size="11" fill="#475569" text-anchor="middle">ALLOWED_GROUP</text>
<rect x="416" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="481" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 07</text>
<text x="481" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">HTTPS が要る</text>
<text x="481" y="240" font-size="11" fill="#475569" text-anchor="middle">クッキーと証明書</text>
<rect x="564" y="175" width="130" height="80" rx="8" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
<text x="629" y="198" font-size="12" font-weight="700" fill="#10b981" text-anchor="middle">UNIT 08</text>
<text x="629" y="220" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">社内で使う設定</text>
<text x="629" y="240" font-size="11" fill="#475569" text-anchor="middle">ブラウザ・SPN</text>
<line x1="250" y1="215" x2="264" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-001)"/>
<line x1="398" y1="215" x2="412" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-001)"/>
<line x1="546" y1="215" x2="560" y2="215" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-001)"/>
<path d="M629,125 L629,145 L185,145 L185,171" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-001)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図21-1: この巻の学習地図</div>
</div>

| 単元 | テーマ | ひとことで言うと |
|---|---|---|
| UNIT 01 | 統合 Windows 認証 | パスワードを確かめるのは Windows。RustNote は結果（名前）を受け取るだけ |
| UNIT 02 | やり取りの流れ | 401 で「Windows で名乗って」→ 名乗り → 確かめ（NTLM は 2 往復） |
| UNIT 03 | SSPI を呼ぶ | Windows の認証の窓口を、`unsafe` を1つのファイルに閉じ込めて使う |
| UNIT 04 | selftest | ブラウザ役とサーバー役を1つのプログラムで演じて、動くかを確かめる |
| UNIT 05 | ログインのページ | 名前が分かったら、利用者を探すか作り、セッションを始める |
| UNIT 06 | グループで絞る | 決めたグループの人だけ。グループの名前は起動のときに確かめる |
| UNIT 07 | HTTPS が要る | ログインのクッキーは HTTPS でしか保存されない |
| UNIT 08 | 社内で使う設定 | ブラウザの設定・サーバーの名前（SPN）・時計 |

### 前提知識（先に読んでおく巻）

- **第6巻（HTTP と Topcoat）:** 状態コード（303・403 など）とヘッダー。
- **第8巻（認証と認可）:** 401、セッション、クッキーの `__Host-session` と属性（`Secure`・`HttpOnly`・`SameSite`）、認証と認可の違い。
- **第19巻・第20巻（Windows 版③④）:** PostgreSQL 版の RustNote。

> **注意:** この教材は、会社のドメインに入っていない、Microsoft アカウントでサインインした Windows 11 のパソコン1台で作りました。ドメインの中での動き（Kerberos・SPN・グループのポリシー）は、試していません。試していないことは、そのつど書いています。

### 使うツールと版

| 項目 | 版・内容 |
|---|---|
| windows-sys | 0.101.0（Windows の関数を Rust から呼ぶ部品） |
| base64 | 0.23.1（認証のデータを、ヘッダーに入れられる文字にする部品） |
| tokio-native-tls | 0.3.1（HTTPS。Windows の SChannel を使う） |
| Topcoat | 0.12.1 |
| 試したパソコン | Windows 11 Home（ARM64）。Microsoft アカウントでサインイン |
| 試した道具 | PowerShell 5.1（`Invoke-WebRequest -UseDefaultCredentials`）・curl 8.23.0 |

## UNIT 01: 統合 Windows 認証

### この単元のゴール

- 統合 Windows 認証で、誰が何を確かめるのかを説明できる
- Negotiate・Kerberos・NTLM・SSPI・ドメインの関係を説明できる

### たとえ話でつかむ

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 210" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-21-0101" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="20" y="30" width="200" height="150" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="120" y="56" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">社員（ブラウザ）</text>
<text x="120" y="104" font-size="34" text-anchor="middle">🧑‍💼🪪</text>
<text x="120" y="140" font-size="11" fill="#0f172a" text-anchor="middle">朝、受付で社員証をもらった</text>
<text x="120" y="158" font-size="11" fill="#0f172a" text-anchor="middle">（Windows にログイン済み）</text>
<rect x="260" y="30" width="200" height="150" rx="12" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="360" y="56" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">会議室の入口（RustNote）</text>
<text x="360" y="104" font-size="34" text-anchor="middle">🚪🔎</text>
<text x="360" y="140" font-size="11" fill="#0f172a" text-anchor="middle">社員証をかざしてもらい</text>
<text x="360" y="158" font-size="11" fill="#0f172a" text-anchor="middle">本物かは受付に確かめてもらう</text>
<rect x="500" y="30" width="200" height="150" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
<text x="600" y="56" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">受付（Windows・ドメイン）</text>
<text x="600" y="104" font-size="34" text-anchor="middle">🏢📇</text>
<text x="600" y="140" font-size="11" fill="#0f172a" text-anchor="middle">社員の名簿と合言葉を持っている</text>
<text x="600" y="158" font-size="11" fill="#0f172a" text-anchor="middle">「この人は 山田 太郎 です」と答える</text>
<line x1="220" y1="105" x2="256" y2="105" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-0101)"/>
<line x1="460" y1="105" x2="496" y2="105" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-0101)"/>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図21-2: たとえ話の絵。会議室の入口は、社員証が本物かを受付に確かめてもらう</div>
</div>

会社の会議室（RustNote）に入るとき、入口で、もう一度名前と合言葉を聞かれるのは面倒です。社員は朝、受付（Windows）で社員証をもらっています。

入口では、社員証をかざしてもらい、それが本物かを**受付に確かめてもらいます**。受付は「この人は 山田 太郎 さんです」と答えます。入口の係は、合言葉を一度も見ません。

統合 Windows 認証は、この仕組みです。

### 図で理解する

| 言葉 | 意味 | たとえ話では |
|---|---|---|
| ドメイン | 会社の中のパソコンとアカウントを、まとめて管理する仕組み（Active Directory） | 会社の受付と社員名簿 |
| ドメインコントローラー | ドメインのアカウントとパスワードを持ち、確かめるサーバー | 受付の係 |
| Kerberos（ケルベロス） | ドメインの中で使う、チケットを使う確かめ方。1往復で済む | 受付が前もって発行した入館券 |
| NTLM（エヌティーエルエム） | 古くからある確かめ方。ドメインの外でも使える。2往復かかる | その場で受付に電話して問い合わせる |
| Negotiate（ネゴシエート） | Kerberos が使えれば Kerberos、使えなければ NTLM、と相談して決める方式 | 「入館券があれば入館券で、無ければ電話で」 |
| SSPI | Windows の、認証を呼び出す窓口（関数の集まり）。RustNote はこれを呼ぶ | 入口の係と受付をつなぐ内線電話 |

> **用語:** 認証（にんしょう：相手が誰かを確かめること）・認可（にんか：その人に、何をしてよいかを決めること）。第8巻で学びました。

- RustNote は、パスワードを受け取りません。ブラウザが送ってくるのは、Windows が作った「名乗りのデータ」（チケットや、問題への答え）です。
- このパソコンのように、ドメインに入っていないパソコンでは、Kerberos は使えず、NTLM になります。

### RustNote ではここで使う

- 第8巻のパスワードのログイン（Argon2・新規登録の画面）は、Windows 版にはありません。`users` の表にも、パスワードの列はありません（第19巻 UNIT 05）。

### 練習問題

1. 統合 Windows 認証で、パスワードを確かめるのは誰ですか。
2. Negotiate は、Kerberos と NTLM をどう使い分けますか。

### 解答と解説

1. Windows です（会社では、ドメインコントローラー）。RustNote は、Windows に「この名乗りは本物か」を確かめてもらい、結果の名前を受け取るだけです。
2. Kerberos が使えれば（ドメインの中で、サーバーの名前が正しく登録されているなど）Kerberos を、使えなければ NTLM を使います。

### まとめ

- 統合 Windows 認証は、Windows にログインしている人を、そのまま受け入れる仕組み。パスワードを確かめるのは Windows。
- ドメインの中では Kerberos（1往復）、外では NTLM（2往復）。それを選ぶのが Negotiate。RustNote は SSPI を通して Windows に頼む。

## UNIT 02: やり取りの流れ

### この単元のゴール

- 401 と `WWW-Authenticate: Negotiate`、`Authorization: Negotiate …` のやり取りを、順番に説明できる
- NTLM の往復が、同じ接続の上で続く必要がある理由を説明できる

### たとえ話でつかむ

入口の係が「社員証を見せてください」（401）と言うと、社員は社員証をかざします（`Authorization`）。電話で確かめる方式（NTLM）だと、受付から「合言葉の問題」が返ってくるので、係はそれを社員に伝え（もう一度 401）、社員は答えをかざし直します。受付が「本物です、山田 太郎 さんです」と答えたら、係は通します（303 でノートの一覧へ）。

### 図で理解する

<div style="max-width: 720px; margin: 18px auto; text-align: center;">
<svg viewBox="0 0 720 360" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Yu Gothic UI, Yu Gothic, Meiryo, sans-serif">
<defs>
<marker id="ar-21-0201" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker>
</defs>
<rect x="40" y="10" width="160" height="34" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
<text x="120" y="32" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">ブラウザ</text>
<rect x="520" y="10" width="160" height="34" rx="8" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
<text x="600" y="32" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">RustNote（＋SSPI）</text>
<line x1="120" y1="44" x2="120" y2="350" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/>
<line x1="600" y1="44" x2="600" y2="350" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/>
<line x1="120" y1="70" x2="596" y2="70" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-0201)"/>
<text x="360" y="64" font-size="12" fill="#0f172a" text-anchor="middle">① GET /login/windows（何も持たない）</text>
<line x1="600" y1="110" x2="124" y2="110" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-0201)"/>
<text x="360" y="104" font-size="12" fill="#0f172a" text-anchor="middle">② 401 ＋ WWW-Authenticate: Negotiate</text>
<line x1="120" y1="150" x2="596" y2="150" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-0201)"/>
<text x="360" y="144" font-size="12" fill="#0f172a" text-anchor="middle">③ Authorization: Negotiate（名乗り。NTLM の1回目）</text>
<line x1="600" y1="190" x2="124" y2="190" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-0201)"/>
<text x="360" y="184" font-size="12" fill="#0f172a" text-anchor="middle">④ 401 ＋ WWW-Authenticate: Negotiate（問題）</text>
<line x1="120" y1="230" x2="596" y2="230" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-0201)"/>
<text x="360" y="224" font-size="12" fill="#0f172a" text-anchor="middle">⑤ Authorization: Negotiate（答え）</text>
<line x1="600" y1="270" x2="124" y2="270" stroke="#475569" stroke-width="2" marker-end="url(#ar-21-0201)"/>
<text x="360" y="264" font-size="12" fill="#0f172a" text-anchor="middle">⑥ 303 → /notes ＋ Set-Cookie（ログインできた）</text>
<rect x="150" y="290" width="420" height="50" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="360" y="311" font-size="11" fill="#475569" text-anchor="middle">③〜⑤は同じ接続（TCP）の上で続ける。Kerberos なら ③ で確かめが</text>
<text x="360" y="329" font-size="11" fill="#475569" text-anchor="middle">終わり、④⑤は無い（この教材のパソコンは NTLM）</text>
</svg>
<div style="font-size: 12px; color: #64748b; margin-top: 6px;">図21-3: ログインのやり取り（NTLM のとき）</div>
</div>

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`WWW-Authenticate: Negotiate`**（HTTP のヘッダー）: サーバーが 401 と一緒に返し、「Negotiate の方式で名乗ってください」と伝えます。後ろに値が付いているときは、NTLM の「問題」などの、続きのデータです。
> - **`Authorization: Negotiate 値`**（HTTP のヘッダー）: ブラウザが、Windows に作ってもらった名乗りのデータを、base64 の文字にして送ります。

<!-- /first-use -->

### まず動かす最小コード

アプリを HTTPS で動かし（UNIT 07）、何も名乗らずに curl で `/login/windows` を開いた、実際の返事の頭です（`-D -` で表示）。

```text
HTTP/1.1 401 Unauthorized
content-type: text/html; charset=utf-8
vary: Accept
vary: accept-encoding
www-authenticate: Negotiate
content-length: 687
date: Fri, 18 Dec 2026 23:25:26 GMT
```

- `401 Unauthorized` と `www-authenticate: Negotiate` が、図21-3 の②です。
- 本文（687 バイト）は、「このページは、Windows のログインを使います。社内のパソコンの Edge か Chrome で開いてください。」という画面です。ブラウザが Windows のログインを使えたときは、この画面は目に入らず、すぐに③へ進みます。

次に、PowerShell の `Invoke-WebRequest -UseDefaultCredentials`（今ログインしている Windows のアカウントで名乗る）で開いたときの、アプリのログです（名前は伏せています）。

```text
GET /login/windows -> 401 Unauthorized (839.5µs)
GET /login/windows -> 401 Unauthorized (1.2952ms)
[login] Windows のアカウント MicrosoftAccount\(メールアドレス) でログインしました（user_id=1）
GET /login/windows -> 303 See Other (32.9169ms)
GET /notes -> 200 OK (18.5638ms)
```

- 1行目が図21-3 の①②、2行目が③④、3〜4行目が⑤⑥です。NTLM なので、401 が2回あります。
- 最後に `/notes` が 200 で開けました。ログインできています。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Invoke-WebRequest -UseDefaultCredentials`**（PowerShell）: 今 Windows にログインしているアカウントで、Windows のログイン（Negotiate など）に答えながら、ページを開きます。

<!-- /first-use -->

### もう一歩: 実務に近い形

#### 同じ接続の上で続ける

NTLM の③〜⑤は、**同じ TCP の接続の上で**続けなければなりません。④の「問題」は、③を送ってきた接続のためだけに作られた物だからです。RustNote は、途中のやり取りを、「相手の IP アドレスとポートの組」（接続ごとに違う）をかぎにして覚えておきます（`src\windows_auth.rs`）。

```rust
/// 途中のやり取りを覚えておく時間（これを過ぎたら捨てる）
const PENDING_TTL: Duration = Duration::from_secs(60);
/// 途中のやり取りを覚えておく数の上限（いたずらで無限にふくらまないように）
const MAX_PENDING: usize = 1_000;
```

- 60 秒たっても続きが来ないやり取りは捨てます。また、同時に覚えておく数は 1,000 までにします。いたずらで「③だけ」を大量に送られても、メモリを使い切らないようにするためです。

### よくあるエラーと読み方

#### エラー1: curl の `--negotiate` が、このパソコンでは名乗れなかった

curl にも、Negotiate で名乗る `--negotiate -u :` という指定があります。このパソコンで試した、実際の記録の一部です（`-v` で、やり取りを詳しく表示。第0巻）。`>` で始まる行が送った物、`<` で始まる行が受け取った物、`*` で始まる行が curl のメモです。

```text
* InitializeSecurityContext failed: SEC_E_NO_CREDENTIALS (0x8009030e) - セキュリティ パッケージで利用できる資格情報がありません
* Server auth using Negotiate with user ''
> GET /login/windows HTTP/1.1
< HTTP/1.1 401 Unauthorized
* InitializeSecurityContext failed: SEC_E_NO_CREDENTIALS (0x8009030e) - セキュリティ パッケージで利用できる資格情報がありません
< www-authenticate: Negotiate
```

- `SEC_E_NO_CREDENTIALS` は、「名乗るための資格情報がありません」という Windows の答えです。curl が、今のアカウントの資格情報を Windows から借りられず、名乗りのデータを作れませんでした。
- 同じパソコンで、PowerShell の `Invoke-WebRequest -UseDefaultCredentials` は名乗れました（上のログ）。同じ番号は、UNIT 04 の selftest で、localhost 以外の名前を使ったときにも出ました。原因は確かめていません。会社のドメインのアカウントで curl を試すことも、この教材ではしていません。
- **どうするか:** このパソコンでは、試しに PowerShell を使います。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`curl --negotiate -u :`**（curl のオプション）: Negotiate の方式で名乗ります。`-u :` は「ユーザー名とパスワードは空。今ログインしているアカウントを使う」という意味です。

<!-- /first-use -->

### RustNote ではここで使う

- `src\routes\login\windows.rs` の `windows_login` が、このやり取りの RustNote 側です（UNIT 05）。

### 練習問題

1. ブラウザが最初に `/login/windows` を開いたとき、RustNote は何を返しますか。
2. NTLM で 401 が 2 回返るのはなぜですか。
3. 途中のやり取りを、相手の IP アドレスとポートの組で覚えておくのはなぜですか。

### 解答と解説

1. 401 と `WWW-Authenticate: Negotiate` です。「Negotiate の方式で名乗ってください」という意味です。
2. NTLM は、①名乗り → ②問題 → ③答え、という形で確かめるからです。1回目の 401 で「名乗って」、2回目の 401 で「この問題に答えて」と返します。
3. NTLM の往復は、同じ接続の上で続ける必要があり、接続ごとに、相手のポートの番号が違うからです。

### まとめ

- 401 ＋ `WWW-Authenticate: Negotiate` → `Authorization: Negotiate 値` → （NTLM ならもう1往復）→ 303 でログイン。
- NTLM の往復は同じ接続の上で続ける。途中のやり取りは、相手のアドレスとポートで覚え、60 秒で捨てる。
- このパソコンでは、curl の `--negotiate` は名乗れず、PowerShell の `-UseDefaultCredentials` は名乗れた。

## UNIT 03: SSPI を Rust から呼ぶ

### この単元のゴール

- windows-sys クレートで、Windows の関数（C 言語の関数）を呼ぶ仕組みを説明できる
- `unsafe` を1つのファイルに閉じ込め、外には安全な関数だけを見せる考え方を説明できる
- `AcceptSecurityContext`・`QueryContextAttributesW` が何をするかを説明できる

### たとえ話でつかむ

内線電話（SSPI）は、受付（Windows）につながる、古い型の電話です。使い方を間違えると、電話機を壊したり、混線したりします。そこで、**電話を使えるのは、決まった係（`sspi.rs`）だけ**にします。ほかの人は、係に「この社員証を確かめて」と頼むだけです。係は、正しい手順で電話をかけ、終わったら必ず受話器を置きます（片付け）。

### まず動かす最小コード

`src\windows_auth\sspi.rs` の、ブラウザから届いた値を Windows に渡す所です。

```rust
impl ServerContext {
    /// ブラウザから届いた値を SSPI に渡して、1 往復進める
    pub fn accept(&mut self, credentials: &ServerCredentials, input: &[u8]) -> Result<Step, SspiError> {
        let mut input_buffer = token_buffer(input);
        let input_desc = buffer_desc(&mut input_buffer);
        let mut output_buffer = token_buffer(&[]);
        let mut output_desc = buffer_desc(&mut output_buffer);
        // 1 回目は新しいやり取りを作り、2 回目からは前のやり取りの続きにする
        let mut handle = self.handle.unwrap_or_default();
        let previous: *const SecHandle = match &self.handle {
            Some(h) => h,
            None => ptr::null(),
        };
        let mut attributes = 0u32;
        let mut expiry = 0i64;
        // SAFETY: どのポインターも、この関数の中で生きている変数を指している。
        // ASC_REQ_ALLOCATE_MEMORY を付けたので、返す値の置き場所は SSPI が用意する（後で take_buffer が片付ける）
        let status = unsafe {
            AcceptSecurityContext(
                &credentials.0,
                previous,
                &input_desc,
                ASC_REQ_ALLOCATE_MEMORY | ASC_REQ_CONNECTION,
                SECURITY_NATIVE_DREP,
                &mut handle,
                &mut output_desc,
                &mut attributes,
                &mut expiry,
            )
        };
        let output = take_buffer(&output_buffer);
        step_result("AcceptSecurityContext", status, &mut self.handle, handle, output)
    }
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`windows_sys::Win32::…`**（windows-sys クレート）: Windows の関数・定数・型を、Rust から呼べる形にした物。`Cargo.toml` の `features`（第1巻）に、使う分野（`Win32_Security_Authentication_Identity` など）を書いた物だけが使えます。RustNote の `Cargo.toml` は、第19巻 UNIT 02 に全部載せました。
> - **`AcceptSecurityContext`**（Windows の SSPI の関数）: サーバーの側で、相手から届いた名乗りのデータを確かめ、続きが要れば返すデータを作ります。
> - **`SecHandle`**（Windows の型）: SSPI の中の、資格ややり取りを指す番号の組。
> - **`*const SecHandle`・`ptr::null()`**（Rust の生ポインター）: メモリの場所を、そのまま指す値（生ポインター）。C 言語の関数に「無し」を渡すときは、`ptr::null()`（どこも指さない）を使います。
> - **`// SAFETY:` のコメント**（Rust の習慣）: `unsafe` の前に、「なぜ安全と言えるか」を書いておく習慣。読む人が確かめやすくなります。

<!-- /first-use -->

- `unsafe`（第11巻）は、「ここは、コンパイラーが安全を確かめられないので、書いた人が責任を持つ」という印です。C 言語の関数を呼ぶときは、いつも要ります。
- 戻り値の `status` は、Windows の決まった番号です。`SEC_E_OK`（終わった）・`SEC_I_CONTINUE_NEEDED`（続きがある）のどちらでもなければ、失敗です。`step_result` が、これを `Step::Done`・`Step::Continue`・`SspiError` に分けます。

### もう一歩: 実務に近い形

#### 確かめが終わったら、名前を聞く

```rust
    /// 認証が終わった利用者の名前（例: `CORP\taro.yamada`）
    pub fn user_name(&self) -> Result<String, SspiError> {
        let handle = self.finished_handle("QueryContextAttributesW")?;
        let mut names = SecPkgContext_NamesW {
            sUserName: ptr::null_mut(),
        };
        // SAFETY: names は SECPKG_ATTR_NAMES のときに決められた形の入れ物
        let status = unsafe {
            QueryContextAttributesW(
                &handle,
                SECPKG_ATTR_NAMES,
                (&mut names as *mut SecPkgContext_NamesW).cast::<c_void>(),
            )
        };
        if status != SEC_E_OK {
            return Err(SspiError { function: "QueryContextAttributesW", code: status });
        }
        // SAFETY: sUserName は 0 で終わる UTF-16 の文字列。読んだら FreeContextBuffer で返す
        let name = unsafe {
            let text = utf16_until_nul(names.sUserName);
            FreeContextBuffer(names.sUserName.cast::<c_void>());
            text
        };
        Ok(name)
    }
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`QueryContextAttributesW`**（Windows の SSPI の関数）: 終わったやり取りについて、情報（ここでは、相手の名前）を聞きます。最後の `W` は「文字を UTF-16 で扱う版」という意味です。
> - **`FreeContextBuffer`**（Windows の SSPI の関数）: SSPI が用意したメモリを、SSPI に返します。返さないと、少しずつメモリが減っていきます。
> - **UTF-16**（文字の決まり）: 1文字を 2 バイト（または 4 バイト）で表す決まり。Windows の関数の多くは、文字を UTF-16 で受け渡します。Rust の `String` は UTF-8 なので、読み替えが要ります。

<!-- /first-use -->

#### 片付けを忘れない（`Drop`）

```rust
impl Drop for ServerContext {
    fn drop(&mut self) {
        if let Some(handle) = &self.handle {
            // SAFETY: accept で作ったやり取りを、ここで 1 回だけ片付ける
            unsafe { DeleteSecurityContext(handle) };
        }
    }
}
```

- `ServerContext` が片付くとき（変数のスコープが終わるとき）に、必ず Windows の中のやり取りを消します（第3巻の `Drop`）。途中でエラーになって `?` で抜けても、片付けは忘れません。

#### スレッドをまたいでよいことを、自分で宣言する

```rust
// SecHandle は 2 つの数（Windows の中の番号）なので、スレッドをまたいで使ってよい。
// SSPI の資格は、いくつものスレッドから同時に使ってよいと決められている
unsafe impl Send for ServerCredentials {}
unsafe impl Sync for ServerCredentials {}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`unsafe impl Send for 型 {}`・`unsafe impl Sync for 型 {}`**（Rust の書き方）: 「この型は、スレッドをまたいで渡してよい（Send）・いくつものスレッドから同時に読んでよい（Sync）」と、書いた人が責任を持って宣言します。コンパイラーには確かめられないので `unsafe` です。

<!-- /first-use -->

- 資格（`ServerCredentials`）は、起動のときに1回だけ作り、全部のリクエストで共有します。そのために `Sync` が要ります。

### よくあるエラーと読み方

SSPI の失敗は、番号（HRESULT）で返ってきます。よく出る番号に、日本語の説明を付けています（`SspiError::meaning`）。

| 番号 | 名前 | 意味 |
|---|---|---|
| 0x8009030C | SEC_E_LOGON_DENIED | ログインに失敗しました |
| 0x80090308 | SEC_E_INVALID_TOKEN | 認証のデータが壊れているか、順番が違います |
| 0x80090311 | SEC_E_NO_AUTHENTICATING_AUTHORITY | 認証を確かめる相手（ドメインコントローラー）に届きません |
| 0x80090322 | SEC_E_WRONG_PRINCIPAL | サーバーの名前（SPN）が違います |
| 0x80090324 | SEC_E_TIME_SKEW | サーバーと PC の時計がずれています |
| 0x8009030E | SEC_E_NO_CREDENTIALS | 名乗るための資格情報がありません |
| 0x80070534 | ERROR_NONE_MAPPED | その名前のアカウントやグループが見つかりません |

- この教材で実際に出たのは、0x8009030E（UNIT 02・UNIT 04）・0x80070534（UNIT 06）と、壊れた値を送るテスト（`broken_token_is_rejected`）での失敗です。ほかの番号は、Windows の説明書にある意味を書いた物で、この教材では出していません。
- 0x8009030E の説明は、この教材を作っている途中で、selftest がこの番号で失敗したときに、説明が「Windows の認証の関数が失敗しました」としか出なかったので足しました（テスト `common_codes_have_japanese_meanings` を先に書いて確かめました）。

> **用語:** HRESULT（エイチリザルト：Windows の関数が、成功か失敗かと、その理由を返すときに使う 32 ビットの番号。失敗は 0x8 で始まる）

### RustNote ではここで使う

- `unsafe` は、`src\windows_auth\sspi.rs` の中だけにあります。ほかのファイルは、`ServerContext::accept`・`user_name`・`is_member_of`・`lookup_sid` などの、安全な関数だけを使います。

### 練習問題

1. `unsafe` を1つのファイルに閉じ込めるのはなぜですか。
2. `ServerContext` に `Drop` を書いているのはなぜですか。
3. `QueryContextAttributesW` で受け取った名前を読んだ後、`FreeContextBuffer` を呼ぶのはなぜですか。

### 解答と解説

1. コンパイラーが安全を確かめられない所を、少なく、見つけやすくするためです。間違いがあれば、そのファイルの中だけを調べれば済みます。
2. エラーで途中で抜けても、Windows の中のやり取りを必ず片付けるためです。片付けないと、Windows の中に使われないやり取りが残り続けます。
3. 名前の文字の置き場所は SSPI が用意した物なので、SSPI に返さないと、メモリが少しずつ減っていくからです。

### まとめ

- windows-sys で SSPI（`AcceptSecurityContext` など）を呼ぶ。C 言語の関数なので `unsafe` が要る。
- `unsafe` は `sspi.rs` に閉じ込め、`// SAFETY:` で理由を書き、外には安全な関数だけを見せる。
- 片付けは `Drop` に書く。失敗の番号には、日本語の説明を付ける。

## UNIT 04: selftest で、自分に名乗ってみる

### この単元のゴール

- `rustnote.exe selftest` で、このパソコンで Windows の認証が動くかを確かめられる
- ブラウザ役（`ClientContext`）とサーバー役（`ServerContext`）の往復を、出力から読める

### たとえ話でつかむ

会議室の入口の係が、受付への内線電話が通じるかを確かめたいとします。社員が来るのを待たずに、**係が自分の社員証を、自分でかざしてみれば**、電話が通じるか・受付が答えてくれるかが分かります。selftest は、この「自分でかざしてみる」です。

### まず動かす最小コード

`src\main.rs` の selftest です。ブラウザが中でしていること（`InitializeSecurityContextW`）を `ClientContext` で、RustNote がしていること（`AcceptSecurityContext`）を `ServerContext` で、1つのプログラムの中で交互に行います。

```rust
/// 自分自身に、今ログインしている Windows のアカウントで名乗ってみる
fn selftest() -> anyhow::Result<()> {
    use windows_auth::{ClientContext, ServerContext, ServerCredentials, Step};

    let target = std::env::args().nth(2).unwrap_or_else(|| "HTTP/localhost".to_string());
    println!("サーバーの名前（SPN）: {target}");
    let server_credentials = ServerCredentials::acquire()?;
    let mut server = ServerContext::default();
    let mut client = ClientContext::new(&target)?;
    let mut from_server = Vec::new();
    for round in 1..=4 {
        let to_server = match client.initialize(&from_server)? {
            Step::Continue(token) | Step::Done(token) => token,
        };
        println!("{round} 往復目: ブラウザ役 → サーバー役 {} バイト", to_server.len());
        match server.accept(&server_credentials, &to_server)? {
            Step::Continue(token) => {
                println!("{round} 往復目: サーバー役 → ブラウザ役 {} バイト（続きがあります）", token.len());
                from_server = token;
            }
            Step::Done(token) => {
                println!("{round} 往復目: 認証できました（最後の返事 {} バイト）", token.len());
                println!("Windows が教えてくれた名前: {}", server.user_name()?);
                return Ok(());
            }
        }
    }
    anyhow::bail!("4 往復しても終わりませんでした")
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`InitializeSecurityContextW`**（Windows の SSPI の関数）: 名乗る側（ブラウザの側）で、名乗りのデータを作ります。サーバーから続きが届いたら、それを渡して、次のデータを作ります。
> - **SPN**（Windows の言葉）: Service Principal Name（サービスの名前）。名乗る相手のサーバーを表す名前で、`HTTP/サーバーの名前` の形です。Kerberos は、この名前でサーバーを探します（UNIT 08）。
> - **`std::env::args().nth(2)`**（Rust の標準ライブラリ）: コマンドに続けて書いた言葉の、3つ目（0 から数えて 2）を取り出します。`rustnote.exe selftest HTTP/名前` の `HTTP/名前` です。

<!-- /first-use -->

実際に動かした結果です（名前は伏せています）。

```text
> .\target\debug\rustnote.exe selftest
サーバーの名前（SPN）: HTTP/localhost
1 往復目: ブラウザ役 → サーバー役 120 バイト
1 往復目: サーバー役 → ブラウザ役 147 バイト（続きがあります）
2 往復目: ブラウザ役 → サーバー役 121 バイト
2 往復目: 認証できました（最後の返事 29 バイト）
Windows が教えてくれた名前: MicrosoftAccount\(メールアドレス)
```

- 2往復で終わりました。UNIT 02 の、ブラウザとの 2 回の 401 と同じ形です（NTLM）。
- 名前が `MicrosoftAccount\メールアドレス` なのは、このパソコンに Microsoft アカウントでサインインしているからです。会社のドメインのパソコンでは `ドメイン名\ユーザー名`（例: `CORP\taro.yamada`）の形になります。

### もう一歩: 実務に近い形

#### 自動テストでも、同じことをする

`src\windows_auth.rs` のテスト `loopback_login_finds_current_windows_user` は、selftest と同じ往復を、`WindowsAuth::step`（RustNote が本当に使う入口）を通して行います。Windows の認証のテストだけを動かした、実際の結果です。

```text
> cargo test --lib windows_auth
running 5 tests
test windows_auth::sspi::tests::common_codes_have_japanese_meanings ... ok
test windows_auth::tests::negotiate_token_is_found_case_insensitively ... ok
test windows_auth::tests::unknown_group_is_found_at_startup ... ok
test windows_auth::tests::broken_token_is_rejected ... ok
test windows_auth::tests::loopback_login_finds_current_windows_user ... ok

test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 28 filtered out; finished in 0.01s
```

- テストは、`USERNAME`（今の Windows のユーザー名）と同じ名前か、`MicrosoftAccount\…` の形なら、正しいと見なします。
- 最後に `pending_count()` が 0 であること（途中のやり取りが残っていないこと）も確かめています。

### よくあるエラーと読み方

#### エラー1: localhost 以外の名前では、名乗れなかった

selftest の後ろに、別のサーバーの名前を付けて動かしました（`rustnote.example.local` は、例のための、実在しない名前です）。

```text
> .\target\debug\rustnote.exe selftest HTTP/rustnote.example.local
サーバーの名前（SPN）: HTTP/rustnote.example.local
1 往復目: ブラウザ役 → サーバー役 40 バイト
1 往復目: サーバー役 → ブラウザ役 118 バイト（続きがあります）
Error: 名乗るための資格情報がありません（SEC_E_NO_CREDENTIALS）（InitializeSecurityContextW が 0x8009030E を返しました）
```

- 2往復目で、ブラウザ役が名乗りのデータを作れませんでした。番号は、UNIT 02 の curl と同じ 0x8009030E です。
- 1往復目の大きさも、localhost のとき（120 バイト）と違います（40 バイト）。Windows は、localhost を特別に扱っているように見えますが、中で何が違うのかは確かめていません。
- **どう考えるか:** このパソコン（ドメインに入っていない・Microsoft アカウント）では、ほかのパソコンに向けて名乗ることを試せません。社内の仮想サーバーでは、まず引数なしの `rustnote.exe selftest` で Windows の認証の窓口が動くことを確かめ、そのあと、社内のパソコンのブラウザから開いて確かめます（UNIT 08）。

### RustNote ではここで使う

- 第22巻で、仮想サーバーに RustNote を置いたら、最初に `rustnote.exe selftest` を動かします。

### 練習問題

1. selftest は、ブラウザを使わずに、何と何の往復を確かめていますか。
2. selftest の出力で、2往復かかったことから、どの方式で確かめたと分かりますか。

### 解答と解説

1. ブラウザ役（`ClientContext`。`InitializeSecurityContextW`）と、サーバー役（`ServerContext`。`AcceptSecurityContext`）の往復です。どちらも、今 Windows にログインしているアカウントで動きます。
2. NTLM です。Kerberos なら、1往復で終わります。

### まとめ

- `rustnote.exe selftest` は、ブラウザ役とサーバー役を1つのプログラムで演じ、Windows の認証が動くかを確かめる。
- このパソコンでは、localhost では2往復（NTLM）で名前が分かり、ほかの名前では 0x8009030E で失敗した。

## UNIT 05: ログインのページ

### この単元のゴール

- `/login` と `/login/windows` の2つのページの役目を説明できる
- 名前が分かった後に、利用者を探す（いなければ作る）流れと、セッションを始める流れを説明できる

### たとえ話でつかむ

会議室の入口には、案内の看板（`/login`）と、社員証をかざす機械（`/login/windows`）があります。看板には「社員証をかざしてください。合言葉は要りません」と書いてあります。機械が「本物です」と言ったら、初めて来た人なら名簿に書き足し、来たことのある人なら「最後に来た日」を書き換えて、入館のリストバンド（セッションのクッキー）を渡します。

### まず動かす最小コード

#### `/login`: 案内のページ

`src\routes\login.rs` です。パスワードの入力欄はなく、`/login/windows` へのボタンだけがあります。

```rust
#[page]
pub async fn login_page(cx: &Cx) -> Result<impl View> {
    if current_user(cx).await?.is_some() {
        return Err(see_other(href!(crate::routes::notes::index).resolve(cx)).into());
    }
    // 「ログインしてください」「ログアウトしました」などを表示する
    let flash = flash::take(cx);
    Ok(view! {
        flash_banner(flash: flash)
        <section class="auth-form">
            <h1>"ログイン"</h1>
            <p>
                "RustNote は、今パソコンにログインしている Windows のアカウントで、そのまま使えます。"
                "パスワードを入れる必要はありません。"
            </p>
            <p class="actions">
                <a class="button" href=(href!(windows::windows_login))>
                    "Windows のアカウントでログイン"
                </a>
            </p>
            <p class="meta">
                "ユーザー名とパスワードを聞かれたときは、Windows にログインするときと同じものを入れてください。"
            </p>
        </section>
    })
}
```

- もうログインしている人は、ノートの一覧へ移します（303）。
- 下の注意書きは、ブラウザが Windows のログインを自動で使えず、ユーザー名とパスワードを聞いてきたときのためです（UNIT 08）。

#### `/login/windows`: 名乗りを受け取るページ

`src\routes\login\windows.rs` の、中心の部分です。

```rust
#[page]
pub async fn windows_login(cx: &Cx) -> Result<impl View> {
    let state = app_state(cx);
    // Authorization: Negotiate <値> の <値> を取り出す
    let token = headers(cx)
        .get(header::AUTHORIZATION)
        .and_then(|value| value.to_str().ok())
        .and_then(negotiate_token)
        .map(str::to_string);

    let message = match token {
        // 1 回目: まだ何も名乗っていない
        None => {
            ask_negotiate(cx, None)?;
            "このページは、Windows のログインを使います。社内のパソコンの Edge か Chrome で開いてください。"
        }
        Some(token) => {
            // 同じ接続かどうかを見分ける目印（相手の IP アドレスとポート）
            let peer = remote_addr(cx)
                .ok_or_else(|| AppError::internal("接続の相手のアドレスが分かりません"))?;
            match state.windows_auth.step(peer, &token).await {
                // NTLM の途中: もう 1 往復
                Ok(Outcome::Continue(next)) => {
                    ask_negotiate(cx, Some(&next))?;
                    "Windows のログインの途中です。"
                }
                Ok(Outcome::Authenticated {
                    account,
                    final_token,
                }) => {
                    // Kerberos では、サーバーからの最後の返事を付けて返す
                    if let Some(final_token) = final_token {
                        ask_negotiate(cx, Some(&final_token))?;
                    }
                    let user = state.users.upsert_by_account(&account).await?;
                    log_in(cx, &user).await?;
                    eprintln!("[login] Windows のアカウント {account} でログインしました（user_id={}）", user.id);
                    flash::set(cx, Flash::LoggedIn);
                    return Err(see_other(href!(crate::routes::notes::index).resolve(cx)).into());
                }
                Ok(Outcome::NotAllowed { account }) => {
                    eprintln!(
                        "[login] {account} は、グループ {} に入っていないので断りました",
                        state.windows_auth.allowed_group().unwrap_or("")
                    );
                    return Err(AppError::Forbidden.into());
                }
                // 壊れた値・Windows が「違う」と言った: もう一度名乗ってもらうことはせず、理由を出す
                Err(error @ (AuthError::BadHeader | AuthError::Sspi(_) | AuthError::BadAccount { .. })) => {
                    eprintln!("[login] Windows のログインに失敗しました: {error}");
                    "Windows のログインに失敗しました。ユーザー名とパスワードを確かめて、もう一度お試しください。"
                }
                Err(error) => return Err(AppError::internal(error).into()),
            }
        }
    };

    Ok(view! {
        (StatusCode::UNAUTHORIZED)
        <section class="auth-form">
            <h1>"Windows のアカウントでログイン"</h1>
            <p>(message)</p>
            <p><a href=(href!(super::login_page))>"← ログインの画面に戻る"</a></p>
        </section>
    })
}
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`headers(cx)`**（Topcoat）: 届いたリクエストのヘッダーの一覧を返します。`.get(header::AUTHORIZATION)` で `Authorization` を取り出します。
> - **`remote_addr(cx)`**（Topcoat）: 接続の相手の IP アドレスとポート（`SocketAddr`）を返します。分からないときは `None` です。
> - **`response_headers(cx).append(名前, 値)`**（Topcoat）: これから返す返事に、ヘッダーを足します。`ask_negotiate` は、これで `WWW-Authenticate` を足します。
> - **`header::WWW_AUTHENTICATE`・`header::AUTHORIZATION`**（http クレートの定数）: ヘッダーの名前を、書き間違えないように定数にした物。
> - **`(StatusCode::UNAUTHORIZED)`**（Topcoat の `view!` の中）: 画面と一緒に返す状態コードを、401 にします。
> - **`error @ (A | B | C)`**（Rust のパターン）: 「A・B・C のどれかに当たったら、その値全体を `error` という名前で使う」という書き方。`@` の左が名前、右が形です。

<!-- /first-use -->

- 返事の 401 の画面は、どの場合も同じ形で、`message` だけが違います。
- ログインできたら、画面を返さずに 303 でノートの一覧へ移します（`return Err(see_other(…))`。第10巻と同じ書き方）。
- `AuthError::Busy`（途中のやり取りが 1,000 を超えた）や、別のスレッドの失敗は、利用者のせいではないので、500（`AppError::internal`）にします。

### もう一歩: 実務に近い形

#### 利用者を探す（いなければ作る）

名前が分かったら、`users` の表で探し、いなければ作ります。SQL は、第19巻 UNIT 06 で見た `INSERT … ON CONFLICT … DO UPDATE` です。同じ人が同時に2つのタブでログインしても、行は1つにしかなりません。

```sql
INSERT INTO users (account_key, account_name) VALUES ($1, $2)
ON CONFLICT (account_key)
DO UPDATE SET account_name = EXCLUDED.account_name, last_login_at = now()
RETURNING id, account_name
```

- `account_key` は、名前を**小文字にそろえた物**です。Windows のアカウントの名前は、大文字と小文字を区別しません（`CORP\Taro.Yamada` と `corp\taro.yamada` は同じ人）。小文字にそろえておけば、同じ人が2人になりません。
- `account_name` は、Windows が教えてくれた大文字・小文字のまま取っておき、画面に出します。

練習用の DB で、名前そのものは出さずに、形だけを確かめた結果です。

```text
 id |   domain_part    | key_is_lowercase | name_has_capitals
----+------------------+------------------+-------------------
  1 | MicrosoftAccount | t                | t
```

- `key_is_lowercase`（`account_key = lower(account_name)`）が `t`（true）なので、かぎは名前を小文字にした物です。`name_has_capitals` が `t` なので、`account_name` には大文字が残っています（`MicrosoftAccount` の M と A）。

#### セッションを始める

`log_in(cx, &user)` は、第8巻で作った物と同じです。Topcoat の `session::start` で新しいトークンを作ってクッキーに入れ、そのハッシュを `sessions` の表に書きます。ログインできたときの返事を、HTTPS で取った、実際のヘッダーです（トークンとお知らせの値は、先の 6 文字だけにしています）。

```text
status: 303 See Other
location: /notes
set-cookie: __Host-session=Qcm4JG…; HttpOnly; SameSite=Lax; Secure; Path=/; Max-Age=2592000
set-cookie: flash=logged…; HttpOnly; SameSite=Lax; Path=/; Max-Age=300
```

- `__Host-session` の属性は、第8巻と同じです。`Secure` が付いているので、HTTPS が要ります（UNIT 07）。
- `Max-Age=2592000` は 30 日（秒で数えた数）です。

> **用語:** ログアウト（RustNote のセッションを終えること。Windows からはサインアウトしない）

- ログアウトすると、RustNote のセッションは消えます。ただ、Windows にはログインしたままなので、もう一度ボタンを押せば、すぐにまた入れます。これは、統合 Windows 認証では普通の動きです。ほかの人に使わせないためには、Windows をロック（Windows キー＋L）します。
- 試しで何度もログインしたので、練習用の DB には、この人のセッションが 10 件ありました。PowerShell は、前のクッキーを付けずにログインし直すので、その度に新しいセッションができます。期限（30 日）が過ぎたセッションは、`log_in` のたびに `delete_expired` で消えます。

### よくあるエラーと読み方

#### エラー1: 401 の画面が見えたまま

ブラウザが Windows のログインを使わなかったときは、401 の画面の文字が、そのまま利用者に見えます。

| 見える文字 | わけ | どうするか |
|---|---|---|
| このページは、Windows のログインを使います。… | ブラウザが、名乗りを送ってこなかった | 社内のパソコンの Edge か Chrome で開く。ブラウザの設定（UNIT 08） |
| Windows のログインに失敗しました。… | 名乗りが壊れていた・Windows が「違う」と言った | アプリのログの `[login]` の行で、理由（番号）を見る |

### RustNote ではここで使う

- ノートのページは、最初に `require_user(cx)` を呼びます（第8巻と同じ）。ログインしていなければ `/login` へ移り、ボタンを押すと `/login/windows` で名乗ります。

### 練習問題

1. `account_key` を小文字にそろえるのはなぜですか。
2. `windows_login` が 401 の画面を返すのは、どんな場合ですか。2つ答えてください。
3. ログアウトした後、ボタンを押すと、パスワードを聞かれずにまた入れます。なぜですか。

### 解答と解説

1. Windows のアカウントの名前は、大文字と小文字を区別しないからです。そろえないと、同じ人が別の利用者として2回登録されることがあります。
2. ①まだ何も名乗っていない（`Authorization` が無い）とき、②NTLM の途中で、もう1往復要るときです。ほかに、名乗りが壊れていた・Windows が「違う」と言ったときも、理由を書いた 401 の画面を返します。
3. RustNote のセッションは消えても、Windows にはログインしたままで、ブラウザがその Windows のアカウントで、また名乗るからです。

### まとめ

- `/login` は案内とボタンだけ。`/login/windows` が、401 と `Negotiate` のやり取りをする。
- 名前が分かったら、小文字のかぎで利用者を探し（いなければ作り）、第8巻と同じ `log_in` でセッションを始めて、303 で一覧へ。

## UNIT 06: グループで、使える人を絞る

### この単元のゴール

- `ALLOWED_GROUP` で、決めた Windows のグループの人だけが使えるようにできる
- グループの名前を、起動のときに SID に変えて確かめる理由を説明できる
- `.env` に `\` を含む値を書くときの注意を説明できる

### たとえ話でつかむ

会議室を「経理部の人だけ」にしたいとします。入口の係は、社員証が本物かに加えて、**その人が経理部の名簿に載っているか**も、受付に確かめてもらいます。

ただし、「経理部」という名前を書き間違えて「経理布」と貼り出したら、誰も入れません。そこで、係は朝いちばんに、受付に「経理部という部はありますか」と聞いておきます。無いと言われたら、その場で張り紙を直します（起動のときに止まる）。

### 図で理解する

| 言葉 | 意味 |
|---|---|
| グループ | Windows のアカウントの集まり。会社では、情報システムの担当が、ドメインに作る（例: `CORP\RustNote-Users`） |
| SID | Windows が、アカウントやグループに付ける番号（例: `S-1-5-32-545`）。名前は変えられても、SID は変わらない |
| 通行証（アクセストークン） | ログインした人について、Windows が作る「この人はどのグループに入っているか」の一覧 |

### まず動かす最小コード

#### 今の自分のグループを見る

`whoami /groups` で、今ログインしている人が、どのグループに入っているかを見られます。実際の出力から、`BUILTIN` の2行だけを抜き出しました（列の幅は詰めています）。

```text
> whoami /groups
Group Name             Type  SID          Attributes
====================== ===== ============ ==================================================
BUILTIN\Administrators Alias S-1-5-32-544 Group used for deny only
BUILTIN\Users          Alias S-1-5-32-545 Mandatory group, Enabled by default, Enabled group
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`whoami /groups`**（Windows のコマンド）: 今ログインしている人が入っているグループを、名前・種類・SID・状態の表で出します。
> - **`BUILTIN\Users`**（Windows のグループ）: そのパソコンの「ふつうの利用者」のグループ。どの Windows にも初めからあり、SID は決まっています（`S-1-5-32-545`）。

<!-- /first-use -->

- `BUILTIN\Administrators` の `Group used for deny only` は、「管理者のグループに入っているが、ふだんは、その力を使わない形になっている」という意味です（管理者として実行したときだけ使う）。
- RustNote の `ALLOWED_GROUP` には、管理者のグループではなく、使う人のためのグループを作って決めます。

#### 起動のときに、名前を SID に変える

`src\windows_auth.rs` の `WindowsAuth::new` です。起動のときに1回だけ呼ばれます。

```rust
    pub fn new(allowed_group: Option<String>) -> Result<WindowsAuth, SetupError> {
        let credentials = ServerCredentials::acquire().map_err(SetupError::Credentials)?;
        let allowed_group = match allowed_group {
            Some(name) => match lookup_sid(&name) {
                Ok(sid) => Some(Arc::new(AllowedGroup { name, sid })),
                Err(source) => return Err(SetupError::GroupNotFound { group: name, source }),
            },
            None => None,
        };
        Ok(WindowsAuth {
            credentials: Arc::new(credentials),
            pending: Arc::new(Mutex::new(HashMap::new())),
            allowed_group,
        })
    }
```

- `lookup_sid` は、Windows の `LookupAccountNameW` で、名前から SID を探します。ログインのたびに名前で探すのではなく、起動のときに1回だけ SID にしておきます。速く、書き間違いも起動の時点で分かります。

#### ログインのたびに、グループに入っているかを見る

確かめが終わったら、その人の通行証に、決めたグループの SID が入っているかを見ます（`src\windows_auth\sspi.rs`）。

```rust
    pub fn is_member_of(&self, sid: &Sid) -> Result<bool, SspiError> {
        let handle = self.finished_handle("QuerySecurityContextToken")?;
        let mut token: HANDLE = ptr::null_mut();
        // SAFETY: 利用者の「通行証」（アクセストークン）を受け取る。使い終わったら CloseHandle で返す
        let status = unsafe { QuerySecurityContextToken(&handle, &mut token) };
        if status != SEC_E_OK {
            return Err(SspiError { function: "QuerySecurityContextToken", code: status });
        }
        let mut is_member = 0;
        // SAFETY: token と sid は、ここまでで正しく作った物
        let ok = unsafe { CheckTokenMembership(token, sid.0.as_ptr().cast_mut().cast(), &mut is_member) };
        let error = last_error();
        // SAFETY: QuerySecurityContextToken で受け取った通行証を返す
        unsafe { CloseHandle(token) };
        if ok == 0 {
            return Err(SspiError { function: "CheckTokenMembership", code: error });
        }
        Ok(is_member != 0)
    }
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`LookupAccountNameW`**（Windows の関数）: アカウントやグループの名前から、SID を探します。見つからなければ、0x80070534（ERROR_NONE_MAPPED）です。
> - **`QuerySecurityContextToken`**（Windows の SSPI の関数）: 確かめが終わったやり取りから、その人の通行証（アクセストークン）を受け取ります。
> - **`CheckTokenMembership`**（Windows の関数）: 通行証の中に、決めた SID のグループが入っているかを調べます。入っていれば、3つ目の入れ物に 0 以外が入ります。
> - **`CloseHandle`**（Windows の関数）: Windows から借りた物（ここでは通行証）を返します。

<!-- /first-use -->

### もう一歩: 実務に近い形

#### 3つの場合を、実際に動かした

このパソコンにあるグループで、3つの場合を試しました（グループは、環境変数 `ALLOWED_GROUP` で決めて動かしました。ログインは、PowerShell の `Invoke-WebRequest -UseDefaultCredentials` で、HTTPS で行いました）。

**① 無いグループ（`CORP\RustNote-Users`）を決めた:** 起動のときに止まりました。

```text
> rustnote.exe
設定ファイル: Some(".env")
Error: 使ってよいグループ「CORP\RustNote-Users」が見つかりません。ALLOWED_GROUP の書き方（ドメイン\グループ名）を確かめてください

Caused by:
    その名前のアカウントやグループが見つかりません（ERROR_NONE_MAPPED）（LookupAccountNameW が 0x80070534 を返しました）
```

- このパソコンには `CORP` というドメインがないので、見つかりませんでした。会社では、グループの名前を、情報システムの担当に正しく聞いてから書きます。

**② 入っていないグループ（`BUILTIN\Guests`）を決めた:** 確かめは通りましたが、403 で断りました。

```text
使ってよいグループ: BUILTIN\Guests
RustNote を起動しました: https://127.0.0.1:3443
GET /login/windows -> 401 Unauthorized (1.1428ms)
GET /login/windows -> 401 Unauthorized (799.1µs)
[login] MicrosoftAccount\(メールアドレス) は、グループ BUILTIN\Guests に入っていないので断りました
GET /login/windows -> 403 Forbidden (17.7319ms)
```

返ってきた画面の文字は、次のとおりでした。

```text
403 Forbidden このアプリを使う許可がありません（決められたグループに入っていません） トップページへ戻る
```

**③ 入っているグループ（`BUILTIN\Users`）を決めた:** ログインできました。

```text
使ってよいグループ: BUILTIN\Users
RustNote を起動しました: https://127.0.0.1:3443
GET /login/windows -> 401 Unauthorized (839.5µs)
GET /login/windows -> 401 Unauthorized (1.2952ms)
[login] Windows のアカウント MicrosoftAccount\(メールアドレス) でログインしました（user_id=1）
GET /login/windows -> 303 See Other (32.9169ms)
GET /notes -> 200 OK (18.5638ms)
```

- ②は「認証はできた（誰かは分かった）が、認可されなかった（使ってよい人ではない）」です。第8巻の、認証と認可の違いそのものです。

#### 会社で使うときの流れ（試していません）

1. 情報システムの担当に、RustNote を使う人のグループを作ってもらいます（例: `CORP\RustNote-Users`）。
2. 使う人を、そのグループに入れてもらいます。
3. `rustnote.env` に `ALLOWED_GROUP='CORP\RustNote-Users'` と書きます（次の「よくあるエラー」）。

- グループに入れてもらった人は、一度 Windows からサインアウトして入り直すまで、新しいグループが通行証に入らないことがあります。「グループに入れたのに 403 になる」ときは、まずこれを試してもらいます。

### よくあるエラーと読み方

#### エラー1: `.env` の `\` で、設定を読めない

`.env`（本番では `rustnote.env`）に、`\` を含む値を、そのまま書きました。

```text
ALLOWED_GROUP=BUILTIN\Users
```

```text
Error: 設定ファイル .env の中の「BUILTIN\Users」を読めません（Windows のパスは ' で囲んでください）
```

- `.env` を読む部品（dotenvy）は、囲まない値や `"` で囲んだ値の中の `\` を、特別な文字の始まりとして読みます（第19巻 UNIT 03）。`\U` は決まった形ではないので、読めません。
- 4つの書き方を試した結果です（読めたかどうかは、起動の表示「使ってよいグループ: …」で確かめました）。

| `.env` の書き方 | 結果 |
|---|---|
| `ALLOWED_GROUP=BUILTIN\Users` | 読めない（上のエラー） |
| `ALLOWED_GROUP="BUILTIN\Users"` | 読めない（同じエラー） |
| `ALLOWED_GROUP=BUILTIN\\Users` | 読めた。`\\` が `\` 1つになり、起動の表示は「使ってよいグループ: BUILTIN\Users」 |
| `ALLOWED_GROUP='BUILTIN\Users'` | 読めた。起動の表示は「使ってよいグループ: BUILTIN\Users」 |

- **どうするか:** `\` を含む値は、`'`（シングルクォート）で囲みます。中身が、書いたとおりに読まれます。

### RustNote ではここで使う

- `ALLOWED_GROUP` を書かなければ、Windows の確かめが通った人は全員使えます。起動のときに「使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）」と出ます。
- 会社のドメインの中では、ドメインの全員が使えることになります。社内の決まりに合わせて、グループで絞ることをすすめます。

### 練習問題

1. グループの名前を、ログインのたびではなく、起動のときに SID に変えるのはなぜですか。2つ答えてください。
2. ②（`BUILTIN\Guests`）で、RustNote は 401 ではなく 403 を返しました。なぜですか。
3. `rustnote.env` に、グループの名前 `CORP\RustNote-Users` を書きます。どう書きますか。

### 解答と解説

1. ①ログインのたびに名前で探すより速いから、②書き間違いが、起動の時点で分かるから（ログインした人が 403 になって初めて気付く、ということがない）です。
2. 誰かは分かった（認証はできた）が、使ってよい人ではなかった（認可されなかった）からです。401 は「誰か分からない・名乗ってください」の意味なので、合いません。
3. `ALLOWED_GROUP='CORP\RustNote-Users'` です。`'` で囲まないと、`\R` が特別な文字の始まりとして読まれ、設定を読めません。

### まとめ

- `ALLOWED_GROUP` のグループに入っている人だけが使える。入っていなければ 403。
- グループの名前は、起動のときに `LookupAccountNameW` で SID に変える。無ければ起動しない。
- `\` を含む値は、`.env` では `'` で囲む。

## UNIT 07: HTTPS が要る

### この単元のゴール

- Windows のログインを使う RustNote に、HTTPS が要る理由を説明できる
- 練習用の証明書を作り、`TLS_PFX_PATH`・`TLS_PFX_PASSWORD` で HTTPS で動かせる
- 証明書のエラーを読み、本番の証明書をどう用意するかを説明できる

### たとえ話でつかむ

入館のリストバンド（ログインのクッキー）には、「封筒（HTTPS）に入れて運ぶこと」（`Secure`）と書いてあります。封筒なしで運ぼうとすると、社員は受け取ってくれません（ブラウザが保存しない）。だから、ほかの部屋から来る人を迎えるには、必ず封筒を用意します。

封筒には、「この封筒は本物の RustNote の物です」という、会社の印（証明書）が押してあります。自分で作った印（自己署名の証明書）は、練習には使えますが、ほかの人は信じてくれません。

### まず動かす最小コード

#### HTTPS なしでは、ほかのパソコン向けに起動しない

`src\config.rs` の、設定を確かめる所です。

```rust
        // ログインのクッキー（__Host-session）には Secure の印が付く。ブラウザは Secure のクッキーを
        // ほかのパソコンの http:// では保存しない（このパソコン自身の http://localhost で保存するかは、
        // ブラウザによって違う）。だから、ほかのパソコンから使うのに HTTP のままだと、
        // ログインしても次の画面で忘れられてしまう。HTTP で動かせるのは、このパソコンの中での試しだけ
        if tls.is_none() && !listen.ip().is_loopback() {
            return Err(ConfigError::HttpsRequired(listen.ip().to_string()));
        }
```

`HOST=0.0.0.0`（ほかのパソコンから受け付ける）で、証明書を決めずに動かした、実際の表示です。

```text
設定ファイル: Some(".env")
Error: 設定を読み込めませんでした

Caused by:
    ほかのパソコンから使う（HOST が 0.0.0.0）ときは HTTPS が要ります。TLS_PFX_PATH と TLS_PFX_PASSWORD を決めてください（ブラウザは、ログインのクッキーを http:// では保存しないため）
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`.is_loopback()`**（Rust の標準ライブラリ）: IP アドレスが、このパソコン自身を指す物（`127.0.0.1`・`::1`）かどうかを返します。

<!-- /first-use -->

- 起動のときに止めるのは、「動いているのに、ログインしても次の画面でログインしていないことになる」という、原因の分かりにくい失敗を防ぐためです。
- `__Host-` の名前のクッキーを、このパソコンの `http://localhost` で保存するかは、ブラウザによって違うと報告されています。この教材では確かめていません。ブラウザで試すときも、練習用の証明書で HTTPS にするのが確実です。

#### 練習用の証明書を作る

PowerShell で、このパソコンの中だけで使う、練習用の証明書を作り、`.pfx` ファイルに書き出しました。

```powershell
$cert = New-SelfSignedCertificate -DnsName localhost -CertStoreLocation Cert:\CurrentUser\My `
    -KeyExportPolicy Exportable -KeyAlgorithm RSA -KeyLength 2048 `
    -NotAfter (Get-Date).AddYears(1) -FriendlyName "RustNote 練習用"
$cert | Format-List Subject, Thumbprint, NotBefore, NotAfter, HasPrivateKey
$pw = Read-Host -AsSecureString "pfx のパスワード"
Export-PfxCertificate -Cert $cert -FilePath .\rustnote.pfx -Password $pw | Format-List Name, Length
```

実際の出力です（指紋は途中まで）。

```text
Subject       : CN=localhost
Thumbprint    : 2375B1EA0F10…（40 文字）
NotBefore     : 2026/12/19 8:17:15
NotAfter      : 2027/12/19 8:27:14
HasPrivateKey : True

Name   : rustnote.pfx
Length : 2654
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`New-SelfSignedCertificate`**（PowerShell）: 自己署名の証明書（誰の印も押していない、自分で作った証明書）を作ります。`-DnsName localhost` は「この証明書は localhost という名前のサーバーの物」という意味です。
> - **`Cert:\CurrentUser\My`**（PowerShell の場所）: 今のユーザーの「個人」の証明書の置き場所。フォルダのように `Cert:\` で開けます。
> - **`-KeyExportPolicy Exportable`**（`New-SelfSignedCertificate` のオプション）: 秘密の鍵を、後でファイルに書き出してよい、という印。`.pfx` に書き出すために要ります。
> - **`Export-PfxCertificate`**（PowerShell）: 証明書と秘密の鍵を、パスワードで包んで `.pfx` ファイルに書き出します。
> - **`.pfx`**（ファイルの形）: 証明書と秘密の鍵を、パスワードで包んで1つにしたファイル。PKCS#12 とも言います。
> - **指紋（Thumbprint）**（証明書の言葉）: 証明書の中身から計算した、40 文字の目印。同じ証明書かどうかを見分けるのに使います。

<!-- /first-use -->

- `Read-Host -AsSecureString`（第18巻）で、パスワードを画面に出さずに入れます。この教材では、パスワードを手で入れる代わりに、でたらめな文字を作って使い、プロジェクトとは別のフォルダに書き出しました。
- `.pfx` には秘密の鍵が入っています。`.gitignore` に `*.pfx` が書いてあるので、Git には入りません。

`.env` に、次のように書きました（フォルダの場所は、自分の場所に読み替えます）。

```text
PORT=3443
TLS_PFX_PATH='D:\…\rustnote_windows\rustnote.pfx'
TLS_PFX_PASSWORD=（書き出したときのパスワード）
```

起動の表示が `https://` になりました。

```text
RustNote を起動しました: https://127.0.0.1:3443
```

### もう一歩: 実務に近い形

#### 自己署名の証明書は、信じてもらえない

信じる設定をせずに、PowerShell で開いた、実際のエラーです。

```text
接続が切断されました: SSL/TLS のセキュリティで保護されているチャネルに対する信頼関係を確立できませんでした。
```

- 「この証明書は本物だ」と保証してくれる人（証明書を発行する機関）がいないので、PowerShell（Windows）は信じませんでした。ブラウザなら、警告の画面が出ます（この教材では、ブラウザでは試していません）。
- この教材の試しでは、試しのスクリプトの中だけで、**この証明書（指紋が一致する物）だけ**を信じるようにしました。パソコン全体の「信頼されたルート証明機関」には入れていません。入れると、そのパソコンが、この証明書の秘密の鍵を持つ誰にでもだまされるようになるからです。
- curl では、`-k` を付けて、証明書の確かめを飛ばしました。練習の中だけの使い方です。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`curl -k`**（curl のオプション）: 証明書が信じられなくても、つなぎます（確かめを飛ばす）。本物のサーバーには使いません。

<!-- /first-use -->

#### 本番の証明書

- 本番の仮想サーバーでは、会社の情報システムの担当に、**利用者がブラウザに打つ名前**（例: `rustnote.corp.example.co.jp`）の証明書を、会社の認証局（社内の証明書を発行する仕組み）で発行してもらうのが普通です。社内のパソコンは、その認証局を初めから信じているので、警告が出ません。
- もらった `.pfx` の置き場所と、フォルダの権限は、第22巻で扱います。

#### 証明書を読む所

`src\server.rs` です。Windows に入っている暗号の部品（SChannel）を、native-tls を通して使います。

```rust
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
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`Identity::from_pkcs12(中身, パスワード)`**（native-tls）: `.pfx`（PKCS#12）の中身を、パスワードで開いて、証明書と秘密の鍵の組にします。
> - **`TlsAcceptor::builder(…).min_protocol_version(…)`**（native-tls）: HTTPS の受け付け役を作ります。`min_protocol_version` で、受け付ける TLS のいちばん古い版を決めます。
> - **SChannel**（Windows の部品）: Windows に入っている、暗号の通信（TLS）の部品。native-tls は、Windows ではこれを使います。

<!-- /first-use -->

- HTTPS の受け付け役（`TlsListener`）は、接続の相手のアドレスを Topcoat に渡します。UNIT 02 の、NTLM の途中のやり取りを覚えておく「かぎ」（`remote_addr`）は、ここから来ます。

### よくあるエラーと読み方

#### エラー1: 証明書のパスワードが違う（と、それで見つけた問題）

`TLS_PFX_PASSWORD` を、わざと違う値にして動かしました。初めの RustNote の表示です。

```text
設定ファイル: Some(".env")
使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）
RustNote を起動しました: https://127.0.0.1:3998
Error: 証明書を開けません（TLS_PFX_PASSWORD が正しいか、確かめてください）

Caused by:
    指定されたネットワーク パスワードが間違っています。 (os error 86)
```

- `指定されたネットワーク パスワードが間違っています` は、Windows の言葉で「パスワードが違う」です（「ネットワーク」と付いていますが、ここでは `.pfx` のパスワードのこと）。
- 困るのは、**「RustNote を起動しました」と出た後に止まっている**ことです。サービスのログを見た人は、いったん「起動できた」と読んでしまいます。証明書を読むのが、待ち受けを始めて、その表示を出した後だったからです。

そこで、証明書を、待ち受けを始める前に読むように直しました（`src\server.rs` の `run`）。

```rust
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
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`.transpose()`**（Rust の標準ライブラリ）: `Option<Result<T, E>>` を `Result<Option<T>, E>` に入れ替えます。「証明書の設定があれば読み、読めなければエラー、設定が無ければ None」を、`?` 1つで書けます。

<!-- /first-use -->

直した後の表示です。「起動しました」の行が出ずに止まります。

```text
設定ファイル: Some(".env")
使ってよいグループ: 決めていません（Windows のログインが通った人は全員使えます）
Error: 証明書を開けません（TLS_PFX_PASSWORD が正しいか、確かめてください）

Caused by:
    指定されたネットワーク パスワードが間違っています。 (os error 86)
```

- 直した後に、正しいパスワードで HTTPS のログイン（303 と Set-Cookie）が今までどおり動くことと、`cargo test` の全部（33・19・13 件）が通ることを確かめました。

### RustNote ではここで使う

- 開発（このパソコンの中だけ）は、`HOST=127.0.0.1` の HTTP でも動きます。ブラウザでログインまで試すときと、本番は HTTPS です。

### 練習問題

1. 証明書を決めずに `HOST=0.0.0.0` で動かすと、RustNote が起動しないのはなぜですか。
2. 練習用の自己署名の証明書を、パソコン全体の「信頼されたルート証明機関」に入れないのはなぜですか。
3. 証明書を、待ち受けを始める前に読むように直したのはなぜですか。

### 解答と解説

1. ログインのクッキーに `Secure` が付いていて、ブラウザは、ほかのパソコンの `http://` ではそれを保存しないからです。動かしても、ログインした次の画面で、ログインしていないことになってしまいます。
2. 入れると、そのパソコンは、この証明書の秘密の鍵を持つ人が作った、どんなサイトの証明書でも信じてしまうからです。練習では、試しのスクリプトの中だけで、指紋が一致する証明書だけを信じました。
3. 前は「RustNote を起動しました」と出た後に、証明書のパスワードの間違いで止まっていて、ログを読む人を迷わせたからです。

### まとめ

- ログインのクッキーは `Secure`。ほかのパソコンから使うなら HTTPS が要る。RustNote は、HTTPS なしでは、ほかのパソコン向けに起動しない。
- 練習では `New-SelfSignedCertificate` と `Export-PfxCertificate` で `.pfx` を作る。本番は、会社の認証局の証明書。
- 証明書は、待ち受けの前に読む。読めなければ「起動しました」と出さずに止まる。

## UNIT 08: 社内で使うときの設定

### この単元のゴール

- 情報システムの担当に頼むこと（ドメイン・名前・SPN・グループ・証明書・ブラウザの設定）を、一覧で説明できる
- Kerberos で確かめられたか、NTLM になったかを、ログから見分けられる

> **注意:** この単元の設定は、会社のドメインがないので、**どれも試していません**。Microsoft・Google の説明書にある決まりを、言葉で説明しています。実際の設定は、情報システムの担当と相談して行ってください。この単元で実際に動かしたのは、`klist` と `w32tm` だけです。

### たとえ話でつかむ

新しい会議室を社内に作るときは、総務に、部屋の名前を館内の案内図に載せてもらい（DNS・SPN）、入れる人の名簿を作ってもらい（グループ）、入口の印を発行してもらいます（証明書）。社員の側でも、「この部屋は社内の部屋」と分かるように、案内の設定をします（ブラウザのイントラネットの設定）。

### 図で理解する

#### 情報システムの担当に頼むこと

| 頼むこと | 何のためか | 関係する単元 |
|---|---|---|
| 仮想サーバーを、会社のドメインに入れる | ドメインのアカウントを確かめられるようにする（Kerberos） | UNIT 01 |
| 利用者が打つ名前（例: `rustnote.corp.example.co.jp`）を DNS に登録する | 社内のパソコンから、名前で開けるようにする | ― |
| その名前の SPN（`HTTP/名前`）を、サービスを動かすアカウントに登録する | Kerberos で確かめられるようにする | この単元 |
| RustNote を使う人のグループを作る | `ALLOWED_GROUP` で使う人を絞る | UNIT 06 |
| その名前の証明書（`.pfx`）を発行する | HTTPS にする | UNIT 07 |
| 社内のパソコンのブラウザで、その名前を「イントラネット」として扱う | ブラウザが、自動で Windows のログインを使うようにする | この単元 |

### まず動かす最小コード

#### Kerberos か NTLM かを、ログで見分ける

RustNote のログで、ログインの前の 401 の数を見ます。

| ログの形 | 方式 |
|---|---|
| `401` → `303`（401 が1回） | Kerberos（1往復で終わった） |
| `401` → `401` → `303`（401 が2回） | NTLM（この教材のパソコンは、こちらでした。UNIT 02） |

社内のパソコンでは、`klist` で、もらった Kerberos のチケットを見られます。このパソコン（ドメインに入っていない）で動かした、実際の結果です。

```text
> klist

現在のログオン ID: 0:0x12c104

キャッシュされたチケット: (0)
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`klist`**（Windows のコマンド）: 今のログインが持っている Kerberos のチケットの一覧を出します。ドメインの中で RustNote を開いた後なら、`HTTP/名前` のチケットがあれば Kerberos で名乗った、と分かります。

<!-- /first-use -->

- ドメインに入っていないので、チケットは 0 枚です。社内のパソコンで RustNote を開いた後に `klist` を動かし、`HTTP/rustnote.corp.example.co.jp` のようなチケットがあるかを見ます（試していません）。

### もう一歩: 実務に近い形

#### ブラウザの設定（イントラネット）

Edge と Chrome は、何も設定しなければ、Windows の「インターネット オプション」の**ローカル イントラネット**のサイトにだけ、自動で Windows のログインを使います。

- 名前に `.`（ドット）が無いサイト（例: `https://rustnote/`）は、ふつう、イントラネットとして扱われます。
- 名前に `.` があるサイト（例: `https://rustnote.corp.example.co.jp/`）は、そのままではイントラネットとして扱われません。情報システムの担当に、グループ ポリシー（会社のパソコンの設定を、まとめて配る仕組み）で、ローカル イントラネットに入れてもらいます。
- Edge と Chrome には、`AuthServerAllowlist`（自動で Windows のログインを使うサイトの一覧）というポリシーもあります。これを決めると、イントラネットかどうかの判断の代わりに、この一覧だけが使われます。
- Firefox は、`about:config` の `network.negotiate-auth.trusted-uris` に、サイトの名前を書きます。
- 自動で使えないときは、ブラウザがユーザー名とパスワードを聞いてくることがあります。ログインのページの注意書き（UNIT 05）は、そのときのためです。

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`AuthServerAllowlist`**（Edge・Chrome のポリシー）: 統合 Windows 認証を使ってよいサーバーの名前の一覧。カンマで区切って書きます（例: `rustnote.corp.example.co.jp`）。前は `AuthServerWhitelist` という名前でした。
> - **`network.negotiate-auth.trusted-uris`**（Firefox の設定）: Negotiate で名乗ってよいサイトの一覧。

<!-- /first-use -->

#### SPN（サーバーの名前の登録）

Kerberos では、ブラウザは「`HTTP/rustnote.corp.example.co.jp` のチケットをください」と、ドメインコントローラーに頼みます。ドメインコントローラーは、その名前（SPN）が登録されたアカウントを探し、そのアカウントだけが読めるチケットを作ります。

- 仮想サーバー自身の名前（コンピューターの名前）には、ドメインに入れたときに、ふつう SPN が登録されます。
- 別の名前（DNS の別名）で開くときは、その名前の SPN を、ドメインの管理者に登録してもらいます。次のようなコマンドです（`CORP\RUSTNOTE-VM$` は、例のコンピューターのアカウント）。

```text
setspn -S HTTP/rustnote.corp.example.co.jp CORP\RUSTNOTE-VM$
setspn -L CORP\RUSTNOTE-VM$
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`setspn -S SPN アカウント`**（Windows のコマンド。ドメインの管理者が使う）: アカウントに SPN を登録します。`-S` は、同じ SPN がほかに無いかを確かめてから登録します。
> - **`setspn -L アカウント`**（Windows のコマンド）: アカウントに登録されている SPN の一覧を出します。
> - **`コンピューター名$`**（Windows の書き方）: 名前の最後の `$` は、コンピューターのアカウント（パソコンやサーバーそのもののアカウント）を表します。

<!-- /first-use -->

- SPN は、RustNote のサービスを動かすアカウント（第22巻）と合っている必要があります。どのアカウントに登録するかは、情報システムの担当と相談して決めます。
- 同じ SPN が2つのアカウントに登録されていると、Kerberos は失敗します（`-S` は、それを防ぎます）。
- SPN が見つからないときは、Negotiate が NTLM に切り替えることがあります。ログインはできますが、401 が2回になります。会社によっては NTLM を止めていて、その場合はログインできません。

#### 時計

Kerberos は、パソコンとサーバーの時計が大きくずれていると、失敗します（SEC_E_TIME_SKEW。ふつう、5分まで）。ドメインに入ったパソコンは、ドメインの仕組みで時刻を合わせます。`w32tm /query /status` で、時刻をどこに合わせているかを見られます。このパソコンで動かした、実際の結果の一部です。

```text
> w32tm /query /status
閏インジケーター: 3 (同期未実行)
階層: 0 (未指定)
最終正常同期時刻: 未指定
ソース: Local CMOS Clock
```

<!-- first-use -->

> **▶ ここで初めて出てくるコード**
>
> - **`w32tm /query /status`**（Windows のコマンド）: Windows の時刻合わせの様子（どこに合わせているか・最後に合わせた時刻）を出します。

<!-- /first-use -->

- このパソコンでは、時刻合わせの記録がなく、ソースは `Local CMOS Clock`（パソコンの中の時計）でした。仮想サーバーでは、`ソース` にドメインコントローラーの名前が出るか、情報システムの担当と確かめます（試していません）。

#### あいだに、ほかのサーバーを置かない

NTLM の往復は、同じ接続の上で続ける必要があります（UNIT 02）。ブラウザと RustNote のあいだに、接続をまとめたり振り分けたりするサーバー（リバース プロキシ・ロード バランサー）を置くと、往復が別の接続に分かれて、失敗することがあります。この教材の構成では、ブラウザから仮想サーバーの RustNote へ、直接つなぎます。

> **用語:** リバース プロキシ（サーバーの前に立って、届いた要求を中のサーバーへ取り次ぐサーバー）・ロード バランサー（届いた要求を、いくつかのサーバーへ振り分けるサーバー）

### よくあるエラーと読み方

| 様子 | 考えられるわけ | 見る所 |
|---|---|---|
| ユーザー名とパスワードを聞かれる | ブラウザが、サイトをイントラネットとして扱っていない | ブラウザの設定・`AuthServerAllowlist` |
| 401 が2回（NTLM）になる | SPN が無い・名前が違う | `setspn -L`・`klist` |
| ログに 0x80090322（SEC_E_WRONG_PRINCIPAL） | SPN が、サービスを動かすアカウントと合っていない | `setspn -L` |
| ログに 0x80090324（SEC_E_TIME_SKEW） | 時計がずれている | `w32tm /query /status` |
| 403 になる | `ALLOWED_GROUP` のグループに入っていない・入ったばかり | `whoami /groups`・サインアウトして入り直す |

- この表は、Windows の説明書の決まりから作りました。番号の意味は UNIT 03 の表と同じです。どれも、この教材では起こしていません。

### RustNote ではここで使う

- 第22巻で、仮想サーバーに RustNote をサービスとして置くときに、この単元の一覧を、情報システムの担当に頼む項目として使います。

### 練習問題

1. 社内のパソコンの Edge で `https://rustnote.corp.example.co.jp/` を開くと、ユーザー名とパスワードを聞かれました。何を頼みますか。
2. RustNote のログで、ログインのたびに 401 が2回出ています。何が考えられますか。

### 解答と解説

1. その名前を、ローカル イントラネットのサイトとして扱うように（または `AuthServerAllowlist` に入れるように）、グループ ポリシーで設定してもらいます。名前に `.` があるので、そのままではイントラネットとして扱われません。
2. Kerberos ではなく NTLM で確かめています。SPN が登録されていないか、名前が違うことが考えられます。`setspn -L` と、社内のパソコンでの `klist` で確かめます。

### まとめ

- 社内で使うには、ドメイン・DNS の名前・SPN・グループ・証明書・ブラウザの設定を、情報システムの担当に頼む。
- 401 が1回なら Kerberos、2回なら NTLM。`klist` でチケットを見る。
- Kerberos は時計のずれに弱い。あいだにプロキシを置かず、直接つなぐ。

## この巻のまとめ

この巻では、パスワードの画面を作らずに、Windows のアカウントのまま RustNote を使えるようにしました。次のチェックリストで、できるようになったことを確かめてください。

**しくみを知る**

- ☐ 統合 Windows 認証で、パスワードを確かめるのが Windows であることと、Negotiate・Kerberos・NTLM の関係を説明できる（UNIT 01）
- ☐ 401 と `WWW-Authenticate: Negotiate`・`Authorization: Negotiate` の往復を、ログから読める（UNIT 02）
- ☐ SSPI を windows-sys で呼び、`unsafe` を `sspi.rs` に閉じ込める考え方と、`Drop` での片付けを説明できる（UNIT 03）
- ☐ `rustnote.exe selftest` で、Windows の認証が動くかを確かめられる（UNIT 04）

**守って社内へ**

- ☐ 名前が分かった後に、小文字のかぎで利用者を探し（いなければ作り）、セッションを始める流れを説明できる（UNIT 05）
- ☐ `ALLOWED_GROUP` でグループの人だけにし、書き間違いが起動のときに分かることと、`.env` で `'` で囲む理由を説明できる（UNIT 06）
- ☐ HTTPS が要る理由を説明し、練習用の証明書で HTTPS で動かせる（UNIT 07）
- ☐ 社内で使うときに、情報システムの担当に頼むことを一覧で説明できる（UNIT 08）

次の第22巻では、仮想サーバーに RustNote を Windows のサービスとして置き、毎日の運用（ログ・見張り・バックアップ）を整えます。

## 用語ミニ辞典

この巻で出てきた主な用語です。コマンドやコードの意味は、各単元の「ここで初めて出てくるコード」の箱と、第23巻の一覧にまとめています。

| 用語 | 読み・意味 | 出てくる単元 |
|---|---|---|
| 統合 Windows 認証 | Windows にログインしている人を、そのままアプリの利用者として受け入れる仕組み | UNIT 01 |
| ドメイン・Active Directory | 会社の中のパソコンとアカウントを、まとめて管理する仕組み | UNIT 01・08 |
| ドメインコントローラー | ドメインのアカウントとパスワードを持ち、確かめるサーバー | UNIT 01・08 |
| Kerberos | ケルベロス。ドメインの中で使う、チケットで確かめる方式。1往復 | UNIT 01・08 |
| NTLM | エヌティーエルエム。古くからある、問題と答えで確かめる方式。2往復 | UNIT 01・02 |
| Negotiate | Kerberos が使えれば Kerberos、使えなければ NTLM、と決める方式 | UNIT 01・02 |
| SSPI | Windows の、認証を呼び出す窓口（関数の集まり） | UNIT 01・03 |
| HRESULT | Windows の関数が返す、成功・失敗と理由の番号。失敗は 0x8 で始まる | UNIT 03 |
| UTF-16 | 1文字を 2 バイト（または 4 バイト）で表す決まり。Windows の関数が使う | UNIT 03 |
| SPN | サーバーの名前（`HTTP/名前`）。Kerberos が、チケットを作る相手を探すのに使う | UNIT 04・08 |
| SID | Windows が、アカウントやグループに付ける番号 | UNIT 06 |
| 通行証（アクセストークン） | ログインした人が、どのグループに入っているかの一覧 | UNIT 06 |
| 自己署名の証明書 | 誰の印も押していない、自分で作った証明書。練習用 | UNIT 07 |
| 認証局 | 証明書を発行し、「本物だ」と保証する仕組み。会社の中にもある | UNIT 07 |
| .pfx（PKCS#12） | 証明書と秘密の鍵を、パスワードで包んだファイル | UNIT 07 |
| ローカル イントラネット | Windows が「社内のサイト」として扱うサイトの区分 | UNIT 08 |
| グループ ポリシー | 会社のパソコンの設定を、まとめて配る仕組み | UNIT 08 |
| リバース プロキシ・ロード バランサー | サーバーの前に立って、要求を取り次ぐ・振り分けるサーバー | UNIT 08 |
