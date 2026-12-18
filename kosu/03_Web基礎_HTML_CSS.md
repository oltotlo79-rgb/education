<div class="kosu-style" hidden><link rel="stylesheet" href="assets/kosu.css"></div>

<div class="cover" markdown="1">

<p class="vol">03 巻</p>

# 画面の骨組みと見た目（HTML と CSS）

<p class="lead">ブラウザに画面が出るまでの流れと、画面の骨組み（HTML）・見た目の決まり（CSS）の読み方を、このアプリの本物のファイルで見ていきます。文字・色・幅の小さな直しが、自分でできるようになります。</p>

<p class="meta">読む時間の目安: 70 分 ／ 対象のアプリ: 2026 年 12 月 15 日の版（0f85f3c）</p>

</div>

<div class="goals" markdown="1">

この巻で分かること

- ページの住所を開いてから画面が出るまでに、どのファイルが、どの順で届くかが分かる
- 画面の骨組みの「札」と「名札」が読める
- このアプリでは骨組みを `.tsx` の中に書いていること、ふつうの書き方との違いが分かる
- 見た目の決まりを読んで、どこが何色・どの大きさ・どの並び方かが分かる
- 画面ごとの `.module.css` と、全部の画面に効く `global.css` の使い分けが分かる
- 文字・色・幅を直したい時に、どのファイルを開けばよいかが分かり、手元で直して確かめられる

</div>

<div class="toc" markdown="1">

目次

