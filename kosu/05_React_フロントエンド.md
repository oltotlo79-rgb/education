<div class="kosu-style" hidden><link rel="stylesheet" href="assets/kosu.css"></div>

<div class="cover" markdown="1">

<p class="vol">05 巻</p>

# 画面側のしくみ（React）

<p class="lead">画面のどこを直したい時に、どのファイルを開き、何を書けばよいか。本物のコードを 1 行ずつ、ふつうの言葉で読み解きます。</p>

<p class="meta">読む時間の目安: 120 分 ／ 対象のアプリ: 2026 年 12 月 15 日の版（0f85f3c）</p>

</div>

<div class="goals" markdown="1">

この巻で分かること

- `frontend/` の中の、どのフォルダに何が入っているかが分かる
- ページの住所ごとに、どの画面のファイルが出るかを `index.tsx` で調べられる
- 画面の部品・部品に渡す値・画面が覚えている値・読み込んだ時の手順を、本物のコードで読める
- 窓口への頼み方（`api.get` など）と、返事の番号が 401・403 の時の動きが分かる
- 文字を変える・ボタンを足す・一覧に列を足す・新しい画面を足す時に、開くファイルと書く所が分かる
- 組み立て（`npm run build`）と、手元での立ち上げ（`npm start`）のしくみが分かる

</div>

<div class="toc" markdown="1">

目次

- [1. React と、frontend フォルダの地図](#1-react-とfrontend-フォルダの地図)
    - [1.1 React は「画面を部品で組み立てる」道具一式](#11-react-は画面を部品で組み立てる道具一式)
    - [1.2 frontend フォルダの地図](#12-frontend-フォルダの地図)
    - [1.3 src フォルダの中](#13-src-フォルダの中)
- [2. 入口と行き先の表（index.tsx）](#2-入口と行き先の表indextsx)
    - [2.1 住所を開いてから、画面が出るまで](#21-住所を開いてから画面が出るまで)
    - [2.2 行き先の表を読む](#22-行き先の表を読む)
    - [2.3 住所が変わった時にしていること](#23-住所が変わった時にしていること)
- [3. 画面の部品](#3-画面の部品)
    - [3.1 1 つの .tsx が 1 つの部品](#31-1-つの-tsx-が-1-つの部品)
    - [3.2 部品が部品を使う](#32-部品が部品を使う)
    - [3.3 部品に渡す値](#33-部品に渡す値)
    - [3.4 見た目のファイル](#34-見た目のファイル)
- [4. 決まった道具（use で始まる物）](#4-決まった道具use-で始まる物)
    - [4.1 画面が覚えている値（useState）](#41-画面が覚えている値usestate)
    - [4.2 読み込んだ時に動く手順（useEffect）](#42-読み込んだ時に動く手順useeffect)
    - [4.3 手順を取っておく（useCallback）](#43-手順を取っておくusecallback)
    - [4.4 ページを移る（useNavigate）](#44-ページを移るusenavigate)
    - [4.5 住所の中の番号を受け取る（useParams）](#45-住所の中の番号を受け取るuseparams)
    - [4.6 画面の中の実物を指す札（useRef）](#46-画面の中の実物を指す札useref)
    - [4.7 移る時に値を渡す（useLocation）](#47-移る時に値を渡すuselocation)
- [5. 窓口に頼む（src/api/axios.ts）](#5-窓口に頼むsrcapiaxiosts)
    - [5.1 頼む道具 api の作り](#51-頼む道具-api-の作り)
    - [5.2 手元と本番で、画面と窓口はどこにあるか](#52-手元と本番で画面と窓口はどこにあるか)
    - [5.3 4 つの頼み方](#53-4-つの頼み方)
    - [5.4 返事の番号ごとの扱い](#54-返事の番号ごとの扱い)
- [6. 1 つの画面を通して読む（人員一覧）](#6-1-つの画面を通して読む人員一覧)
    - [6.1 全体の形と動く順番](#61-全体の形と動く順番)
    - [6.2 借りてくる物と、1 人分の形](#62-借りてくる物と1-人分の形)
    - [6.3 画面が覚えている値](#63-画面が覚えている値)
    - [6.4 一覧を読む手順](#64-一覧を読む手順)
    - [6.5 「検索」ボタンを押した時](#65-検索ボタンを押した時)
    - [6.6 画面を描く](#66-画面を描く)
    - [6.7 ボタンを押してから、表が変わるまで](#67-ボタンを押してから表が変わるまで)
- [7. 工数入力の画面（KosuNew.tsx）](#7-工数入力の画面kosunewtsx)
    - [7.1 どんな部品でできているか](#71-どんな部品でできているか)
    - [7.2 開いた時と、就業日を変えた時](#72-開いた時と就業日を変えた時)
    - [7.3 作業時間と、ブラウザのメモ帳](#73-作業時間とブラウザのメモ帳)
    - [7.4 「更新」と「残業のみ登録」を押した時](#74-更新と残業のみ登録を押した時)
- [8. グラフと時刻の入力](#8-グラフと時刻の入力)
    - [8.1 グラフ（Chart.js と react-chartjs-2）](#81-グラフchartjs-と-react-chartjs-2)
    - [8.2 時刻の入力（MUI の x-date-pickers）](#82-時刻の入力mui-の-x-date-pickers)
- [9. よくある直し](#9-よくある直し)
    - [9.1 画面の文字を変える](#91-画面の文字を変える)
    - [9.2 ボタンを足す](#92-ボタンを足す)
    - [9.3 一覧に列を足す](#93-一覧に列を足す)
    - [9.4 新しい画面を足す](#94-新しい画面を足す)
    - [9.5 困った時の見分け方](#95-困った時の見分け方)
- [10. 組み立てと、手元での立ち上げ](#10-組み立てと手元での立ち上げ)
    - [10.1 npm の命令の一覧](#101-npm-の命令の一覧)
    - [10.2 手元で立ち上げる（npm start）](#102-手元で立ち上げるnpm-start)
    - [10.3 組み立て（npm run build）](#103-組み立てnpm-run-build)
    - [10.4 保管庫に入っている build と dist](#104-保管庫に入っている-build-と-dist)
    - [10.5 自動の確かめと本番出し](#105-自動の確かめと本番出し)

</div>

## 1. React と、frontend フォルダの地図

### 1.1 React は「画面を部品で組み立てる」道具一式

このアプリの画面側（周りの人は「フロントエンド」と呼びます）は、React（リアクト。画面を部品の組み合わせで作るための、JavaScript の道具一式（フレームワーク）の名前）で作られています。
画面側は、使う人のブラウザの中で動く部分です。ボタンや表を出し、押された時に裏側（バックエンド）へ頼みごとをします。

React では、画面を小さな部品に分けて作ります。この部品を、この資料では **画面の部品**（コンポーネント）と呼びます。
「ショップを選ぶ欄」「ページを切り替えるボタン」「読み込み中の絵」のような小さな部品を作っておき、それを組み合わせて「人員一覧」のような 1 枚の画面を作ります。
1 枚の画面そのものも、1 つの大きな部品です。

<div class="box example" markdown="1">

ブロックのおもちゃを思いうかべてください。
「窓」「ドア」「屋根」のブロックを 1 回作っておけば、家を何軒でも組み立てられます。
このアプリでも、「ショップを選ぶ欄」（`ShopSelect`）を 1 回作り、人員登録・人員一覧・班員登録など 6 つの画面で使い回しています。
窓のブロックの色を変えると、その窓を使った家が全部変わるのと同じで、`ShopSelect` を直すと 6 つの画面が全部変わります。

</div>

React には、もう 1 つ大事な考え方があります。
**「画面が覚えている値を変えると、React が画面を自動で描き直す」** ということです。
たとえば、一覧の「次」のボタンを押すと、画面が覚えている「今のページの番号」が 1 から 2 に変わります。
すると React が、その番号を使っている所を描き直します。
人が「ここの文字を消して、ここに新しい表を書いて」と 1 つずつ指示しなくてよいのです。

このアプリの画面側は、1 つの画面の骨組み（`index.html`）を最初に 1 回だけ読み込み、その後は React がブラウザの中で画面を差し替えます。
メニューから「人員MENU」に移っても、ブラウザは裏側から新しいページを丸ごと取り寄せてはいません。
React が、住所に合った部品に描き替えているだけです（くわしくは 2 で見ます）。

画面側のファイルは、TypeScript（タイプスクリプト。JavaScript に「値の種類」の決まりを足した言葉の名前）で書かれています。
ファイルの名前の終わりは `.tsx` です。
TypeScript と JavaScript の書き方は、04 巻「画面を動かす言葉」で見ました。この巻は、その続きです。

<div class="box term" markdown="1">

**JSX（ジェイエスエックス）**: `.tsx` のファイルの中で、`<h1>人員MENU</h1>` のように、画面の骨組み（HTML）に似た形で画面を書く書き方の名前です。
見た目は HTML に似ていますが、`{data.length}` のように波かっこ `{ }` の中に TypeScript の値や式を入れられるのが違いです。
また、見た目の名札は `class` ではなく `className` と書きます。

</div>

### 1.2 frontend フォルダの地図

画面側のファイルは、保管庫（リポジトリ）の `frontend/` フォルダに全部入っています。
裏側は `kosu/` と `hozen_another/` です（07 巻「裏側のしくみ」）。

<figure class="fig"><img src="assets/fig/05-1.svg" alt="frontend フォルダの中の地図。src の中に画面のフォルダ 7 つと、共通の部品・見た目・自動の確かめなどのフォルダがある"><figcaption><b>図 5-1</b>frontend フォルダの地図。直すのは、ほとんど src/ の中</figcaption></figure>

<div class="folder" markdown="1">

`frontend/` ― 画面側のすべて

フォルダのいちばん上にある物です。日々の直しで開くのは、ほとんど `src/` の中だけです。

| ファイル・フォルダ | 何の物か |
|---|---|
| `src/` | 画面のもと。画面の部品・見た目・自動の確かめが全部ここにある（1.3 で見る） |
| `index.html` | 最初に読み込まれる、画面の骨組み。中は空の入れ物 `<div id="root">` だけ（2.1） |
| `package.json` | 使う借りてきた部品（ライブラリ）の一覧と、`npm start` などの命令の一覧（10.1） |
| `package-lock.json` | 借りてきた部品の、実際に入れた版の記録。手で書き換えない |
| `vite.config.mts` | Vite（ヴィート。手元で画面を配り、本番用に組み立てる道具の名前）の決まり（10.2・10.3） |
| `tsconfig.json` | TypeScript で値の種類を確かめる時の決まり（10.3） |
| `public/` | 組み立てずに、そのまま配る物（`manifest.json`・`robots.txt`・印の絵 `static/favicon.ico`） |
| `build/` | 組み立て（ビルド）の結果。本番では裏側の Django がここを配る（10.4） |
| `dist/` | 古い組み立ての結果。今は使っていない（10.4） |
| `.gitignore` | 保管庫に入れないファイルの一覧 |
| `README.md` | 昔の道具（Create React App）の時の説明のまま。`localhost:3000` などは今と違うので、読まなくてよい |
| `package.json.save` | 編集の道具が残した `package.json` の控え。使っていない |
| `node-v22.17.1-linux-x64.tar.xz` | Linux 用の Node.js の一式（約 29 MB）。どこからも使っていない |

</div>

<div class="box memo" markdown="1">

`build/`・`dist/`・`package.json.save`・`node-v22.17.1-linux-x64.tar.xz` は、保管庫に入れなくてよい物です。
片づけ方は 15 巻「直すべき所と直し方」の D-3 にまとめてあります。
`package.json` に残っている `eslintConfig`・`browserslist` の 2 つも昔の道具の名残で、15 巻の D-7 で扱っています。

</div>

### 1.3 src フォルダの中

`src/` の中は、画面の種類ごとのフォルダと、共通の物のフォルダに分かれています。

| フォルダ・ファイル | 中身 | ファイルの数 |
|---|---|---|
| `MainPage/` | ログイン・ヘルプ・メインメニューの画面 | 3 |
| `KosuPage/` | 工数の画面（入力・一覧・編集・削除・休憩時間・勤務入力・集計・メニュー） | 9 |
| `DefinitionPage/` | 工数区分定義・作業詳細の選択肢の画面 | 11 |
| `MemberPage/` | 人員の画面（登録・一覧・編集・削除・メニュー） | 5 |
| `TeamPage/` | 班員の画面（登録・工数履歴・入力状況・残業・メニューなど） | 7 |
| `InquirPage/` | 問い合わせの画面 | 5 |
| `AdministratorPage/` | 管理者の画面（設定・データ管理・全工数・裏で動く仕事・操作履歴） | 9 |
| `Components/` | いくつもの画面で使う、共通の部品 | 16 |
| `styles/` | 見た目の決まり（CSS）のファイル。全部の画面に効く `global.css` と、部品ごとの `〜.module.css` | 60 |
| `tests/` | 自動の確かめ（テスト）のファイル。画面・部品ごとに 1 つ | 65 |
| `api/` | 窓口に頼む道具 `axios.ts`（5 で見る） | 1 |
| `img/` | ロゴやメニューのボタンの絵（`.png`） | 10 |
| `index.tsx` | 画面側の入口と、住所ごとの行き先の表（2 で見る） | 1 |
| `setupTests.ts` | 自動の確かめの前に読み込む準備のファイル | 1 |
| `vite-env.d.ts` | 絵や見た目のファイルを借りてくる時の、値の種類の決まり。書き換えない | 1 |

画面のフォルダ 7 つの中のファイルを足すと、3 + 9 + 11 + 5 + 7 + 5 + 9 = **49** です。
これが、このアプリの画面の数です。2 で見る行き先の表にも、ちょうど 49 の住所が並んでいます。

<div class="box tip" markdown="1">

**1 つの画面には、同じ名前のファイルが 3 つあります。**
たとえば人員一覧の画面なら、次の 3 つです。

- 画面そのもの: `src/MemberPage/MemberList.tsx`
- 見た目: `src/styles/MemberPage/MemberList.module.css`
- 自動の確かめ: `src/tests/MemberPage/MemberList.test.tsx`

画面の見た目を変えたい時は `styles/` の同じ名前のファイルを、動きを変えた時は `tests/` の同じ名前のファイルも開く、と覚えておくと迷いません。
（見た目のファイルは、画面 49 と、`Components/` のうち 10 の部品にあり、`global.css` と合わせて 60 です。）

</div>

<div class="box point" markdown="1">

**ファイルを開いたら、まず頭の説明書き（コメント）を読みます。**
画面側のファイルは全部、いちばん上に `====` で囲んだ説明書きがあります。
画面のファイルなら「概要（何の画面か）」「使用API（頼む窓口）」「画面URL（ページの住所）」「関連ファイル」が書いてあります。
49 の画面のファイルすべてに「画面URL」と「使用API」の行があるので、住所と窓口の対応は、ここを見ればすぐ分かります。

</div>

## 2. 入口と行き先の表（index.tsx）

### 2.1 住所を開いてから、画面が出るまで

ブラウザで `/member-list`（人員一覧のページの住所（URL））を開いた時に、何が起きているかを順に見ます。

<figure class="fig"><img src="assets/fig/05-2.svg" alt="ブラウザが住所を開くと、裏側が index.html を返し、index.tsx が画面を選び、その画面が窓口に頼み、返事の番号で表を描くかログインの画面へ移るかが決まる流れ"><figcaption><b>図 5-2</b>住所を開いてから画面が出るまで。ログインしているかは、画面が窓口に頼んだ時に分かる</figcaption></figure>

<div class="steps" markdown="1">

1. ブラウザが、裏側に `/member-list` を頼みます。
2. 裏側（Django（ジャンゴ。裏側を作るための、Python の道具一式の名前））は、住所が `/api/` や `/admin/` で始まらない時は、どの住所でも同じ `index.html` を返します（`hozen_another/urls.py` の最後の行。07 巻）。
3. `index.html` が `index.tsx` を読み込み、`index.tsx` の **行き先の表**（ルーティング）が、住所 `/member-list` に合う画面の部品 `MemberList` を選んで描きます。
4. `MemberList` は、描かれるとすぐ、裏側の **窓口**（API）`/api/member_list/` に「人員の一覧をください」と **頼み**（リクエスト）を送ります。
5. 裏側が **返事**（レスポンス）を返します。返事には **返事の番号**（ステータスコード）が付いていて、200 なら一覧を描き、401 ならログインの画面へ、403 ならメインメニューへ移ります（5.4）。

</div>

`index.html` の中は、ほとんど空です。

<div class="code-title">frontend/index.html（8〜12 行目）</div>

```html
    <body>
        <noscript>このアプリケーションを利用するにはJavaScriptを有効にしてください。</noscript>
        <div id="root"></div>
        <script type="module" src="/src/index.tsx"></script>
    </body>
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `<noscript>…</noscript>` | ブラウザで JavaScript が止められている時だけ出る文です |
| `<div id="root">` … | 空の入れ物です（開いてすぐ閉じていて、中身がありません）。React は、ここに画面を全部描きます |
| `<script type="module" src="/src/index.tsx">` | 画面側の入口 `index.tsx` を読み込みます。ここから全部が始まります |

</div>

`index.tsx` のいちばん下に、「入れ物 `root` に画面を描く」手順があります。

<div class="code-title">frontend/src/index.tsx（298〜308 行目）</div>

```tsx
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
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `ReactDOM.createRoot(document.getElementById('root') …)` | `index.html` の `<div id="root">` を、React が描く場所として決めます |
| `root.render( … )` | その場所に、かっこの中の物を描きます |
| `<React.StrictMode>` | 手元で動かす時だけ、まずい書き方を見つけるために余分に確かめてくれる包みです。本番の動きは変わりません |
| `<Router>` | ページの住所と画面を結びつける包みです。この中でないと、住所を読む道具が使えません |
| `<App />` | 2.2 で見る、行き先の表を持つ部品です |

</div>

<div class="box memo" markdown="1">

`<Router>` の正体は、React Router（リアクトルーター。住所に合わせて画面を切り替える、借りてきた部品の名前。`react-router-dom`）の `BrowserRouter` です。
`index.tsx` の 30 行目で `BrowserRouter as Router` と、短い別の名前を付けて借りてきています。

</div>

### 2.2 行き先の表を読む

`index.tsx` の真ん中に、住所と画面の対応の表があります。最初の所を見ます。

<div class="code-title">frontend/src/index.tsx（175〜183 行目）</div>

```tsx
  return (
    <Routes>
      {/* ===== メイン ===== */}
      {/* ログイン画面 */}
      <Route path="/login" element={<Login />} />
      {/* ヘルプ画面（パスワード認証後にデータ初期化ができる） */}
      <Route path="/help" element={<Help />} />
      {/* メインメニュー画面（トップページ） */}
      <Route path="/" element={<MainMenu />} />
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `<Routes>` 〜 `</Routes>` | 行き先の表です。この中の `<Route>` を上から見て、今の住所に合う 1 行の画面だけを描きます |
| `{/* ログイン画面 */}` | JSX の中の説明書きです。`{/*` と `*/}` で囲みます |
| `path="/login"` | 住所が `/login` の時に、の意味です |
| `element={<Login />}` | その時に描く画面の部品です。`Login` は 33 行目で `./MainPage/Login` から借りてきています |
| `path="/"` | 住所が `/` だけの時（いちばん上のページ）。メインメニューです |

</div>

番号の入る住所は、次のように書きます。人員の所を見ます。

<div class="code-title">frontend/src/index.tsx（229〜239 行目）</div>

```tsx
      {/* ===== 人員 ===== */}
      {/* 人員メニュー画面 */}
      <Route path="/member-menu" element={<MemberMenu />} />
      {/* 人員登録画面 */}
      <Route path="/member-new" element={<MemberNew />} />
      {/* 人員データ一覧画面 */}
      <Route path="/member-list" element={<MemberList />} />
      {/* 人員データ編集画面（:employee_no = 従業員番号） */}
      <Route path="/member-update/:employee_no" element={<MemberEdit />} />
      {/* 人員削除画面（:employee_no = 従業員番号） */}
      <Route path="/member-delete/:employee_no" element={<MemberDelete />} />
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `path="/member-update/:employee_no"` | `:` で始まる所は「ここには何かが入る」という印です。`/member-update/101` なら、`employee_no` に `101` が入ります |
| `element={<MemberEdit />}` | 人員の編集の画面です。入った番号は、画面の中で `useParams()` を使って受け取ります（4.5） |

</div>

全部の行き先を表にします。`index.tsx` の `<Route>` は **49 行** あり、画面のファイルの数と同じです。
「タブの題」は、ブラウザのタブに出る題（`- 業務工数システム` の前の所）です。

| 住所 | 画面（タブの題） ― ファイル（`src/` の中） |
|---|---|
| `/login` | ログイン ― `MainPage/Login.tsx` |
| `/help` | ヘルプ ― `MainPage/Help.tsx` |
| `/` | Main Menu ― `MainPage/MainMenu.tsx` |
| `/kosu-menu` | 工数Menu ― `KosuPage/KosuMenu.tsx` |
| `/kosu-new` | 工数入力 ― `KosuPage/KosuNew.tsx` |
| `/kosu-list` | 工数一覧 ― `KosuPage/KosuList.tsx` |
| `/kosu-update/:id` | 工数編集 ― `KosuPage/KosuEdit.tsx` |
| `/kosu-delete/:id` | 工数削除 ― `KosuPage/KosuDelete.tsx` |
| `/today-break-time` | 当日休憩時間変更 ― `KosuPage/TodayBreakTime.tsx` |
| `/break-time` | 休憩時間変更 ― `KosuPage/BreakTime.tsx` |
| `/kosu-calendar` | 勤務入力 ― `KosuPage/KosuCalendar.tsx` |
| `/kosu-total` | 工数集計 ― `KosuPage/KosuTotal.tsx` |
| `/def-menu` | 工数区分定義Menu ― `DefinitionPage/DefMenu.tsx` |
| `/def-search` | 工数区分定義切り替え ― `DefinitionPage/DefSearch.tsx` |
| `/def-new` | 工数区分定義登録 ― `DefinitionPage/DefNew.tsx` |
| `/def-list` | 工数区分定義一覧 ― `DefinitionPage/DefList.tsx` |
| `/def-update/:id` | 工数区分定義編集 ― `DefinitionPage/DefEdit.tsx` |
| `/def-delete/:id` | 工数区分定義削除 ― `DefinitionPage/DefDelete.tsx` |
| `/def-ver` | 工数区分定義切り替え ― `DefinitionPage/DefVer.tsx` |
| `/def-detail-new` | 作業詳細選択肢登録 ― `DefinitionPage/DefDetailNew.tsx` |
| `/def-detail-list` | 作業詳細選択肢一覧 ― `DefinitionPage/DefDetailList.tsx` |
| `/def-detail-update/:id` | 作業詳細選択肢編集 ― `DefinitionPage/DefDetailEdit.tsx` |
| `/def-detail-delete/:id` | 作業詳細選択肢削除 ― `DefinitionPage/DefDetailDelete.tsx` |
| `/member-menu` | 人員Menu ― `MemberPage/MemberMenu.tsx` |
| `/member-new` | 人員登録 ― `MemberPage/MemberNew.tsx` |
| `/member-list` | 人員一覧 ― `MemberPage/MemberList.tsx` |
| `/member-update/:employee_no` | 人員編集 ― `MemberPage/MemberEdit.tsx` |
| `/member-delete/:employee_no` | 人員削除 ― `MemberPage/MemberDelete.tsx` |
| `/team-menu` | 班員Menu ― `TeamPage/TeamMenu.tsx` |
| `/team-new` | 班員登録 ― `TeamPage/TeamNew.tsx` |
| `/team-list` | 班員工数履歴 ― `TeamPage/TeamList.tsx` |
| `/team-detail/:id` | 班員工数履歴詳細 ― `TeamPage/TeamDetail.tsx` |
| `/team-calendar` | 班員工数入力状況 ― `TeamPage/TeamCalendar.tsx` |
| `/team-overtime` | 班員残業 ― `TeamPage/TeamOverTime.tsx` |
| `/team-view` | ショップ単位工数入力状況 ― `TeamPage/TeamView.tsx` |
| `/inquir-menu` | 問い合わせMenu ― `InquirPage/InquirMenu.tsx` |
| `/inquir-new` | 問い合わせ ― `InquirPage/InquirNew.tsx` |
| `/inquir-list` | 問い合わせ履歴 ― `InquirPage/InquirList.tsx` |
| `/inquir-detail/:id` | 問い合わせ内容 ― `InquirPage/InquirDetail.tsx` |
| `/inquir-update/:id` | 問い合わせ編集 ― `InquirPage/InquirUpdate.tsx` |
| `/manager-menu` | 管理者Menu ― `AdministratorPage/AdministratorMenu.tsx` |
| `/manager-update` | 設定編集 ― `AdministratorPage/AdministratorUpdate.tsx` |
| `/manager-loading` | データ管理 ― `AdministratorPage/AdministratorLoading.tsx` |
| `/manager-kosu` | 全工数管理 ― `AdministratorPage/AdministratorKosuList.tsx` |
| `/manager-kosu-update/:id` | 全工数編集 ― `AdministratorPage/AdministratorKosuUpdate.tsx` |
| `/manager-task` | 「非同期タスクデータ管理」 ― `AdministratorPage/AdministratorTaskList.tsx` |
| `/manager-task-detail/:id` | 「非同期タスク詳細」 ― `AdministratorPage/AdministratorTaskDetail.tsx` |
| `/manager-history` | データ操作履歴一覧 ― `AdministratorPage/AdministratorHistoryList.tsx` |
| `/manager-history-detail/:id` | データ操作履歴詳細 ― `AdministratorPage/AdministratorHistoryDetail.tsx` |

<div class="box warn" markdown="1">

**住所の名前と、ファイルの名前がずれている所があります。**
編集の画面は、住所が `〜-update` で、ファイルは `〜Edit.tsx` です（例: `/kosu-update/:id` → `KosuEdit.tsx`）。
管理者の画面は、住所が `/manager-〜` で、ファイルは `Administrator〜.tsx` です。
また、`/def-search` と `/def-ver` は、どちらもタブの題が「工数区分定義切り替え」です（`index.tsx` の 127 行目と 132 行目）。
迷ったら、この表か `index.tsx` の `<Route>` の行で確かめます。

</div>

<div class="box memo" markdown="1">

行き先の表には、「どれにも合わない時」の行（`path="*"`）がありません。
そのため、表に無い住所（たとえば `/abc`）を開くと、裏側は `index.html` を返しますが、React は何も描かず、白い画面になります。
メニューのボタンから移る時には起きないので、今は困っていません。

</div>

### 2.3 住所が変わった時にしていること

`index.tsx` の `App` という部品は、住所が変わるたびに 1 つだけ仕事をしています。ブラウザのタブの題を変えることです。

<div class="code-title">frontend/src/index.tsx（103〜118 行目）</div>

```tsx
const App: React.FC = () => {
  const location = useLocation(); // 現在の画面URL情報（pathname に "/kosu-list" などが入る）

  // ---------- 副作用（useEffect） ----------

  // 画面URL（location）が変わったとき: ブラウザのタブに表示するタイトルを、その画面用に切り替える
  React.useEffect(() => {
    // 画面URL → タブのタイトル の対応表
    //   ※location.pathname には "/kosu-update/12" のように実際の値が入るため、
    //     ":id" や ":employee_no" を含むキーとは一致せず、それらの画面では下の既定タイトルになる
    const routeTitles: { [key: string]: string } = {
      "/login": "ログイン - 業務工数システム",
      "/help": "ヘルプ - 業務工数システム",
      "/": "Main Menu - 業務工数システム",
      "/kosu-menu": "工数Menu - 業務工数システム",
      "/kosu-new": "工数入力 - 業務工数システム",
```

<div class="code-title">frontend/src/index.tsx（165〜168 行目）</div>

```tsx
    // URLに基づいてタイトルを設定
    //   対応表に無いURLの場合は「業務工数システム」だけを表示する
    document.title = routeTitles[location.pathname] || "業務工数システム";
  }, [location]);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const App: React.FC = () => {` | `App` という名前の画面の部品を作ります。`React.FC` は「React の画面の部品」という値の種類です |
| `const location = useLocation();` | 今のページの住所を受け取ります。`location.pathname` に `/kosu-list` などが入ります |
| `React.useEffect(() => { … }, [location]);` | 住所（`location`）が変わるたびに、中の手順を動かします（4.2） |
| `const routeTitles = { "/login": "ログイン - 業務工数システム", … }` | 住所とタブの題の対応の、ひとまとめの値です |
| `document.title = routeTitles[location.pathname] …` | 対応の表から今の住所の題を探して、タブに出します |

</div>

167 行目の縦の線 2 本（`||`）は、「左の値が無ければ、右の値を使う」という意味です。
対応の表に無い住所の時は、右の「業務工数システム」だけをタブに出します。

ここで大事なのは、**`index.tsx` は、ログインしているかを確かめていない** ことです。
住所が変わった時に `index.tsx` がするのは、タブの題を変えることだけです。

では、ログインしていない人が、いきなり `/kosu-list` を開いたらどうなるでしょう。

<div class="steps" markdown="1">

1. 裏側は、ほかの住所と同じく `index.html` を返します。
2. 行き先の表が `KosuList` を選び、描き始めます。最初は「読み込み中」の絵が出ます。
3. `KosuList` が、窓口 `/api/kosu_list/` に頼みます。
4. 裏側は、ログインの覚え書き（セッション）にログインした人がいないので、返事の番号 **401** を返します（`kosu/permissions.py`。07 巻）。
5. `KosuList` は 401 を受けて、`navigate("/login")` でログインの画面へ移ります（5.4）。

</div>

つまり、**ログインの確かめは、49 の画面がそれぞれ、自分の窓口に頼んだ時の返事で行っています。**
新しい画面を足す時も、開いた時に窓口へ頼み、401 ならログインの画面へ移る書き方を、必ず入れます（9.4）。

<div class="box memo" markdown="1">

タブの題の表には `"/kosu-update/:id"` のように `:id` の入った住所も書いてありますが、本当の住所は `/kosu-update/12` のように番号が入るので、表の文字と一致しません。
そのため、番号の入る画面では、タブの題は「業務工数システム」だけになります。
このことは、`index.tsx` の 111〜112 行目の説明書きにも書いてあります。

</div>

## 3. 画面の部品

### 3.1 1 つの .tsx が 1 つの部品

画面側では、**1 つの `.tsx` のファイルに、1 つの画面の部品** を書きます。
どのファイルも、上から次の順に並んでいます。この順を覚えておくと、初めてのファイルでも、どこに何があるかが分かります。

| 順 | まとまり | 説明書きの見出し |
|---|---|---|
| 1 | 頭の説明書き（何の画面か・窓口・住所） | `ファイル名 :` など |
| 2 | 借りてくる（ほかのファイルや部品を、このファイルで使えるようにする。周りでは「インポート」） | `インポート` |
| 3 | 値の種類の決まり（受け取るデータの形） | `型定義` |
| 4 | 部品の本体（覚える値 → 読み込み → ボタンを押した時 → 画面を描く） | `コンポーネント本体` |
| 5 | 外に出す（ほかのファイルから借りられるようにする。周りでは「エクスポート」） | `エクスポート` |

いちばん短い画面の 1 つ、人員メニューの画面（`MemberPage/MemberMenu.tsx`、106 行）で見てみます。
まず、借りてくる所です。

<div class="code-title">frontend/src/MemberPage/MemberMenu.tsx（21〜26 行目）</div>

```tsx
import React, { useState, useEffect } from "react";
import api from "../api/axios"; // 共通設定済みのaxiosインスタンス（API通信用）
import axios from "axios"; // エラー判定（axios.isAxiosError）にだけ使用
import { useNavigate, Link } from "react-router-dom";
import Loading from "../Components/Loading"; // 読み込み中の表示
import styles from "../styles/MemberPage/MemberMenu.module.css";
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `import React, { useState, useEffect } from "react";` | React と、決まった道具 `useState`・`useEffect` を借りてきます（4 で見る） |
| `import api from "../api/axios";` | 窓口に頼む道具 `api` を借りてきます。`../` は「1 つ上のフォルダ」です。`MemberPage/` から 1 つ上の `src/` に上がり、`api/axios.ts` を指します（`.ts` は書かなくてよい） |
| `import axios from "axios";` | 借りてきた部品 axios（アクシオス。裏側に頼みを送るための部品の名前）そのものです。この画面では、エラーが窓口の返事かどうかを見分けるのにだけ使います |
| `import { useNavigate, Link } from "react-router-dom";` | React Router から、ページを移る道具 `useNavigate` と、押すと移るリンク `Link` を借りてきます |
| `import Loading from "../Components/Loading";` | 共通の部品「読み込み中の絵」を借りてきます |
| `import styles from "../styles/…/MemberMenu.module.css";` | この画面だけの見た目のファイルを `styles` という名前で借りてきます（3.4） |

</div>

次に、部品の本体の始まりです。

<div class="code-title">frontend/src/MemberPage/MemberMenu.tsx（40〜44 行目）</div>

```tsx
const MemberMenu: React.FC = () => {
  // ---------- state（画面の状態） ----------
  const [loading, setLoading] = useState<boolean>(true); // 読み込み中かどうか（true の間はローディング表示）
  const [error, setError] = useState<string | null>(null); // エラーメッセージ（null ならエラーなし）
  const navigate = useNavigate(); // 画面遷移用の関数
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const MemberMenu: React.FC = () => {` | `MemberMenu` という画面の部品を作ります。最後の `};`（101 行目）までが本体です |
| `const [loading, setLoading] = useState<boolean>(true);` | 画面が覚えている値「読み込み中か」を作ります。最初は `true`（読み込み中）です（4.1） |
| `const [error, setError] = useState<string | null>(null);` | 画面が覚えている値「エラーの文」です。最初は `null`（何も無い）です |
| `const navigate = useNavigate();` | ページを移る道具を受け取ります（4.4） |

</div>

本体の終わりには、画面を描く所があります。

<div class="code-title">frontend/src/MemberPage/MemberMenu.tsx（80〜101 行目）</div>

```tsx
  // ---------- 描画（JSX） ----------

  // 読み込み中はローディング表示だけを出す
  if (loading) return <div><Loading isLoading={loading} /></div>;
  // エラー発生時はエラーメッセージだけを出す
  if (error) return <div>Error: {error}</div>;

  return (
    <div className={styles["menu-wrapper"]}>
      {/* 画面タイトル */}
      <h1 className={styles["h1-collar"]}>人員MENU</h1>
      {/* メインメニュー画面へ戻るリンク */}
      <nav className={styles["member-nav"]}>
        <Link to="/">メインMENU</Link>
      </nav>
      {/* 人員登録画面へのボタン */}
      <Link to="/member-new" className={styles["member-button1"]}>人員登録</Link>
      {/* 人員一覧画面へのボタン */}
      <Link to="/member-list" className={styles["member-button2"]}>人員一覧</Link>
    </div>
  );
};
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `if (loading) return <div><Loading isLoading={loading} />…` | 読み込み中なら、読み込み中の絵だけを描いて、ここで終わります。`return` の後ろは描かれません |
| `if (error) return <div>Error: {error}…` | エラーの文があれば、それだけを描いて終わります |
| `return ( … );` | どちらでもなければ、かっこの中の画面を描きます |
| `<div className={styles["menu-wrapper"]}>` | 見た目の名札 `menu-wrapper` を付けた箱です。名札の見た目は `MemberMenu.module.css` に書いてあります |
| `<h1 …>人員MENU</h1>` | 画面の見出しです。画面に出る文字は、ここをそのまま書き換えれば変わります（9.1） |
| `<Link to="/member-new" …>人員登録</Link>` | 押すと `/member-new`（人員登録の画面）へ移るボタンです。見た目はボタンですが、中身はリンクです |

</div>

いちばん下で、作った部品を外に出します。

<div class="code-title">frontend/src/MemberPage/MemberMenu.tsx（103〜106 行目）</div>

```tsx
// ============================================================
// エクスポート
// ============================================================
export default MemberMenu;
```

`export default MemberMenu;` の 1 行があるので、`index.tsx` の 59 行目で `import MemberMenu from './MemberPage/MemberMenu';` と借りてこられます。
この行を消すと、`index.tsx` から見えなくなり、組み立てが失敗します。

<div class="box tip" markdown="1">

**`<Link>` と、ふつうのリンク `<a href>` の違い。**
`<Link to="…">` は、ページを読み込み直さずに、React が画面だけを描き替えます。
`<a href="…">` だと、ブラウザが裏側から `index.html` を取り直すところから始めるので、遅くなります。
画面の中で、このアプリの別の画面へ移る時は、`<Link>` を使います。

</div>

### 3.2 部品が部品を使う

画面の部品は、`Components/` にある共通の部品を借りてきて、自分の中に置きます。
人員一覧の画面（`MemberList.tsx`）は、共通の部品を 4 つ使っています。

<figure class="fig"><img src="assets/fig/05-3.svg" alt="人員一覧の画面 MemberList が、ShopSelect・TableContainer・Pagination・Loading の 4 つの部品に値を渡し、ShopSelect と Pagination は押された時に親へ知らせる"><figcaption><b>図 5-3</b>人員一覧の画面（親）と、中で使う部品（子）。親が値を渡し、子は押された時に親へ知らせる</figcaption></figure>

`Components/` の 16 の部品と、使っている画面は次のとおりです（借りてくる行を数えて確かめた物です）。

| 部品（`Components/` の中） | 何をする部品か | 使っている画面 |
|---|---|---|
| `Loading.tsx` | 読み込み中の絵（揺れるヘルメットと「Loading...」） | ログインとヘルプ以外の 47 の画面 |
| `Pagination.tsx` | 一覧の下の「最初・前・次・最後」のボタン | 一覧の画面 9 つ（下の注） |
| `TableContainer.tsx` | 一覧の表の外枠。画面の高さに合わせ、はみ出した分は枠の中で動かして見る | 一覧の画面 9 つ（下の注） |
| `ShopSelect.tsx` | ショップを選ぶ欄 | 人員登録・人員編集・人員一覧・班員登録・ショップ単位工数入力状況・全工数管理 |
| `TyokuSelect.tsx` | 直を選ぶ欄（画面には「1直」「常昼」など、値は "1"〜"6"） | 工数入力・工数編集・勤務入力・全工数管理・全工数編集 |
| `WorkSelect.tsx` | 就業形態（出勤・休出・年休など）を選ぶ欄 | 工数入力・工数編集・勤務入力・全工数管理・全工数編集 |
| `DefSelect.tsx` | 工数区分を選ぶ欄 | 工数入力・工数編集 |
| `DefVersionSelect.tsx` | 工数区分定義 Ver を選ぶ欄 | 工数区分定義切り替え（`DefVer`）・全工数編集 |
| `ItemSelect.tsx` | 問い合わせの内容（要望・不具合・問い合わせ）を選ぶ欄 | 問い合わせ・問い合わせ編集・問い合わせ履歴 |
| `ContentSelect.tsx` | `ItemSelect` と同じ選択肢の欄 | どの画面も使っていない（自動の確かめだけがある） |
| `JudgementSelect.tsx` | 工数入力の OK / NG を選ぶ欄 | 全工数管理 |
| `TeamMemberSelect.tsx` | 人を 1 人選ぶ欄（「従業員番号 - 氏名」） | 班員登録・班員工数履歴・問い合わせ履歴・全工数管理 |
| `KosuDisplay.tsx` | 1 日の工数を「作業時間・作業内容・作業詳細」の表にする | 工数入力・工数削除・班員工数履歴詳細 |
| `KosuBarChart.tsx` | 1 日の工数を、工数区分ごとに色分けした帯のグラフにする（8.1） | 工数入力・工数編集・工数削除・班員工数履歴詳細 |
| `DefTable.tsx` | グラフの色と工数区分名の対応 | 工数入力・工数編集・工数削除・班員工数履歴詳細 |
| `LogConsole.tsx` | 裏側の動いた記録（`web_console.log`）を 5 秒ごとに取り直して出す | メインメニュー・設定編集（設定で表示を ON にした時だけ） |

注: 一覧の画面 9 つは、工数一覧・人員一覧・班員工数履歴・工数区分定義一覧・作業詳細選択肢一覧・問い合わせ履歴・全工数管理・「非同期タスクデータ管理」・データ操作履歴一覧です。

<div class="box warn" markdown="1">

**共通の部品を直すと、使っている画面が全部変わります。**
たとえば `ShopSelect.tsx` の選択肢を 1 つ足すと、上の表の 6 つの画面が全部変わります。
直したら、表の画面を全部開いて確かめ、`tests/Components/` の同じ名前の自動の確かめも流します（12 巻）。
ショップの選択肢は、裏側の人員の表の形の決まり（`kosu/models.py` の `shop_list`）とそろえる必要もあります（08 巻）。

</div>

### 3.3 部品に渡す値

親の部品が子の部品に渡す値を、この資料では **部品に渡す値**（props）と呼びます。
骨組みの名札に値を書くのと同じ形で、`<ShopSelect value={searchShop} />` のように渡します。

子の部品の側では、「どんな値を受け取るか」を、値の種類の決まり（`interface`）で先に書いておきます。
`ShopSelect.tsx` を見ます。

<div class="code-title">frontend/src/Components/ShopSelect.tsx（30〜36 行目）</div>

```tsx
/** ShopSelect が親コンポーネントから受け取る props（部品に渡す設定値） */
interface ShopSelectProps {
  id?: string; // select要素の id 属性（label の htmlFor と対応させる。省略時は "shop"）
  value: string; // 現在選択されているショップ（"" なら未選択）
  onChange: (event: React.ChangeEvent<HTMLSelectElement>) => void; // 選択が変わったときに呼ばれる親側の関数
  name?: string; // select要素の name 属性（省略時は "shop"）
}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `interface ShopSelectProps { … }` | `ShopSelect` が受け取る値の一覧です。ここに無い名前の値は渡せません（渡すと、組み立ての時の確かめで止まります） |
| `id?: string;` | 名前の後ろの `?` は「渡さなくてもよい」という印です |
| `value: string;` | 今選ばれているショップです。`?` が無いので、必ず渡します |
| `onChange: (event: …) => void;` | 選び直された時に呼ぶ、親の側の手順のまとまり（関数）です。値ではなく「手順」を渡せるのが大事な所です |

</div>

<div class="code-title">frontend/src/Components/ShopSelect.tsx（76〜91 行目）</div>

```tsx
const ShopSelect: React.FC<ShopSelectProps> = ({
  value,
  onChange,
  // 以下2つは省略可能。省略されたときは右辺の値が使われる
  name = "shop",
  id = "shop",
}) => (
  <select id={id} name={name} value={value} onChange={onChange} className={styles["form-width"]}>
    {/* 選択肢を1件ずつ option 要素として表示（key には一意な value を使う） */}
    {shopOptions.map((option) => (
      <option key={option.value} value={option.value}>
        {option.label}
      </option>
    ))}
  </select>
);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `({ value, onChange, name = "shop", id = "shop" }) =>` | 受け取った値を、名前ごとに取り出します。`name = "shop"` は「渡されなかったら `"shop"` を使う」という意味です |
| `<select … value={value} onChange={onChange}>` | 選ぶ欄です。今の値は親からもらった `value`、選び直されたら親の `onChange` を呼びます |
| `shopOptions.map((option) => ( <option …> ))` | 選択肢の並び（45〜60 行目の `shopOptions`）を 1 つずつ `<option>` に変えて並べます。`map` は「並びの 1 つずつに同じことをして、新しい並びを作る」手順です |
| `key={option.value}` | 並べた 1 つ 1 つに付ける、重ならない名札です。React が描き直す時の目印にします。並べる時は必ず付けます |

</div>

`ShopSelect` 自身は、選ばれている値を覚えていません。覚えているのは親です。
人員一覧の画面では、次のように渡しています。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（196〜204 行目）</div>

```tsx
          {/* ショップのプルダウン（「---」＝空文字は絞り込みなし） */}
          <label>
            ショップ：
            <ShopSelect
              name="shopFilter"
              value={searchShop}
              onChange={(e) => setSearchShop(e.target.value)}
            />
          </label>
```

選び直されると、`onChange` に渡した手順 `(e) => setSearchShop(e.target.value)` が呼ばれ、親の覚えている値 `searchShop` が変わります。
`searchShop` が変わると、React が親を描き直し、新しい `value` が `ShopSelect` に渡ります。
**「値は親が持ち、子は見せるだけ。子は、押された時に親の手順を呼んで知らせる」** のが、React の部品の基本の形です。

ページを切り替えるボタン（`Pagination.tsx`）も、同じ形です。

<div class="code-title">frontend/src/Components/Pagination.tsx（34〜40 行目）</div>

```tsx
interface PaginationProps {
  currentPage: number; // 現在表示しているページ番号（1始まり）
  totalPages: number; // 総ページ数
  setCurrentPage: (page: number) => void; // ページ番号を変更する親側の関数（通常は useState の更新関数をそのまま渡す）
  buttonColor?: string; // ボタンの背景色（例: "#0ff"）。省略時は白（"#fff"）
  hoverColor?: string; // マウスを乗せたときのボタンの背景色。省略時は白（"#fff"）
}
```

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（266〜273 行目）</div>

```tsx
            {/* ページ切り替えボタン（押すと currentPage が変わり、useEffect で再取得される） */}
            <Pagination
              currentPage={currentPage}
              totalPages={totalPages}
              setCurrentPage={setCurrentPage}
              buttonColor="#ffd700"
              hoverColor="#ffa500"
            />
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `setCurrentPage: (page: number) => void;` | ページの番号を変える、親の手順を受け取ります |
| `buttonColor?: string;` | ボタンの色。渡さなければ白（`"#fff"`）になります（59 行目） |
| `setCurrentPage={setCurrentPage}` | 親は、自分の覚えている値を変える手順を、そのまま渡しています |
| `buttonColor="#ffd700"` | 人員の画面は黄色のボタンにしています。文字の値は `"…"` で、それ以外の値は `{…}` で渡します |

</div>

「次」を押すと、`Pagination` の中の `handleNextPage`（69〜71 行目）が `setCurrentPage(currentPage + 1)` を呼びます。
これで親の `currentPage` が変わり、親が一覧を読み込み直します（6 で通して見ます）。

### 3.4 見た目のファイル

見た目の決まり（CSS）は、2 種類のファイルに分かれています。

| ファイル | 効く所 | 画面のファイルでの書き方 |
|---|---|---|
| `styles/global.css` | 全部の画面（`index.tsx` の 31 行目で借りてくる） | `className="yellow_button"`（名札の文字をそのまま書く） |
| `styles/<フォルダ>/<名前>.module.css` | その画面だけ | `import styles from "…";` で借りてきて、`className={styles["名札"]}` |

`〜.module.css` の名札は、その画面の中だけで効きます。
別の画面に同じ `h1-collar` という名札があっても、混ざりません。
そのため、画面ごとに安心して同じ名札の名前を使えます。

`global.css` には、画面の系統ごとに色を変えたボタンの名札があります。

<div class="code-title">frontend/src/styles/global.css（8〜18 行目）</div>

```css
 * 共通クラス : 以下のボタン用クラスは TSX 側で className="light_blue_button" のように
 *              文字列で直接指定して使う（系統ごとにボタンの色を変えている）。
 *   - blue_button       : メインメニュー・ログイン画面（MainPage/MainMenu.tsx, Login.tsx）、工数編集画面（KosuPage/KosuEdit.tsx）
 *   - yellow_button     : 人員系画面（MemberPage/MemberList・MemberNew・MemberEdit・MemberDelete.tsx）
 *   - green_button      : 工数区分定義系画面（DefinitionPage/DefNew・DefEdit・DefDelete・DefVer・
 *                         DefDetailNew・DefDetailList・DefDetailEdit・DefDetailDelete.tsx）、工数入力画面（KosuPage/KosuNew.tsx）
 *   - light_blue_button : 工数系画面（KosuPage/KosuNew・KosuEdit・KosuList・KosuDelete・KosuCalendar・
 *                         BreakTime・TodayBreakTime.tsx）
 *   - orange_button     : 班員系画面（TeamPage/TeamNew・TeamList・TeamCalendar・TeamView.tsx）
 *   - pink_button       : 問い合わせ系画面（InquirPage/InquirNew・InquirList・InquirDetail・InquirUpdate.tsx）
 *   - gray_button       : 管理者系画面（AdministratorPage/ 配下の各画面）、ヘルプ画面（MainPage/Help.tsx）
```

画面の系統ごとに、ボタンと見出しの色がそろえてあります（人員は黄、工数は水色、工数区分定義は緑、班員はオレンジ、問い合わせはピンク、管理者は灰色）。
新しい画面を足す時は、同じ系統の名札を使うと、色がそろいます。
見た目の決まりの書き方は、03 巻「画面の骨組みと見た目」で見ました。

<div class="box memo" markdown="1">

いくつかの画面では、`style={{ color: "red" }}` のように、画面のファイルの中に直接見た目を書いている所があります（工数入力の画面のエラーの枠や、OK / NG の色など）。
見た目を探す時は、`〜.module.css` だけでなく、画面のファイルの中の `style={{` も探します。

</div>

## 4. 決まった道具（use で始まる物）

React には、画面の部品の中で使う、`use` で始まる **決まった道具**（フック）がいくつかあります。
このアプリでよく使う物を、本物の例で見ます。

| 道具 | 何をするか | 使っている画面のファイルの数 |
|---|---|---|
| `useState` | 画面が覚えている値を作る | ほぼ全部 |
| `useEffect` | 画面が出た時・値が変わった時に、決まった手順を動かす | ほぼ全部 |
| `useNavigate` | 手順の中から、ほかのページへ移る | 49（画面のファイル全部） |
| `useParams` | 住所の中の番号を受け取る | 15 |
| `useCallback` | 手順のまとまりを取っておき、作り直しを減らす | 18 |
| `useRef` | 画面の中の実物（見出しや表）を指す札を作る・描き直しの要らない値を覚える | 23 |
| `useLocation` | 今のページの住所と、移る時に渡された値を読む | `index.tsx` と班員メニューなど |

（`useState`・`useEffect` 以外の数は、`Components/` を除いた画面のファイルを数えた物です。）

### 4.1 画面が覚えている値（useState）

**画面が覚えている値**（state）は、`useState` で作ります。
ログインの画面（`MainPage/Login.tsx`）は、2 つだけ覚えています。

<div class="code-title">frontend/src/MainPage/Login.tsx（45〜47 行目）</div>

```tsx
  const [employee_no, setNumber] = useState<string>(""); // 入力中の従業員番号（入力欄の値なので文字列で保持）
  const [errorMessage, setErrorMessage] = useState<string>(""); // ログイン失敗時のエラーメッセージ（空文字なら非表示）
  const navigate = useNavigate(); // 画面遷移用の関数
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const [employee_no, setNumber] = useState<string>("");` | 覚えている値 `employee_no` と、それを変える手順 `setNumber` を、組で作ります。最初の値は `""`（空の文字）です |
| `<string>` | 覚える値の種類です。ここでは文字です |
| `const [errorMessage, setErrorMessage] = useState<string>("");` | ログインに失敗した時の文です。空なら何も出しません |

</div>

入力欄と、覚えている値は、次のように結びつけます。

<div class="code-title">frontend/src/MainPage/Login.tsx（114〜125 行目）</div>

```tsx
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
| `value={employee_no}` | 入力欄に出す文字は、いつも覚えている値です |
| `onChange={(e) => { … }}` | 1 文字打つたびに呼ばれる手順です |
| `const value = e.target.value;` | 今、入力欄に入っている文字を受け取ります |
| `setNumber(…)` | 覚えている値を、その文字に変えます。変わると React が描き直し、入力欄に新しい文字が出ます |
| `required` | 空のままでは送れない、というブラウザの決まりです |

</div>

<div class="box warn" markdown="1">

**覚えている値は、必ず `set〜` の手順で変えます。**
`employee_no = "123"` のように直接書き換えても、React は気づかず、画面は描き直されません。
また、`set〜` を呼んだ直後の行では、まだ古い値が見えます。新しい値は、次に描き直された時から使えます。

</div>

### 4.2 読み込んだ時に動く手順（useEffect）

`useEffect` は、「画面が出た時」や「ある値が変わった時」に、決まった手順を動かす道具です。
窓口からデータを読むのは、ほとんどこの中です。人員メニューの画面を見ます。

<div class="code-title">frontend/src/MemberPage/MemberMenu.tsx（49〜78 行目）</div>

```tsx
  useEffect(() => {
    /**
     * 人員メニューAPIを呼び出し、利用可否を確認する。
     *
     * 401（未ログイン・定義Ver未選択）ならログイン画面へ、403（権限なし）ならメニューへ遷移する。
     *
     * @returns なし（エラー時は error の state に反映）
     */
    const fetchMemberMenu = async () => {
      try {
        // GET /api/member_menu/ : 権限ありのログイン者かを確認（レスポンスの中身は使わない）
        await api.get("/api/member_menu/");
      } catch (err) {
        // サーバーからの応答があるエラー: ステータスコードで処理を分ける
        if (axios.isAxiosError(err)) {
          // 401: 未ログイン、または工数区分定義Verが未選択 → ログイン画面へ
          if (err.response?.status === 401) navigate("/login");
          // 403: 権限なし（人員の「権限」が付いていない） → メインメニューへ
          else if (err.response?.status === 403) navigate("/");
          // その他: サーバーが返したメッセージを表示
          else setError(err.response?.data.message);
        } else setError("不明なエラーが発生しました。IT担当者に連絡してください。"); // 通信以外の予期しないエラー
      } finally {
        // 成功・失敗どちらでも読み込み中表示を終了する
        setLoading(false);
      }
    };

    fetchMemberMenu();
  }, [navigate]);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `useEffect(() => { … }, [navigate]);` | 画面が出た直後に、中の手順を 1 回動かします。後ろの `[navigate]` は「見張る値の並び」で、この値が変わった時にも動かし直します。`navigate` はふつう変わらないので、実際は 1 回だけです |
| `const fetchMemberMenu = async () => { … };` | 窓口に頼む手順のまとまりを作ります。`async` は「中で返事を待つ（`await`）ことがある」という印です |
| `await api.get("/api/member_menu/");` | 窓口に頼み、返事が来るまで待ちます。この画面は返事の中身を使わず、「この画面を使ってよいか」だけを確かめています |
| `try { … } catch (err) { … }` | `try` の中でエラーが起きたら、`catch` の中へ飛びます。窓口が 401 や 403 を返した時は、ここに来ます（5.4） |
| `finally { setLoading(false); }` | うまくいっても、いかなくても、最後に必ず「読み込み中」を終わらせます |
| `fetchMemberMenu();` | 作った手順を、ここで呼びます |

</div>

見張る値の並びの書き方で、動く時が変わります。

| 書き方 | 動く時 | 例 |
|---|---|---|
| `useEffect(() => { … }, []);` | 画面が出た時の 1 回だけ | メインメニューの、別のタブの変化を見張る仕掛け |
| `useEffect(() => { … }, [currentPage, fetchData]);` | 画面が出た時と、並びの値のどれかが変わった時 | 人員一覧の読み込み（6.4） |
| `useEffect(() => { … });`（並びを書かない） | 描き直すたびに毎回 | このアプリでは使っていない |

`useEffect` の中で `return () => { … };` と書くと、その手順は「画面から消える時（または動かし直す前）の後片付け」になります。
読み込み中の絵（`Loading.tsx`）は、時計の後片付けをしています。

<div class="code-title">frontend/src/Components/Loading.tsx（53〜62 行目）</div>

```tsx
  // isLoading が変わったとき: 読み込みが終わっていれば、1秒後に描画をやめるタイマーを開始する
  useEffect(() => {
    if (!isLoading) {
      // ローディング終了後にフェードアウトを開始
      const timeout = setTimeout(() => {
        setShouldRender(false); // 完全にレンダリングを停止
      }, 1000); // CSSトランジションと同期（1秒）。Loading.module.css の transition: opacity 1s と同じ長さ
      return () => clearTimeout(timeout); // コンポーネントアンマウント時にクリーンアップ（タイマーを止める）
    }
  }, [isLoading]);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `if (!isLoading) {` | 読み込みが終わっていたら、の意味です（`!` は「〜でない」） |
| `setTimeout(() => { … }, 1000);` | 1000 ミリ秒（1 秒）後に、中の手順を 1 回動かす時計を仕掛けます。絵が 1 秒かけて薄くなるのに合わせてあります |
| `setShouldRender(false);` | 1 秒後に、絵をすっかり消します |
| `return () => clearTimeout(timeout);` | 後片付け。1 秒たつ前に画面が消えたら、時計を止めます |

</div>

### 4.3 手順を取っておく（useCallback）

`useCallback` は、手順のまとまりを取っておき、見張る値が変わった時だけ作り直す道具です。
人員一覧の画面の、一覧を読む手順 `fetchData` に使われています（`MemberList.tsx` の 85 行目と 126 行目）。

```tsx
const fetchData = useCallback(async () => {
  // …一覧を読む手順…
}, [currentPage, navigate, currentFilterNumber, currentFilterShop]);
```

これは、本物を短くした見本です（中身は 6.4 で、本物で読みます）。
後ろの並びのどれか（ページの番号・検索の条件）が変わった時だけ、`fetchData` が新しく作り直されます。
`fetchData` を見張っている `useEffect` は、作り直されたことに気づいて、一覧を読み直します。
「条件が変わったら読み直す」を、この 2 つの道具の組で作っています。

### 4.4 ページを移る（useNavigate）

`useNavigate` は、ボタンを押した後の手順の中など、コードの中からほかのページへ移るための道具です。

<div class="code-title">frontend/src/MainPage/Login.tsx（68〜78 行目）</div>

```tsx
    try {
      // POST /api/login/ : 従業員番号でログイン（サーバー側の人員データと照合するため数値に変換して送る）
      const response = await api.post("/api/login/", { employee_no: Number(employee_no) });
      const data = response.data;
      // ログイン成功: メインメニューへ遷移
      if (data.status === "success") {
        navigate("/");
      // 200 で返ったが成功でない場合: サーバーのメッセージ（なければ固定文言）を表示
      } else {
        setErrorMessage(data.message || "サーバーエラーが発生しました。");
      }
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `await api.post("/api/login/", { employee_no: Number(employee_no) });` | 窓口 `/api/login/` に、従業員番号を送ります。入力欄の値は文字なので、`Number(…)` で数に変えています |
| `if (data.status === "success") {` | 返事の中の `status` が `"success"` なら、の意味です |
| `navigate("/");` | メインメニュー（住所 `/`）へ移ります |
| `setErrorMessage(data.message || "サーバーエラーが発生しました。");` | そうでなければ、返事の文（無ければ決まった文）を出します |

</div>

押すとすぐ移るだけなら `<Link to="…">`（3.1）、窓口の返事を見てから移るなら `navigate("…")`、と使い分けます。
`navigate` は、49 の画面のファイル全部で、401 の時にログインの画面へ移るのに使われています（5.4）。

<div class="box memo" markdown="1">

ログインの画面は、従業員番号だけで入れます（合言葉のような、本人しか知らない文字はありません）。
この決まりについては、15 巻の S-6 に、困ることと直し方がまとめてあります。

</div>

### 4.5 住所の中の番号を受け取る（useParams）

行き先の表で `path="/member-delete/:employee_no"` と書いた画面は、`useParams` で、住所の中の番号を受け取ります。
人員削除の画面（`MemberPage/MemberDelete.tsx`）を見ます。

<div class="code-title">frontend/src/MemberPage/MemberDelete.tsx（58〜60 行目）</div>

```tsx
  const navigate = useNavigate(); // 画面遷移用の関数
  const { employee_no } = useParams<{ employee_no: string }>(); // URLの :employee_no 部分（削除対象の従業員番号。文字列）
  const employeeNo = Number(employee_no); // URLの従業員番号を数値に変換したもの（APIのURLに使う）
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const { employee_no } = useParams<{ employee_no: string }>();` | 住所の `:employee_no` の所に入っていた文字を受け取ります。`/member-delete/101` なら `"101"` です |
| `const employeeNo = Number(employee_no);` | 受け取るのはいつも文字なので、数に変えます |

</div>

`useParams` の名前（ここでは `employee_no`）は、`index.tsx` の `path` に書いた `:` の後ろの名前と、同じにしなければいけません。
人員の画面は `:employee_no`、そのほかの画面はほとんど `:id` です。

### 4.6 画面の中の実物を指す札（useRef）

`useRef` で作った札を `ref={…}` で骨組みに付けると、描かれた後の実物の大きさなどを測れます。
人員一覧の画面は、見出しと検索欄に札を付けています。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（70〜72 行目）</div>

```tsx
  // 表の高さ計算用に、検索欄と見出しのDOM要素を参照する（TableContainer に渡す）
  const searchBarRef = useRef<HTMLDivElement>(null);
  const headerRef = useRef<HTMLHeadingElement>(null);
```

この 2 つの札は、表の外枠 `TableContainer` に渡されます（3.2 の図）。
`TableContainer` は、札が指す見出しと検索欄の高さを測り、「ブラウザの高さ − 検索欄 − 見出し − 40」を表の高さの上限にしています（`TableContainer.tsx` の 75〜89 行目）。
`useRef` の札は、中身が変わっても描き直しが起きないので、「覚えておきたいが、画面には関係ない値」にも使われます（工数入力の画面の、前の直と就業日。7.3）。

### 4.7 移る時に値を渡す（useLocation）

`navigate` は、移る先に値を渡すこともできます。
班員の画面のいくつかは、班員がまだ登録されていない時（返事の番号 400）に、班員メニューへ戻し、文を渡しています。

<div class="code-title">frontend/src/TeamPage/TeamList.tsx（200〜202 行目）</div>

```tsx
        // 400: 班員が未登録 → 班員メニューへ戻し、サーバーのメッセージを表示してもらう
        else if (err.response?.status === 400)
          navigate("/team-menu", { state: { errorMessage: err.response?.data.message } });
```

受け取る側の班員メニュー（`TeamPage/TeamMenu.tsx`）は、`useLocation` で、渡された文を読みます。

<div class="code-title">frontend/src/TeamPage/TeamMenu.tsx（56〜59 行目）</div>

```tsx
  const location = useLocation(); // 現在のURL情報（遷移元から渡された state を読むために使う）
  // 他の班員画面（班員工数履歴・班員工数入力状況・班員残業）から遷移時に渡されたエラーメッセージ
  // （例: 班員が未登録のとき「班員情報を登録してください。」が渡される）
  const redirectedError = location.state?.errorMessage
```

`location.state?.errorMessage` の `?.` は、「`state` が無ければ、止まらずに『無し』にする」という書き方です。
メニューから直接開いた時は、渡された値が無いので、何も出ません。

## 5. 窓口に頼む（src/api/axios.ts）

### 5.1 頼む道具 api の作り

画面は、データを読む時も、保存する時も、裏側の窓口に頼みます。
頼む道具は、全部の画面で同じ物を使います。`src/api/axios.ts` で作っている `api` です。

<div class="box example" markdown="1">

役所の窓口に、書類を出しに行く場面を思いうかべてください。
窓口の人は、まず「あなたはだれですか」と、受付の番号札を見ます。
書き込みの書類なら、「本当にあなたが書いた物ですか」と、合言葉も聞きます。
`api` は、この番号札と合言葉を、頼むたびに自動で持って行ってくれる係です。
画面のファイルは「この窓口に、この書類を」と言うだけで済みます。

</div>

<div class="code-title">frontend/src/api/axios.ts（29〜40 行目）</div>

```ts
const api = axios.create({
    // 接続先の基準URL（baseURL）は付けない。api.get("/api/〜") は、画面を表示しているのと同じサーバーへ送られる
    //   本番: Django が画面と API の両方を出している
    //   手元: Vite の開発サーバー（http://localhost:5173）が /api を Django（http://localhost:8000）へ中継する（vite.config.mts）
    // Cookie（セッションID・CSRFトークン）をリクエストに付けて送る。これが無いとサーバー側でログイン者を特定できない
    withCredentials: true,
    // CSRF（なりすまし送信）対策: Django が発行する Cookie「csrftoken」の値を読み取り、
    // リクエストヘッダー「X-CSRFToken」に入れて送る（Django はこの2つが一致するかを確認する）。
    //   ※axios がこのヘッダーを自動で付けるのは、画面と同じオリジン（サーバー）へのリクエストの場合
    xsrfCookieName: "csrftoken", // CSRFトークンを読み取る Cookie の名前（Django の既定値）
    xsrfHeaderName: "X-CSRFToken", // CSRFトークンを入れて送るヘッダーの名前（Django が確認するヘッダー）
});
```

<div class="code-title">frontend/src/api/axios.ts（45 行目）</div>

```ts
export default api;
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const api = axios.create({ … });` | 借りてきた部品 axios で、決まりを付けた頼む道具を作り、`api` という名前を付けます |
| （つなぐ先の住所を書いていない） | 30〜32 行目の説明書きのとおり、`api.get("/api/〜")` は、今開いている画面と同じ所へ送られます |
| `withCredentials: true,` | 頼むたびに、ブラウザの覚え書き（Cookie）を一緒に送ります。この中に、ログインの覚え書き（セッション）の番号札と、合言葉（CSRF トークン）が入っています |
| `xsrfCookieName: "csrftoken",` | 合言葉は、`csrftoken` という名前のブラウザの覚え書きから読みます（Django が配る物） |
| `xsrfHeaderName: "X-CSRFToken",` | 読んだ合言葉を、頼みの `X-CSRFToken` という欄に書いて送ります。裏側は、覚え書きの合言葉と、この欄の合言葉が同じかを確かめます |
| `export default api;` | 作った道具を外に出します。画面は `import api from "../api/axios";` で借りてきます |

</div>

裏側の確かめ方は、07 巻「裏側のしくみ」で見ます（`kosu/permissions.py`）。
画面側で覚えておくことは、**頼むのは必ず `api` を使う** ことです。
借りてきた部品 axios を直接使ったり、ブラウザの `fetch` を使ったりすると、番号札と合言葉が付かず、ログインしているのに 401 や 403 が返ってきます。

### 5.2 手元と本番で、画面と窓口はどこにあるか

`api` は「今開いている画面と同じ所」へ頼みます。では、画面はどこから来ているのでしょう。手元と本番で違います。

<figure class="fig"><img src="assets/fig/05-5.svg" alt="手元では、ブラウザが 5173 番の Vite から画面を受け取り、/api/ の頼みだけ Vite が 8000 番の Django へ中継する。本番では、ブラウザが Django から画面と窓口の両方を受け取る"><figcaption><b>図 5-5</b>手元では Vite が画面を配り、窓口への頼みを Django へ中継する。本番では Django が全部を配る</figcaption></figure>

- **本番:** 裏側の Django が、画面（`frontend/build/` の中の組み立てた物）と窓口の両方を配っています。画面と窓口が同じ住所なので、そのまま届きます。
- **手元:** `npm start` で立ち上げた Vite が、`http://localhost:5173` で画面を配ります。窓口の Django は、別の窓口番号（ポート）の `http://localhost:8000` にいます。そこで Vite が、`/api` で始まる頼みだけを 8000 番へ **中継**（プロキシ）します。

中継の決まりは、`vite.config.mts` に書いてあります。

<div class="code-title">frontend/vite.config.mts（37〜41 行目）</div>

```ts
  server: {
    proxy: {
      '/api': 'http://localhost:8000',
    },
  },
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `server: { … }` | `npm start` で手元の画面を配る時の決まりです |
| `proxy: { '/api': 'http://localhost:8000' }` | 住所が `/api` で始まる頼みは、自分では答えず、自分のパソコン自身（localhost）の 8000 番の Django へ回します |

</div>

<div class="box warn" markdown="1">

**手元の `.env` に 1 行足しておかないと、5173 番で開いた画面から、ログインの後の書き込みができません。**
登録・更新・削除・ログアウトなどを押すと、裏側が合言葉の確かめで断り、返事の番号 403 が返ります。
裏側の「信じてよい送り元」の一覧（`settings.py` の `CSRF_TRUSTED_ORIGINS`）の初めの値に、5173 番が無いためです。
足す 1 行は 10.2 に、くわしいことは 15 巻「直すべき所と直し方」の D-15 にあります。

</div>

### 5.3 4 つの頼み方

`api` には、頼みの種類ごとに 4 つの手順があります。`src/` の中（自動の確かめを除く）を数えると、次のとおりです。

| 書き方 | 何を頼むか | 数 | 本物の例 |
|---|---|---|---|
| `api.get(住所)` | 読む（見せてください） | 49 か所 | 人員を 1 人読む |
| `api.post(住所, 送る物)` | 送る・新しく作る | 30 か所 | 人員を登録する・ログインする |
| `api.put(住所, 送る物)` | 今ある物を直す | 8 か所 | 人員を直す |
| `api.delete(住所)` | 消す | 8 か所 | 人員を消す |


**読む（`api.get`）。** 人員削除の画面は、消す前に、その人のデータを読んで見せます。

<div class="code-title">frontend/src/MemberPage/MemberDelete.tsx（83〜84 行目）</div>

```tsx
        const response = await api.get<Member>(`/api/member_update/${employeeNo}/`);
        setRecord(response.data);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `` `/api/member_update/${employeeNo}/` `` | 斜めの引用符 `` ` `` で囲んだ文字の中の `${…}` には、入れ物の値が入ります。`employeeNo` が 101 なら `/api/member_update/101/` です |
| `api.get<Member>(…)` | `<Member>` は「返ってくる中身は、38〜44 行目の `Member` の形」という印です |
| `await` | 返事が来るまで、次の行へ進まずに待ちます |
| `response.data` | 返事の中身です。裏側が文字で書いたデータの形（JSON）で返した物が、ひとまとめの値に変わって入っています |

</div>

**送る（`api.post`）。** 人員登録の画面は、入力された中身を丸ごと送ります。

<div class="code-title">frontend/src/MemberPage/MemberNew.tsx（210〜213 行目）</div>

```tsx
    try {
      // POST /api/member_new/ : 人員を新規登録する（休憩時間はサーバー側でショップに応じて設定される）
      await api.post("/api/member_new/", formData);
      alert("登録完了！");
```

`api.post` の 2 つめの材料（引数）`formData` が、送る物です。`formData` は、画面が覚えている入力の中身（97〜129 行目）です。
送った後は `alert("登録完了！")` で、ブラウザの小さな知らせの窓を出します。

**直す（`api.put`）。** 人員編集の画面です。

<div class="code-title">frontend/src/MemberPage/MemberEdit.tsx（195〜201 行目）</div>

```tsx
    try {
      // PUT /api/member_update/<従業員番号>/ : 人員データを更新する
      //   URLには変更前の従業員番号を使い、従業員番号の変更後の値は formData 側で送る
      await api.put(`/api/member_update/${employeeNo}/`, formData);
      // 成功: 完了を知らせて人員一覧へ戻る
      alert("データが更新されました！");
      navigate("/member-list");
```

住所には「直す前の」従業員番号を入れ、直した後の中身（従業員番号を変えた時は、新しい番号も）は `formData` で送ります（197 行目の説明書き）。
うまくいったら、`navigate("/member-list")` で人員一覧へ戻ります。

**消す（`api.delete`）。** 人員削除の画面の「削除」ボタンの手順です。

<div class="code-title">frontend/src/MemberPage/MemberDelete.tsx（155〜164 行目）</div>

```tsx
    if (!confirmed) {
      return;
    }

    try {
      // DELETE /api/member_delete/<従業員番号>/ : 人員データを削除する
      await api.delete(`/api/member_delete/${employeeNo}/`);
      // 成功: 完了を知らせて人員一覧へ戻る
      alert("削除が完了しました");
      navigate("/member-list");
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `if (!confirmed) { return; }` | その前の 154 行目で、ブラウザの確かめの窓（`window.confirm`）を出しています。「キャンセル」を押されたら、ここで止めます |
| `await api.delete(…);` | 窓口に「消してください」と頼み、返事を待ちます |
| `navigate("/member-list");` | 消せたら、人員一覧へ戻ります |

</div>

<div class="box tip" markdown="1">

**画面がどの窓口に頼んでいるかを、すばやく調べる方法。**
VS Code で `frontend/src` の中を `api.` で探すと（<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F</kbd>）、頼んでいる所が全部出ます。
また、画面のファイルの頭の説明書きの「使用API」の行に、窓口の住所と、裏側のどのファイルの、どの窓口の処理（ビュー）が受けるかが書いてあります。
窓口の住所から裏側の処理を探す方法は、07 巻「裏側のしくみ」にあります。

</div>

### 5.4 返事の番号ごとの扱い

窓口が「うまくいかなかった」返事を返すと、`await api.〜` の行でエラーになり、`catch` の中へ飛びます。
人員削除の画面の、消す時の `catch` を見ます。

<div class="code-title">frontend/src/MemberPage/MemberDelete.tsx（165〜174 行目）</div>

```tsx
    } catch (err) {
      // サーバーからの応答があるエラー: ステータスコードで処理を分ける
      if (axios.isAxiosError(err)) {
        // 401: 未ログイン → ログイン画面へ
        if (err.response?.status === 401) navigate("/login");
        // その他（404: 該当する人員なし など）: サーバーが返したメッセージを表示
        //   ※403 も個別には扱わずここに入る
        else setError(err.response?.data.message);
      } else setError("不明なエラーが発生しました。IT担当者に連絡してください。"); // 通信以外の予期しないエラー
    }
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `axios.isAxiosError(err)` | このエラーが、窓口に頼んだ時のエラーかどうかを見分けます |
| `err.response?.status` | 返事の番号です。`?.` は「返事が無ければ、止まらずに『無し』にする」書き方です |
| `if (… === 401) navigate("/login");` | 401（ログインしていない）なら、ログインの画面へ移ります |
| `else setError(err.response?.data.message);` | それ以外なら、裏側が返事に入れた文（`message`）を、エラーの文として覚えます。覚えると、182 行目の `if (error) return …` で、その文だけの画面になります |
| `else setError("不明なエラーが発生しました。…");` | 窓口のエラーでない時（コードの書き間違いなど）は、決まった文を出します |

</div>

この画面の、消す時の手順では、403 を別に扱っていません（171 行目の説明書き）。
画面ごと・手順ごとに、扱いが少しずつ違います。アプリ全体を数えると、次のとおりです。

| 返事の番号 | 画面の動き | どこにあるか |
|---|---|---|
| 401（ログインしていない） | `navigate("/login")` でログインの画面へ | 49 の画面のファイル全部（90 か所） |
| 403（使ってよい人でない） | `navigate("/")` でメインメニューへ | 46 のファイル（77 か所）。ログイン・ヘルプ・メインメニューには無い |
| 403（工数入力の「更新」だけ） | 移らずに、返事の番号と中身を赤い枠で全部出す | `KosuNew.tsx` の 532 行目 |
| 400（送った中身がおかしい） | 多くは、裏側の文をそのまま出す | ほとんどの画面 |
| 400（班員が登録されていない） | 班員メニューへ移り、裏側の文を渡す（4.7） | 班員工数履歴・班員工数入力状況・班員残業 |
| 400（当日休憩時間変更） | 工数入力の画面へ移る | `TodayBreakTime.tsx` の 176 行目 |
| 404・500 など | 特別な扱いは無く、「それ以外」として裏側の文を出す | 全部の画面 |

工数入力の画面の「更新」の時だけは、403 の中身を全部出すようにしてあります。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（526〜536 行目）</div>

```tsx
    } catch (err) {
      // サーバーからの応答があるエラー: ステータスコードで処理を分ける
      if (axios.isAxiosError(err)) {
        // 401: 未ログイン → ログイン画面へ
        if (err.response?.status === 401) navigate("/login");
        // 403: 権限なし → 原因調査のため、遷移せずにエラーの詳細（ステータス・本文）を表示する
        else if (err.response?.status === 403) setErrorMessage(formatApiError(err));
        // その他（400: 入力エラー など）: サーバーのメッセージ、なければエラーの詳細を表示する
        else setErrorMessage(err.response?.data?.message || formatApiError(err));
      // 通信以外の予期しないエラー
      } else setErrorMessage("不明なエラーが発生しました。IT担当者に連絡してください。");
```

`formatApiError`（117〜146 行目）は、返事の番号・番号の名前・返事の中身を、何行かの文にまとめる手順です。
ほかの画面は 403 だとメインメニューへ黙って戻るので、なぜ断られたかが分かりません。
工数入力の画面では、合言葉の確かめで断られた時に、裏側の文（`CSRF Failed: …`）がそのまま見えます。

<div class="box warn" markdown="1">

**500 や、返事が無い時は、画面に何も出ないことがあります。**
「それ以外」の扱いは、裏側が返事に入れた `message` を出します。
ところが、裏側で思わぬ失敗をした時（500）は、Django が決まった HTML の画面を返すので、`message` がありません。
裏側が止まっていて返事が無い時も、`err.response` が無いので同じです。
すると、エラーの文が空のまま「読み込み中」だけが終わり、何も知らせずに、空の一覧などが出ます。
実際に、工数集計の画面でこれが起きていました（前の B-23。2026 年 12 月 15 日の版で直りました）。
「押しても何も起きない」「データが無いはずがないのに空」の時は、ブラウザの開発者ツール（<kbd>F12</kbd>）の「ネットワーク」で、窓口の返事の番号を見ます（9.5）。

</div>

## 6. 1 つの画面を通して読む（人員一覧）

ここまでの道具が、1 つの画面の中でどう組み合わさるかを、人員一覧の画面（`src/MemberPage/MemberList.tsx`、284 行）で、上から順に読みます。
検索・一覧・ページ切り替えと、一覧の画面によくある物が全部入っていて、長すぎない画面です。
工数一覧・班員工数履歴・問い合わせ履歴など、ほかの一覧の画面も、ほぼ同じ形です。

### 6.1 全体の形と動く順番

| 行 | まとまり | この巻の節 |
|---|---|---|
| 1〜18 | 頭の説明書き | 1.3 |
| 23〜31 | 借りてくる | 6.2 |
| 38〜44 | 値の種類の決まり（1 人分の形） | 6.2 |
| 57〜72 | 画面が覚えている値・札 | 6.3 |
| 85〜126 | 一覧を読む手順 `fetchData` | 6.4 |
| 132〜134 | 読み込みの `useEffect` | 6.4 |
| 146〜156 | 「検索」ボタンの手順 | 6.5 |
| 161〜163 | エラー・読み込み中なら、それだけ描く | 6.6 |
| 165〜278 | 画面を描く | 6.6 |
| 284 | 外に出す | 3.1 |

画面が動く順番は、次の図のとおりです。「検索」やページのボタンを押すと、図の 2 に戻り、もう一度読み込みます。

<figure class="fig"><img src="assets/fig/05-4.svg" alt="人員一覧の画面が、画面が出る・useEffect が動く・窓口に頼む・返事を覚える・表を描き直す・検索やページのボタンの順に動き、ボタンの後はもう一度 useEffect に戻る"><figcaption><b>図 5-4</b>人員一覧の画面が動く順番。条件が変わるたびに、2〜5 をくり返す</figcaption></figure>

### 6.2 借りてくる物と、1 人分の形

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（23〜31 行目）</div>

```tsx
import React, { useState, useEffect, useCallback, useRef } from "react";
import { Link, useNavigate } from "react-router-dom";
import api from "../api/axios"; // 共通設定済みのaxiosインスタンス（API通信用）
import axios from "axios"; // エラー判定（axios.isAxiosError）にだけ使用
import ShopSelect from "../Components/ShopSelect"; // ショップを選ぶプルダウン
import TableContainer from "../Components/TableContainer"; // 画面の高さに合わせてスクロールする表の外枠
import Pagination from "../Components/Pagination"; // ページ切り替えボタン
import Loading from "../Components/Loading"; // 読み込み中の表示
import styles from "../styles/MemberPage/MemberList.module.css";
```

人員メニュー（3.1）と比べると、決まった道具の `useCallback`（4.3）と `useRef`（4.6）、共通の部品の `ShopSelect`・`TableContainer`・`Pagination` が増えています。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（37〜44 行目）</div>

```tsx
/** 人員一覧の1行分のデータ（GET /api/member_list/ のレスポンス results の要素。表示する項目のみ定義） */
interface Member {
  employee_no: number; // 従業員番号。編集・削除画面のURLと行の key に使う
  name: string; // 氏名
  shop: string; // ショップ（所属部署）
  authority: boolean; // 権限（true: 人員・班員の管理画面を使える）
  administrator: boolean; // 管理者（true: 管理者・工数区分定義の編集画面を使える）
}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `interface Member { … }` | 窓口から返ってくる 1 人分の形を、名前を付けて決めます |
| `employee_no: number;` | 従業員番号は数（`number`） |
| `name: string;` | 氏名は文字（`string`） |
| `authority: boolean;` | 「権限」は、はい・いいえ（`boolean`。`true` か `false`） |

</div>

裏側は、人員の表の列を全部返しています（形の変換係（シリアライザ）の `MemberSerializer` が `fields = '__all__'`）。
この画面は、そのうち表に出す 5 つだけを書いています。書いていない列も返事には入っていますが、この画面からは使いません。
一覧に列を足す時は、ここに 1 行足すところから始めます（9.3）。

### 6.3 画面が覚えている値

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（57〜68 行目）</div>

```tsx
const MemberList: React.FC = () => {
  // ---------- state（画面の状態） ----------
  const [data, setData] = useState<Member[]>([]); // 表に表示する人員データ（現在のページ分）
  const [loading, setLoading] = useState<boolean>(true); // 読み込み中かどうか（true の間はローディング表示）
  const [error, setError] = useState<string | null>(null); // エラーメッセージ（null ならエラーなし）
  const [searchNumber, setSearchNumber] = useState<string>(""); // 検索欄に入力中の従業員番号（検索ボタンを押すまで反映しない）
  const [searchShop, setSearchShop] = useState<string>(""); // 検索欄で選択中のショップ（検索ボタンを押すまで反映しない）
  const [currentFilterNumber, setCurrentFilterNumber] = useState<string>(""); // 実際に検索に使っている従業員番号（空文字なら絞り込みなし）
  const [currentFilterShop, setCurrentFilterShop] = useState<string>(""); // 実際に検索に使っているショップ（空文字なら絞り込みなし）
  const [currentPage, setCurrentPage] = useState<number>(1); // 現在表示しているページ番号（1始まり）
  const [totalPages, setTotalPages] = useState<number>(0); // 総ページ数
  const navigate = useNavigate(); // 画面遷移用の関数
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `data`（`useState<Member[]>([])`） | 表に出す人員の並びです。`Member[]` は「`Member` の並び」。最初は空の並び `[]` です |
| `loading`（最初は `true`） | 読み込み中か。最初は読み込み中なので、読み込み中の絵が出ます |
| `error`（最初は `null`） | エラーの文。`null` の間は出しません |
| `searchNumber`・`searchShop` | 検索欄に **今入っている** 条件です。打つたびに変わります |
| `currentFilterNumber`・`currentFilterShop` | **実際に検索に使っている** 条件です。「検索」を押した時だけ変わります |
| `currentPage`（最初は `1`）・`totalPages` | 今のページの番号と、全部のページの数です |
| `navigate` | ページを移る道具です（4.4） |

</div>

検索の条件を 2 組に分けているのが、この画面の工夫です。
1 組だけだと、従業員番号を 1 文字打つたびに読み込み直しが起きてしまいます。
「打っている途中の条件」と「使っている条件」を分けることで、「検索」を押した時だけ読み込み直すようにしています。

### 6.4 一覧を読む手順

一覧を読む手順 `fetchData` の、前半（うまくいった時）です。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（85〜108 行目）</div>

```tsx
  const fetchData = useCallback(async () => {
    setLoading(true);
    try {
      // GET /api/member_list/ : 人員一覧を取得
      //   page       : 取得するページ番号
      //   employee_no: 従業員番号の部分一致検索（空文字ならサーバー側で絞り込みなし）
      //   shop       : ショップの完全一致検索（空文字ならサーバー側で絞り込みなし）
      const response = await api.get(
        "/api/member_list/",
        {
          params: {
            page: currentPage,
            employee_no: currentFilterNumber,
            shop: currentFilterShop,
          }
        }
      );

      // results: 現在ページのデータ / page_size: 1ページの件数（管理者設定の一覧表示項目数）
      const results = response.data.results || [];
      const pageSize = response.data.page_size || 20;
      setData(results);
      // 総件数 ÷ 1ページの件数 を切り上げて総ページ数を求める
      setTotalPages(Math.ceil(response.data.count / pageSize));
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `setLoading(true);` | 読み込み中にします。描き直されて、読み込み中の絵が出ます |
| `params: { page: …, employee_no: …, shop: … }` | 住所の後ろに付ける条件です。実際には `/api/member_list/?page=1&employee_no=&shop=` のような住所になります |
| `response.data.results || []` | 返事の `results`（このページの人員の並び）。無ければ空の並びにします |
| `response.data.page_size || 20` | 1 ページの人数。裏側は、管理者の設定の「一覧表示項目数」を返します。無ければ 20 です |
| `Math.ceil(response.data.count / pageSize)` | 全部の人数を 1 ページの人数で割り、端数を切り上げて、全部のページの数にします（45 人で 1 ページ 20 人なら 3） |

</div>

後半のうまくいかなかった時（109〜121 行目の `catch`）は、5.4 で見た形と同じです。この手順は 403 も扱い、メインメニューへ戻します。
その後ろの、手順の終わりです。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（122〜126 行目）</div>

```tsx
    } finally {
      // 成功・失敗どちらでも読み込み中表示を終了する
      setLoading(false);
    }
  }, [currentPage, navigate, currentFilterNumber, currentFilterShop]);
```

`finally` の中は、うまくいっても、いかなくても、最後に必ず動きます。ここで読み込み中を終わらせます。
最後の `[currentPage, navigate, currentFilterNumber, currentFilterShop]` が、`useCallback` の見張る値の並びです。
ページの番号か、使っている検索の条件が変わると、`fetchData` が作り直されます。

そして、`fetchData` を動かすのが、次の `useEffect` です。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（132〜134 行目）</div>

```tsx
  useEffect(() => {
    fetchData();
  }, [currentPage, fetchData]);
```

画面が出た時と、`currentPage` か `fetchData` が変わった時に、`fetchData()` を呼びます。
`fetchData` は検索の条件が変わると作り直されるので、結局「ページか条件が変わったら読み直す」になります。

### 6.5 「検索」ボタンを押した時

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（146〜156 行目）</div>

```tsx
  const handleSearch = () => {
    setCurrentFilterNumber(searchNumber);
    setCurrentFilterShop(searchShop);

    // 2ページ目以降を見ていた場合は1ページ目に戻す（絞り込み後は件数が変わるため）
    if (currentPage !== 1) {
      setCurrentPage(1);
    } else {
      // 1ページ目なら何もしない（条件の変更だけで再取得される）
    }
  };
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `setCurrentFilterNumber(searchNumber);` | 検索欄に今入っている従業員番号を、「使う条件」にします |
| `setCurrentFilterShop(searchShop);` | ショップも同じです |
| `if (currentPage !== 1) { setCurrentPage(1); }` | 2 ページ目より後ろを見ていたら、1 ページ目に戻します。`!==` は「同じでない」です |

</div>

この手順は、窓口に直接は頼みません。
条件を覚え直すだけで、`fetchData` が作り直され、`useEffect` が気づいて読み直します（図 5-4 の 6 → 2）。

### 6.6 画面を描く

読み込み中とエラーの時は、それだけを描いて終わります。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（160〜163 行目）</div>

```tsx
  // エラー発生時はエラーメッセージだけを出す
  if (error) return <div>Error: {error}</div>;
  // 読み込み中はローディング表示だけを出す
  if (loading) return <div><Loading isLoading={loading} /></div>;
```

そうでなければ、見出し・戻るリンク・検索欄・表を描きます。まず見出しと戻るリンクです。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（165〜179 行目）</div>

```tsx
  return (
    <>
      <div className={styles["member-list-wrapper"]}>
        {/* 画面タイトル（高さを表の高さ計算に使うため ref を付ける） */}
        <h1
          ref={headerRef}
          className={styles["h1-collar"]}
        >
          人員データ一覧
        </h1>

        {/* 人員メニュー画面へ戻るリンク */}
        <nav className={styles["member-nav"]}>
          <Link to="/member-menu">人員MENU</Link>
        </nav>
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `<> … </>` | 名前の無い包みです。いくつかの物を、余分な箱を作らずに 1 つにまとめます |
| `ref={headerRef}` | 見出しに札を付けます。表の外枠が、高さを測るのに使います（4.6） |
| `<Link to="/member-menu">人員MENU</Link>` | 人員メニューへ戻るリンクです |

</div>

次の検索欄（181〜204 行目）には、検索欄の札 `searchBarRef` が付いています。
中の従業員番号の入力欄は、`value={searchNumber}` と `onChange` で、覚えている値 `searchNumber` と結んであります（4.1 と同じ形）。
ショップの選ぶ欄は、3.3 で見ました。その後に「検索」ボタンがあります。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（205〜209 行目）</div>

```tsx
          {/* 検索ボタン */}
          <button onClick={handleSearch} className="yellow_button">
            検索
          </button>
        </div>
```

`onClick={handleSearch}` で、押された時に 6.5 の手順を呼びます。`className="yellow_button"` は、`global.css` の黄色のボタンの名札です（3.4）。

次が表です。

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（211〜235 行目）</div>

```tsx
        {/* データが0件ならメッセージ、1件以上なら一覧表を表示 */}
        {data.length === 0 ? (
          <p>No data found.</p>
        ) : (
          <TableContainer
            searchBarRef={searchBarRef}
            headerRef={headerRef}
          >
            <table>
              {/* 表の見出し行 */}
              <thead>
                <tr>
                  <th className={styles["th-collar"]}>従業員番号</th>
                  <th className={styles["th-collar"]}>氏名</th>
                  <th className={styles["th-collar"]}>ショップ</th>
                  <th className={styles["th-collar"]}>権限</th>
                  <th className={styles["th-collar"]}>管理者権限</th>
                  <th className={styles["th-collar"]}>編集</th>
                  <th className={styles["th-collar"]}>削除</th>
                </tr>
              </thead>
              {/* 表の本体: 人員1人につき1行を表示（key には従業員番号を使う） */}
              <tbody>
                {data.map((item) => (
                  <tr key={item.employee_no}>
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `{data.length === 0 ? ( … ) : ( … )}` | 場合分けです。`?` の前が「はい」なら `:` の前を、「いいえ」なら `:` の後ろを描きます。人員が 0 人なら「No data found.」、1 人以上なら表です |
| `<TableContainer searchBarRef={…} headerRef={…}>` | 表の外枠の部品に、検索欄と見出しの札を渡します。間に書いた表が、外枠の中身になります |
| `<thead>` の中の `<th>` | 表の見出しの行です。列を足す時は、ここに 1 つ足します（9.3） |
| `data.map((item) => ( <tr key={item.employee_no}> … ))` | 人員の並びの 1 人ずつ（`item`）を、表の 1 行（`<tr>`）に変えます。名札 `key` には、重ならない従業員番号を使います |

</div>

<div class="code-title">frontend/src/MemberPage/MemberList.tsx（236〜251 行目）</div>

```tsx
                    {/* 従業員番号・氏名・ショップ */}
                    <td>{item.employee_no}</td>
                    <td>{item.name}</td>
                    <td>{item.shop}</td>
                    {/* 権限・管理者権限: true なら「有」、false なら「無」と表示 */}
                    <td>{item.authority ? "有" : "無"}</td>
                    <td>{item.administrator ? "有" : "無"}</td>
                    {/* 人員編集画面へのリンク（URLに従業員番号を含める） */}
                    <td>
                      <Link
                        to={`/member-update/${item.employee_no}`}
                        className={styles["a-collar"]}
                      >
                        編集
                      </Link>
                    </td>
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `<td>{item.name}</td>` | 1 人分の氏名を、表のます目に出します |
| `{item.authority ? "有" : "無"}` | 「権限」が `true` なら「有」、`false` なら「無」と出します |
| `` to={`/member-update/${item.employee_no}`} `` | 「編集」のリンクの行き先です。従業員番号を住所に入れます。行き先の画面は、`useParams` で受け取ります（4.5） |

</div>

その次の「削除」のリンク（252〜260 行目）も同じ形で、行き先が `/member-delete/〜` です。

表の後ろには、ページを切り替えるボタン `<Pagination … />` があります（266〜273 行目。3.3 で見た物）。

### 6.7 ボタンを押してから、表が変わるまで

ここまでを、「ショップで P を選んで『検索』を押した時」の流れでまとめます。

<div class="steps" markdown="1">

1. ショップの欄で P を選ぶと、`ShopSelect` が親の `onChange` を呼び、`searchShop` が `"P"` になります。まだ読み込み直しはしません。
2. 「検索」を押すと、`handleSearch` が `currentFilterShop` を `"P"` にします。
3. 見張る値が変わったので、`useCallback` が `fetchData` を作り直します。
4. `fetchData` が変わったので、`useEffect` が `fetchData()` を呼びます。
5. `fetchData` が `loading` を `true` にし（読み込み中の絵が出る）、`api.get` で `/api/member_list/?page=1&employee_no=&shop=P` を頼みます。
6. 返事の `results` を `data` に、計算したページの数を `totalPages` に覚えます。
7. `loading` が `false` になり、React が、P の人だけの表を描き直します。

</div>

<div class="box try" markdown="1">

手元で人員一覧の画面を開き、ブラウザの開発者ツール（<kbd>F12</kbd>）の「ネットワーク」を開いておきます。
「検索」や「次」を押すたびに、`member_list/?page=…` という頼みが 1 つずつ増えるのを見てみましょう。
頼みを押すと、返事の中身（`results`・`count`・`page_size`）も見られます。
手元での立ち上げ方は 10.2 にあります（検索や一覧は読むだけなので、5173 番の画面でも動きます）。

</div>

## 7. 工数入力の画面（KosuNew.tsx）

工数入力の画面（`src/KosuPage/KosuNew.tsx`、986 行）は、現場の人が毎日使う、いちばん大事な画面です。
全部を 1 行ずつは読みません。どんな部品でできていて、何を窓口に送っているかをつかみます。

### 7.1 どんな部品でできているか

<figure class="fig"><img src="assets/fig/05-6.svg" alt="工数入力の画面の入力欄の並びと、開いた時・就業日を変えた時・残業のみ登録・更新の時に頼む窓口、作業時間をブラウザのメモ帳に残すこと"><figcaption><b>図 5-6</b>工数入力の画面の部品と、頼む窓口（緑）。作業時間は、ブラウザのメモ帳にも残す</figcaption></figure>

借りてくる物のうち、共通の部品の所です（34〜36 行目の、時刻を選ぶ欄の部品は 8.2 で見ます）。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（40〜45 行目）</div>

```tsx
import TyokuSelect from "../Components/TyokuSelect"; // 直の選択欄
import WorkSelect from "../Components/WorkSelect"; // 勤務（就業形態）の選択欄
import DefSelect from "../Components/DefSelect"; // 工数区分の選択欄
import KosuDisplay from "../Components/KosuDisplay"; // 作業内容を時間帯ごとに一覧表示する表
import KosuBarChart from "../Components/KosuBarChart"; // 作業内容を時刻ごとに色分けして表示するグラフ
import DefTable from "../Components/DefTable"; // 工数区分名と色の対応表（グラフの凡例）
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `TyokuSelect`・`WorkSelect`・`DefSelect` | 直・就業形態・工数区分を選ぶ、共通の部品です（3.2） |
| `KosuDisplay`・`KosuBarChart`・`DefTable` | 登録済みの工数を、表・グラフ・色の対応で見せる部品です |

</div>

画面の上から、次の欄が並んでいます（`return` の中、753〜969 行目のフォーム）。

| 欄 | 部品・書き方 | 覚えている値 |
|---|---|---|
| 就業日（横に OK / NG） | ふつうの日付の欄 `<input type="date">` | `data.work_day2`・`data.judgement` |
| 勤務・直 | `WorkSelect`（`mode='LIMIT'`。終日休みの勤務は出さない）・`TyokuSelect` | `data.work_time`・`data.tyoku2` |
| 作業内容 | `DefSelect`。横に「工数区分定義確認」のリンク | `data.time_work` |
| 作業詳細 | 選ぶ欄。「手入力」にチェックすると、文字の欄に変わる | `data.detail_work`・`isDetailSelectMode` |
| 作業時間 | `MobileTimePicker` 2 つ（開始〜終了）と「現在時刻」ボタン | `selectedTimes.time1`・`selectedTimes.time2` |
| 残業時間 | 数の欄と、±1 分・±15 分のボタン 4 つ、「残業のみ登録」ボタン | `data.over_time` |
| 休憩時間工数入力可 | 切り替えのスイッチ。横に「休憩変更登録」のリンク | `isBreakChangeChecked` |
| 「更新」ボタン | フォームを送る（`type="submit"`） | ― |

その下に、その日にもう登録した工数があれば、`KosuDisplay`（時間帯ごとの表）・`KosuBarChart`（色分けの帯のグラフ）・`DefTable`（色と工数区分名の対応）を並べます（972〜978 行目）。

<div class="box warn" markdown="1">

**名前と意味が逆に見える値があります。**
作業詳細の入力のしかたを覚える `isDetailSelectMode` は、`false` の時が「選ぶ欄」、`true` の時が「手入力」です（167〜168 行目の説明書き）。
名前だけを見て直すと、逆の動きにしてしまいます。

</div>

### 7.2 開いた時と、就業日を変えた時

開いた時は、窓口 `/api/kosu_new/` から、入力に要る物をまとめて読みます。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（241〜247 行目）</div>

```tsx
  const fetchData = useCallback(async () => {
    try {
      // GET /api/kosu_new/ : セッションの就業日（未設定なら今日）の工数データ・工数区分定義・
      //                      作業詳細の選択肢・ログイン者の人員データを取得
      const response = await api.get("/api/kosu_new/");
      // 使用中の工数区分定義Verが最新でない場合、サーバーから警告文が届く
      setWarningMessage(response.data.warning || null);
```

返事には、次の物が入っています（`fetchData`、241〜301 行目）。

| 返事の中の名前 | 中身 | 画面での使い道 |
|---|---|---|
| `warning` | 使っている工数区分定義 Ver が、いちばん新しくない時の注意の文 | 上に出す |
| `session_day` | 今入力している就業日（ログインの覚え書きにしまってある。無ければ今日） | 就業日の欄 |
| `kosu_data` | その日の工数データ（勤務・直・残業・OK / NG・登録済みの作業内容など） | 入力欄と、下の表・グラフ |
| `def_data` | 工数区分定義（工数区分の名前など） | 作業内容の選ぶ欄・色の対応 |
| `detail_list` | 作業詳細の選択肢の全部 | 作業詳細の選ぶ欄（選んだ工数区分の物だけに絞る） |
| `member_data` | ログインした人の氏名とショップ | 見出し「〇〇の工数入力」・直ごとの時刻 |

就業日を変えると、まず裏側に「入力する日を変えます」と知らせ、それから読み直します。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（342〜347 行目）</div>

```tsx
      // 就業日を変えた場合: サーバー側の就業日を切り替えてから、その日のデータを取得し直す
      if (name === "work_day2") {
        try {
          // POST /api/set_day/ : セッションの就業日を更新（空なら400エラー「就業日が未指定です。」）
          await api.post("/api/set_day/", { day: value || "" });
          fetchData();
```

入力する日は、画面ではなく、裏側のログインの覚え書きにしまってあります。
そのため、工数入力の画面を開き直しても、ほかの画面へ移っても、選んだ就業日が続きます。

### 7.3 作業時間と、ブラウザのメモ帳

作業時間の初めの値は、**ブラウザのメモ帳**（周りの人は「localStorage（ローカルストレージ）」と呼びます）から読みます。
ブラウザのメモ帳は、ブラウザが、そのパソコンの中に、住所ごとに文字を残しておける場所です。
ブラウザの覚え書き（Cookie）と違い、裏側へは送られません。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（186〜200 行目）</div>

```tsx
  const [selectedTimes, setSelectedTimes] = useState<{
    time1: Date | null;
    time2: Date | null;
  }>({
    time1: (() => {
      const cachedTime1 = localStorage.getItem("time1");
      const workDay = data ? new Date(data.work_day2) : new Date();
      return cachedTime1 ? new Date(cachedTime1) : roundToNearestFiveMinutes(new Date(), workDay);
    })(),
    time2: (() => {
      const cachedTime2 = localStorage.getItem("time2");
      const workDay = data ? new Date(data.work_day2) : new Date();
      return cachedTime2 ? new Date(cachedTime2) : roundToNearestFiveMinutes(new Date(), workDay);
    })(),
  });
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `useState<{ time1: Date | null; time2: Date | null; }>` | 開始の時刻 `time1` と終了の時刻 `time2` を、組で覚えます。`Date` は日時の値の種類です |
| `localStorage.getItem("time1")` | ブラウザのメモ帳から、`time1` という名前で残した文字を読みます。無ければ `null` です |
| `cachedTime1 ? new Date(cachedTime1) : roundToNearestFiveMinutes(…)` | 残っていればその時刻を、無ければ今の時刻を 5 分刻みに切り捨てた物を使います（8:43 なら 8:40） |

</div>

「更新」がうまくいくと、今回の終了の時刻を、次の開始と終了の時刻にして、メモ帳にも残します。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（505〜514 行目）</div>

```tsx
      // 続けて入力しやすいよう、今回の終了時刻を次の開始時刻・終了時刻の初期値にする
      if (formattedTime2) {
        const workDay = new Date(data.work_day2);
        setSelectedTimes({
          time1: new Date(formattedTime2),
          time2: roundToNearestFiveMinutes(new Date(formattedTime2), workDay),
        });
        localStorage.setItem("time1", formattedTime2);
        localStorage.setItem("time2", formattedTime2);
      }
```

これで、次に入力する時も、画面を開き直した時も、前回の終わりの時刻から続けて入れられます。

もう 1 つ、直か就業日を **変えた時** は、作業時間を直ごとの決まった時刻にそろえ、メモ帳にも残します（640〜693 行目）。
「変わったか」を見分けるために、前の直と就業日を `useRef` の札（4.6）で覚えています（181〜182 行目）。

| 直 | そろえる時刻 |
|---|---|
| 1直・連1直 | 6:30 |
| 2直 | 組立系のショップ（W1・W2・A1・A2・J・組長以上(W,A)）は 11:10、ほかは 13:50 |
| 3直 | 組立系のショップは 19:50、ほかは 22:25 |
| 常昼 | 8:00 |
| 連2直 | 17:10 |

<div class="box tip" markdown="1">

**ブラウザのメモ帳は、パソコンとブラウザごとに別です。**
ほかのパソコンや、別のブラウザで開くと、前回の時刻は引き継がれません。
変な時刻が出続ける時は、開発者ツール（<kbd>F12</kbd>）の「アプリケーション」→「ローカル ストレージ」で、`time1`・`time2` を消すと、今の時刻から始まります。

</div>

### 7.4 「更新」と「残業のみ登録」を押した時

「更新」を押すと、`handleSubmit`（392〜538 行目）が、送る前に中身を確かめます。
おかしい所があれば、窓口には送らず、赤い枠に文を出して止まります。

| 確かめること | 出る文 |
|---|---|
| 勤務・直・作業内容・作業詳細・作業時間が全部入っているか | 入力必要項目が入力されていません。 |
| 開始と終了が同じ時刻でないか | 作業時間が誤っています確認して下さい。 |
| 作業時間が 13 時間より短いか（終了が開始より前なら、日をまたいだと考える） | 作業時間が13時間を越えています。確認してください。 |
| 残業が 15 分きざみか（休出の時は 5 分きざみ） | 残業の最小単位は15分です。確認してください。（休出の時は「休出時の残業は(15n+5)分です。確認してください。」） |
| 作業詳細が 100 文字までか | 作業詳細は100文字以内にしてください。 |
| 作業詳細に `$` が入っていないか（裏側が区切りに使うため） | 作業詳細に『$』は使用できません。 |

全部よければ、次の物を送ります。

<div class="code-title">frontend/src/KosuPage/KosuNew.tsx（479〜494 行目）</div>

```tsx
    // 送信データ: 入力値 + 作業時間（time1/time2）+ 休憩変更チェック（break_change）
    //   tomorrow_check は常に false（サーバーの工数入力処理では使われていない）
    const updatedData = {
      ...data,
      over_time: data.over_time || 0,
      time1: formattedTime1,
      time2: formattedTime2,
      tomorrow_check: false,
      break_change: isBreakChangeChecked,
    };

    try {
      // POST /api/kosu_new/ : 指定した時間帯に工数区分・作業詳細を書き込み、勤務・直・残業も更新する
      //   既に工数が入っている時間帯と重なる場合などはサーバーが400エラーを返す
      //   break_change が false のときは、休憩時間帯がサーバー側で休憩として書き込まれる
      await api.post("/api/kosu_new/", updatedData);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `...data,` | 画面が覚えている入力の中身を、全部そのまま入れます（`...` は「中身を広げて入れる」書き方） |
| `time1: formattedTime1,` | 開始の時刻です。412 行目で `toISOString()` を使い、世界の基準の時刻の文字（日本の 8:00 なら前の日の `23:00:00.000Z`）に変えてあります。裏側が日本の時刻に戻します |
| `tomorrow_check: false,` | いつも `false` です。裏側の工数入力の処理では使っていません（480 行目の説明書き） |
| `break_change: isBreakChangeChecked,` | 「休憩時間工数入力可」のスイッチです。OFF なら、休憩の時間帯は裏側が「休憩」で埋めます |
| `await api.post("/api/kosu_new/", updatedData);` | 窓口に送ります。もう工数が入っている時間帯と重なる時などは、裏側が 400 と文を返します |

</div>

「残業のみ登録」は、作業時間を入れずに、残業の分数だけを送ります（`handleSendOverTime`、547〜583 行目）。
残業のきざみだけ確かめて、`api.post("/api/over_time/", data)` を頼み、うまくいったら読み直して OK / NG を出し直します。

<div class="box memo" markdown="1">

443〜457 行目には「21 時間を超えたらエラー」という確かめもありますが、その前の 13 時間の確かめで必ず止まるので、この文が出ることはありません（442 行目の説明書きにも、そう書いてあります）。

</div>

## 8. グラフと時刻の入力

### 8.1 グラフ（Chart.js と react-chartjs-2）

グラフは、Chart.js（チャートジェイエス。グラフを描く、借りてきた部品の名前）を、React の部品として使える形にした `react-chartjs-2` で描いています。
使っているのは 2 か所です。

| ファイル | 何のグラフか | 使っている画面 |
|---|---|---|
| `Components/KosuBarChart.tsx` | 1 日の作業を、5 分ずつ工数区分の色で塗った帯 | 工数入力・工数編集・工数削除・班員工数履歴詳細 |
| `KosuPage/KosuTotal.tsx` | 工数区分ごとの合計の分数の棒グラフ（棒の上に数も出す） | 工数集計 |

`KosuBarChart.tsx` の頭を見ます。

<div class="code-title">frontend/src/Components/KosuBarChart.tsx（23〜39 行目）</div>

```tsx
import React from "react";
import { Bar } from "react-chartjs-2"; // Chart.js を React で使うための棒グラフ部品
import styles from "../styles/Components/KosuBarChart.module.css";
// Chart.js 本体と、棒グラフの描画に必要な部品（軸・棒・タイトル・ツールチップ・凡例）
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from "chart.js";

// Chart.jsのモジュールを登録
// （Chart.js v3以降は、使う部品を事前に登録しないとグラフが描画できない仕組みのため）
ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `import { Bar } from "react-chartjs-2";` | 棒グラフの部品 `Bar` を借りてきます |
| `import { Chart as ChartJS, CategoryScale, … } from "chart.js";` | Chart.js の本体と、横の目盛り・縦の目盛り・棒などの部品を借りてきます |
| `ChartJS.register(…);` | 使う部品を、Chart.js に知らせます。知らせていない部品は描けません |

</div>

<div class="code-title">frontend/src/Components/KosuBarChart.tsx（46〜50 行目）</div>

```tsx
interface Props {
  initialTimeWork: string | null; // 作業内容（288文字。1文字=5分。英字=工数区分、"$"=休憩、"#"=未入力）。nullの場合もある
  tyoku: string; // 直の番号（"1"〜"6"）。グラフの左端の時刻を決めるのに使う
  shop: string; // ショップ。2直・3直のときは組立系（W1/W2/A1/A2/J/組長以上(W,A)）かどうかで左端の時刻が変わる
}
```

グラフに渡すのは、その日の作業内容の文字（`initialTimeWork`）と、直とショップです。
作業内容は、**1 文字が 5 分、全部で 288 文字**（24 時間 × 12）の文字です。
英字 1 文字が工数区分、`$` が休憩、`#` が未入力を表します。
`KosuBarChart` は、この文字を 1 文字ずつ数に変え、直に合わせて左の端の時刻をずらし、作業の無い前後を切り詰めてから描きます（136〜222 行目）。
色は 50 色を順に作っていて（106〜115 行目）、色の対応を出す `DefTable.tsx` と同じ作り方なので、グラフと対応の色がそろいます。

<div class="code-title">frontend/src/Components/KosuBarChart.tsx（290〜295 行目）</div>

```tsx
  // グラフの大きさは CSS の chart-container クラスで決める
  return (
    <div className={styles["chart-container"]}>
      <Bar data={data} options={options} />
    </div>
  );
```

描く所は、これだけです。`data`（何を描くか）と `options`（どう描くか）は、その前の 227〜286 行目で組み立てています。
グラフの大きさは、`KosuBarChart.module.css` の `chart-container` で決めています。

工数集計の画面は、棒の上に数を出すために、`chartjs-plugin-datalabels` も借りてきて、知らせています。

<div class="code-title">frontend/src/KosuPage/KosuTotal.tsx（50〜58 行目）</div>

```tsx
ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ChartDataLabels
);
```

<div class="box warn" markdown="1">

**グラフの色を変える時は、3 つのファイルをそろえます。**
`KosuBarChart.tsx`・`DefTable.tsx`・`KosuTotal.tsx` には、同じ名前で同じ計算の、色を作る手順 `generateColorPalette` があります（`KosuTotal.tsx` の 106〜107 行目の説明書き）。
1 つだけ直すと、同じ工数区分が、グラフと対応の表と工数集計とで、違う色になります。

</div>

### 8.2 時刻の入力（MUI の x-date-pickers）

作業時間や休憩時間の、時刻を選ぶ欄は、MUI（エムユーアイ。画面の部品を集めた、借りてきた部品の名前）の `@mui/x-date-pickers` の中の `MobileTimePicker` です（工数入力の画面では 34〜36 行目で借りてきます）。
押すと、時計の絵の窓が出て、時と分を選べます。
使っている画面は、工数入力・工数編集・休憩時間変更（`BreakTime.tsx`）・当日休憩時間変更（`TodayBreakTime.tsx`）の 4 つです。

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
| `<LocalizationProvider dateAdapter={AdapterDateFns}>` | 時刻を選ぶ欄で、日時の計算に `date-fns`（日付を計算する、借りてきた部品の名前）を使う、と決める包みです |
| `value={selectedTimes.time1}` | 今の値は、画面が覚えている開始の時刻です |
| `onChange={(newTime) => handleTimeChange("time1", newTime)}` | 選び直されたら、覚えている開始の時刻を変えます |
| `ampm={false}` | 午前・午後ではなく、24 時間の書き方にします |
| `minutesStep={5}` | 分を 5 分きざみにします |
| `onAccept={() => { … }}` | 時刻を決めて窓が閉じた時の手順です。MUI が窓を出している間に入れ物 `root` に付けた印（`aria-hidden`）を、外しています |

</div>

就業日の欄は MUI ではなく、ブラウザの決まった日付の欄（`<input type="date">`）です。見た目はブラウザごとに少し違います。

## 9. よくある直し

ここでは、よくある直しを、開くファイルと書く所の順に見ます。
どの直しも、最後に手元で自動の確かめ（`npm run test:run`）と組み立て（`npm run build`）を流し、通ってから記録します（10）。
送った後の流れ（取り込みのお願い・本番に出す）は、02 巻「変更の記録と共有」と 09 巻「毎日の運用・本番に出す・困った時」にあります。

### 9.1 画面の文字を変える

<div class="steps" markdown="1">

1. VS Code で <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F</kbd> を押し、変えたい文字（たとえば「人員MENU」）を、`frontend/src` の中で探します。
2. 画面のファイル（`.tsx`）の `<h1>`・`<button>`・`<Link>` などの間の文字を書き換えます。タブの題なら、`index.tsx` の `routeTitles`（113〜163 行目）です。
3. 同じ文字が `tests/` の中にも出てきたら、そちらも同じに書き換えます（下の注意）。
4. 手元で画面を開いて確かめ、`npm run test:run` を流します。

</div>

<div class="box warn" markdown="1">

**自動の確かめが、画面の文字を見ています。**
たとえば人員メニューの自動の確かめは、「人員MENU」「人員登録」「人員一覧」の文字が出ることを確かめています。

</div>

<div class="code-title">frontend/src/tests/MemberPage/MemberMenu.test.tsx（84〜88 行目）</div>

```tsx
    // 検証: 読み込み完了後に見出しが表示される
    expect(await screen.findByText("人員MENU")).toBeInTheDocument();
    // 検証: 人員登録画面・人員一覧画面へのボタンが表示される
    expect(screen.getByText("人員登録")).toBeInTheDocument();
    expect(screen.getByText("人員一覧")).toBeInTheDocument();
```

画面の「人員MENU」だけを変えると、この確かめが落ちます。
自動の確かめと本番出し（GitHub Actions）は、確かめが 1 つでも落ちると本番に出さないので、直しが本番に届きません。
文字を変えたら、`tests/` の同じ名前のファイルも探します。

### 9.2 ボタンを足す

**ほかの画面へ移るだけのボタン** は、画面のファイルだけで足せます。
人員メニューに、班員メニューへ移るボタンを足す見本です（アプリには無い、見本のコードです）。

```tsx
<Link to="/team-menu" className={styles["member-button2"]}>班員MENU</Link>
```

`MemberMenu.tsx` の 98 行目（「人員一覧」のボタン）の次に書きます。
見た目は、今ある名札 `member-button2` を使い回しています。色を変えたい時は、`MemberMenu.module.css` に新しい名札（たとえば `member-button3`）を足します。
メインメニューのボタンのように「権限」のある人にだけ見せたい時は、`{data?.authority && ( … )}` で囲みます（`MainMenu.tsx` の 280〜291 行目）。
画面でボタンを隠すのは見た目だけで、本当に止めているのは裏側の使ってよい範囲の確かめです（07 巻）。

**押すと窓口に頼むボタン** は、手順のまとまりと、窓口が要ります。
人員一覧に「読み直し」ボタンを足すなら、もうある手順 `fetchData` を呼ぶだけで済みます（見本です）。

```tsx
<button onClick={fetchData} className="yellow_button">
  読み直し
</button>
```

新しく何かを保存するボタンなら、`async` の手順の中で `api.post` などを呼び、`try`〜`catch` で 401・403 を扱います（5.4 の形をそのまま写す）。
頼む先の窓口が無ければ、裏側に窓口を作る必要があります（07 巻「裏側のしくみ」）。

### 9.3 一覧に列を足す

人員一覧に「休憩エラー有効チェック」（人員の表の `break_check` の列）を足すとします。
人員一覧の窓口は、人員の表の列を全部返している（6.2）ので、この直しは画面側だけで済みます。
`MemberList.tsx` に、次の 3 か所を書き足します（見本です）。

<div class="steps" markdown="1">

<div class="step" markdown="1">

**1 人分の形に足す（38〜44 行目の `interface Member` の中）。**

```tsx
break_check: boolean | null; // 休憩エラー有効チェック
```

</div>

<div class="step" markdown="1">

**見出しの行に足す（227 行目の「管理者権限」の `<th>` の次）。**

```tsx
<th className={styles["th-collar"]}>休憩エラー</th>
```

</div>

<div class="step" markdown="1">

**1 人分の行に足す（242 行目の `item.administrator` の `<td>` の次。見出しと同じ順にする）。**

```tsx
<td>{item.break_check ? "有" : "無"}</td>
```

</div>

</div>

人員の表に **まだ無い** 値を出したい時は、画面側だけでは足りません。
表に列を足す（表の形の決まりと、表の形を変える手順書。08 巻「データのしまい方」）、形の変換係と窓口が、その値を返すようにする（07 巻「裏側のしくみ」）、の順で、裏側から直します。
ほかの一覧の画面は、窓口が全部の列を返しているとは限りません。頼む窓口の、形の変換係（`kosu/views/serializers.py`）の `fields` を見て確かめます。

### 9.4 新しい画面を足す

例として、人員の画面のフォルダに、住所 `/member-report` の「人員レポート」の画面を足すとします（名前は見本です）。

<div class="steps" markdown="1">

<div class="step" markdown="1">

**似た画面を写して、画面のファイルを作ります。**
いちばん近い画面（メニューなら `MemberMenu.tsx`、一覧なら `MemberList.tsx`）を写して `MemberPage/MemberReport.tsx` にし、部品の名前・頭の説明書き・見出しを変えます。
開いた時に窓口へ頼み、401 ならログインの画面へ、403 ならメインメニューへ移る所（5.4）は、消さずに残します。

</div>

<div class="step" markdown="1">

**見た目のファイルを作ります。** `styles/MemberPage/MemberMenu.module.css` などを写して `MemberReport.module.css` にし、画面のファイルの `import styles from …` の行の名前も直します。

</div>

<div class="step" markdown="1">

**`index.tsx` に 3 か所足します。** 借りてくる行（87 行目までの並びの中）・行き先の表の `<Route>`（235 行目の人員一覧の近く）・タブの題（`routeTitles` の中）です。

```tsx
import MemberReport from './MemberPage/MemberReport';
```

```tsx
<Route path="/member-report" element={<MemberReport />} />
```

```tsx
"/member-report": "人員レポート - 業務工数システム",
```

</div>

<div class="step" markdown="1">

**メニューにボタンを足します。** 9.2 と同じ形で、`MemberMenu.tsx` に `<Link to="/member-report" …>人員レポート</Link>` を足します。

</div>

<div class="step" markdown="1">

**窓口が要れば、裏側に作ります。** 07 巻「裏側のしくみ」を見ます。

</div>

<div class="step" markdown="1">

**自動の確かめを足します。** `tests/MemberPage/MemberMenu.test.tsx` などを写して `MemberReport.test.tsx` にし、借りてくる画面と、確かめる文字を直します。書き方は 12 巻「自動の確かめ」です。

</div>

<div class="step" markdown="1">

**手元で確かめます。**

```powershell
cd frontend
npm run test:run
npm run build
```

</div>

</div>

<div class="box check" markdown="1">

- 手元の画面で、メニューのボタンから新しい画面に移れる
- ブラウザのタブに「人員レポート - 業務工数システム」と出る
- ログアウトしてから住所を直接開くと、ログインの画面に移る
- `npm run test:run` が全部通り、`npm run build` が止まらずに終わる

</div>

### 9.5 困った時の見分け方

| 起きたこと | まず疑う所 |
|---|---|
| 白い画面のまま、何も出ない | 住所が行き先の表に無い（2.2）。または画面のコードの書き間違い。開発者ツール（<kbd>F12</kbd>）の「コンソール」に赤い字が出ていないかを見る |
| 開くと、すぐログインの画面に戻る | 返事の番号 401。ログインしていないか、使う工数区分定義 Ver が決まっていない（裏側の多くの窓口が、その時も 401 を返す） |
| 押すと、メインメニューに戻ってしまう | 返事の番号 403。使ってよい人でないか、手元の 5173 番の画面から書き込んだ（10.2） |
| 押しても何も起きない・空の一覧が出る | 500 や、返事が無い（5.4）。開発者ツールの「ネットワーク」で、窓口の返事の番号と中身を見る |
| 直したのに、本番で変わらない | 自動の確かめと本番出しが、確かめか組み立てで落ちた（09 巻）。または、ブラウザの一時置き場（キャッシュ）に古い画面が残っている（<kbd>Ctrl</kbd> + <kbd>F5</kbd> で読み直す） |
| `npm run build` が `error TS…` で止まる | 値の種類の確かめで止まった。出た文の、ファイルと行を直す（10.3） |

## 10. 組み立てと、手元での立ち上げ

### 10.1 npm の命令の一覧

画面側の命令は、`frontend/` の中で、npm（エヌピーエム。Node.js の、部品を入れたり命令を動かしたりする道具の名前）を使って打ちます。
命令の中身は、`package.json` の `scripts` に書いてあります。

<div class="code-title">frontend/package.json（21〜29 行目）</div>

```json
  "scripts": {
    "dev": "vite",
    "start": "vite",
    "build": "tsc --noEmit && vite build",
    "preview": "vite preview",
    "test": "vitest",
    "test:ui": "vitest --ui",
    "test:run": "vitest run"
  },
```

| 打つ命令 | 中で動く物 | 何をするか |
|---|---|---|
| `npm ci` | （npm そのもの） | `package-lock.json` の記録どおりに、借りてきた部品を `frontend/node_modules/` に入れる。初めての時と、部品が変わった時に打つ |
| `npm start`（`npm run dev` も同じ） | `vite` | 手元で画面を配る（10.2） |
| `npm run build` | `tsc --noEmit && vite build` | 値の種類を確かめてから、本番用に組み立てる（10.3） |
| `npm run preview` | `vite preview` | 組み立てた結果を、手元で試しに配る |
| `npm test` | `vitest` | 自動の確かめを流し、ファイルを直すたびに流し直す |
| `npm run test:run` | `vitest run` | 自動の確かめを 1 回だけ流す（自動の確かめと本番出しと同じ） |
| `npm run test:ui` | `vitest --ui` | 自動の確かめを、ブラウザの画面で見る |

`frontend/node_modules/` は保管庫に入っていないので、写しを作った後は、必ず 1 回 `npm ci` を打ちます。
Node.js は、自動の確かめと本番出しと同じ 22 を使います。手元で Node.js 25 を使うと、画面側の自動の確かめのうち 51 個が落ちます（ブラウザのメモ帳のため。対処は 12 巻「自動の確かめ」）。

### 10.2 手元で立ち上げる（npm start）

手元で画面を直しながら見る時は、裏側（Django）と画面側（Vite）の 2 つを立ち上げます。
Python の準備（仮想の置き場など）は、01 巻「自分のパソコンで動かす」で済ませておきます。

<div class="steps" markdown="1">

<div class="step" markdown="1">

**1 つめの文字で命令する画面で、裏側を立ち上げます。** 保管庫のフォルダ（`hozen-kosu-React`）で打ちます。

```powershell
python manage.py runserver
```

</div>

<div class="step" markdown="1">

**2 つめの文字で命令する画面で、画面側を立ち上げます。** 同じ保管庫のフォルダから、`frontend` に移って打ちます（`npm ci` は初めての時だけ）。

```powershell
cd frontend
npm ci
npm start
```

</div>

<div class="step" markdown="1">

**ブラウザで `http://localhost:5173/` を開きます。** `127.0.0.1:5173` では開けません（Vite が、`localhost` の決まった形でだけ待っているため）。

</div>

</div>

<div class="box check" markdown="1">

- 2 つめの画面に `Local: http://localhost:5173/` のような行が出る
- ブラウザにログインの画面が出て、従業員番号でログインできる
- `.tsx` を直して保存すると、ブラウザの画面がすぐ変わる（読み込み直さなくてよい）

</div>

<div class="box warn" markdown="1">

**`.env` に 1 行足しておかないと、5173 番の画面では、ログインの後の書き込みが、全部 403 になります。**
ログイン・一覧を見る・検索は動きますが、登録・更新・削除・ログアウトなどを押すと、裏側が「CSRF Failed: Origin checking failed - http://localhost:5173 does not match any trusted origins.」と断ります。
裏側の「信じてよい送り元」（`settings.py` の `CSRF_TRUSTED_ORIGINS`）の初めの値に 5173 番が無く、Vite の中継が宛先を 8000 番に書きかえるためです。
多くの画面は 403 を受けるとメインメニューへ黙って戻るので、「押すとメインメニューに戻る」ように見えます。工数入力の「更新」だけは、この文がそのまま赤い枠に出ます（5.4）。

</div>

12 月 15 日の版から、この一覧を秘密の設定のファイル（`.env`。01 巻）で決められるようになりました。保管庫の一番上の `.env` に、次の 1 行を足して、裏側を立ち上げ直します。

```text
CSRF_TRUSTED_ORIGINS=http://localhost:5173,http://localhost:8000,http://127.0.0.1:8000
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `CSRF_TRUSTED_ORIGINS=` | 信じてよい送り元の一覧を、`.env` で決める。カンマで区切って並べる |
| `http://localhost:5173` | Vite の手元の画面。これを足すのが目当て |
| `http://localhost:8000,http://127.0.0.1:8000` | 初めの値にあった 2 つ。`.env` に書くと初めの値は使われなくなるので、一緒に書く |

</div>

2026 年 12 月 19 日に、作業用の写しで、5173 から来た形の頼みを本物の窓口に送って確かめました。この 1 行が無いとログアウトが 403、あると 200（うまくいった）になりました。くわしくは [15 巻「直すべき所と直し方」の D-15](./15_直すべき所と直し方.md#64-d-15-手元の画面localhost5173から書き込むと403-になる) にあります。

### 10.3 組み立て（npm run build）

`npm run build` は、`tsc --noEmit && vite build` の 2 つを順に動かします。`&&` は「前がうまくいった時だけ、後ろを動かす」です。

<div class="steps" markdown="1">

1. `tsc --noEmit`: TypeScript の道具で、値の種類が合っているかを全部のファイルで確かめます。ファイルは作りません（`--noEmit`）。合わない所があると、`error TS…` と出して止まり、2 へ進みません。
2. `vite build`: Vite が `src/` の全部のファイルを、ブラウザがそのまま読める少しの数の JavaScript・見た目のファイルにまとめ、`frontend/build/` に出します。

</div>

確かめる範囲は、`tsconfig.json` で決めています。

<div class="code-title">frontend/tsconfig.json（24〜30 行目）</div>

```json
  "include": [
    "src",
    "vite.config.mts"
  ],
  "exclude": [
    "src/tests"
  ]
```

`src/tests` は確かめの範囲から外してあります。自動の確かめのファイルは、組み立ての時ではなく、`npm run test:run` の時に確かめられます。

出す先は、`vite.config.mts` で決めています。

<div class="code-title">frontend/vite.config.mts（46〜50 行目）</div>

```ts
  build: {
    outDir: 'build', // 出力先フォルダ（frontend/build/）。既定値の dist/ では Django から配信されない
    assetsDir: 'static', // JS・CSS・画像の出力先（build/static/）。index.html からは /static/〜 で参照される
    emptyOutDir: true, // ビルドのたびに build/ の中身を空にしてから出力する（古いファイルを残さない）
  },
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `outDir: 'build',` | 出す先は `frontend/build/` です。Vite の決まった出し先 `dist/` では、Django が見つけられません |
| `assetsDir: 'static',` | JavaScript・見た目・絵は `build/static/` に入れ、`/static/〜` の住所で読み込ませます |
| `emptyOutDir: true,` | 組み立てるたびに、`build/` の中を空にしてから出します。古いファイルを残しません |

</div>

Django の側では、`settings.py` で、この `build/` を使うように決めています。

<div class="code-title">hozen_another/settings.py（206〜212 行目）</div>

```python
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'frontend/build/static'),
]

# Reactのbuild内のindex.htmlをテンプレートとして指定
#   main_views.py の react_view が render(request, 'index.html') でこのファイルを返す
TEMPLATES[0]['DIRS'] = [os.path.join(BASE_DIR, 'frontend/build')]
```

`build/index.html` を画面のひな形として返し（2.1 の 2）、`build/static/` の中身を `/static/〜` の住所で配ります。
`vite.config.mts` の出し先と、この 2 か所がそろっていないと、本番で画面が出ません。片方を変える時は、必ずもう片方もそろえます。

### 10.4 保管庫に入っている build と dist

`frontend/build/` と `frontend/dist/` は、どちらも保管庫に入っています（それぞれ 16 ファイル）。

| フォルダ | 中身 | 使われているか |
|---|---|---|
| `build/` | `index.html` と `static/` の中の JavaScript・見た目・絵 | 本番: 自動の確かめと本番出しが毎回作り直して使う。手元: 組み立てないまま `runserver` で 8000 番を開くと、保管庫に入っている（古いかもしれない）物が出る |
| `dist/` | 出し先を決める前の、古い組み立ての結果（`assets/` の住所で読み込む形） | 使われていない |

手元で `npm run build` を打つと、`build/` の中のファイルの名前（`index-NijM2j3d.js` のような、中身から作る名前）が変わり、Git の変更の一覧に出ます。
本番では作り直されるので、記録しなくても本番の画面は変わります。記録するかどうかは、前任者に確かめます。
どちらのフォルダも、保管庫に入れなくてよい物として、15 巻の D-3 に片づけ方があります。

### 10.5 自動の確かめと本番出し

`master` に送ると、自動の確かめと本番出しが、裏側と画面側の自動の確かめと組み立てを流し、全部通った時だけ Azure に出します（09 巻）。
画面側の所は、次の 3 行です。

<div class="code-title">.github/workflows/master_hozen-kosu-react.yml（33〜38 行目）</div>

```yaml
      - name: Frontend tests and build
        run: |
          cd frontend
          npm ci
          npm run test:run
          npm run build
```

`npm ci` で部品を入れ、`npm run test:run` で画面側の自動の確かめ（534 個）を流し、`npm run build` で組み立てられるかを確かめます。
どれか 1 つでも落ちると、本番には出ません。手元で同じ 3 つを通してから送れば、ここで落ちることはまずありません。
本番に出す方の仕事も、もう一度 `npm ci` と `npm run build` をしてから、`frontend/build/` を含めて Azure に送っています（55〜59 行目）。

<div class="summary" markdown="1">

この巻のまとめ

- 直すのはほとんど `frontend/src/` の中です。画面は 49、共通の部品は 16。1 つの画面に、画面・見た目・自動の確かめの、同じ名前のファイルが 3 つあります
- 住所と画面の対応は `index.tsx` の行き先の表にあります。ログインしているかは、各画面が窓口の返事の番号 401 を見て確かめます
- 親は子の部品に値と手順を渡し、子は押された時に親の手順を呼びます。`useState`・`useEffect`・`useNavigate`・`useParams` で、覚える・読み込む・移る・番号を受け取る、をします
- 窓口へは必ず `api`（`api/axios.ts`）で頼みます。401 はログインの画面へ、403 はメインメニューへ。500 や返事が無い時は、何も出ないことがあります
- 工数入力の画面は、作業時間をブラウザのメモ帳に残し、4 つの窓口に頼みます。グラフは Chart.js、時刻の欄は MUI です
- 直したら、手元で `npm run test:run` と `npm run build` を通します。画面の文字は、自動の確かめも見ています
- 手元では `npm start` の 5173 番で画面を見ます。ログインの後の書き込みもするには、`.env` に `CSRF_TRUSTED_ORIGINS` の 1 行を足しておきます（10.2・15 巻の D-15）

</div>

<div class="nextnav" markdown="1">

[← 04 巻 画面を動かす言葉（JavaScript と TypeScript）](./04_JavaScript_TypeScript.md)

[06 巻 裏側を書く言葉（Python） →](./06_Python基礎.md)

</div>