- [1. ブラウザに画面が出るまで](#1-ブラウザに画面が出るまで)
    - [1.1 画面は 3 種類のファイルでできている](#11-画面は-3-種類のファイルでできている)
    - [1.2 本番で画面が出るまで](#12-本番で画面が出るまで)
    - [1.3 手元で試す時（npm start）](#13-手元で試す時npm-start)
    - [1.4 画面の入口は index.tsx](#14-画面の入口は-indextsx)
- [2. 画面の骨組み（HTML）の基本](#2-画面の骨組みhtmlの基本)
    - [2.1 札（タグ）で囲む](#21-札タグで囲む)
    - [2.2 札の中に札（入れ子）](#22-札の中に札入れ子)
    - [2.3 よく出る札](#23-よく出る札)
    - [2.4 書き添え（属性）と名札（class・id）](#24-書き添え属性と名札classid)
- [3. このアプリでは、骨組みを .tsx の中に書く](#3-このアプリでは骨組みを-tsx-の中に書く)
    - [3.1 プログラムの中に書いた骨組み](#31-プログラムの中に書いた骨組み)
    - [3.2 ふつうの書き方との違い](#32-ふつうの書き方との違い)
    - [3.3 { } の中に、値や場合分けを書く](#33---の中に値や場合分けを書く)
    - [3.4 大文字で始まる札は、画面の部品](#34-大文字で始まる札は画面の部品)
- [4. 見た目の決まり（CSS）の基本](#4-見た目の決まりcssの基本)
    - [4.1 決まりの形](#41-決まりの形)
    - [4.2 選び方の種類](#42-選び方の種類)
    - [4.3 よく出る項目](#43-よく出る項目)
    - [4.4 外側の空き・枠・内側の空き](#44-外側の空き枠内側の空き)
    - [4.5 縦に並べる・横に並べる（display: flex）](#45-縦に並べる横に並べるdisplay-flex)
    - [4.6 大きさの単位](#46-大きさの単位)
    - [4.7 色の書き方](#47-色の書き方)
    - [4.8 動き（アニメーション）](#48-動きアニメーション)
    - [4.9 決まりがぶつかった時](#49-決まりがぶつかった時)
- [5. このアプリの見た目のファイル](#5-このアプリの見た目のファイル)
    - [5.1 置き場所](#51-置き場所)
    - [5.2 global.css ― 全部の画面に効く](#52-globalcss--全部の画面に効く)
    - [5.3 〇〇.module.css ― その画面だけに効く](#53-〇〇modulecss--その画面だけに効く)
    - [5.4 Login.tsx と見た目のファイルのつながり](#54-logintsx-と見た目のファイルのつながり)
    - [5.5 名札を 2 つ付ける](#55-名札を-2-つ付ける)
    - [5.6 .tsx の中に直接書いた見た目（style）](#56-tsx-の中に直接書いた見た目style)
    - [5.7 部品に渡す色](#57-部品に渡す色)
- [6. MUI（借りてきた画面の部品）](#6-mui借りてきた画面の部品)
    - [6.1 MUI は時刻を選ぶ部品だけ](#61-mui-は時刻を選ぶ部品だけ)
    - [6.2 使い方の例](#62-使い方の例)
    - [6.3 MUI の見た目を直す時の注意](#63-mui-の見た目を直す時の注意)
- [7. やってみよう: 手元で見た目を変える](#7-やってみよう-手元で見た目を変える)
    - [7.1 準備](#71-準備)
    - [7.2 ボタンの色を変える](#72-ボタンの色を変える)
    - [7.3 文字の大きさを変える](#73-文字の大きさを変える)
    - [7.4 ブラウザの検証の画面で調べる](#74-ブラウザの検証の画面で調べる)
- [8. よくある直しと、開くファイル](#8-よくある直しと開くファイル)
    - [8.1 早見表](#81-早見表)
    - [8.2 直す時の順番](#82-直す時の順番)

</div>

## 1. ブラウザに画面が出るまで

### 1.1 画面は 3 種類のファイルでできている

ブラウザ（Edge や Chrome など、ホームページを見るための道具）に出る画面は、役目の違う 3 種類のファイルでできています。

| 種類 | 役目 | 書き方の名前 | このアプリでの置き場所 |
|---|---|---|---|
| 骨組み | 見出し・文・入力欄・ボタン・表などを、どの順に並べるか | HTML | `frontend/index.html` と、各画面の `.tsx` の中 |
| 見た目 | 色・大きさ・空き・並べ方 | CSS | `frontend/src/styles/` の `.css` |
| 動き | ボタンを押した時に何をするか・データをもらって表に入れる | JavaScript（TypeScript） | 各画面の `.tsx` |

この巻では、骨組みと見た目を扱います。動きの書き方は、04 巻『画面を動かす言葉（JavaScript と TypeScript）』で扱います。

この巻に出てくる名前は、次のとおりです。

- **HTML**（エイチ・ティー・エム・エル）: 画面の骨組み（周りの人は「マークアップ」とも呼びます）を書くための書き方の名前です。
- **CSS**（シー・エス・エス）: 見た目の決まり（周りの人は「スタイル」「スタイルシート」と呼びます）を書くための書き方の名前です。
- **JavaScript**（ジャバスクリプト）: ブラウザの中で動くプログラムの言葉の名前です。**TypeScript**（タイプスクリプト）は、JavaScript に値の種類の札を付けられるようにした言葉の名前です（04 巻）。
- **React**（リアクト）: 画面を部品に分けて組み立てるための、画面側（周りの人は「フロントエンド」と呼びます）の道具一式の名前です（05 巻）。

<div class="box example" markdown="1">

画面を家にたとえると、骨組みは柱と壁と部屋の並び、見た目は壁紙やペンキの色、動きは電気やドアの仕掛けです。壁紙を張り替えても（見た目を変えても）、部屋の並び（骨組み）は変わりません。

</div>

### 1.2 本番で画面が出るまで

現場の人が本番の住所を開いてから、画面が出るまでの流れを図にしました。

<figure class="fig"><img src="assets/fig/03-1.svg" alt="ブラウザがページの住所を開き、裏側から index.html と、動きと見た目のファイルを受け取って、画面を描くまでの流れ"><figcaption><b>図 3-1</b>本番で、ページの住所を開いてから画面が出るまで</figcaption></figure>

<div class="steps" markdown="1">

1. 使う人が、ブラウザでページの住所（周りの人は「URL」と呼びます）を開きます。たとえば、本番の住所の後ろに `/kosu-list` を付けた住所です。
2. 裏側（周りの人は「バックエンド」と呼びます）の Django（ジャンゴ。裏側を作るための、Python の道具一式の名前）は、窓口（`/api/…`）や管理サイト（`/admin/`）など決まった住所の時以外は、**どの住所でも同じ `frontend/build/index.html` を返します**。
3. ブラウザは `index.html` を読み、その中に書いてある 2 つのファイル（動きのファイルと見た目のファイル）を、裏側にもらいに行きます。
4. 裏側が、その 2 つのファイルを返します。
5. 動きのファイルが、`index.html` の中の空の場所（`<div id="root">`）に、住所に合う画面を描きます。

</div>

「どの住所でも同じ `index.html` を返す」所は、裏側の行き先の表（周りの人は「ルーティング」と呼びます）に書いてあります。

<div class="code-title">hozen_another/urls.py（36〜41 行目）</div>

```python
  # 上記のどれにも一致しないURLは、すべて React の画面（frontend/build/index.html）を返す
  #   正規表現 ^(?!admin).*$ : 「admin で始まらない」任意の文字列に一致する
  #   （(?!admin) は「直後が admin ではない」という条件だけを確認する書き方）
  #   例: /kosu-list や /member-update/123 → index.html を返し、React Router が画面を表示する
  #   ※/api/ の下に存在しないURLもここに一致するため、404 ではなく index.html が返る
  re_path(r'^(?!admin).*$', react_view),  # adminを除外してReactのビューに対応
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `re_path(r'^(?!admin).*$', react_view)` | `admin` で始まらない住所は、全部 `react_view` という手順に回します。この行より上に書いた `/api/` などは、先にそちらに回ります |
| `react_view` | `index.html` を返すだけの手順です（`kosu/views/main_views.py` の 110〜111 行目） |

</div>

裏側が返す `frontend/build/index.html` の中身は、次のとおりです（1 行目の `<!doctype html>` は省きました）。

<div class="code-title">frontend/build/index.html（2〜14 行目）</div>

```html
<html lang="ja">  
    <head>  
        <meta charset="UTF-8" />  
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />  
        <title>保全工数管理</title>  
      <script type="module" crossorigin src="/static/index-NijM2j3d.js"></script>
      <link rel="stylesheet" crossorigin href="/static/index-suh8ZWa4.css">
    </head>  
    <body>  
        <noscript>このアプリケーションを利用するにはJavaScriptを有効にしてください。</noscript>  
        <div id="root"></div>    
    </body>  
</html>  
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `<html lang="ja">` | ここから最後の `</html>` までが、このページ全部です。`lang="ja"` は「日本語のページ」という印です |
| `<head>` 〜 `</head>` | ページの「頭」。画面には出ない、ページについての情報を書く所です |
| `<title>保全工数管理</title>` | ブラウザのタブに出る題です。ただし、画面が描かれた後に、動きのファイルが「ログイン - 業務工数システム」のような題に書きかえます（`frontend/src/index.tsx` の 113〜167 行目） |
| `<script … src="/static/index-NijM2j3d.js">` | 動きのファイルを読む行です。画面側のプログラムが全部、この 1 つのファイルに入っています |
| `<link rel="stylesheet" … href="/static/index-suh8ZWa4.css">` | 見た目のファイルを読む行です。全部の画面の見た目の決まりが、この 1 つのファイルに入っています |
| `<body>` 〜 `</body>` | ページの「体」。画面に出る物を書く所です |
| `<noscript>…</noscript>` | ブラウザで JavaScript が止められている時にだけ出る文です |
| `<div id="root">` | **中身が空の場所** です（開き札のすぐ後ろで閉じています）。ここに、動きのファイルが画面を描きます |

</div>

<div class="box point" markdown="1">

`index.html` には、画面の中身がほとんど書いてありません。ログインの画面も、工数の一覧も、全部 **動きのファイルが `<div id="root">` の中に描いて** います。ですから、画面の文字や並びを直したい時に開くのは `index.html` ではなく、`frontend/src/` の中の、その画面の `.tsx` です。

</div>

`index-NijM2j3d.js` の `NijM2j3d` のような英数字は、組み立て（周りの人は「ビルド」と呼びます）の時に、中身から自動で付けられる印です。中身が変わると印も変わるので、ブラウザが古いファイルを使い続けることがありません。組み立ては `npm run build` という命令でします。本番に出す時は、GitHub Actions（GitHub の上で、自動の確かめと本番出しをする仕組みの名前）が組み立て直してから出します（09 巻）。

### 1.3 手元で試す時（npm start）

自分のパソコン（手元。周りの人は「ローカル」と呼びます）で画面を直しながら見る時は、`frontend` フォルダで `npm start` と打ちます（`npm.cmd run dev` と打っても同じです。01 巻）。すると **Vite**（ヴィート。画面側を手元で動かし、本番用に組み立てる道具の名前）が立ち上がり、`http://localhost:5173` で画面が見られるようになります。

<figure class="fig"><img src="assets/fig/03-2.svg" alt="ブラウザが手元の Vite から画面のファイルを受け取り、/api/ の頼みだけが Django に中継される様子"><figcaption><b>図 3-2</b>手元で試す時は、Vite が画面のファイルを配り、窓口への頼みだけを Django に回す</figcaption></figure>

この時に Vite が最初に配るのは、`frontend/build/index.html` ではなく、`frontend/index.html` です。

<div class="code-title">frontend/index.html（2〜13 行目）</div>

```html
<html lang="ja">  
    <head>  
        <meta charset="UTF-8" />  
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />  
        <title>保全工数管理</title>  
    </head>  
    <body>  
        <noscript>このアプリケーションを利用するにはJavaScriptを有効にしてください。</noscript>  
        <div id="root"></div>  
        <script type="module" src="/src/index.tsx"></script>  
    </body>  
</html>  
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `<script type="module" src="/src/index.tsx">` | 画面側のプログラムの入口 `frontend/src/index.tsx` を、そのまま読みます。ブラウザは `.tsx` をそのままでは読めないので、Vite がその場で JavaScript に直して渡します |

</div>

Vite は、窓口（周りの人は「API」と呼びます）への頼み（周りの人は「リクエスト」と呼びます）だけを、手元の Django に回します（中継。周りの人は「プロキシ」と呼びます）。これは `frontend/vite.config.mts` に書いてあります。

<div class="code-title">frontend/vite.config.mts（37〜41 行目）</div>

```typescript
  server: {
    proxy: {
      '/api': 'http://localhost:8000',
    },
  },
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `'/api': 'http://localhost:8000'` | 住所が `/api` で始まる頼みは、手元の Django（窓口番号 8000）に回します。窓口番号（周りの人は「ポート」と呼びます）は、1 台のパソコンの中で、どの係に届けるかを分ける番号です |

</div>

| | 本番 | 手元（`npm start`） |
|---|---|---|
| 開く住所 | 本番の住所 | `http://localhost:5173` |
| 最初に届く骨組み | `frontend/build/index.html` | `frontend/index.html` |
| 動きと見た目のファイル | 組み立てた `build/static/` の 2 つ | `src/` の中のファイルを、Vite がその場で直して配る |
| 窓口への頼み | 同じ住所の Django | Vite が `http://localhost:8000` の Django に中継 |
| ファイルを直した時 | 組み立てて、本番に出すまで変わらない | **保存すると、すぐにブラウザの画面が描き直される** |

<div class="box warn" markdown="1">

- 手元の画面は `http://localhost:5173` で開きます。`frontend/README.md` には「`localhost:3000`」と書いてありますが、前の道具のころの古い説明です（001 巻『フォルダとファイルの役割』）。
- 手元の `.env` に 1 行（`CSRF_TRUSTED_ORIGINS`）を足しておかないと、5173 で開いた画面では、ログインの後の書き込み（登録・ログアウトなど）が、全部「403」という断りの返事になります。**見た目を直して確かめるだけなら困りません。** 足す 1 行は 01 巻『自分のパソコンで動かす』の `.env` の見本にあり、くわしくは [15 巻『直すべき所と直し方』の D-15](./15_直すべき所と直し方.md#64-d-15-手元の画面localhost5173から書き込むと403-になる) にあります。

</div>

### 1.4 画面の入口は index.tsx

`<div id="root">` に画面を描き始めるのは、`frontend/src/index.tsx` の最後の部分です。

<div class="code-title">frontend/src/index.tsx（296〜309 行目）</div>

```tsx
// HTML の <div id="root"></div> を、React が画面を描画する場所として登録する
//   as HTMLElement: getElementById は「見つからない場合 null」の型を返すため、必ず存在するものとして扱う指定
const root = ReactDOM.createRoot(document.getElementById('root') as HTMLElement);

// アプリ全体を描画する
//   React.StrictMode: 開発時だけ、問題になりやすい書き方を検出するための追加チェックを行う（本番の動作には影響しない）
//   Router（BrowserRouter）: App の中で useLocation や Routes を使えるよう、外側から包む
root.render(
  <React.StrictMode>
    <Router>
      <App />
    </Router>
  </React.StrictMode>
);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `document.getElementById('root')` | 骨組みの中から、`id="root"` の札を探します |
| `root.render( … )` | そこに、`( )` の中の物を描きます |
| `<App />` | アプリ全体です。`App` の中で、住所に合う画面が 1 つ選ばれます |

</div>

どの住所でどの画面を出すかは、同じ `index.tsx` の 176〜288 行目に、`<Route path="/kosu-list" element={<KosuList />} />` のような行で並んでいます。この行は 49 行あり、このアプリの画面は 49 個です。このしくみは 05 巻『画面側のしくみ（React）』で詳しく見ます。

## 2. 画面の骨組み（HTML）の基本

### 2.1 札（タグ）で囲む

画面の骨組みは、**札**（周りの人は「タグ」と呼びます）で文字や部品を囲んで書きます。ログイン画面の見出しは、次の 1 行です。

<div class="code-title">frontend/src/MainPage/Login.tsx（110 行目）</div>

```tsx
        <h2>ログイン</h2>
```

| 部分 | 呼び方 | 意味 |
|---|---|---|
| `<h2>` | 開き札 | 「ここから中見出し」 |
| `ログイン` | 中身 | 画面に出る文字 |
| `</h2>` | 閉じ札 | 「中見出しはここまで」。開き札の名前の前に `/` が付きます |

札の名前（ここでは `h2`）が、「その中身が何か」を表します。`h2` は「2 番目の大きさの見出し」という意味です。どんな大きさ・色で出るかは、札ではなく、見た目の決まり（4. で見ます）が決めます。

### 2.2 札の中に札（入れ子）

札の中には、さらに札を入れられます。これを入れ子と言います。ログイン画面の骨組みを、入れ子の形で描くと、次のようになります。

<figure class="fig"><img src="assets/fig/03-3.svg" alt="ログイン画面の札の入れ子。外枠の div の中に、ロゴの img と form があり、form の中に見出しと入力欄の枠がある"><figcaption><b>図 3-3</b>ログイン画面の入れ子（Login.tsx の 94〜137 行目）</figcaption></figure>

入れ子では、**後から開いた札から先に閉じます**。`<form>` の中で `<div>` を開いたら、`</form>` より前に `</div>` で閉じます。閉じる順がずれると、骨組みが崩れます。このアプリでは、閉じ忘れや順のずれがあると、組み立ての時や `npm start` の画面で、エラーとして知らせてくれます。

<div class="box tip" markdown="1">

VS Code（マイクロソフトの、プログラムを書くための道具の名前）では、行の左の数字の横にマウスを乗せると、小さな「v」の印が出ます。これを押すと、その札の中身を畳んで隠せます。長い画面のファイルで、入れ子の形をつかむ時に便利です。

</div>

### 2.3 よく出る札

このアプリの画面のファイル（`.tsx`。自動の確かめのファイルは除く）で使われている札を数えると、次のようになります。

| 札 | 何を表すか | 数 | このアプリでの使われ方 |
|---|---|---|---|
| `div` | ひとかたまり（意味を持たない箱） | 336 | 画面の外枠・入力欄の並び・表の外枠など、何にでも使う |
| `label` | 入力欄の前に付ける文字 | 122 | 「従業員番号」「勤務・直：」など |
| `Link` | ほかの画面へ移るリンク | 112 | 「工数MENU」へ戻る、一覧の「編集」「削除」など（3.4 で見ます） |
| `th`・`td`・`tr` | 表の見出しのます・ふつうのます・横の 1 列 | 101・92・61 | 一覧の表 |
| `input` | 文字や数を打つ欄・チェックの四角など | 87 | 従業員番号・日付・チェックの四角など |
| `button` | ボタン | 74 | 「ログイン」「指定月」「更新」など |
| `h1`・`h2` | 大見出し・中見出し | 48・14 | 画面の題（「工数履歴」など） |
| `nav` | ほかの画面へのリンクの並び | 48 | 画面の上の「〇〇MENU」へ戻るリンク |
| `p` | 1 つの段落の文 | 41 | 「こんにちは 〇〇さん」など |
| `option`・`select` | 選ぶ欄の 1 つの選び先・選ぶ欄 | 39・24 | 「勤務」「直」「作業詳細」を選ぶ欄 |
| `span` | 文の中の一部分 | 34 | 文の一部だけに見た目を当てる時 |
| `table`・`thead`・`tbody` | 表・表の見出しの部分・表の中身の部分 | 20・14・20 | 一覧の表 |
| `form` | 入力欄とボタンをまとめて送る枠 | 20 | 入力の画面の白いカードのような枠 |
| `img` | 絵 | 9 | ロゴ・メニューの絵 |
| `textarea` | 何行も打てる欄 | 7 | 問い合わせの中身など |
| `a` | リンク（ふつうの書き方） | 0 | このアプリでは使わず、代わりに `Link` を使う |

`input` は、書き添えの `type`（2.4 で見ます）で形が変わります。このアプリでは `text`（文字）・`number`（数）・`date`（日付）・`checkbox`（チェックの四角）・`file`（ファイルを選ぶ）・`button`（ボタン）・`password`（打った字が隠れる欄。ヘルプ画面だけ）が使われています。

<div class="box memo" markdown="1">

`h1` から `h6` まで 6 段の見出しがありますが、このアプリで使っているのは `h1`・`h2` と、`h3` が 1 か所だけです。`ul`・`li`（箇条書き）は使われていません。

</div>

### 2.4 書き添え（属性）と名札（class・id）

開き札の中には、`名前="値"` の形で、付け足しの情報を書けます。これを **書き添え**（周りの人は「属性」と呼びます）と言います。ログイン画面の、従業員番号の欄を見てみます。

<div class="code-title">frontend/src/MainPage/Login.tsx（113〜125 行目）</div>

```tsx
          <label htmlFor="numberInput">従業員番号</label>
          <input
            type="number"
            id="numberInput"
            value={employee_no}
            onChange={(e) => {
              // 入力値をそのまま state に保存する（空欄のときは空文字）
              const value = e.target.value;
              setNumber(value === "" ? "" : value);
            }}
            required
            className={styles["input-focus"]}
          />
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `<label htmlFor="numberInput">` | 「この文字は、`id` が `numberInput` の欄の説明です」。文字を押すと、その欄が選ばれます |
| `type="number"` | 数だけを打てる欄にします |
| `id="numberInput"` | この欄の **名前**。1 つの画面の中で、ほかと同じ名前にしてはいけません |
| `required` | 何も打たないと送れない、という印です。値を書かない書き添えもあります |
| `className={styles["input-focus"]}` | 見た目の決まりを当てるための **名札** です（3. で見ます） |
| `<input … />` | `input` は中身を持たない札なので、開き札の終わりに `/` を付けて、1 つで閉じます |

</div>

書き添えの中で、この巻でいちばん大事なのが **名札**（周りの人は「class」「クラス名」と呼びます）です。名札は、見た目の決まりを「どの札に当てるか」を決めるための名前です。

- 1 つの札に、名札を空白で区切って、いくつも付けられます。
- 同じ名札を、いくつもの札に付けられます。たとえば `blue_button` という名札は、ログイン画面の「ログイン」と、メインメニューの「ログアウト」の両方に付いていて、どちらも同じ青いボタンになります。

`id` も名前ですが、1 つの画面に 1 つだけの名前です。このアプリでは、`id` は主に `label` と入力欄の組を作るのに使い、見た目を当てるのには名札を使っています。

<div class="box term" markdown="1">

**書き添え（属性）**: 開き札の中に `名前="値"` の形で書く、付け足しの情報です。`type="number"`・`id="numberInput"` など。

**名札（class）**: 見た目の決まりを当てるために、札に付ける名前です。ふつうの書き方では `class="…"`、このアプリの `.tsx` の中では `className="…"` と書きます。

</div>

## 3. このアプリでは、骨組みを .tsx の中に書く

### 3.1 プログラムの中に書いた骨組み

このアプリの画面の骨組みは、`.html` のファイルではなく、各画面の `.tsx` のファイルの中に書いてあります。動きのプログラム（TypeScript）の中に、骨組みをそのまま書ける書き方です（周りの人は「JSX」と呼びます）。この資料では「プログラムの中に書いた骨組み」と呼びます。

ログイン画面（`frontend/src/MainPage/Login.tsx`）の、骨組みの部分を見てみます。`return (` の後ろから `);` までが、この画面の骨組みです。

<div class="code-title">frontend/src/MainPage/Login.tsx（93〜97 行目）</div>

```tsx
  return (
    <div className={styles["login-wrapper"]}>
      {/* システムのロゴ画像 */}
      <img src={logo} alt="業務工数システムロゴ" className={styles["login-logo"]} />
      {/* ログインフォーム: 「ログイン」ボタンで handleSubmit を実行する */}
```

<div class="code-title">frontend/src/MainPage/Login.tsx（109〜138 行目）</div>

```tsx
        {/* フォームの見出し */}
        <h2>ログイン</h2>
        <div className={styles["search-bar"]}>
          {/* 従業員番号の入力欄（数値のみ入力可・未入力では送信不可） */}
          <label htmlFor="numberInput">従業員番号</label>
          <input
            type="number"
            id="numberInput"
            value={employee_no}
            onChange={(e) => {
              // 入力値をそのまま state に保存する（空欄のときは空文字）
              const value = e.target.value;
              setNumber(value === "" ? "" : value);
            }}
            required
            className={styles["input-focus"]}
          />
          {/* エラーメッセージがあるときだけ表示 */}
          {errorMessage && (
            <div role="alert">{errorMessage}</div>
          )}

          {/* ログインボタン */}
          <button type="submit" className="blue_button">ログイン</button>
        </div>
      </form>
      {/* ヘルプ画面へのリンク: 画面右下に固定表示される「?」ボタン（CSSで描画。表示から30秒後にフェードイン） */}
      <Link to="/help" className={styles["help-button"]}></Link>
    </div>
  );
```

98〜108 行目（`<form` の書き添えの続き）は、Enter キーで送ってしまわないようにする動きの部分なので、ここでは省きました。

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `{/* システムのロゴ画像 */}` | 説明書き（周りの人は「コメント」と呼びます）。画面には出ません |
| `src={logo}` | 絵のファイルの場所を、`{ }` の中の入れ物 `logo` から入れます。`logo` は、この画面の頭で借りてきた `../img/TitleRogo.png` です |
| `className={styles["login-logo"]}` | 名札。この画面だけの見た目のファイル `Login.module.css` の `.login-logo` を当てます（5.3 で見ます） |
| `{errorMessage && ( … )}` | 「エラーの文があるときだけ、`( )` の中を出す」という場合分けです（04 巻） |
| `className="blue_button"` | 名札を、文字でそのまま書いています。全部の画面に効く `global.css` の `.blue_button` が当たります |
| `<Link to="/help" …></Link>` | ヘルプの画面へ移るリンク。中身は空で、「?」の字は見た目の決まりで描いています（4.8 で見ます） |

</div>

### 3.2 ふつうの書き方との違い

プログラムの中に書いた骨組みは、ふつうの HTML とほとんど同じですが、いくつか違いがあります。ここが読めれば、このアプリの画面のファイルの骨組みは、ほぼ読めます。

| ふつうの HTML | このアプリの `.tsx` の中 | このアプリの例 |
|---|---|---|
| `class="…"` | `className="…"` | `className="blue_button"`（Login.tsx 132 行目） |
| `for="…"`（`label` の） | `htmlFor="…"` | `htmlFor="numberInput"`（Login.tsx 113 行目） |
| 値は `"…"` で書くだけ | `{ }` の中に、入れ物や計算を書ける | `value={employee_no}`（Login.tsx 117 行目） |
| `<img …>`・`<input …>` は閉じなくてよい | 中身の無い札も、必ず `/>` で閉じる | `<img … />`（Login.tsx 96 行目） |
| 説明書きは `<!-- … -->` | `{/* … */}` | Login.tsx 95 行目 |
| `onclick="…"`（押された時） | `onClick={…}`（大文字が混ざる） | `onClick={handleLogout}`（MainMenu.tsx 305 行目） |
| `style="color: red"` | `style={{ color: 'red' }}`（`{ }` が 2 重） | 5.6 で見ます |
| 札は小文字の名前だけ | **大文字で始まる札は、画面の部品** | `<Link>`・`<Pagination>`（3.4 で見ます） |
| — | `<>` 〜 `</>`（名前の無い札） | 下で見ます |

`<>` 〜 `</>` は、「いくつかの札を 1 つにまとめるだけで、画面には何も足さない札」です。プログラムの中に書いた骨組みは、外側を 1 つの札で包む決まりがあるので、包むためだけに使います。工数の一覧の画面（`KosuList.tsx`）の 217 行目と 337 行目がそうです。

<div class="box warn" markdown="1">

`className` を `class` と、`htmlFor` を `for` と書いてしまうと、組み立て（`npm run build`）の最初にする札の確かめ（04 巻）で、エラーになって止まります。`npm start` の画面では、この確かめをしないので、気付かないことがあります。ほかの画面のファイルをまねて、`className`・`htmlFor` で書きます。

</div>

次の知らせは、このアプリそのものではなく、試し用の小さなフォルダ（TypeScript 7.0.2・React 19 の型）に、`class` と `for` を書いた見本のファイルを作り、札の確かめにかけて取った物です（`'...'` の所は長いので省きました）。

```text
Property 'class' does not exist on type '...'. Did you mean 'className'?
Property 'for' does not exist on type '...'. Did you mean 'htmlFor'?
```

### 3.3 { } の中に、値や場合分けを書く

`{ }` の中には、プログラムの値を書けます。工数の一覧の表で、1 行分を作る所を見てみます。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（286〜302 行目）</div>

```tsx
              <tbody>
                {data.map((item) => (
                  <tr key={item.id}>
                    {/* 就業日と曜日（例: 2026-11-09 (月)） */}
                    <td>{item.work_day2} ({getDayOfWeek(item.work_day2)})</td>
                    {/* 直の名称 */}
                    <td>{formatTyoku(item.tyoku2)}</td>
                    {/* 整合性: 工数入力OK/NG判定に応じて文字と色を切り替える */}
                    <td
                      className={
                        item.judgement
                          ? styles["status-ok"]
                          : styles["status-ng"]
                      }
                    >
                      {item.judgement ? "OK" : "NG"}
                    </td>
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `{data.map((item) => ( … ))}` | 工数のデータの並びから、1 件ずつ取り出して、`<tr>`（表の横の 1 列）を作ります。データが 10 件なら、10 列できます（04 巻） |
| `{item.work_day2}` | その 1 件の「就業日」の値を、ここに入れます |
| `className={ item.judgement ? styles["status-ok"] : styles["status-ng"] }` | 「整合性」が OK なら `status-ok`、そうでなければ `status-ng` の名札を付けます。名札を変えることで、文字の色を青と赤に分けています |
| `{item.judgement ? "OK" : "NG"}` | 画面に出す文字も、同じように「OK」と「NG」に分けます |

</div>

このように、骨組みの中に `{ }` で値や場合分けを書けるので、データに合わせて表の列の数や、文字の色が変わる画面を作れます。`{ }` の中の書き方は、04 巻で詳しく見ます。

### 3.4 大文字で始まる札は、画面の部品

`<Link>`・`<Pagination>`・`<Loading>`・`<MobileTimePicker>` のように、**大文字で始まる札は、ふつうの HTML の札ではなく、画面の部品**（周りの人は「コンポーネント」と呼びます）です。部品は、ほかのファイルで作られていて、その中に、さらにふつうの札が入っています。

| 大文字の札 | どこで作られているか | ブラウザの中では |
|---|---|---|
| `<Link to="/help">` | 借りてきた部品 react-router-dom | ふつうの `<a href="/help">` のリンクになる |
| `<Pagination …>` | このアプリの `frontend/src/Components/Pagination.tsx` | 「最初」「前」「次」「最後」の 4 つの `<button>` と、ページの数の `<span>` |
| `<Loading …>` | このアプリの `frontend/src/Components/Loading.tsx` | 読み込み中の表示 |
| `<MobileTimePicker …>` | 借りてきた部品 MUI（6. で見ます） | 時刻を選ぶ欄と、押すと開く小さな窓 |

部品には、`buttonColor="#0ff"` のように、書き添えの形で値を渡せます（部品に渡す値。周りの人は「props」と呼びます）。部品の作り方は 05 巻で見ます。この巻では、「大文字で始まる札は、別のファイルにある部品」とだけ覚えておけば十分です。

## 4. 見た目の決まり（CSS）の基本

### 4.1 決まりの形

見た目の決まりは、**「どの札に」「どの項目を」「どの値にするか」** を書いた物です。ログイン画面の、従業員番号の欄の見た目を見てみます。

<div class="code-title">frontend/src/styles/MainPage/Login.module.css（70〜77 行目）</div>

```css
/* 従業員番号の入力欄 */
.search-bar input {
  padding: 8px 10px; /* 内側の余白（上下8px・左右10px） */
  border: 1px solid #999; /* 灰色の細い枠線 */
  border-radius: 4px; /* 角を少し丸める */
  font-size: 1rem; /* 文字サイズ: ルート要素の文字サイズと同じ */
  width: calc(100% - 60px); /* 横幅: 親要素の幅から60pxを引いた幅（左右に30pxずつ余白を残す） */
}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `.search-bar input` | **選び方**（周りの人は「セレクタ」と呼びます）。「名札 `search-bar` の札の中にある、`input` の札」に、この決まりを当てます |
| `{` 〜 `}` | この中に、当てる見た目を並べます |
| `padding: 8px 10px;` | 「`padding`（内側の空き）」という項目を、「上下 8px・左右 10px」という値にします。1 つの項目は `項目: 値;` の形で、最後に `;` を付けます |
| `border: 1px solid #999;` | 枠を、太さ 1px・実線・灰色にします |
| `/* … */` | 説明書き。見た目には関係しません |

</div>

### 4.2 選び方の種類

このアプリで使われている、主な選び方です。

| 選び方 | 当たる札 | このアプリの例 |
|---|---|---|
| `.名札` | その名札が付いた札 | `.login-logo`（Login.module.css 61 行目） |
| `札の名前` | その名前の札、全部 | `form`・`h1`・`table`（global.css） |
| `.名札 札の名前` | 名札の付いた札の **中にある** 札 | `.search-bar input`（上の例） |
| `選び方:hover` | マウスを乗せている時だけ | `.blue_button:hover`（global.css 220 行目） |
| `選び方:focus` | 打つために選んでいる時だけ | `.search-bar input:focus`（Login.module.css 80 行目） |
| `選び方::after` | 札の中身の後ろに、見た目だけの物を付け足す | `.help-button::after`（Login.module.css 126 行目。「?」の字） |
| `札の名前[書き添え="値"]` | その書き添えを持つ札だけ | `div[role="alert"]`（global.css 370 行目。エラーの枠） |
| `*` | 全部の札 | global.css 30 行目 |
| `A, B` | A と B の両方に同じ決まり | `html, body`（global.css 37 行目） |

### 4.3 よく出る項目

このアプリの見た目のファイル 60 個で、よく使われている項目です（数の多い順に、主な物）。

| 項目 | 意味 | 値の例 |
|---|---|---|
| `width`・`max-width`・`min-width` | 幅・いちばん広い時の幅・いちばん狭い時の幅 | `100%`・`400px` |
| `height` | 高さ | `100vh`・`20px` |
| `color` | 文字の色 | `#0ff`・`red` |
| `background-color` | 背景の色 | `#007bff` |
| `font-size` | 文字の大きさ | `1rem`・`20px` |
| `font-weight` | 文字の太さ | `bold`（太字） |
| `text-align` | 行の中で、文字を左・真ん中・右のどこに寄せるか | `center` |
| `margin` | 外側の空き（となりの物との間） | `20px 0` |
| `padding` | 内側の空き（枠と中身の間） | `10px` |
| `border` | 枠の太さ・種類・色 | `1px solid #ddd` |
| `border-radius` | 角の丸み | `4px` |
| `display` | 並べ方の種類 | `flex`（4.5 で見ます） |
| `gap` | 並べた物どうしの間 | `15px` |
| `text-shadow`・`box-shadow` | 文字の影・箱の影 | 4.7 で見ます |
| `opacity` | 透けぐあい（0 で見えない・1 でふつう） | `0`・`1` |
| `transform` | ずらす・回す・大きくする | `rotate(45deg)` |
| `cursor` | マウスを乗せた時の矢印の形 | `pointer`（指の形） |
| `animation`・`transition` | 動き・なめらかな変化 | 4.8 で見ます |

いちばん多いのは `width`（240 回）・`color` と `text-shadow`（235 回ずつ）・`display`（191 回）・`background-color`（187 回）・`margin`（181 回）・`font-size`（154 回）です。

### 4.4 外側の空き・枠・内側の空き

札 1 つ 1 つは、見えない四角の箱だと考えます。箱は、外から順に「外側の空き」「枠」「内側の空き」「中身」の 4 つの層でできています。

<figure class="fig"><img src="assets/fig/03-4.svg" alt="外側の空き・枠・内側の空き・中身の 4 つの層"><figcaption><b>図 3-4</b>札 1 つ分の箱の、4 つの層</figcaption></figure>

`margin` と `padding` は、値の数で、どの向きの空きかが変わります。

| 書き方 | 意味 | このアプリの例 |
|---|---|---|
| `margin: 10px;` | 上下左右、全部 10px | global.css 208 行目の `padding: 10px;` |
| `margin: 20px 0;` | 上下 20px・左右 0 | Login.module.css 56 行目 |
| `margin: 0 auto;` | 上下 0・左右は「余った分を半分ずつ」＝真ん中に置く | Login.module.css 42 行目 |
| `margin: 0 auto 16px auto;` | 上・右・下・左の順（時計回り） | global.css 376 行目 |
| `margin-bottom: 40px;` | 下だけ 40px | Login.module.css 66 行目 |

全部の画面に効く `global.css` の頭では、次のように決めています。

<div class="code-title">frontend/src/styles/global.css（29〜34 行目）</div>

```css
/* 全要素共通: ブラウザ標準の余白を消し、幅・高さの計算方法を統一する */
* {
  margin: 0; /* 外側の余白をなくす */
  padding: 0; /* 内側の余白をなくす */
  box-sizing: border-box; /* width/height に枠線と内側余白を含めて計算する（レイアウトが崩れにくい） */
}
```

`box-sizing: border-box;` は、「`width` で決めた幅に、枠と内側の空きも含める」という決まりです。このおかげで、このアプリでは、`width: 400px` と書いた箱は、枠まで入れて 400px になります。

### 4.5 縦に並べる・横に並べる（display: flex）

このアプリの見た目のファイルで、いちばんよく出る並べ方が `display: flex;` です。名札を付けた箱の **中の物** を、縦か横に、すき間をそろえて並べます。

ログイン画面の入力欄の枠は、中の物を縦に並べています。

<div class="code-title">frontend/src/styles/MainPage/Login.module.css（49〜58 行目）</div>

```css
/* 入力欄の枠（「従業員番号」ラベル・入力欄・エラー表示・「ログイン」ボタン）: 縦一列に中央寄せで並べる */
.search-bar {
  display: flex; /* 子要素をフレックスレイアウトで配置する */
  flex-direction: column; /* 子要素を縦方向に並べる */
  justify-content: center; /* 縦方向（並びの方向）の中央に寄せる */
  align-items: center; /* 横方向の中央に揃える */
  gap: 15px; /* 子要素同士の間隔 */
  margin: 20px 0; /* 上下に20pxの余白 */
  flex-wrap: wrap; /* 収まりきらないときは折り返す */
}
```

工数の一覧の画面の検索欄は、同じ名前の名札 `search-bar` ですが、こちらは横に並べています。

<div class="code-title">frontend/src/styles/KosuPage/KosuList.module.css（72〜81 行目）</div>

```css
/* 検索欄（日付入力＋検索ボタン群）: 横一列に中央寄せで並べる */
.search-bar {
  display: flex; /* 子要素をフレックスレイアウトで配置する */
  flex-direction: row; /* 子要素を横方向に並べる */
  justify-content: center; /* 横方向の中央に寄せる */
  align-items: center; /* 縦方向の中央に揃える */
  gap: 15px; /* 子要素同士の間隔 */
  margin: 20px 0; /* 上下に20pxの余白 */
  flex-wrap: wrap; /* 横幅が足りないときは折り返す */
}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `display: flex;` | 中の物を、すき間をそろえて並べるやり方にします |
| `flex-direction: column;` / `row;` | 縦に並べる / 横に並べる |
| `justify-content: center;` | 並べる向き（縦なら縦・横なら横）で、真ん中に寄せます |
| `align-items: center;` | 並べる向きと交わる向きで、真ん中にそろえます |
| `gap: 15px;` | 中の物どうしの間を 15px あけます |
| `flex-wrap: wrap;` | 1 列に入りきらない時は、折り返します |

</div>

同じ `search-bar` という名札なのに、ログイン画面では縦、工数の一覧では横になるのは、**それぞれの画面の `.module.css` に別々に書いてあるから** です（5.3 で見ます）。

工数の一覧の検索欄は、画面の幅が狭い時（スマートフォンなど）には、縦に並べ直します。

<div class="code-title">frontend/src/styles/KosuPage/KosuList.module.css（156〜162 行目）</div>

```css
/* 画面幅が768px以下のとき: 検索欄を縦並びにし、リンク文字を小さくする */
@media (max-width: 768px) {
  /* 検索欄: 日付入力欄とボタン群を縦に並べる */
  .search-bar {
    flex-direction: column; /* 子要素を縦方向に並べる */
    gap: 10px; /* 間隔を少し詰める */
  }
```

`@media (max-width: 768px) { … }` は、「画面の幅が 768px 以下の時だけ、中の決まりを使う」という意味です。このアプリでは、スマートフォン向けの見た目は、みな 768px を境にしています。

### 4.6 大きさの単位

| 単位 | 意味 | このアプリの例 |
|---|---|---|
| `px` | 画面の点 1 つ分。いちばんよく使われている | `padding: 10px` |
| `%` | 外側の箱の幅（や高さ）の何割か | `width: 100%`（外側いっぱい） |
| `rem` | ページの基本の文字の大きさの何倍か。ふつうは 1rem＝16px | `font-size: 1rem`・`0.8rem` |
| `em` | その札の文字の大きさの何倍か | `height: 1em`（メインメニューのボタンの絵） |
| `vw`・`vh` | ブラウザの画面の幅・高さの 1% | `max-width: 90vw`・`min-height: 100vh` |

文字の大きさは、画面の幅に合わせて伸び縮みするように、`clamp(いちばん小さい値, ふだんの値, いちばん大きい値)` という書き方も使っています。

<div class="code-title">frontend/src/styles/global.css（89〜93 行目）</div>

```css
:root {
  --heading1: clamp(1.5rem, 1.5rem + 3vw, 4rem); /* 大見出し(h1)用: 24px〜64px の範囲で画面幅に比例 */
  --heading2: clamp(0.7rem, 0.8rem + 3vw, 1.5rem); /* 中見出し(h2)用: 約11px〜24px の範囲で画面幅に比例 */
  --paragraph: clamp(0.3rem, 0.6rem + 3vw, 1rem); /* 本文(p)用: 約5px〜16px の範囲で画面幅に比例 */
}
```

`--heading1` のように `--` で始まる名前は、見た目の決まりの中の **入れ物** です。ここで値を入れておき、`h1` の決まりで `font-size: var(--heading1);`（global.css 115 行目）のように使います。ここを 1 か所直すと、全部の画面の `h1` の大きさが変わります。

### 4.7 色の書き方

| 書き方 | 意味 | このアプリの例 |
|---|---|---|
| `#007bff` | `#` と 6 けたの英数字。赤・緑・青の強さを 2 けたずつ（00〜ff）で書く | 青いボタン（global.css 205 行目） |
| `#0ff` | 3 けたの短い書き方。`#00ffff` と同じ | 工数の画面の水色 |
| `red`・`blue`・`white` | 色の名前 | 一覧の「OK」「NG」（KosuList.module.css 130・136 行目） |
| `rgba(0, 0, 0, 0.1)` | 赤・緑・青（0〜255）と、透けぐあい（0〜1） | うすい影（global.css 152 行目） |
| `hsl(0, 70%, 50%)` | 色合いの角度・あざやかさ・明るさ | 工数区分の色（`Components/DefTable.tsx` 53 行目） |

このアプリでは、**画面のまとまりごとに色が決まっています**。工数の画面は水色（`#0ff`）、工数区分定義の画面は緑（`#0f0`）、人員の画面は黄（`#ffd700`）、班員の画面はオレンジ、問い合わせの画面はピンク、管理者の画面は灰色です。見出し・表の見出し・ボタンの色が、そのまとまりの色にそろえてあります。

白い文字の周りに灰色のふちを付けているのが、`text-shadow` です。工数の一覧の画面の、表の見出しの決まりを見てみます。

<div class="code-title">frontend/src/styles/KosuPage/KosuList.module.css（122〜126 行目）</div>

```css
/* 表の見出しセル（就業日・直・整合性・編集・削除） */
.th-collar {
  background-color: #0ff; /* 背景色: 水色 */
  text-shadow: -0.5px -0.5px 0 #555, 0.5px -0.5px 0 #555, -0.5px 0.5px 0 #555, 0.5px 0.5px 0 #555; /* 灰色の縁取り */
}
```

`text-shadow` に、上下左右に 0.5px ずらした灰色（`#555`）の影を 4 つ重ねて、ふちのように見せています。背景は水色（`#0ff`）、文字は `global.css` の `th` の決まりで白です。このアプリの見出しやボタンの多くに、同じ書き方があります。

### 4.8 動き（アニメーション）

見た目の決まりだけで、簡単な動きも付けられます。このアプリのほとんどの画面は、開いた時に、下から少し浮き上がりながら出てきます。

<div class="code-title">frontend/src/styles/MainPage/Login.module.css（15〜27 行目）</div>

```css
/* 画面表示時のアニメーション: 下から50px浮き上がりながら透明→不透明に変化する */
@keyframes fadeInUp {
  /* 開始時点の状態 */
  from {
    opacity: 0; /* 完全に透明 */
    transform: translateY(50px); /* 本来の位置より50px下にずらす */
  }
  /* 終了時点の状態 */
  to {
    opacity: 1; /* 完全に不透明 */
    transform: translateY(0); /* 本来の位置に戻す */
  }
}
```

<div class="code-title">frontend/src/styles/MainPage/Login.module.css（34〜35 行目）</div>

```css
.login-wrapper {
  animation: fadeInUp 1s ease-out; /* 上の fadeInUp を1秒かけて実行（終盤ほどゆっくり） */
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `@keyframes fadeInUp { … }` | 「fadeInUp」という名前の動きを決めます |
| `from { … }` / `to { … }` | 動きの始まりの様子 / 終わりの様子 |
| `opacity: 0;` → `opacity: 1;` | 見えない → 見える |
| `transform: translateY(50px);` → `translateY(0);` | 50px 下 → もとの位置 |
| `animation: fadeInUp 1s ease-out;` | fadeInUp の動きを、1 秒かけて、終わりほどゆっくり動かします |

</div>

ログイン画面の右下の「?」のボタンは、画面を開いてから 30 秒たつと出てきます。これも見た目の決まりだけで作っています。

<div class="code-title">frontend/src/styles/MainPage/Login.module.css（92〜109 行目）</div>

```css
/* 「?」ボタン本体: 正方形を45度回転させたひし形を画面右下に固定し、最初は透明にしておく */
.help-button {
  display: flex; /* 中の「?」をフレックスレイアウトで配置する */
  align-items: center; /* 「?」を縦方向の中央に置く */
  justify-content: center; /* 「?」を横方向の中央に置く */
  width: 20px; /* ボタンの横幅 */
  height: 20px; /* ボタンの高さ */
  background-color: #ffffff; /* 背景色: 白 */
  border: 2px solid #007bff; /* 青い枠線 */
  transform: rotate(45deg); /* 45度回転させてひし形に見せる */
  position: fixed; /* スクロールしても画面上の同じ位置に固定する */
  bottom: 30px; /* 画面の下端から30pxの位置 */
  right: 30px; /* 画面の右端から30pxの位置 */
  text-decoration: none; /* リンクの下線を消す */
  cursor: pointer; /* マウスカーソルを指の形にして押せることを示す */
  opacity: 0; /* 最初は完全に透明にして見えなくしておく */
  animation: fadeIn 0s linear 30.0s forwards; /* 30秒待ってから下の fadeIn を一瞬（0秒）で実行し、終了後の状態（不透明）を保つ */
}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `transform: rotate(45deg);` | 四角を 45 度回して、ひし形に見せます |
| `position: fixed;` と `bottom`・`right` | 画面を動かしても、右下から 30px の所に止めておきます |
| `opacity: 0;` | 最初は見えません |
| `animation: fadeIn 0s linear 30.0s forwards;` | 30 秒待ってから、見える形（`fadeIn` の終わりの様子）に切りかえ、そのままにします |

</div>

ボタンの「マウスを乗せると、色がなめらかに濃くなる」動きは、`transition: background-color 0.3s ease;`（global.css 213 行目）で付けています。「背景の色が変わる時は、0.3 秒かけて変える」という意味です。

### 4.9 決まりがぶつかった時

1 つの札に、いくつもの決まりが当たることがあります。同じ項目の値がぶつかった時は、大まかに次の順で決まります。

1. **詳しく選んだ方が勝つ。** 札の名前だけ（`a`）より、名札（`.kosu-menu-button`）の方が強い。名札 1 つより、名札と状態（`.kosu-menu-button:hover`）の方が強い。
2. **強さが同じなら、後に書いた方が勝つ。**
3. `.tsx` の中に `style={{ }}` で直接書いた見た目（5.6 で見ます）は、見た目のファイルの決まりより強い。

「後に書いた方が勝つ」の本物の例が、メインメニューの見た目のファイルにあります。

<div class="code-title">frontend/src/styles/MainPage/MainMenu.module.css（89〜95 行目）</div>

```css
/* 「工数MENU」ボタンにマウスを乗せたとき */
.kosu-menu-button:hover {
  background-color: #0af; /* 背景色: 少し濃い青 */
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); /* 下側に薄い影を付けて浮き上がって見せる */
  text-decoration: underline; /* 下線を付ける（※直後の none で上書きされるため実際には効かない） */
  text-decoration: none; /* 下線を消す（global.css の a:hover の下線を打ち消す） */
}
```

`text-decoration`（文字の下線）が 2 回書いてあり、後の `none`（下線なし）が勝つので、1 回目の `underline` は効いていません。説明書きにも、そう書いてあります。

## 5. このアプリの見た目のファイル

### 5.1 置き場所

見た目のファイルは、全部 `frontend/src/styles/` の中にあります。

<div class="folder" markdown="1">

`frontend/src/styles/` ― 見た目の決まり

全部の画面に効くファイルが 1 つと、画面（や部品）ごとのファイルが 59 個あります。画面のフォルダと同じ名前のフォルダに分かれています。

| 置き場所 | 数 | 中身 |
|---|---|---|
| `global.css` | 1 | 全部の画面に効く見た目（5.2） |
| `MainPage/` | 3 | ログイン・ヘルプ・メインメニュー |
| `KosuPage/` | 9 | 工数の入力・一覧・編集・削除・休憩・勤務入力・集計 |
| `DefinitionPage/` | 11 | 工数区分定義と作業詳細選択肢 |
| `MemberPage/` | 5 | 人員 |
| `TeamPage/` | 7 | 班員 |
| `InquirPage/` | 5 | 問い合わせ |
| `AdministratorPage/` | 9 | 管理者 |
| `Components/` | 10 | 共通の部品（ページ切り替え・読み込み中・表の外枠など） |

</div>

画面の `.tsx` と見た目のファイルは、名前で組になっています。たとえば `frontend/src/KosuPage/KosuList.tsx` の見た目は、`frontend/src/styles/KosuPage/KosuList.module.css` です。

### 5.2 global.css ― 全部の画面に効く

`global.css` は、画面側の入口 `index.tsx` の 31 行目 `import './styles/global.css';` で読み込まれ、全部の画面に効きます。459 行あり、中身は次のように分かれています。

| 行 | 中身 |
|---|---|
| 29〜75 | ブラウザが最初から付けている余白や飾りを消す（どのブラウザでも同じ見た目から始める） |
| 89〜93 | 文字の大きさの入れ物（`--heading1`・`--heading2`・`--paragraph`） |
| 100〜111 | ページ全体（うすい灰色の背景・中身を真ん中に） |
| 114〜131 | 大見出し `h1`・中見出し `h2`・段落 `p`（どれも真ん中寄せ） |
| 148〜168 | 入力の枠 `form`（白いカード・幅は 350〜450px） |
| 175〜195 | 表 `table`・`th`・`td`（うすい灰色の線・白い太字の見出し） |
| 204〜361 | 共通のボタン 7 色 |
| 370〜389 | エラーの枠 `div[role="alert"]`（うすい赤） |
| 396〜411 | 画面の上のリンクの並び `nav` |
| 422〜443 | 日付の欄（どこを押しても日付の選び方が開くように） |
| 450〜459 | MUI の時刻の欄（6.3 で見ます） |

共通のボタンは 7 色あり、画面の `.tsx` で `className="light_blue_button"` のように、名札を **文字でそのまま** 書いて使います。

| 名札 | ふだんの色 | マウスを乗せた時 | 使っている画面（`.tsx` の数） |
|---|---|---|---|
| `blue_button` | `#007bff`（青） | `#0056b3` | ログイン・メインメニュー・工数編集（3） |
| `yellow_button` | `#ffd700`（黄） | `#ffa500` | 人員の画面（4） |
| `green_button` | `#0f0`（緑） | `#32cd32` | 工数区分定義の画面・工数入力（9） |
| `light_blue_button` | `#0ff`（水色） | `#0af` | 工数の画面（7） |
| `orange_button` | `#f50`（オレンジ） | `#f10` | 班員の画面（4） |
| `pink_button` | `#ff8bc5`（ピンク） | `#ff1493` | 問い合わせの画面（4） |
| `gray_button` | `#656565`（灰） | `#3a3a3a` | 管理者の画面・ヘルプ（8） |

青いボタンの決まりは、次のとおりです。ほかの 6 色も、色と左右の空き以外は同じ形です（207 行目の文字のふち `text-shadow` は、長いので省きました。4.7 と同じ書き方です）。

<div class="code-title">frontend/src/styles/global.css（203〜206 行目）</div>

```css
/* 青ボタン: メインメニュー・ログイン画面・工数編集画面で使用 */
.blue_button {
  background-color: #007bff; /* 背景色: 青 */
  color: #fff; /* 文字色: 白 */
```

<div class="code-title">frontend/src/styles/global.css（208〜223 行目）</div>

```css
  padding: 10px; /* ボタン内側の余白 */
  font-size: 1rem; /* 文字サイズ: ルート要素の文字サイズと同じ */
  border: none; /* 枠線なし */
  border-radius: 4px; /* 角を少し丸める */
  cursor: pointer; /* マウスカーソルを指の形にして押せることを示す */
  transition: background-color 0.3s ease; /* 背景色の変化を0.3秒かけて滑らかにする（マウスを乗せたとき） */
  writing-mode: horizontal-tb; /* 文字を横書き（左→右、上→下）にする */
  white-space: nowrap; /* ボタン内の文字を折り返さない */
  width: auto; /* 幅は文字の長さに合わせる */
  max-width: 100%; /* 親要素の幅を超えない */
}
/* 青ボタンにマウスを乗せたとき */
.blue_button:hover {
  background-color: #0056b3; /* 背景色: 濃い青 */
  text-decoration: none; /* リンク（a タグ）をボタンとして使った場合も下線を出さない */
}
```

<div class="box warn" markdown="1">

`global.css` を直すと、**全部の画面** が変わります。たとえば `.blue_button` の色を変えると、ログイン画面だけでなく、メインメニューの「ログアウト」と工数編集の画面のボタンも変わります。直した後は、その名札を使っている画面を全部開いて確かめます。名札を使っている画面は、VS Code で <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F</kbd>（フォルダ全体から探す）を押して、`blue_button` のように名札で探すと見つかります。

</div>

### 5.3 〇〇.module.css ― その画面だけに効く

名前が `.module.css` で終わるファイルは、**その画面だけに効く** 見た目のファイルです（周りの人は「CSS Modules」と呼びます）。使い方は 2 つの手順です。

1. 画面の `.tsx` の頭で、見た目のファイルを `styles` という名前で借りてきます（借りてくる。周りの人は「import」と呼びます）。
2. 名札を付ける所で、`className={styles["名札"]}` と書きます。

<div class="code-title">frontend/src/MainPage/Login.tsx（29 行目）</div>

```tsx
import styles from "../styles/MainPage/Login.module.css";
```

<div class="code-title">frontend/src/MainPage/Login.tsx（94 行目）</div>

```tsx
    <div className={styles["login-wrapper"]}>
```

`styles["login-wrapper"]` は、「借りてきた `Login.module.css` の中の、`.login-wrapper` の名札」という意味です。名札の名前に `-`（ハイフン）が入っていない時は、`styles.chartDataList`（`Components/DefTable.tsx` 88 行目）のように、点でつないで書くこともあります。意味は同じです。

`.module.css` の名札は、組み立ての時に、**ほかの画面とぶつからない名前に自動で書きかえられます**。たとえば、組み立てた見た目のファイル（`frontend/build/static/index-suh8ZWa4.css`）を見ると、ログイン画面の名札は次のような名前になっています。

| 見た目のファイルに書いた名札 | 組み立てた後の名前 |
|---|---|
| `.login-wrapper` | `._login-wrapper_zjuwf_67` |
| `.search-bar` | `._search-bar_zjuwf_99` |
| `.login-logo` | `._login-logo_zjuwf_121` |

`search-bar` という名札は、28 個の `.module.css` に別々に書いてあります。それでも、組み立てた後は `_search-bar_` の後ろの印がファイルごとに違うので、ログイン画面の決まりが工数の一覧の画面に当たることはありません。だから、画面ごとに同じ名札を気にせず使えます。

<div class="box point" markdown="1">

`.tsx` の名札の書き方を見れば、どの見た目のファイルを開けばよいかが分かります。

- `className={styles["…"]}` → その画面の `.module.css`（`.tsx` の頭の `import styles from "…"` に書いてあるファイル）
- `className="…"`（文字でそのまま） → `global.css`

</div>

### 5.4 Login.tsx と見た目のファイルのつながり

ログイン画面で、`.tsx` のどこと、見た目のファイルのどこがつながっているかを、図と表にしました。

<figure class="fig"><img src="assets/fig/03-5.svg" alt="Login.tsx の名札が、Login.module.css と global.css のどの決まりにつながっているか"><figcaption><b>図 3-5</b>Login.tsx の名札と、見た目のファイルのつながり</figcaption></figure>

| 行（札） | 名札 | 決まりのある所（行） | 何をしているか |
|---|---|---|---|
| 94（`div`） | `login-wrapper` | Login.module.css 34〜43 | 画面全体の外枠 |
| 96（`img`） | `login-logo` | Login.module.css 61〜68 | ロゴを真ん中に置く |
| 98（`form`） | （無し） | global.css 148〜168 | 白いカードの枠 |
| 110（`h2`） | （無し） | global.css 121〜125 | 見出しの大きさ |
| 111（`div`） | `search-bar` | Login.module.css 50〜58 | 中を縦に並べる |
| 114（`input`） | （無し） | Login.module.css 71〜84 | 欄の線と文字 |
| 124（`input` の続き） | `input-focus` | **どこにも無い** | 何も効かない |
| 128（`div`） | （無し） | global.css 370〜389 | エラーの赤い枠 |
| 132（`button`） | `blue_button` | global.css 204〜223 | 青いボタン |
| 136（`Link`） | `help-button` | Login.module.css 93〜137 | 右下の「?」 |

「行」は Login.tsx の行の番号です。名札の列は、`blue_button` だけが文字でそのまま書いた名札（`className="blue_button"`）で、ほかは `styles["login-wrapper"]` のように書いた、`.module.css` の名札です。

98 行目の `form`・110 行目の `h2` は、名札が無くても、`global.css` の「札の名前」の選び方（`form`・`h2`）で決まりが当たります。114 行目の `input` は、`.search-bar input`（名札 `search-bar` の中の `input`）の決まりが当たります。128 行目の `div` は、書き添え `role="alert"` を持つので、`div[role="alert"]` の決まりが当たります。

<div class="box warn" markdown="1">

Login.tsx の 124 行目には `className={styles["input-focus"]}` と書いてありますが、`.input-focus` という決まりは、どの見た目のファイルにもありません。そのため、この名札は何も効いていません。ブラウザで見ると、この欄には名札が付いていません。従業員番号の欄の見た目は、`.search-bar input` の決まり（Login.module.css 71〜84 行目）だけで決まっています。

このように、`.module.css` に無い名札を書いても、エラーにはならず、何も起きません。名札を直した時に見た目が変わらなかったら、まず「その名前の決まりが、本当に `.module.css` にあるか」を確かめます。

</div>

### 5.5 名札を 2 つ付ける

`global.css` の名札と、画面の `.module.css` の名札を、両方付けたい時があります。工数の入力の画面に、その書き方があります。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（793〜798 行目）</div>

```tsx
            <label htmlFor="time_work">
              作業内容：
              <Link to="/def-search" className={`green_button ${styles["font-min"]}`}>
                工数区分定義確認
              </Link>
            </label>
```

`` className={`green_button ${styles["font-min"]}`} `` は、`` ` `` で囲んだ文字の中に、`${ }` で値を入れる書き方です（04 巻）。ここでは、文字の `green_button` と、`styles["font-min"]`（組み立ての後は `_font-min_…` のような名前）を、空白でつないで 1 つの文字にしています。ブラウザの中では、名札が 2 つ付いた札になります。

`KosuNew.module.css` の `.font-min` は、文字の大きさを `0.8rem`（ふつうの 0.8 倍）にするだけの決まりです（383〜385 行目）。緑のボタンの形はそのままで、文字だけ小さくしています。

### 5.6 .tsx の中に直接書いた見た目（style）

見た目の多くは見た目のファイルにありますが、`.tsx` の中に `style={{ … }}` で直接書いた所も、48 か所あります。工数区分の色の丸印がその例です。

<div class="code-title">frontend/src/Components/DefTable.tsx（94〜104 行目）</div>

```tsx
          {/* 色の丸印: 直径14pxの円（borderRadius 50% で四角を丸くする）を工数区分の色で塗る */}
          <span
            className={styles["color-dot"]}
            style={{
              backgroundColor: item.color,
              display: "inline-block",
              borderRadius: "50%",
              width: "14px",
              height: "14px",
            }}
          />
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `style={{ … }}` | 外側の `{ }` は「ここからプログラムの値」、内側の `{ }` は「項目と値をひとまとめにした物」です |
| `backgroundColor: item.color` | 見た目のファイルの `background-color` と同じです。`.tsx` の中では、`-` を取って、次の字を大文字にした名前で書きます |
| `width: "14px"` | 値は `"…"` で囲んだ文字で書きます |

</div>

このように、工数区分ごとに色が変わるなど、**データによって変わる見た目** は、`.tsx` の中に書いてあることが多いです。直す色が見た目のファイルに見つからない時は、その画面の `.tsx` で `style=` を探します。

### 5.7 部品に渡す色

共通の部品の色を、使う画面の側から渡している所もあります。工数の一覧の画面の、ページ切り替えのボタンです。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（326〜333 行目）</div>

```tsx
            {/* ページ切り替えボタン（押すと currentPage が変わり、useEffect で再取得される） */}
            <Pagination
              currentPage={currentPage}
              totalPages={totalPages}
              setCurrentPage={setCurrentPage}
              buttonColor="#0ff"
              hoverColor="#0af"
            />
```

`buttonColor="#0ff"`（ふだんの色）と `hoverColor="#0af"`（マウスを乗せた時の色）を、部品 `Pagination` に渡しています。部品の側（`Components/Pagination.tsx` の 83〜89 行目）は、受け取った色を、見た目の入れ物 `--btn-bg-color`・`--btn-hover-color` に入れ、`Pagination.module.css` で `var(--btn-bg-color, #fff)` のように使っています。ですから、**ページ切り替えのボタンの色を変える時は、`Pagination.module.css` ではなく、その一覧の画面の `.tsx` を直します**。画面ごとに、そのまとまりの色を渡しています。

## 6. MUI（借りてきた画面の部品）

### 6.1 MUI は時刻を選ぶ部品だけ

**MUI**（エム・ユー・アイ。ボタンや入力欄などの画面の部品を集めた、借りてきた部品の名前）は、このアプリでは **時刻を選ぶ部品 `MobileTimePicker` だけ** に使われています。使っている画面は、次の 4 つです。

| 画面 | ファイル |
|---|---|
| 工数入力 | `frontend/src/KosuPage/KosuNew.tsx` |
| 工数編集 | `frontend/src/KosuPage/KosuEdit.tsx` |
| 休憩時間変更 | `frontend/src/KosuPage/BreakTime.tsx` |
| 当日休憩時間変更 | `frontend/src/KosuPage/TodayBreakTime.tsx` |

ほかのボタン・入力欄・選ぶ欄は、MUI ではなく、ふつうの札（`button`・`input`・`select`）に、`global.css` や `.module.css` の見た目を当てた物です。日付の欄も、MUI ではなく、ブラウザが持っている `<input type="date">` です。

`frontend/package.json` の借りてきた部品の一覧（周りの人は「ライブラリ」「パッケージ」と呼びます）には、`@mui/material`（MUI の本体）と `@mui/x-date-pickers`（日付・時刻を選ぶ部品）、MUI が見た目を付けるのに使う `@emotion/react`・`@emotion/styled` が入っています。部品の一覧は 11 巻『使っている部品の一覧』にあります。

### 6.2 使い方の例

工数の入力の画面で、MUI の部品を借りてくる所と、使う所です。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（34 行目）</div>

```tsx
import { LocalizationProvider } from "@mui/x-date-pickers"; // 時刻選択欄に日付ライブラリを渡す外枠（MUI部品）
```

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（36 行目）</div>

```tsx
import { MobileTimePicker } from "@mui/x-date-pickers"; // ダイアログ形式の時刻選択欄（MUI部品）
```

35 行目（日付の計算に使う部品 `AdapterDateFns` を借りてくる行）は、長いので省きました。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（853〜866 行目）</div>

```tsx
              <LocalizationProvider dateAdapter={AdapterDateFns}>
                <MobileTimePicker
                  className={styles["time-picker"]}
                  value={selectedTimes.time1}
                  onChange={(newTime) => handleTimeChange("time1", newTime)}
                  ampm={false}
                  minutesStep={5}
                  onAccept={() => {
                    // ダイアログ表示中に付けられた aria-hidden を root 要素から外す
                    const rootElement = document.getElementById("root");
                    if (rootElement) rootElement.removeAttribute("aria-hidden");
                  }}
                />
              </LocalizationProvider>
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `import { … } from "@mui/x-date-pickers";` | MUI の日付・時刻の部品の中から、`{ }` の中の部品を借りてきます |
| `<LocalizationProvider dateAdapter={AdapterDateFns}>` | 時刻の部品を使う時に外側を包む部品です。日付の計算に使う別の借りてきた部品（date-fns）を渡しています |
| `<MobileTimePicker … />` | 時刻を選ぶ欄です。押すと、時計の形の小さな窓が開きます |
| `className={styles["time-picker"]}` | MUI の部品にも、名札で見た目を当てられます |
| `ampm={false}` | 午前・午後ではなく、24 時間の形で出します |
| `minutesStep={5}` | 分を 5 分ずつ選べるようにします |
| `onAccept={() => { … }}` | 時刻を決めて窓が閉じた時にすること（04 巻・05 巻） |

</div>

### 6.3 MUI の見た目を直す時の注意

`global.css` の最後に、MUI の時刻の欄のための決まりがあります。

<div class="code-title">frontend/src/styles/global.css（450〜459 行目）</div>

```css
.MuiPickersInputBase-root .css-15ni0jc {
  position: absolute; /* 入力欄を基準に重ねて配置する */
  top: 0; /* 入力欄の上端に合わせる */
  left: 0; /* 入力欄の左端に合わせる */
  width: 100%; /* 入力欄の横幅いっぱいに広げる */
  height: 100%; /* 入力欄の高さいっぱいに広げる */
  opacity: 0; /* 完全に透明にする（見えないがクリックは受け付ける） */
  z-index: 1; /* 重なり順を手前にして、クリックを確実に受け取る */
  cursor: pointer; /* マウスカーソルを指の形にして押せることを示す */
}
```

`.css-15ni0jc` は、MUI が中で自動で付けている名札です。説明書き（445〜449 行目）にあるとおり、MUI の版が上がると名前が変わり、この決まりが効かなくなることがあります。

<div class="box warn" markdown="1">

MUI の部品の中身の見た目は、MUI が自動で付けた名札で決まっていて、その名前は版によって変わります。MUI の版を上げた後は、4 つの画面で、時刻の欄の **どこを押しても窓が開くか** を確かめます。部品の版の上げ方は 11 巻にあります。

</div>

## 7. やってみよう: 手元で見た目を変える

### 7.1 準備

この節では、手元の画面で、見た目を変えて確かめます。前もって、01 巻『自分のパソコンで動かす』の手順で、画面側の借りてきた部品を入れて（周りの人は「インストール」と呼びます）おきます。

この節で使うのはログイン画面だけです。ログイン画面は、開いた時に窓口へ頼みを送らないので、`npm start` だけで見られます（裏側の `python manage.py runserver` を立ち上げなくても出ます）。

<div class="steps" markdown="1">

<div class="step" markdown="1">

**VS Code で、アプリのフォルダ（`hozen-kosu-React`）を開きます。** 上のメニューの「ターミナル」→「新しいターミナル」で、文字で命令する画面（周りの人は「ターミナル」と呼びます）を開きます。

</div>

<div class="step" markdown="1">

**次の命令（周りの人は「コマンド」と呼びます）を打ちます。**

```powershell
cd frontend
npm start
```

</div>

<div class="step" markdown="1">

**ブラウザで開きます。** 文字で命令する画面に `http://localhost:5173/` のような住所が出たら、ブラウザで `http://localhost:5173/login` を開きます。ログイン画面が出ます。

</div>

</div>

<div class="box tip" markdown="1">

`npm start` は、止めるまで動き続けます。止める時は、文字で命令する画面で <kbd>Ctrl</kbd> + <kbd>C</kbd> を押します。動かしている間に、ほかの命令を打ちたい時は、文字で命令する画面をもう 1 つ開きます。

</div>

### 7.2 ボタンの色を変える

<div class="box try" markdown="1">

1. VS Code で `frontend/src/styles/global.css` を開き、205 行目に移ります（<kbd>Ctrl</kbd> + <kbd>G</kbd> で行の番号を打つと移れます）。
2. `background-color: #007bff;` の `#007bff` を `#e53935`（赤）に書きかえます。
3. <kbd>Ctrl</kbd> + <kbd>S</kbd> で保存します。
4. ブラウザのログイン画面を見ます。ページを開き直さなくても、「ログイン」ボタンが赤くなります。

</div>

<div class="box check" markdown="1">

保存して 1〜2 秒で、ボタンの色が変われば成功です。変わらない時は、次を確かめます。

- 文字で命令する画面で、`npm start` が動いたままになっているか（止まっていたら、もう一度打つ）。
- 書きかえた所に、`;` を消してしまっていないか。
- 開いている住所が `http://localhost:5173` か（本番の住所や `8000` の画面は、組み立て直すまで変わりません）。

</div>

試し終わったら、`#007bff` に戻して保存します。戻し忘れが心配な時は、02 巻『変更の記録と共有（Git と GitHub）』の `git diff`（どこを変えたかを見る）と `git restore`（変えた所を元に戻す）を使います。

```powershell
git diff
git restore frontend/src/styles/global.css
```

### 7.3 文字の大きさを変える

<div class="box try" markdown="1">

1. `frontend/src/styles/MainPage/Login.module.css` を開き、75 行目の `font-size: 1rem;` を `font-size: 2rem;` にして保存します。
2. ログイン画面の従業員番号の欄に、数を打ってみます。打った数字が、前の 2 倍の大きさになります。
3. ほかの画面の入力欄は変わりません（この決まりは `Login.module.css` にあり、ログイン画面だけに効くからです）。
4. 試し終わったら、`1rem` に戻して保存します。

</div>

### 7.4 ブラウザの検証の画面で調べる

画面のある所の見た目を直したい時、どの名札のどの決まりが効いているかは、ブラウザの **検証の画面**（周りの人は「開発者ツール」と呼びます）で調べられます。Chrome でも Edge でも、同じように使えます。

<div class="steps" markdown="1">

1. ログイン画面を開いたまま、<kbd>F12</kbd> を押します（調べたい所を右クリックして出るメニューからも開けます）。画面の右か下に、検証の画面が開きます。
2. 検証の画面の左上にある、四角の中に矢印の絵のボタンを押します（<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>C</kbd> でも同じ）。
3. 画面の「ログイン」ボタンを押します。検証の画面の「Elements」の欄で、`<button type="submit" class="blue_button">ログイン</button>` の行に色が付くはずです。`.tsx` の `className` は、ブラウザの中では `class` として書き出されます。違う行に色が付いた時は、ボタンの文字の上をもう一度押してみます。
4. その横（または下）の「Styles」の欄に、このボタンに効いている見た目の決まりが、強い順に並びます。`.blue_button` の決まりと、その中の `background-color: #007bff;` があるはずです。見つからない時は、「Elements」の欄で選んでいる行が `<button …>` かを確かめます。
5. 線で消されている行は、ほかの決まりに負けて効いていない行です（4.9）。

</div>

「Styles」の欄の値（たとえば `#007bff`）を押すと、その場で書きかえて、画面がどう変わるか試せます。ただし、これはブラウザの中だけの **一時的な試し** で、ファイルは変わりません。ページを開き直すと元に戻ります。よい値が見つかったら、その値を VS Code で見た目のファイルに書きます。

`.module.css` の名札は、検証の画面では `_search-bar_zjuwf_99` のような、書きかえられた名前で見えます（後ろの英数字は、手元と本番で違うことがあります）。**最初の `_` と、次の `_` の間が、もとの名札** です。この名前で、VS Code で <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F</kbd> を押して探すと、その名札が書いてある `.module.css` が見つかります。同じ名札がいくつものファイルにある時は、その画面の名前のファイル（ログイン画面なら `Login.module.css`）を選びます。

<div class="box try" markdown="1">

検証の画面で、従業員番号の欄を選んでみます。「Elements」の欄の `<input type="number" id="numberInput" …>` の行に、`class` が無いはずです。5.4 の注意で見た `styles["input-focus"]` が、どの見た目のファイルにも無いので、名札の値が何も無く、`class` が書き出されないためです。`class` が付いていたら、だれかが `.input-focus` の決まりを足したのかもしれません。`Login.module.css` を開いて確かめます。

</div>

## 8. よくある直しと、開くファイル

### 8.1 早見表

画面に出る **文字** を直す時は、その画面の `.tsx` を開きます。

| 直したい文字 | 開くファイル | 探す所 |
|---|---|---|
| 画面の大見出し（例「工数履歴」） | `KosuList.tsx` 224 行目 | `<h1>` の中 |
| ボタンの文字（例「指定月」） | `KosuList.tsx` 254 行目 | `<button>` の中 |
| 入力欄の前の文字（例「従業員番号」） | `Login.tsx` 113 行目 | `<label>` の中 |
| メニューのボタン（例「工数MENU」） | `MainMenu.tsx` 272 行目 | `<Link>` の中 |
| ブラウザのタブの題 | `index.tsx` 113〜163 行目 | `routeTitles` |

**見た目** を直す時は、次のファイルを開きます。

| 直したい見た目 | 開くファイル | 探す所 |
|---|---|---|
| 共通のボタンの色（7 色） | `global.css` 204〜361 行目 | `.blue_button` など |
| メインメニューの大きなボタンの色 | `MainMenu.module.css` | `.kosu-menu-button` など |
| 画面の大見出しの色 | その画面の `.module.css` | `.h1-collar` など |
| 一覧の表の見出しの色 | その画面の `.module.css` | `.th-collar` など |
| ページ切り替えのボタンの色 | その一覧の画面の `.tsx` | `buttonColor`・`hoverColor` |
| エラーの枠の色 | `global.css` 370〜383 行目 | `div[role="alert"]` |
| 全部の画面の見出し・文の大きさ | `global.css` 89〜93 行目 | `--heading1` など |
| 全部の画面の入力の枠の幅 | `global.css` 148〜168 行目 | `form` |
| その画面だけの入力欄の幅 | その画面の `.module.css` | `.search-bar input` など |
| 工数区分の色の丸印 | `DefTable.tsx` 47〜56・94〜104 行目 | `hsl`・`style` |
| ロゴの絵 | `frontend/src/img/` | `TitleRogo.png`・`MenuRogo.png` |
| 時刻を選ぶ欄 | `KosuNew.tsx` など 4 つ（6.1） | `MobileTimePicker` |

`.tsx` は `frontend/src/` の下の画面のフォルダ（`KosuList.tsx` なら `KosuPage/`、`DefTable.tsx` なら `Components/`）に、`.css` は `frontend/src/styles/` の下にあります。ファイルの名前が分かっていれば、VS Code で <kbd>Ctrl</kbd> + <kbd>P</kbd> を押して名前を打つと、すぐに開けます。

### 8.2 直す時の順番

<div class="steps" markdown="1">

1. **手元の画面で、直したい所を見つけます。** `npm start` で開きます。
2. **検証の画面で、名札を調べます。** その所に付いている名札と、効いている決まりを見ます（7.4）。
3. **VS Code で、ファイルを探します。** 文字を直す時は、画面に出ている文字で探します。見た目を直す時は、名札で探します（<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F</kbd>）。
4. **直して保存し、手元の画面で確かめます。** `global.css` を直した時は、同じ名札を使うほかの画面も開いて確かめます。
5. **自動の確かめ（周りの人は「テスト」と呼びます）を流します。** `frontend` フォルダで `npm run test:run` と打ちます（12 巻『自動の確かめ（テスト）』）。
6. **組み立てが通るか確かめます。** `npm run build` と打ちます。エラーが出なければ、本番に出す時にも、組み立てで止まりません。
7. **記録して、送ります。** 02 巻と 09 巻『毎日の運用・本番に出す・困った時』の手順で、本番に出します。

</div>

<div class="box warn" markdown="1">

画面に出る文字を変えると、自動の確かめが失敗することがあります。自動の確かめの中には、画面の文字を目印にして探している物があるからです。たとえば `frontend/src/tests/MainPage/Login.test.tsx` の 85 行目は見出しの「ログイン」を、87 行目は「従業員番号」の文字を探しています。文字を変えた時は、その画面の自動の確かめも合わせて直します（12 巻）。

</div>

<div class="box tip" markdown="1">

見た目の直しは、まず **検証の画面の中で値を試して**、よい値が決まってから、ファイルに書くと早く済みます。ファイルを直す時は、1 か所直すたびに保存して、手元の画面で確かめます。一度にたくさん直すと、どの直しで崩れたかが分からなくなります。

</div>

<div class="summary" markdown="1">

この巻のまとめ

- ブラウザは、まず `index.html` を受け取り、そこに書いてある動きと見た目のファイルを受け取って、`<div id="root">` の中に画面を描く。本番は `frontend/build/index.html`、手元（`npm start`・`http://localhost:5173`）は `frontend/index.html`
- 画面の骨組みは、札（`<h2>`〜`</h2>`）で囲み、入れ子にして書く。札には書き添えと名札（class）を付けられる
- このアプリでは、骨組みを各画面の `.tsx` の中に書く。`className`・`htmlFor`・`{ }`・`/>` で閉じる・大文字の札は画面の部品
- 見た目の決まりは「選び方 { 項目: 値; }」。よく出るのは幅・色・文字の大きさ・空き・`display: flex`
- `className={styles["…"]}` はその画面の `.module.css`（その画面だけに効く）、`className="…"` は `global.css`（全部の画面に効く）
- `Login.tsx` の `styles["input-focus"]` のように、見た目のファイルに無い名札は、何も効かない
- MUI は時刻を選ぶ部品だけで、4 つの画面で使っている
- 直したい所は、検証の画面（<kbd>F12</kbd>）で名札を調べ、VS Code で探して直し、手元の画面と自動の確かめで確かめる

</div>

<div class="nextnav" markdown="1">

[← 02 巻 変更の記録と共有](./02_Git_GitHub.md)

[04 巻 画面を動かす言葉 →](./04_JavaScript_TypeScript.md)

</div>
