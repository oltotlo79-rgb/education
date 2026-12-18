<div class="kosu-style" hidden><link rel="stylesheet" href="assets/kosu.css"></div>

<div class="cover" markdown="1">

<p class="vol">04 巻</p>

# 画面を動かす言葉（JavaScript と TypeScript）

<p class="lead">画面のファイル（.tsx）に書いてある、動きの書き方を、このアプリの本物のコードで 1 つずつ読みます。小さな見本は自分のパソコンで動かして、結果を確かめられます。</p>

<p class="meta">読む時間の目安: 90 分 ／ 対象のアプリ: 2026 年 12 月 15 日の版（0f85f3c）</p>

</div>

<div class="goals" markdown="1">

この巻で分かること

- JavaScript と TypeScript の違いと、ブラウザに届く前に「値の種類の札」が外されることが分かる
- 入れ物・値の種類・並び・ひとまとめの値の書き方が読める
- 場合分け（`if`・`? :`・`&&`・`||`・`?.`）と、手順のまとまり（`=>`）が読める
- 窓口に頼んで返事を待つ書き方（`async`・`await`・`try`・`catch`）が分かる
- `import` と `export` で、ファイルどうしがどうつながっているかが分かる
- 値の種類の札（`: string`・`interface` など）が読め、札の間違いを確かめる道具を動かせる

</div>

<div class="toc" markdown="1">

目次

- [1. JavaScript と TypeScript](#1-javascript-と-typescript)
    - [1.1 画面の動きを書く言葉](#11-画面の動きを書く言葉)
    - [1.2 ブラウザは札を読めない](#12-ブラウザは札を読めない)
    - [1.3 見本を自分のパソコンで動かす](#13-見本を自分のパソコンで動かす)
    - [1.4 説明書きの書き方](#14-説明書きの書き方)
- [2. 入れ物と値の種類](#2-入れ物と値の種類)
    - [2.1 const と let](#21-const-と-let)
    - [2.2 値の種類](#22-値の種類)
    - [2.3 文字の中に値を入れる](#23-文字の中に値を入れる)
    - [2.4 数と文字の行き来](#24-数と文字の行き来)
- [3. 並びとひとまとめの値](#3-並びとひとまとめの値)
    - [3.1 並び](#31-並び)
    - [3.2 ひとまとめの値](#32-ひとまとめの値)
    - [3.3 並びに付いている手順](#33-並びに付いている手順)
    - [3.4 画面の中で並びを使う](#34-画面の中で並びを使う)
    - [3.5 同じ手順を繰り返す](#35-同じ手順を繰り返す)
    - [3.6 取り出す書き方と、広げる書き方](#36-取り出す書き方と広げる書き方)
- [4. 場合分けと比べ方](#4-場合分けと比べ方)
    - [4.1 if と else](#41-if-と-else)
    - [4.2 比べる記号](#42-比べる記号)
    - [4.3 かつ・または・ではない](#43-かつまたはではない)
    - [4.4 2 つの値から選ぶ](#44-2-つの値から選ぶ)
    - [4.5 「有る時だけ出す」と「無ければこれ」](#45-有る時だけ出すと無ければこれ)
    - [4.6 途中が無くても止まらない書き方](#46-途中が無くても止まらない書き方)
    - [4.7 「無い」とみなされる値](#47-無いとみなされる値)
    - [4.8 値ごとに分ける（switch）](#48-値ごとに分けるswitch)
- [5. 手順のまとまり](#5-手順のまとまり)
    - [5.1 矢印の書き方](#51-矢印の書き方)
    - [5.2 材料と結果](#52-材料と結果)
    - [5.3 材料の決まった値](#53-材料の決まった値)
    - [5.4 その場で書く短い手順](#54-その場で書く短い手順)
    - [5.5 画面そのものも手順のまとまり](#55-画面そのものも手順のまとまり)
- [6. 返事を待つ書き方](#6-返事を待つ書き方)
    - [6.1 頼んでから、返事が来るまで](#61-頼んでから返事が来るまで)
    - [6.2 ログインの手順を読む](#62-ログインの手順を読む)
    - [6.3 try・catch・finally の通る順番](#63-trycatchfinally-の通る順番)
    - [6.4 await を忘れると](#64-await-を忘れると)
    - [6.5 このアプリの頼み方の数](#65-このアプリの頼み方の数)
- [7. 借りてくる・外に出す](#7-借りてくる外に出す)
    - [7.1 ファイルを分けて、つなぐ](#71-ファイルを分けてつなぐ)
    - [7.2 axios.ts を読む](#72-axiosts-を読む)
    - [7.3 借りてくる形](#73-借りてくる形)
    - [7.4 置き場所の書き方](#74-置き場所の書き方)
    - [7.5 外に出す（export default）](#75-外に出すexport-default)
- [8. 値の種類の札（TypeScript）](#8-値の種類の札typescript)
    - [8.1 札の書き方](#81-札の書き方)
    - [8.2 ひとまとめの値の形（interface）](#82-ひとまとめの値の形interface)
    - [8.3 無くてもよい印と、どれかの印](#83-無くてもよい印とどれかの印)
    - [8.4 形に名前を付ける（type）](#84-形に名前を付けるtype)
    - [8.5 中身の札を渡す](#85-中身の札を渡す)
    - [8.6 言い切る書き方](#86-言い切る書き方)
    - [8.7 札の確かめを動かす（tsc）](#87-札の確かめを動かすtsc)
    - [8.8 札は、動く時には外れる](#88-札は動く時には外れる)
- [9. 決まった道具は 05 巻で](#9-決まった道具は-05-巻で)
- [10. よく出る書き方の早見表](#10-よく出る書き方の早見表)
    - [10.1 早見表](#101-早見表)
    - [10.2 よく見るエラーの文](#102-よく見るエラーの文)

</div>

## 1. JavaScript と TypeScript

### 1.1 画面の動きを書く言葉

03 巻『画面の骨組みと見た目（HTML と CSS）』では、画面の骨組みと見た目を見ました。この巻は、画面の **動き** です。「ボタンを押したら、裏側に頼む」「返ってきたデータを、表に 1 行ずつ並べる」「データが 0 件なら『No data found.』と出す」といった動きが、どう書いてあるかを読みます。

画面は、データを読む時も保存する時も、裏側（周りの人は「バックエンド」と呼びます）の **窓口**（周りの人は「API」と呼びます）に **頼み**（周りの人は「リクエスト」と呼びます）を送り、**返事**（周りの人は「レスポンス」と呼びます）を受け取ります。その書き方は 6. で見ます。

この巻に出てくる名前は、次のとおりです。

- **JavaScript**（ジャバスクリプト）: ブラウザの中で動く、プログラムの言葉の名前です。ブラウザがそのまま読めるプログラムの言葉は、これだけです。
- **TypeScript**（タイプスクリプト）: JavaScript に、**値の種類の札** を付けられるようにした言葉の名前です。マイクロソフトが作りました。書き方の大部分は JavaScript と同じです。
- **Node.js**（ノード・ジェイエス）: ブラウザの外で JavaScript を動かす道具の名前です。01 巻『自分のパソコンで動かす』で入れました。画面を手元で動かす Vite（ヴィート）も、`npm` の命令も、Node.js の上で動いています。この巻では、見本を動かすのに使います。

このアプリの画面側（周りの人は「フロントエンド」と呼びます）は、全部 TypeScript で書いてあります。`frontend/src/` の中のファイルを数えると、次のとおりです。自動の確かめ（周りの人は「テスト」と呼びます）のファイル 65 個は、数に入れていません。

| ファイルの終わり | 数 | 中身 |
|---|---|---|
| `.tsx` | 66 | 画面 49・共通の部品 16・入口の `index.tsx` 1。TypeScript の中に、画面の骨組みも書ける |
| `.ts` | 3 | 骨組みを書かない TypeScript。`api/axios.ts`（窓口に頼む道具）・`setupTests.ts`（自動の確かめの準備）・`vite-env.d.ts`（絵や見た目のファイルを借りてくる時の札の決まり） |
| `.js` | 0 | JavaScript だけのファイルは、ありません |

<div class="box term" markdown="1">

**値の種類**（周りの人は「型」と呼びます）: 数・文字・はい／いいえ など、値がどんな種類かのことです。

**値の種類の札**: TypeScript で、入れ物や材料に「ここには数が入る」と書いておく印です。`: number` のように書きます（8. で見ます）。03 巻の「札」（`<h2>` などの骨組みの札）とは別の物です。この巻で「札」と書いた時は、値の種類の札のことです。

</div>

### 1.2 ブラウザは札を読めない

ブラウザが読めるのは JavaScript だけで、TypeScript の札は読めません。そこで、本番に出す前の組み立て（周りの人は「ビルド」と呼びます）で、札が合っているかを確かめてから、札を外して JavaScript だけのファイルにします。

<figure class="fig"><img src="assets/fig/04-1.svg" alt="frontend/src の .tsx と .ts を、tsc で札の確かめをし、通ったら vite build で札を外して 1 つの JavaScript のファイルにする。札の間違いがあると、確かめの所で止まる"><figcaption><b>図 4-1</b>書いた .tsx が、ブラウザで動く JavaScript になるまで</figcaption></figure>

組み立ての命令は、`frontend/package.json` に書いてあります。

<div class="code-title">frontend/package.json（22〜24 行目）</div>

```json
    "dev": "vite",  
    "start": "vite",  
    "build": "tsc --noEmit && vite build",  
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `"dev": "vite"`・`"start": "vite"` | `npm run dev`（`npm start` でも同じ）で Vite を立ち上げます。手元で画面を見る時の命令です |
| `"build": "tsc --noEmit && vite build"` | `npm run build` で、2 つの命令を順に動かします。`&&` は「前の命令がうまくいった時だけ、後ろを動かす」という意味です |
| `tsc --noEmit` | tsc（ティー・エス・シー。TypeScript の札を確かめる道具の名前）で、札が合っているかを確かめます。`--noEmit` は「確かめるだけで、ファイルは作らない」という意味です |
| `vite build` | Vite が札を外し、全部の画面を JavaScript のファイル 1 つにまとめて、`frontend/build/` に置きます（03 巻） |

</div>

<div class="box point" markdown="1">

**手元で画面を見ている時（`npm run dev`）は、札の確かめをしません。** Vite は、札を外して画面を出すだけです。札を間違えても、手元の画面は動いてしまいます。間違いに気付くのは、`npm run build` をした時か、GitHub に送った後の自動の確かめと本番出し（09 巻『毎日の運用・本番に出す・困った時』）で止まった時です。コードを直したら、本番に出す前に、手元で `npm run build` まで通しておきます。

</div>

VS Code（マイクロソフトの、プログラムを書くための道具の名前）で `.tsx` を開くと、札の間違いのある所に、赤い波線が出ます。マウスを乗せると、何が違うかが出ます。ただし、`frontend` フォルダで `npm.cmd ci` をして、借りてきた部品（周りの人は「ライブラリ」と呼びます）を入れた後でないと（01 巻）、部品が見つからないという赤い波線が、あちこちに出ます。

### 1.3 見本を自分のパソコンで動かす

この巻には、アプリのコードのほかに、短い **見本** が出てきます。見本は、Node.js で動かして、結果を確かめられます。

<div class="steps" markdown="1">

<div class="step" markdown="1">

**練習用のフォルダを作ります。** エクスプローラーで「ドキュメント」を開き、新しいフォルダ `js-renshu` を作ります。アプリのフォルダ（`hozen-kosu-React`）の中には作りません。中に作ると、練習のファイルを保管庫（周りの人は「リポジトリ」と呼びます）に記録してしまうことがあるからです。

</div>

<div class="step" markdown="1">

**VS Code で開きます。** 「ファイル」→「フォルダーを開く」で `js-renshu` を開きます。左の一覧の空いた所を右クリックして「新しいファイル」を選び、`renshu.js` と名前を付けます。

</div>

<div class="step" markdown="1">

**見本を書いて、保存します。** 次の 2 行を書いて、<kbd>Ctrl</kbd> + <kbd>S</kbd> で保存します。

```javascript
console.log("こんにちは");
console.log(1 + 2);
```

</div>

<div class="step" markdown="1">

**動かします。** 上のメニューの「ターミナル」→「新しいターミナル」で、文字で命令する画面（周りの人は「ターミナル」と呼びます）を開き、次の命令（周りの人は「コマンド」と呼びます）を打ちます。

```powershell
node renshu.js
```

</div>

</div>

次のように出れば、うまくいっています。

```text
こんにちは
3
```

`console.log( … )` は、かっこの中の値を、文字で命令する画面に出す手順です。この巻の見本では、結果を見るために使います。アプリのコードでは使っていません（ブラウザの中で使うと、<kbd>F12</kbd> で開く検証の画面の「Console」に出ます）。

<div class="box tip" markdown="1">

- 見本は、`renshu.js` の中身を書きかえて、何度でも使い回して構いません。
- この巻の見本の結果は、Node.js の 22.12.0（01 巻で入れる 22 系）と 25.9.0 の両方で動かして、同じ物が出ることを確かめてあります（8.8 の 1 つだけは、版で違います）。
- 見本の行の頭の空白は、読みやすくするための物です。空白の数が違っても、動きは変わりません。

</div>

### 1.4 説明書きの書き方

コードの中には、人が読むための **説明書き**（周りの人は「コメント」と呼びます）が書けます。説明書きは、動きには関係しません。このアプリには、3 つの書き方が出てきます。

<div class="code-title">frontend/src/MainPage/Login.tsx（26〜27 行目）</div>

```tsx
import api from "../api/axios"; // 共通設定済みのaxiosインスタンス（API通信用）
import axios from "axios"; // エラー判定（axios.isAxiosError）にだけ使用
```

<div class="code-title">frontend/src/MainPage/Login.tsx（51〜60 行目）</div>

```tsx
  /**
   * ログインフォームの送信処理。
   *
   * 入力された従業員番号を数値に変換してサーバーへ送る。
   * サーバーは人員データに登録がある番号ならセッションにログイン情報を保存して
   * { status: "success" } を返し、登録がなければ 400 とエラーメッセージを返す。
   *
   * @param event - フォーム送信イベント（ページの再読み込みを止めるために使う）
   * @returns なし（成功時は画面遷移、失敗時は errorMessage の state に反映）
   */
```

<div class="code-title">frontend/src/MainPage/Login.tsx（95〜96 行目）</div>

```tsx
      {/* システムのロゴ画像 */}
      <img src={logo} alt="業務工数システムロゴ" className={styles["login-logo"]} />
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `// …` | `//` から、その行の終わりまでが説明書きです |
| `/** … */` | `/*` から `*/` までが、何行でも説明書きです。このアプリでは、手順のまとまり（5. で見ます）の前に、この形で何をするかを書いています |
| `@param` ・ `@returns` | 「材料の説明」「結果の説明」という印です（5.2 で見ます） |
| `{/* … */}` | 画面の骨組みの中に書く時の形です。骨組みの中では `//` が使えないので、`{ }` で囲みます |

</div>

<div class="box warn" markdown="1">

説明書きは動きに関係しないので、コードを直した時に、直し忘れて古いまま残ることがあります。説明書きとコードの言うことが違う時は、**コードを信じます**。このアプリの例は、7.2 で見ます。

</div>

## 2. 入れ物と値の種類

### 2.1 const と let

値に名前を付けて取っておく物を、**入れ物**（周りの人は「変数」と呼びます）と言います。入れ物は、`const` か `let` を頭に付けて作ります。

```javascript
let page = 1;
page = 2;
console.log(page);

const size = 20;
size = 30;
console.log(size);
```

これは見本です。`renshu.js` に書いて動かすと、次のように出ます（1 行目の置き場所は、自分のパソコンの物が出ます。後ろの `at …` の行は省きました）。

```text
2
C:\Users\<名前>\Documents\js-renshu\renshu.js:6
size = 30;
     ^

TypeError: Assignment to constant variable.
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `let page = 1;` | `page` という入れ物を作り、`1` を入れます。`let` の入れ物は、後から別の値を入れ直せます |
| `page = 2;` | `page` に `2` を入れ直します。`=` は「等しい」ではなく「右の値を、左の入れ物に入れる」という意味です |
| `const size = 20;` | `const` の入れ物は、一度入れたら入れ直せません |
| `TypeError: Assignment to constant variable.` | 「`const` の入れ物に入れ直そうとした」というエラーです。6 行目で止まったので、7 行目の `console.log(size)` は動いていません |
| `;` | 1 つの文の終わりの印です |

</div>

このアプリの画面側では、`const` が 1,365 か所、`let` が 58 か所です。昔の書き方の `var` は、1 か所もありません。

<div class="box tip" markdown="1">

新しく入れ物を作る時は、まず `const` にします。後で入れ直す必要が出た時だけ `let` にします。入れ直さない入れ物が `const` になっていれば、読む人は「この値は、ここから変わらない」と安心して読めます。

</div>

### 2.2 値の種類

入れ物に入れる値には、種類があります。このアプリでよく出るのは、次の 5 つです。

| 値の種類 | 書き方の例 | 札の書き方（8.） | 意味 |
|---|---|---|---|
| 数 | `20`・`-5`・`1.5` | `number` | 計算できる数 |
| 文字 | `"山田"`・`'山田'` | `string` | `"`・`'` で囲む。どちらで囲んでも同じ |
| はい／いいえ | `true`・`false` | `boolean` | 「OK か」「管理者か」のような、2 つに 1 つの値 |
| 無い | `null` | `null` | 「わざと空にしてある」という印 |
| まだ無い | `undefined` | `undefined` | 「まだ何も入っていない」「その名前の値が無い」 |

`typeof` を付けると、値の種類を調べられます。

```javascript
const name = "山田 太郎";
const page = 1;
console.log(name, page);
console.log(typeof 20, typeof "20", typeof true);
console.log(typeof null, typeof undefined);
```

これは見本です。動かすと、次のように出ます。

```text
山田 太郎 1
number string boolean
object undefined
```

`20` は数、`"20"` は文字です。見た目が同じでも、種類が違います（2.4 で、これが大事になります）。`typeof null` が `object` になるのは、JavaScript の昔からの決まりです。覚えなくて構いません。

このアプリでは、`null` は「まだ読んでいない」「エラーが無い」の印に使われています。たとえばメインメニューの画面は、裏側からデータを読む前の値を `null` にしています（`MainMenu.tsx` の 112〜115 行目）。

### 2.3 文字の中に値を入れる

斜めの引用符 `` ` `` で囲んだ文字の中には、`${ }` で値を入れられます。工数一覧の画面の「編集」のリンクです。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（305〜306 行目）</div>

```tsx
                      <Link
                        to={`/kosu-update/${item.id}`}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `` `/kosu-update/${item.id}` `` | `item.id`（その行の工数データの番号）を、ページの住所（周りの人は「URL」と呼びます）の中に入れます。番号が 12 なら `/kosu-update/12` になります |
| `to={ … }` | リンクの行き先です（03 巻・05 巻） |

</div>

この書き方は、画面側に 284 か所あります。窓口の住所を作る所や、日付を「2026-12-09」の形にする所で、よく使われています。

<div class="box warn" markdown="1">

`${ }` が効くのは、斜めの引用符 `` ` `` で囲んだ時だけです。`"…"` や `'…'` で囲むと、`${item.id}` という字が、そのまま出てしまいます。斜めの引用符は、日本語のキーボードでは <kbd>Shift</kbd> + <kbd>@</kbd> で打てます。

</div>

### 2.4 数と文字の行き来

入力欄に打った値は、数を打つ欄（`type="number"`）でも、**文字** として受け取ります。数として計算したり比べたりする時は、`Number( )` で数に直します。逆に、数を文字に直す時は `String( )` を使います。

```javascript
const id = 12;
console.log(`/kosu-update/${id}`);

const month = String(3).padStart(2, "0");
console.log(`2026-${month}-09`);

console.log(Number("120") + 4);
console.log("123" + 1);
console.log(Number(""), Number("abc"));
```

これは見本です。動かすと、次のように出ます。

```text
/kosu-update/12
2026-03-09
124
1231
0 NaN
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `String(3).padStart(2, "0")` | 数の `3` を文字の `"3"` に直し、2 文字になるまで頭に `"0"` を足して `"03"` にします |
| `Number("120") + 4` | 文字の `"120"` を数に直してから足すので、`124` です |
| `"123" + 1` | 文字に `+` で数を付けると、**足し算ではなく、文字のつなぎ** になります。`1231` です |
| `Number("")` | 空の文字を数に直すと `0` になります |
| `Number("abc")` | 数に直せない時は `NaN`（ナン。「数ではない」という印）になります |

</div>

ログインの画面は、打たれた従業員番号を、送る前に `Number(employee_no)` で数に直しています（`Login.tsx` の 70 行目。6.2 で見ます）。

日付は、`new Date( )` で作った値から、年・月・日を取り出します。管理者の画面で、「今日」の日付を「2026-12-09」の形にしている所です。

<div class="code-title">frontend/src/AdministratorPage/AdministratorLoading.tsx（53〜59 行目）</div>

```tsx
const getTodayDateString = () => {
  const today = new Date();
  const year = today.getFullYear();
  const month = String(today.getMonth() + 1).padStart(2, '0');
  const day = String(today.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
};
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `new Date()` | 今の日時を作ります |
| `today.getFullYear()` | 年（`2026` など）を取り出します |
| `today.getMonth() + 1` | 月を取り出します。**月は 0 から数える** ので（1 月が 0、12 月が 11）、1 を足します |
| `today.getDate()` | 日を取り出します |
| `` return `${year}-${month}-${day}`; `` | 「年-月-日」の形の文字にして、結果として返します（5. で見ます） |

</div>

```javascript
const today = new Date(2026, 11, 9);
console.log(today.getFullYear(), today.getMonth(), today.getDate());

const month = String(today.getMonth() + 1).padStart(2, "0");
const day = String(today.getDate()).padStart(2, "0");
console.log(`${today.getFullYear()}-${month}-${day}`);
```

これは見本です。`new Date(2026, 11, 9)` は、2026 年 **12 月** 9 日を作ります（月の 11 は 12 月）。動かすと、次のように出ます。

```text
2026 11 9
2026-12-09
```

計算には、`+`（足す）・`-`（引く）・`*`（掛ける）・`/`（割る）・`%`（割った余り）を使います。小数を切り上げる時は `Math.ceil( )`、切り捨てる時は `Math.floor( )` です。工数一覧の画面は、全部の件数を 1 ページの件数で割り、切り上げて、ページの数を出しています。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（153〜154 行目）</div>

```tsx
      // 総件数 ÷ 1ページの件数 を切り上げて総ページ数を求める
      setTotalPages(Math.ceil(response.data.count / pageSize));
```

たとえば 45 件を 20 件ずつに分けると、`45 / 20` は `2.25` で、切り上げて 3 ページです。

## 3. 並びとひとまとめの値

### 3.1 並び

値を順番に並べた物を **並び**（周りの人は「配列」と呼びます）と言います。`[ ]` の中に、`,` で区切って書きます。並びの中の 1 つを取り出す時は、`並び[番号]` と書きます。**番号は 0 から数えます。**

工数一覧の画面の、日付から曜日を出す所です。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（75〜81 行目）</div>

```tsx
const getDayOfWeek = (dateStr: string): string => {
  // Date.getDay() の戻り値（0=日曜〜6=土曜）の順に並べた曜日表
  const days = ["日", "月", "火", "水", "木", "金", "土"];
  const date = new Date(dateStr);
  // 不正な日付だと getDay() が NaN になり undefined となるため、空文字で代用する
  return days[date.getDay()] || "";
};
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const days = ["日", "月", … "土"];` | 7 つの文字の並びを作り、`days` に入れます。`days[0]` が `"日"`、`days[1]` が `"月"` です |
| `date.getDay()` | 曜日を、日曜 0・月曜 1 … 土曜 6 の数で返します |
| `days[date.getDay()]` | その数の番目の文字、つまり曜日の字を取り出します |
| `|| ""` | 取り出せなかった時は、空の文字にします（4.5 で見ます） |

</div>

```javascript
const days = ["日", "月", "火", "水", "木", "金", "土"];
console.log(days[new Date("2026-11-09").getDay()]);
console.log(new Date("abc").getDay());
console.log(days[NaN]);
console.log(days[NaN] || "（空）");
```

これは見本です。動かすと、次のように出ます。

```text
月
NaN
undefined
（空）
```

日付になっていない文字（`"abc"`）だと、曜日の数が `NaN` になり、並びから取り出した値は `undefined`（まだ無い）になります。`|| "（空）"` で、その時だけ別の値を使えます。

### 3.2 ひとまとめの値

「名前: 値」をいくつも束ねた物を、**ひとまとめの値**（周りの人は「オブジェクト」と呼びます）と言います。`{ }` の中に、`名前: 値` を `,` で区切って書きます。中の値を取り出す時は、`値.名前` と書きます。

裏側から返ってくる工数一覧のデータは、「ひとまとめの値の並び」です。1 件が 1 つのひとまとめの値で、それが 1 ページ分並んでいます。

<figure class="fig"><img src="assets/fig/04-2.svg" alt="data という並びの中に、id・work_day2・judgement を持つひとまとめの値が 3 つ並んでいる。data[0].work_day2 で 0 番目の就業日を取り出す"><figcaption><b>図 4-2</b>工数一覧のデータの形。並びの中に、ひとまとめの値が並ぶ</figcaption></figure>

```javascript
const data = [
  { id: 1, work_day2: "2026-11-09", judgement: true },
  { id: 2, work_day2: "2026-11-10", judgement: false },
  { id: 3, work_day2: "2026-11-11", judgement: true },
];
console.log(data.length);
console.log(data[0].work_day2);
console.log(data.map((item) => item.work_day2));
console.log(data.filter((item) => item.judgement).length);
console.log(data.find((item) => item.id === 2));
console.log(data.find((item) => item.id === 9));
```

これは見本です。工数一覧のデータの形をまねて、3 件だけ作りました。動かすと、次のように出ます。

```text
3
2026-11-09
[ '2026-11-09', '2026-11-10', '2026-11-11' ]
2
{ id: 2, work_day2: '2026-11-10', judgement: false }
undefined
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `data.length` | 並びの数です。3 件なので `3` |
| `data[0].work_day2` | 0 番目（1 件目）の、`work_day2`（就業日）です |
| `data.map((item) => item.work_day2)` | 1 件ずつ取り出して `item` と呼び、`item.work_day2` だけを集めた、新しい並びを作ります |
| `data.filter((item) => item.judgement)` | `judgement` が `true` の物だけを残した、新しい並びを作ります。2 件残ります |
| `data.find((item) => item.id === 2)` | `id` が 2 の物を、最初の 1 件だけ探して返します |
| `data.find((item) => item.id === 9)` | 見つからない時は `undefined` です |

</div>

ひとまとめの値の中の値は、`値["名前"]` とも書けます。03 巻で見た `styles["login-wrapper"]` は、この書き方です。名前が入れ物に入っている時（たとえば `defData[key]`）や、名前に `-` が入っている時に使います。

### 3.3 並びに付いている手順

`.map` や `.filter` のように、並びや文字には、決まった手順が付いています。画面側（自動の確かめを除く）で使われている数を数えると、次のとおりです。

| 書き方 | 何をするか | 数 |
|---|---|---|
| `並び.map(…)` | 1 つずつ作り直した、新しい並びを作る | 85 |
| `文字.slice(…)`・`並び.slice(…)` | 一部分を切り出す（`"2026-12-09".slice(0, 7)` は `"2026-12"`） | 59 |
| `.length` | 並びの数・文字の数 | 53 |
| `文字.padStart(…)` | 頭に字を足して、決まった長さにする（2.4） | 40 |
| `並び.push(…)` | 並びの最後に足す | 35 |
| `文字.split(…)` | 区切りの字で分けて、並びにする | 19 |
| `.includes(…)` | 中に、その値があるか | 19 |
| `並び.forEach(…)` | 1 つずつ、決まった手順をする | 12 |
| `並び.filter(…)` | 合う物だけを残す | 11 |
| `並び.reduce(…)` | 全部を 1 つの値にまとめる（合計など） | 9 |
| `Object.keys(…)` | ひとまとめの値の、名前だけの並びを作る | 8 |
| `並び.find(…)` | 合う物を 1 つ探す | 7 |

いくつもの手順を、`.` でつないで続けて書くこともできます。工数区分を選ぶ欄の部品で、選び先の並びを作る所です。

<div class="code-title">frontend/src/Components/DefSelect.tsx（68〜77 行目）</div>

```tsx
  const defOptions = Object.keys(defData)
    .filter((key) => key.startsWith("kosu_title_")) // キーが"kosu_title_"で始まるもののみ取得
    .map((key, index) => ({
      value: alphabet[index], // 並び順に応じて記号を設定（0番目 → "A"）
      label: defData[key] || "", // データが存在しない場合は空文字に
    }))
    .filter(({ label }) => label !== ""); // 工数区分名が登録されているもののみ残す

  // オプションリストの末尾に固定値として「休憩」を追加する（作業内容では "$" が休憩を表す）
  defOptions.push({ value: "$", label: "休憩" });
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `Object.keys(defData)` | 工数区分定義のデータ `defData` の、名前（`kosu_title_1` など）だけの並びを作ります |
| `.filter((key) => key.startsWith("kosu_title_"))` | 名前が `kosu_title_` で始まる物だけを残します |
| `.map((key, index) => ({ … }))` | 1 つずつ、`value`（記号 A・B・C…）と `label`（工数区分の名前）のひとまとめの値に作り直します。`index` は 0 から数えた番目です |
| `alphabet[index]` | 62 行目の文字 `"ABC…"` の、`index` 番目の字です。文字も、並びと同じように番号で 1 字取り出せます |
| `.filter(({ label }) => label !== "")` | 名前が空の物を外します |
| `defOptions.push({ value: "$", label: "休憩" });` | 最後に「休憩」を足します |

</div>

`defOptions` は `const` の入れ物ですが、`.push` で中身を足しています。`const` で止められるのは「入れ物の入れ直し」だけで、中身の並びに足すことはできます。

### 3.4 画面の中で並びを使う

並びの `.map` は、画面の骨組みの中で、表の行を作るのに使われます。工数一覧の表の中身です。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（287〜292 行目）</div>

```tsx
                {data.map((item) => (
                  <tr key={item.id}>
                    {/* 就業日と曜日（例: 2026-11-09 (月)） */}
                    <td>{item.work_day2} ({getDayOfWeek(item.work_day2)})</td>
                    {/* 直の名称 */}
                    <td>{formatTyoku(item.tyoku2)}</td>
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `data.map((item) => ( … ))` | 工数のデータを 1 件ずつ `item` として取り出し、`( )` の中の骨組みを 1 つずつ作ります。データが 20 件なら、表の行が 20 できます |
| `<tr key={item.id}>` | 表の 1 行です。`key` は、行を見分ける印です（05 巻） |
| `{item.work_day2}` | その行の就業日を出します |
| `{getDayOfWeek(item.work_day2)}` | 3.1 の手順で曜日を出します。「2026-11-09 (月)」のようになります |

</div>

### 3.5 同じ手順を繰り返す

同じ手順を何度もする時は、**繰り返し**（周りの人は「ループ」と呼びます）の `for` を使います。工数区分の色を 50 色作る所です。

<div class="code-title">frontend/src/Components/DefTable.tsx（47〜56 行目）</div>

```tsx
const generateColorPalette = (): string[] => {
  const colors = [];
  // 360度を50色で分けた間隔（360 / 50 = 7.2 を切り捨てて 7度）
  const step = Math.floor(360 / 50);
  // 工数区分の最大数（50区分）ぶんの色を作る
  for (let i = 0; i < 50; i++) {
    colors.push(`hsl(${(i * step) % 360}, 70%, 50%)`);
  }
  return colors;
};
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const colors = [];` | 空の並びを作ります |
| `for (let i = 0; i < 50; i++) { … }` | `i` を 0 から始めて、`i` が 50 より小さい間、`{ }` の中を繰り返します。1 回ごとに `i++`（`i` に 1 を足す）をします。`i` は 0・1・2 … 49 と変わり、50 回繰り返します |
| `colors.push( … )` | 色の書き方（03 巻）の文字 `hsl(…)` を作って、並びに足します。`i` が 1 なら `hsl(7, 70%, 50%)` です |
| `return colors;` | できた 50 色の並びを、結果として返します |

</div>

画面側の `for` は 31 か所で、ほとんどがこの「0 から数える」形です。並びの全部に同じことをするだけなら、`.map` や `.forEach` で書くことも多いです。

### 3.6 取り出す書き方と、広げる書き方

ひとまとめの値から、中の値をまとめて取り出して、同じ名前の入れ物に入れる書き方があります。メインメニューの画面が、裏側の返事を受け取る所です。

<div class="code-title">frontend/src/MainPage/MainMenu.tsx（165〜168 行目）</div>

```tsx
        const response = await api.get<Response>("/api/main_menu/");
        const { login_data, admin_data } = response.data;
        setData(login_data);
        setAdminData(admin_data);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const { login_data, admin_data } = response.data;` | 返事の中身 `response.data` から、`login_data`（ログインした人のデータ）と `admin_data`（管理者設定）を取り出し、同じ名前の入れ物に入れます。`const login_data = response.data.login_data;` を 2 行書くのと同じです |

</div>

並びからも、`[ ]` で順に取り出せます。`const [employee_no, setNumber] = …` のような形は、並びの 0 番目を `employee_no` に、1 番目を `setNumber` に入れています（9. で見ます）。

逆に、`...` を前に付けると、ひとまとめの値の中身を、別のひとまとめの値の中に **広げて** 入れられます。工数一覧の画面が、窓口に頼む時に付ける値です。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（134〜147 行目）</div>

```tsx
      const response = await api.get("/api/kosu_list/", {
        params: {
          page: page,
          // 検索日がある場合だけ、絞り込み用のパラメータを追加する
          //   day   : 検索日
          //   mode  : "month"=同じ年月のデータすべて / "day"=その日のデータのみ
          //   filter: "true" のときだけサーバー側で絞り込みが行われる
          ...(day && {
            day: day,
            mode: mode ? "month" : "day",
            filter: "true",
          })
        }
      });
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `params: { page: page, … }` | 窓口の住所の後ろに付けて送る値です。`?page=1` のような形で送られます |
| `...(day && { … })` | 検索の日付 `day` が入っている時だけ、`{ day, mode, filter }` の 3 つを広げて足します。`day` が空の時は、何も足しません（`&&` は 4.5 で見ます） |
| `mode ? "month" : "day"` | `mode` が `true` なら `"month"`、そうでなければ `"day"` です（4.4 で見ます） |

</div>

```javascript
const kosu = { work_day2: "2026-11-09" };
const copy = { ...kosu, over_time: 30 };
console.log(copy);

let day = "";
console.log({ page: 1, ...(day && { day: day, filter: "true" }) });
day = "2026-11-09";
console.log({ page: 1, ...(day && { day: day, filter: "true" }) });

const { work_day2, over_time } = copy;
console.log(work_day2, over_time);
```

これは見本です。動かすと、次のように出ます。

```text
{ work_day2: '2026-11-09', over_time: 30 }
{ page: 1 }
{ page: 1, day: '2026-11-09', filter: 'true' }
2026-11-09 30
```

`day` が空の時は `{ page: 1 }` だけ、日付が入っている時は `day` と `filter` が足されているのが分かります。

## 4. 場合分けと比べ方

### 4.1 if と else

「もし〜なら、これをする」と、する事を変えるのが **場合分け**（周りの人は「条件分岐」と呼びます）です。`if (決まり) { … }` と書き、`( )` の中が「はい」の時だけ `{ }` の中をします。「そうでなければ」は `else` です。

工数一覧の画面で、窓口からの返事が「うまくいかなかった」時の分け方です。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（159〜163 行目）</div>

```tsx
        if (err.response?.status === 401) navigate("/login");
        // 403: 権限なし → メインメニューへ
        else if (err.response?.status === 403) navigate("/");
        // その他: サーバーが返したメッセージを表示
        else setError(err.response?.data.message);
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `if (err.response?.status === 401) navigate("/login");` | 返事の番号（周りの人は「ステータスコード」と呼びます）が 401（ログインしていない）なら、ログインの画面へ移ります。する事が 1 つだけの時は、`{ }` を省けます |
| `else if (… === 403) navigate("/");` | そうでなく、403（使ってよい人でない）なら、メインメニューへ移ります |
| `else setError(…);` | どちらでもなければ、裏側が返事に入れた文を、エラーの文として覚えます |

</div>

上から順に見て、最初に「はい」になった所だけをします。画面側の `if` は 642 か所、`else` は 322 か所です。

`if` の `( )` の中には、比べる式だけでなく、値をそのまま書くこともあります。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（212〜214 行目）</div>

```tsx
  if (loading) return <div><Loading isLoading={loading} /></div>;
  // エラー発生時はエラーメッセージだけを出す
  if (error) return <div>Error: {error}</div>;
```

`loading`（読み込み中か）は `true` か `false` です。`error` は、エラーが無い時は `null`、ある時はエラーの文です。`if (error)` は「エラーの文が入っていれば」という意味になります（4.7 で見ます）。`return` は、その場で手順を終えて、後ろの行をしないという意味です。

### 4.2 比べる記号

| 記号 | 意味 | 数 |
|---|---|---|
| `===` | 等しい（値の種類も同じ） | 421 |
| `!==` | 等しくない | 71 |
| `<`・`>` | より小さい・より大きい | ― |
| `<=`・`>=` | 以下・以上 | ― |

比べた結果は、`true` か `false` です。

```javascript
console.log(1 == "1", 1 === "1");
console.log(Number("1") === 1);
```

これは見本です。動かすと、次のように出ます。

```text
true false
true
```

数の `1` と文字の `"1"` は、`===` では「違う」です。入力欄の値（文字）を数と比べる時は、先に `Number( )` で直します。

<div class="box warn" markdown="1">

**等しいかは、`=` を 3 つ並べた `===` で比べます。** `=` が 1 つだと「入れる」、2 つの `==` は値の種類を勝手にそろえてから比べる、別の意味になります（上の見本の `1 == "1"` が `true` になったのは、そのためです）。このアプリには `==` は 1 か所もありません。直す時も `===` を使います。

</div>

### 4.3 かつ・または・ではない

| 記号 | 意味 | 例 |
|---|---|---|
| `&&` | かつ（両方が「はい」の時だけ「はい」） | `a > 0 && a < 10` |
| `||` | または（どちらかが「はい」なら「はい」） | `status === 401 || status === 403` |
| `!` | ではない（「はい」と「いいえ」を逆にする） | `!confirmed` |

`&&` と `||` には、もう 1 つの使い方があります。4.5 で見ます。

### 4.4 2 つの値から選ぶ

`決まり ? はいの時の値 : いいえの時の値` と書くと、2 つの値のどちらかを選べます。工数一覧の「整合性」の欄です。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（294〜301 行目）</div>

```tsx
                    <td
                      className={
                        item.judgement
                          ? styles["status-ok"]
                          : styles["status-ng"]
                      }
                    >
                      {item.judgement ? "OK" : "NG"}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `item.judgement ? styles["status-ok"] : styles["status-ng"]` | 工数の入力が OK（`true`）なら `status-ok` の名札、そうでなければ `status-ng` の名札を付けます（03 巻）。名札で、文字の色が変わります |
| `{item.judgement ? "OK" : "NG"}` | OK なら「OK」、そうでなければ「NG」と出します |

</div>

骨組みの、大きなまとまりを選ぶのにも使います。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（267〜269 行目）</div>

```tsx
        {data.length === 0 ? (
          <p>No data found.</p>
        ) : (
```

データが 0 件なら「No data found.」の文を、そうでなければ、その後ろ（270 行目から）の表を出します。画面側に `? :` は 200 か所ほどあります。

### 4.5 「有る時だけ出す」と「無ければこれ」

`&&` と `||` は、はい／いいえ以外の値にも使えます。

- `A && B` は、A が「有る」なら B を、「無い」なら A を返します。骨組みの中では「A が有る時だけ、B を出す」の意味になります。
- `A || B` は、A が「有る」なら A を、「無い」なら B を返します。「A が無ければ、代わりに B」の意味になります。

ログインの画面の、エラーの文を出す所です。

<div class="code-title">frontend/src/MainPage/Login.tsx（127〜129 行目）</div>

```tsx
          {errorMessage && (
            <div role="alert">{errorMessage}</div>
          )}
```

`errorMessage`（エラーの文）が空の時は何も出さず、文が入っている時だけ、赤い枠のエラーを出します（03 巻）。

工数一覧の画面が、返事の中身を受け取る所です。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（150〜151 行目）</div>

```tsx
      const results = response.data.results || [];
      const pageSize = response.data.page_size || 20;
```

返事に `results`（1 ページ分のデータ）が無ければ空の並びを、`page_size`（1 ページの件数）が無ければ 20 を使います。

### 4.6 途中が無くても止まらない書き方

`?.` は、「途中が無くても、止まらずに『まだ無い』にする」書き方です。

| 書き方 | 意味 |
|---|---|
| `err.response.status` | `err.response` が無い時に、エラーで止まります |
| `err.response?.status` | `err.response` が無ければ、止まらずに `undefined` になります |

裏側が止まっていて返事が来なかった時は、`err.response` がありません。そのため、このアプリでは返事の番号を見る時に、必ず `err.response?.status` と書いています。画面側に `?.` は 379 か所あります。

`??` は `||` に似ていますが、「無い」とみなすのが `null` と `undefined` の時だけです。`0` や空の文字は、そのまま使います。画面側に 14 か所あります。

```javascript
const judgement = false;
console.log(judgement ? "OK" : "NG");

const message = "";
console.log(message || "サーバーエラーが発生しました。");

console.log(0 || 20, 0 ?? 20);

const err = {};
console.log(err.response?.status);
```

これは見本です。動かすと、次のように出ます。

```text
NG
サーバーエラーが発生しました。
20 0
undefined
```

`0 || 20` は、`0` を「無い」とみなすので `20` です。`0 ?? 20` は、`0` をそのまま使うので `0` です。

### 4.7 「無い」とみなされる値

`if ( )`・`&&`・`||`・`? :` では、はい／いいえ以外の値も、「有る」か「無い」かに分けられます。「無い」とみなされるのは、次の 6 つだけです。

| 「無い」とみなされる値 | 意味 |
|---|---|
| `false` | いいえ |
| `0` | 数のゼロ |
| `""` | 空の文字 |
| `null` | 無い |
| `undefined` | まだ無い |
| `NaN` | 数ではない |

これ以外は、全部「有る」とみなされます。`Boolean( )` で確かめられます。

```javascript
console.log(Boolean(""), Boolean(0), Boolean(null));
console.log(Boolean(undefined), Boolean(NaN), Boolean(false));
console.log(Boolean("0"), Boolean(" "), Boolean([]));
```

これは見本です。動かすと、次のように出ます。

```text
false false false
false false false
true true true
```

<div class="box warn" markdown="1">

- 文字の `"0"`、空白 1 つの `" "`、空の並び `[]` は、「有る」になります。
- 数の `0` は「無い」になります。`残業時間 || 20` のように書くと、残業時間が 0 の時にも 20 になってしまいます。0 をそのまま使いたい時は、`??` を使います。

</div>

### 4.8 値ごとに分ける（switch）

1 つの値が何かで、いくつにも分ける時は `switch` が使えます。工数一覧の画面で、直の番号を名前に直す所です。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（56〜67 行目）</div>

```tsx
const formatTyoku = (value: string | number): string => {
  // 文字列で渡されても比較できるよう数値に変換してから判定する
  switch (Number(value)) {
    case 1: return "1直";
    case 2: return "2直";
    case 3: return "3直";
    case 4: return "常昼";
    case 5: return "連1直";
    case 6: return "連2直";
    default: return "";
  }
};
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `switch (Number(value)) { … }` | `value` を数に直した値で分けます |
| `case 1: return "1直";` | 値が `1` なら、「1直」を結果として返して終わります |
| `default: return "";` | どの `case` にも合わなければ、空の文字を返します |

</div>

`switch` は、画面側に 3 か所だけです。直の名前を足したい時（たとえば 7 番）は、`case 6` の下に `case 7: return "…";` の行を足します。同じような直の名前の分け方は、ほかの画面にもあることがあるので、VS Code で `"連2直"` を探して（<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F</kbd>）、全部を確かめます。

## 5. 手順のまとまり

### 5.1 矢印の書き方

いくつかの手順に名前を付けて、何度でも呼び出せるようにした物を、**手順のまとまり**（周りの人は「関数」と呼びます）と言います。このアプリでは、全部 **矢印の書き方**（周りの人は「アロー関数」と呼びます）で書いてあります。

```javascript
const 名前 = (材料1, 材料2) => {
  // する事
  return 結果;
};
```

これは形だけを書いた物で、このままでは動きません。3.1 で見た `getDayOfWeek` は、この形です。

| 部分 | 意味 |
|---|---|
| `const getDayOfWeek =` | 手順のまとまりにも、入れ物と同じように名前を付けます |
| `(dateStr: string)` | **材料**（周りの人は「引数」と呼びます）。呼ぶ時に渡された値が、`dateStr` という名前で使えます。`: string` は札です（8.） |
| `: string` （`)` の後ろ） | 結果の札。「文字を返す」という意味です |
| `=> { … }` | 矢印の後ろの `{ }` が、する事です |
| `return …;` | **結果**（周りの人は「戻り値」と呼びます）を返して、終わります |

呼ぶ時は、`getDayOfWeek("2026-11-09")` のように、名前の後ろの `( )` に材料を入れます。結果の `"月"` が、呼んだ所に返ってきます。

画面側には、`=>` が 747 か所あります。昔の書き方の `function` は、1 か所もありません。ほかの本や資料で `function 名前(材料) { … }` という形を見たら、矢印の書き方と同じ物だと思って構いません。

### 5.2 材料と結果

```javascript
const formatTyoku = (value) => {
  switch (Number(value)) {
    case 1: return "1直";
    case 4: return "常昼";
    default: return "";
  }
};
console.log(formatTyoku(1), formatTyoku("4"), formatTyoku(9) === "");

const add = (a, b) => a + b;
console.log(add(40, 2));

const greet = (name, suffix = "さん") => `${name}${suffix}`;
console.log(greet("山田"), greet("山田", "様"));
```

これは見本です。4.8 の `formatTyoku` を、札を外して短くしました。動かすと、次のように出ます。

```text
1直 常昼 true
42
山田さん 山田様
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `formatTyoku("4")` | 文字の `"4"` を渡しても、中で `Number( )` で数に直すので「常昼」になります |
| `const add = (a, b) => a + b;` | する事が 1 つの式だけの時は、`{ }` と `return` を省けます。式の値が、そのまま結果になります |
| `suffix = "さん"` | 材料に、**決まった値** を書いておけます。呼ぶ時に省くと、決まった値の `"さん"` が使われます |

</div>

### 5.3 材料の決まった値

工数区分を選ぶ欄の部品は、受け取る材料のうち 4 つに、決まった値を書いています。

<div class="code-title">frontend/src/Components/DefSelect.tsx（51〜59 行目）</div>

```tsx
const DefSelect: React.FC<DefSelectProps> = ({
  value,
  onChange,
  defData,
  className = "form-select", // classNameのデフォルト値を設定（※このプロジェクトのCSSには form-select の定義はない）
  name = "time_work", // name属性のデフォルト値を設定
  id = "time_work", // id属性のデフォルト値を設定
  disabled = false, // disabled のデフォルト値を設定（通常は選択可能）
}) => {
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `({ value, onChange, … }) =>` | 材料は 1 つのひとまとめの値で、その中から `value` などを取り出して使います（3.6 の取り出す書き方）。画面の部品（周りの人は「コンポーネント」と呼びます）は、この形で、部品に渡す値（周りの人は「props」と呼びます。05 巻）を受け取ります |
| `className = "form-select"` | 使う画面が `className` を渡さなければ、`"form-select"` を使います |
| `disabled = false` | 渡されなければ、選べる状態にします |

</div>

55 行目の説明書きにあるとおり、`form-select` という名札の見た目の決まりは、このアプリのどの `.css` にもありません。名札を付けても、何も効いていません（03 巻で見た `input-focus` と同じです）。

### 5.4 その場で書く短い手順

手順のまとまりには、名前を付けずに、その場で書くこともできます。画面の骨組みの中で、「押された時にすること」を書く時によく使います。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（250〜255 行目）</div>

```tsx
            <button
              onClick={() => handleSearch(true)}
              className="light_blue_button"
            >
              指定月
            </button>
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `onClick={ … }` | ボタンが押された時にする事です |
| `() => handleSearch(true)` | 材料の無い、その場の手順です。押されると、`handleSearch(true)`（202〜207 行目。「指定月」で探す）を呼びます |

</div>

<div class="box warn" markdown="1">

`onClick={handleSearch(true)}` のように `() =>` を書き忘れると、押した時ではなく、**画面を描いた時に** `handleSearch(true)` が動いてしまいます。押した時に材料を付けて呼びたい時は、必ず `() =>` で包みます。

</div>

ログインの画面の、従業員番号の欄にも、その場の手順があります。

<div class="code-title">frontend/src/MainPage/Login.tsx（118〜122 行目）</div>

```tsx
            onChange={(e) => {
              // 入力値をそのまま state に保存する（空欄のときは空文字）
              const value = e.target.value;
              setNumber(value === "" ? "" : value);
            }}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `onChange={(e) => { … }}` | 欄の中身が変わるたびにする事です。材料の `e` に、何が起きたかが入っています |
| `e.target.value` | 打たれた後の、欄の中身（文字）です |
| `setNumber( … )` | 画面が覚えている値（周りの人は「state」と呼びます）を変えます（9. と 05 巻） |

</div>

### 5.5 画面そのものも手順のまとまり

画面のファイルの中心も、矢印の書き方の手順のまとまりです。

<div class="code-title">frontend/src/MainPage/Login.tsx（43 行目）</div>

```tsx
const Login: React.FC = () => {
```

`Login` という名前の、材料の無い手順のまとまりです。139 行目の `};` までが中身で、最後の `return ( … );`（93〜138 行目）で、画面の骨組みを結果として返します。`: React.FC` は「これは画面の部品です」という札です。画面の部品のしくみは、05 巻『画面側のしくみ（React）』で見ます。

## 6. 返事を待つ書き方

### 6.1 頼んでから、返事が来るまで

画面は、データを読む時も保存する時も、裏側の **窓口** に **頼み** を送り、**返事** を受け取ります（1.1）。返事が来るまでには、少し時間がかかります（データが多いと、何秒もかかることがあります）。

その間、ブラウザは止まりません。ほかのボタンを押したり、画面を動かしたりできます。そのかわり、プログラムの方で「返事が来るまで、次の行に進まずに待つ」と書く必要があります。それが `async` と `await` です。

<figure class="fig"><img src="assets/fig/04-3.svg" alt="画面側が await api.post で裏側の窓口に頼み、返事が来るまで待つ。うまくいった返事なら try の続きへ、断られた返事なら catch へ飛ぶ。finally はどちらの時も最後に通る"><figcaption><b>図 4-3</b>窓口に頼んで、返事を待つ（ログインの画面の場合）</figcaption></figure>

| 書き方 | 意味 |
|---|---|
| `async () => { … }` | 「この手順のまとまりの中で、待つことがある」という印です |
| `await 頼み` | 返事が来るまで、ここで待ちます。`async` の付いた手順の中でだけ書けます |
| `try { … }` | まず、ここをします |
| `catch (err) { … }` | `try` の中でエラーが起きたら（窓口に断られた時を含む）、すぐにここへ飛びます。`err` に、エラーの中身が入っています |
| `finally { … }` | うまくいった時も、エラーの時も、最後に必ずここを通ります |

### 6.2 ログインの手順を読む

ログインの画面で、「ログイン」ボタンを押した時の手順です。

<div class="code-title">frontend/src/MainPage/Login.tsx（61〜89 行目）</div>

```tsx
  const handleSubmit = async (
    event: React.SyntheticEvent<HTMLFormElement>
  ): Promise<void> => {
    // フォーム送信によるページ再読み込み（ブラウザ標準の動作）を止め、前回のエラー表示を消す
    event.preventDefault();
    setErrorMessage("");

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
    } catch (err) {
      // サーバーからの応答があるエラー: ステータスコードで処理を分ける
      if (axios.isAxiosError(err)) {
        // 401: 未ログイン → ログイン画面へ（この画面自身）
        if (err.response?.status === 401) navigate("/login");
        // その他（400: 未登録の従業員番号・工数区分定義が1件もない など）: サーバーのメッセージを表示
        else setErrorMessage(err.response?.data.message);
      // 通信以外の予期しないエラー
      } else setErrorMessage("不明なエラーが発生しました。IT担当者に連絡してください。");
    }
  };
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `const handleSubmit = async ( … ): Promise<void> => {` | `handleSubmit` という、待つことがある手順のまとまりです。材料は `event`（何が起きたか）。`Promise<void>` は「待つことがあり、結果は返さない」という札です |
| `event.preventDefault();` | ブラウザがふつうにする「ページを読み込み直す」を止めます。止めないと、画面が最初からになってしまいます |
| `setErrorMessage("");` | 前のエラーの文を消します |
| `await api.post("/api/login/", { … })` | 窓口 `/api/login/` に、従業員番号を数に直して送り、返事を待ちます。`api` は 7.2 で見ます |
| `const data = response.data;` | 返事の中身です。裏側が文字で書いたデータの形（周りの人は「JSON」と呼びます）で返した物が、ひとまとめの値になって入っています |
| `if (data.status === "success") { navigate("/"); }` | 中身の `status` が `"success"` なら、メインメニュー（`/`）へ移ります |
| `catch (err) { … }` | 窓口が断った時（返事の番号が 400 や 401 など）は、ここへ飛びます |
| `axios.isAxiosError(err)` | エラーが、窓口に頼んだ時のエラーかを見分けます |
| `err.response?.data.message` | 裏側が返事に入れた、断った理由の文です。番号が 400（登録の無い従業員番号など）の時は、この文を出します |
| `else setErrorMessage("不明なエラー…")` | 窓口のエラーでない時（コードの書き間違いなど）は、決まった文を出します |

</div>

<div class="box memo" markdown="1">

68 行目の `try` の前の 2 行は、待たずにすぐ動きます。`await` の行で返事を待ち、返事が来たら 71 行目から続きます。返事の番号ごとに、どの画面がどう動くかの一覧は、05 巻にあります。

</div>

### 6.3 try・catch・finally の通る順番

メインメニューの画面は、開いた時に、ログインした人のデータを読みます。こちらは `finally` もあります。

<div class="code-title">frontend/src/MainPage/MainMenu.tsx（162〜182 行目）</div>

```tsx
    const fetchData = async () => {
      try {
        // GET /api/main_menu/ : ログイン者の人員データと最新の管理者設定を取得
        const response = await api.get<Response>("/api/main_menu/");
        const { login_data, admin_data } = response.data;
        setData(login_data);
        setAdminData(admin_data);
      } catch (err) {
        // サーバーからの応答があるエラー: ステータスコードで処理を分ける
        if (axios.isAxiosError(err)) {
          // 401: 未ログイン、または工数区分定義Verが未選択 → ログイン画面へ
          if (err.response?.status === 401) navigate("/login");
          // その他: サーバーが返したメッセージを表示
          else setError(err.response?.data.message);
        // 通信以外の予期しないエラー
        } else setError("不明なエラーが発生しました。IT担当者に連絡してください。");
      } finally {
        // 成功・失敗どちらでも読み込み中表示を終了する
        setLoading(false);
      }
    };
```

`finally` の中の `setLoading(false)` は、「読み込み中」の表示を終わらせます。うまくいった時も、断られた時も、読み込み中のままにならないように、`finally` に書いてあります。

通る順番を、見本で確かめます。

```javascript
// 0.5 秒たってから、うまくいった返事か、断りの返事を返す（窓口の代わり）
const ask = (ok) =>
  new Promise((resolve, reject) => {
    setTimeout(() => {
      if (ok) resolve({ status: "success" });
      else reject(new Error("断られました"));
    }, 500);
  });

const run = async () => {
  try {
    console.log("1. 頼みます");
    const data = await ask(true);
    console.log("2. 返事:", data.status);
    await ask(false);
    console.log("ここは通りません");
  } catch (err) {
    console.log("3. うまくいきませんでした:", err.message);
  } finally {
    console.log("4. 最後に必ず通ります");
  }
};

run();
console.log("5. 待っている間に、ほかの手順が進みます");
```

これは見本です。初めの `ask` は、本物の窓口の代わりに、0.5 秒待ってから返事を返す手順です（中の書き方は覚えなくて構いません）。動かすと、次のように出ます。

```text
1. 頼みます
5. 待っている間に、ほかの手順が進みます
2. 返事: success
3. うまくいきませんでした: 断られました
4. 最後に必ず通ります
```

<div class="explain" markdown="1">

| 出た順 | なぜ |
|---|---|
| 1 → 5 | `run()` の中の `await` で返事を待っている間に、`run()` の後ろの行（5.）が先に動きます。ブラウザが止まらないのと同じです |
| 2 | 0.5 秒たって、うまくいった返事が来たので、`await` の次の行に進みます |
| 3 | 2 回目は断られたので、「ここは通りません」の行を飛ばして、`catch` へ飛びます |
| 4 | 最後に `finally` を通ります |

</div>

### 6.4 await を忘れると

```javascript
const ask = () =>
  new Promise((resolve) => {
    setTimeout(() => resolve({ status: "success" }), 300);
  });

const run = async () => {
  const response = ask(); // await を忘れた
  console.log(response);
  console.log(response.status);

  const response2 = await ask();
  console.log(response2);
};

run();
```

これは見本です。動かすと、次のように出ます。

```text
Promise { <pending> }
undefined
{ status: 'success' }
```

`await` を忘れると、返事を待たずに次の行へ進みます。入れ物に入るのは返事の中身ではなく、「後で返事が来る」という約束（`Promise { <pending> }`。`pending` は「まだ」という意味）です。中身を見ると `undefined` になります。

<div class="box warn" markdown="1">

窓口に頼む行（`api.get`・`api.post`・`api.put`・`api.delete`）には、必ず `await` を付けます。忘れると、エラーにならずに「データが空のまま」「保存したのに、前の画面のまま」のような、気付きにくい不具合（周りの人は「バグ」と呼びます）になります。

</div>

### 6.5 このアプリの頼み方の数

画面側（自動の確かめを除く）で数えると、次のとおりです。

| 書き方 | 何を頼むか | 数（ファイルの数） |
|---|---|---|
| `await api.get(…)` | 読む | 48 か所（47） |
| `await api.post(…)` | 送る・新しく作る | 30 か所（19） |
| `await api.put(…)` | 今ある物を直す | 8 か所（7） |
| `await api.delete(…)` | 消す | 8 か所（8） |

`async` は 99 か所、`try` は 98 か所、`finally` は 68 か所、`axios.isAxiosError` は 90 か所（48 ファイル）あります。ほとんどの画面が、6.2・6.3 と同じ形で頼んでいます。1 つの画面を新しく作る時も、近い画面の形をまねると間違えにくいです。

4 つの頼み方の使い分けと、返事の番号（401・403 など）ごとの画面の動きは、05 巻で詳しく見ます。

## 7. 借りてくる・外に出す

### 7.1 ファイルを分けて、つなぐ

画面側のプログラムは、69 のファイルに分かれています。ほかのファイルの物を使う時は、**借りてきます**（周りの人は「インポート」と呼び、`import` と書きます）。借りられるのは、相手のファイルが **外に出した**（周りの人は「エクスポート」と呼び、`export` と書きます）物だけです。

<figure class="fig"><img src="assets/fig/04-4.svg" alt="Login.tsx が、左の借りてきた部品 react・react-router-dom・axios と、右のこのアプリの中の ../api/axios・../img/TitleRogo.png・Login.module.css を借りてくる。外に出した Login を index.tsx が借りる"><figcaption><b>図 4-4</b>ログインの画面が借りてくる物と、ログインの画面を借りるファイル</figcaption></figure>

### 7.2 axios.ts を読む

いちばん短い例として、窓口に頼む道具を作っている `frontend/src/api/axios.ts`（全部で 45 行）を見ます。

<div class="code-title">frontend/src/api/axios.ts（22 行目）</div>

```ts
import axios from "axios";  
```

<div class="code-title">frontend/src/api/axios.ts（45 行目）</div>

```ts
export default api;
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `import axios from "axios";` | 借りてきた部品の axios（アクシオス。窓口に頼むための部品の名前）を借りて、`axios` という名前で使えるようにします |
| `export default api;` | このファイルで作った `api`（29〜40 行目）を、外に出します。ほかのファイルは `import api from "../api/axios";` で借ります |

</div>

その間の 29〜40 行目で、`axios.create({ … })` を使って、全部の画面で使う頼む道具 `api` を作っています。中身（ブラウザの覚え書きと合言葉を、頼むたびに付ける決まり）は、05 巻で読みます。

<div class="box warn" markdown="1">

このファイルの頭の説明書きは、少し古いままです。

<div class="code-title">frontend/src/api/axios.ts（9〜10 行目）</div>

```ts
 * 主な機能   :
 *   - 接続先の基準URL（baseURL）の設定
```

「つなぐ先の住所（`baseURL`）を決める」と書いてありますが、30 行目の説明書きとコードのとおり、今は決めていません。また、14〜15 行目の「関連ファイル」にある `frontend/.env.production` は、今の保管庫にはありません。前は使っていた物の名残です。1.4 で見たとおり、こういう時はコードを信じます。

</div>

### 7.3 借りてくる形

ログインの画面の頭で、借りてきている所です。

<div class="code-title">frontend/src/MainPage/Login.tsx（24〜29 行目）</div>

```tsx
import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import api from "../api/axios"; // 共通設定済みのaxiosインスタンス（API通信用）
import axios from "axios"; // エラー判定（axios.isAxiosError）にだけ使用
import logo from "../img/TitleRogo.png"; // 画面上部に表示するシステムのロゴ画像
import styles from "../styles/MainPage/Login.module.css";
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `import 名前 from "…";` | 相手のファイルが `export default` で外に出した物を、`名前` で借ります。名前は、借りる側で決めてよい（`TitleRogo.png` を `logo` と呼んでいる） |
| `import { Link, useNavigate } from "…";` | 相手が名前を付けて外に出した物を、その名前で借ります。`{ }` の中の名前は、相手と同じでなければいけません |
| `import React, { useState } from "react";` | 両方を 1 行で借ります |
| `"react"`・`"react-router-dom"`・`"axios"` | `./` や `../` で始まらない名前は、借りてきた部品です。`frontend/node_modules/` の中にあります（`npm ci` で入れた物。11 巻『使っている部品の一覧』） |
| `"../api/axios"` | `./` や `../` で始まる名前は、このアプリの中のファイルです（7.4） |
| `logo`・`styles` | 絵や見た目のファイルも借りられます。絵は、組み立てた後の住所（文字）になり、見た目のファイルは、名札の表になります（03 巻） |

</div>

画面側の `import` の行は 459 行あります。ファイルを開いたら、まず頭の `import` を見ると、その画面が何を使っているかが分かります。

### 7.4 置き場所の書き方

`import` の `" "` の中の、ファイルの置き場所の書き方（周りの人は「パス」と呼びます）は、**借りる側のファイルがあるフォルダ** から数えます。

| 書き方 | 意味 | `src/MainPage/Login.tsx` から書いた時 |
|---|---|---|
| `./名前` | 同じフォルダの中 | `./Help` → `src/MainPage/Help.tsx` |
| `../名前` | 1 つ上のフォルダの中 | `../api/axios` → `src/api/axios.ts` |
| `../../名前` | 2 つ上のフォルダの中 | （このアプリの画面ではあまり使わない） |
| `./` も `../` も無い | 借りてきた部品 | `axios` → `frontend/node_modules/axios` |

`.tsx` と `.ts` は、終わりを省いて書きます。絵（`.png`）と見た目（`.css`）は、終わりまで書きます。

### 7.5 外に出す（export default）

画面のファイルの最後の行は、どれも `export default 名前;` です。

<div class="code-title">frontend/src/MainPage/Login.tsx（144 行目）</div>

```tsx
export default Login;
```

画面側の 69 ファイルのうち、66 ファイルが `export default` で 1 つずつ外に出しています（出していないのは、入口の `index.tsx` と、`setupTests.ts`・`vite-env.d.ts` の 3 つ）。名前を付けて外に出す形（`export const …`）は、このアプリでは使っていません。

外に出した `Login` は、入口の `index.tsx` が借りています。

<div class="code-title">frontend/src/index.tsx（33 行目）</div>

```tsx
import Login from './MainPage/Login';
```

`index.tsx` は `src/` のすぐ下にあるので、`./MainPage/Login` です。借りた `Login` は、179 行目の行き先の表で、住所 `/login` の画面として使われています（05 巻）。

<div class="box warn" markdown="1">

ファイルの名前を変えたり、別のフォルダに動かしたりすると、そのファイルを借りている所の `import` を、全部直す必要があります。直し忘れると、札の確かめ（`npm run build`）で、次のようなエラーになって止まります（練習用のフォルダで、無いファイルを借りて試した物です）。

```text
imp.ts(1,17): error TS2307: Cannot find module './api/axioss' or its corresponding type declarations.
```

「`./api/axioss` というファイルが見つからない」という意味です。

</div>

## 8. 値の種類の札（TypeScript）

### 8.1 札の書き方

TypeScript では、入れ物や材料の名前の後ろに `: 値の種類` と書いて、そこに入る値の種類を決めておけます。これが **値の種類の札** です。

| 札 | 意味 | このアプリの例 |
|---|---|---|
| `: number` | 数 | `employee_no: number` |
| `: string` | 文字 | `dateStr: string` |
| `: boolean` | はい／いいえ | `judgement: boolean` |
| `: string[]` | 文字の並び | `(): string[]`（3.5 の結果） |
| `: Kosu[]` | `Kosu` の形の並び | 工数一覧のデータ（8.5） |
| `: void` | 結果を返さない | `Promise<void>`（6.2） |
| `: string | null` | 文字か、無い（8.3） | エラーの文 |

札を付けておくと、間違った種類の値を入れた時に、札の確かめ（`tsc`）が教えてくれます。札を省いても、TypeScript が入れた値から種類を読み取ります。`const page = 1;` なら、`page` は数です。

### 8.2 ひとまとめの値の形（interface）

ひとまとめの値に、どんな名前の値が、どの種類で入っているかは、`interface` で決めます。工数一覧の 1 件の形です。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（37〜44 行目）</div>

```tsx
interface Kosu {
  id: number; // 工数データのID（主キー）。編集・削除画面のURLに使う
  employee_no3: number; // 従業員番号
  name: string; // 氏名
  work_day2: string; // 就業日（"YYYY-MM-DD"）
  tyoku2: string; // 直の番号（"1"〜"6"。formatTyoku で表示名に変換する）
  judgement: boolean; // 工数入力OK/NG判定（true: 入力内容に不整合なし）
}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `interface Kosu { … }` | `Kosu` という形を決めます。形の名前は、大文字で始めるのが決まりです |
| `id: number;` | `id` には数が入ります |
| `work_day2: string;` | `work_day2`（就業日）には文字が入ります。日付も、裏側からは `"2026-11-09"` のような文字で届きます |
| `judgement: boolean;` | `judgement`（OK か）には `true` か `false` が入ります |

</div>

この形は、裏側の窓口が返す 1 件の中身に合わせて、画面側で書いた物です。裏側の返す中身を変えた時は（07 巻『裏側のしくみ（Django）』）、ここも合わせて直します。画面側に `interface` は 97 個（61 ファイル）あります。

### 8.3 無くてもよい印と、どれかの印

工数区分を選ぶ欄の部品が、受け取る値の形です。

<div class="code-title">frontend/src/Components/DefSelect.tsx（27〜35 行目）</div>

```tsx
interface DefSelectProps {
  value: string; // セレクトボックスの現在の選択値（工数区分の記号1文字、"$"=休憩、""=未選択）
  onChange: (event: React.ChangeEvent<HTMLSelectElement>) => void; // 値変更時に呼ばれる親側の関数
  defData: { [key: string]: string | undefined }; // 工数区分定義データ（キー "kosu_title_1"〜"kosu_title_50" に工数区分名が入る）
  className?: string; // select要素に付けるCSSクラス名（省略時は "form-select"）
  name?: string; // セレクトボックスのname属性（省略時は "time_work"）
  id?: string; // セレクトボックスのid属性（省略時は "time_work"）
  disabled?: boolean; // true のとき選択不可（グレー表示）にする。省略時は false
}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `className?: string;` | 名前の後ろの `?` は、「渡さなくてもよい」という印です。渡さない時は、5.3 の決まった値が使われます |
| `onChange: (event: …) => void;` | 手順のまとまりを受け取る、という札です。「`event` を材料にして、結果を返さない手順」の形です |
| `{ [key: string]: string | undefined }` | 「名前は何でもよい文字で、値は文字か `undefined`」という形のひとまとめの値です |
| `string | undefined` | `|` は「どれか」という意味です。「文字か、まだ無い」のどちらかが入ります |

</div>

`|` は、`useState<string | null>(null)`（文字か、無い）のような形でもよく出てきます。「最初は `null` で、後で文字が入る」値です。

### 8.4 形に名前を付ける（type）

`type` でも、形に名前を付けられます。このアプリでは、`TeamCalendar.tsx`・`TeamOverTime.tsx`・`TeamView.tsx` の 3 か所だけで、どれも同じ形です。

<div class="code-title">frontend/src/TeamPage/TeamCalendar.tsx（51〜54 行目）</div>

```tsx
/** 「従業員番号_就業日」（例: "12345_2026-11-09"）をキーに工数データを引ける対応表 */
type KosuMap = {
  [key: string]: Kosu;
};
```

「名前は何でもよい文字（`"12345_2026-11-09"` のような形）で、値は `Kosu` の形」という、引き出しの多い棚のような形です。

### 8.5 中身の札を渡す

`< >` の中に札を書いて、「中身はこの種類」と伝える書き方があります。

<div class="code-title">frontend/src/KosuPage/KosuList.tsx（97 行目）</div>

```tsx
  const [data, setData] = useState<Kosu[]>([]); // 表に表示する工数データ（現在のページ分）
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `useState<Kosu[]>([])` | 画面が覚えている値の中身は「`Kosu` の形の並び」で、最初は空の並び `[]` です（`useState` は 9. と 05 巻） |
| `api.get<Response>("/api/main_menu/")` | 3.6 で見た行です。返事の中身は `Response` の形（`MainMenu.tsx` の 93〜96 行目）です |

</div>

### 8.6 言い切る書き方

TypeScript が「無いかもしれない」と考える所で、書いた人が「必ず有る」と言い切る書き方があります。

<div class="code-title">frontend/src/index.tsx（298 行目）</div>

```tsx
const root = ReactDOM.createRoot(document.getElementById('root') as HTMLElement);
```

<div class="code-title">frontend/src/Components/DefTable.tsx（79〜84 行目）</div>

```tsx
  const titles = Object.keys(defData)
    .filter((key) => key.startsWith("kosu_title_") && defData[key])
    .map((key, index) => ({
      title: defData[key]!, // 直前の filter で空でないことを確認済みのため「!」で undefined でないと明示する
      color: colorPalette[index],
    }));
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `document.getElementById('root') as HTMLElement` | `id="root"` の札（03 巻）を探す手順は、見つからない時に `null` を返すことがあります。`as HTMLElement` で「必ず見つかる」と言い切っています |
| `defData[key]!` | 後ろの `!` も、「`undefined` ではない」と言い切る印です。直前の `.filter` で空の物を外したので、言い切ってよい、と説明書きにあります |

</div>

<div class="box warn" markdown="1">

`as` と `!` は、札の確かめを **黙らせるだけ** です。本当に無かった時は、動かした時にエラーになります。札の確かめのエラーを消すために、理由なく `as` や `!` を足してはいけません。

</div>

### 8.7 札の確かめを動かす（tsc）

札の確かめのやり方は、`frontend/tsconfig.json` に書いてあります。

<div class="code-title">frontend/tsconfig.json（13〜21 行目）</div>

```json
    "strict": true,
    "forceConsistentCasingInFileNames": true,
    "noFallthroughCasesInSwitch": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
```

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

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `"strict": true` | 厳しく確かめます。`null` かもしれない値をそのまま使う所なども、間違いとして知らせます |
| `"noFallthroughCasesInSwitch": true` | `switch` の `case` で、`return` などを書き忘れて次の `case` に流れてしまう所を、間違いとして知らせます |
| `"noEmit": true` | 確かめるだけで、ファイルは作りません（ファイルを作るのは Vite） |
| `"jsx": "react-jsx"` | `.tsx` の中の骨組みを、React の形として読みます |
| `"include": [ "src", … ]` | `src/` の中を確かめます |
| `"exclude": [ "src/tests" ]` | 自動の確かめのファイル（`src/tests/`）は、札の確かめから外します |

</div>

札を間違えると、どう知らせてくれるかを、練習用のフォルダで試します。

<div class="box try" markdown="1">

1. 1.3 の `js-renshu` フォルダに、`sample.ts` というファイルを作り、下の見本を書いて保存します。
2. 文字で命令する画面で、`npm.cmd install typescript@=7.0.2` と打ちます。フォルダの中に、札の確かめの道具 tsc の 7.0.2（アプリと同じ版）が入ります。インターネットにつながっている必要があります。
3. `npx.cmd tsc --noEmit --strict --pretty false sample.ts` と打ちます。

`npm.cmd`・`npx.cmd` と書くのは、PowerShell の「スクリプトの実行が無効」というエラーに当たらないためです（01 巻）。

</div>

```typescript
interface Kosu {
  id: number;
  work_day2: string;
  judgement: boolean;
}
const a: Kosu = { id: "12", work_day2: "2026-11-09", judgement: true };
const b: Kosu = { id: 13, work_day2: "2026-11-10" };

const formatTyoku = (value: string | number): string => {
  return String(value) + "直";
};
formatTyoku(true);

let errorMessage: string = "";
errorMessage = null;
```

これは見本です。わざと 4 か所、札と合わない値を書きました。tsc 7.0.2 で確かめると、次のように出ます。

```text
sample.ts(6,19): error TS2322: Type 'string' is not assignable to type 'number'.
sample.ts(7,7): error TS2741: Property 'judgement' is missing in type '{ id: number; work_day2: string; }' but required in type 'Kosu'.
sample.ts(12,13): error TS2345: Argument of type 'boolean' is not assignable to parameter of type 'string | number'.
sample.ts(15,1): error TS2322: Type 'null' is not assignable to type 'string'.
```

<div class="explain" markdown="1">

| 出た文 | 意味（ふつうの言葉で） |
|---|---|
| `sample.ts(6,19)` | `sample.ts` の 6 行目の、左から 19 字目です |
| `Type 'string' is not assignable to type 'number'.` | 数の札の所（`id`）に、文字の `"12"` を入れようとしています |
| `Property 'judgement' is missing …` | `Kosu` の形なのに、`judgement` がありません |
| `Argument of type 'boolean' is not assignable to parameter of type 'string | number'.` | 「文字か数」の材料に、はい／いいえの `true` を渡しています |
| `Type 'null' is not assignable to type 'string'.` | 文字の札の入れ物に、`null` を入れようとしています |

</div>

`--pretty false` を付けないと、色が付き、間違えた行と、その下に `~~` の印が付いた形で出ます。中身は同じです。

アプリ全部の札を確かめる時は、`frontend` フォルダで `npm.cmd run build` と打ちます（前半が `tsc --noEmit` です）。

### 8.8 札は、動く時には外れる

札は、確かめる時だけに使われ、動く時には外れています。メインメニューの画面に、それがよく分かる説明書きがあります。

<div class="code-title">frontend/src/MainPage/MainMenu.tsx（76〜79 行目）</div>

```tsx
interface Admin {
  administrator_employee_no1: number; // 問い合わせ担当者の従業員番号1（サーバーでは文字列項目のため比較時に Number() で数値化）
  administrator_employee_no2: number; // 問い合わせ担当者の従業員番号2
  administrator_employee_no3: number; // 問い合わせ担当者の従業員番号3
```

札では数（`number`）としていますが、説明書きのとおり、裏側からは **文字** で届きます。札は、裏側から届いた中身までは確かめません。そのため、231 行目で `Number(adminData.administrator_employee_no1) === data?.employee_no` のように、わざわざ数に直してから比べています。直さずに `===` で比べると、文字と数なので、いつも「違う」になってしまいます（4.2）。

同じことを、見本で確かめます。

```typescript
interface Kosu {
  id: number;
  work_day2: string;
}
const kosu: Kosu = { id: "12", work_day2: "2026-11-09" };
console.log(kosu.id + 1);
```

これは見本です。`kakunin.ts` という名前で保存して、tsc で確かめると、5 行目が間違いとして知らされます。

```text
kakunin.ts(5,22): error TS2322: Type 'string' is not assignable to type 'number'.
```

ところが、同じファイルを Node.js でそのまま動かすと（`node kakunin.ts`）、札を外して動き、次のように出ます。

```text
121
```

`id` には文字の `"12"` が入っているので、`+ 1` は足し算ではなく文字のつなぎ（2.4）になり、`121` です。札の確かめを通さずに動かすと、こういう間違いがそのまま動きます。

<div class="box memo" markdown="1">

`.ts` のファイルを `node` でそのまま動かせるのは、新しい版の Node.js だけです。上の結果は Node.js 25.9.0 で動かした物です。01 巻で入れる 22 系の 22.12.0 で同じことをすると、札を読めずに、`SyntaxError: Unexpected identifier 'Kosu'`（`Kosu` という思わぬ言葉がある）というエラーで止まりました。その時は、結果を読むだけで十分です。

</div>

<div class="box point" markdown="1">

札は「書いた人どうしの約束」で、確かめるのは tsc だけです。裏側から届いたデータや、入力欄に打たれた値が本当にその種類かは、札では分かりません。数として使う値は `Number( )` で直してから使う、という書き方が、このアプリのあちこちにあるのは、そのためです。

</div>

## 9. 決まった道具は 05 巻で

画面のファイルには、`use` で始まる名前の **決まった道具**（周りの人は「フック」と呼びます）が、たくさん出てきます。ログインの画面の、初めの 3 行です。

<div class="code-title">frontend/src/MainPage/Login.tsx（45〜47 行目）</div>

```tsx
  const [employee_no, setNumber] = useState<string>(""); // 入力中の従業員番号（入力欄の値なので文字列で保持）
  const [errorMessage, setErrorMessage] = useState<string>(""); // ログイン失敗時のエラーメッセージ（空文字なら非表示）
  const navigate = useNavigate(); // 画面遷移用の関数
```

この巻で見た書き方で読むと、次のようになります。

| 書いてあること | この巻で見た書き方 |
|---|---|
| `const [employee_no, setNumber] = …` | 並びの 0 番目を `employee_no`、1 番目を `setNumber` に取り出す（3.6） |
| `useState<string>("")` | 中身は文字の札で、最初は空の文字（8.5） |
| `const navigate = useNavigate();` | 手順のまとまりの結果を、入れ物に入れる（5.1） |

`useState` は、**画面が覚えている値** を作る道具です。`setNumber("123")` のように値を変えると、React がその値を使っている所を描き直します。画面側では `useState` を 319 か所、画面を開いた時などに動く手順を書く `useEffect` を 79 か所で使っています。

このしくみは、React の考え方と一緒に読まないと分かりにくいので、05 巻『画面側のしくみ（React）』の 4. で詳しく見ます。

## 10. よく出る書き方の早見表

### 10.1 早見表

| 書き方 | 意味 | この巻 |
|---|---|---|
| `// …`・`/* … */`・`{/* … */}` | 説明書き | 1.4 |
| `const 名前 = 値;`・`let 名前 = 値;` | 入れ物を作る（`const` は入れ直せない） | 2.1 |
| `"…"`・`'…'` | 文字 | 2.2 |
| `` `…${値}…` `` | 文字の中に値を入れる | 2.3 |
| `Number(…)`・`String(…)` | 数に直す・文字に直す | 2.4 |
| `[a, b, c]`・`並び[0]` | 並び・0 番目 | 3.1 |
| `{ 名前: 値 }`・`値.名前`・`値["名前"]` | ひとまとめの値・中の値 | 3.2 |
| `.map(…)`・`.filter(…)`・`.find(…)` | 作り直す・残す・探す | 3.3 |
| `for (let i = 0; i < 50; i++) { … }` | 50 回繰り返す | 3.5 |
| `const { a, b } = 値;`・`const [a, b] = 並び;` | 取り出す | 3.6 |
| `{ ...値 }` | 広げて入れる | 3.6 |
| `if (…) { … } else { … }` | 場合分け | 4.1 |
| `===`・`!==` | 等しい・等しくない | 4.2 |
| `&&`・`||`・`!` | かつ・または・ではない | 4.3 |
| `決まり ? A : B` | A か B を選ぶ | 4.4 |
| `A && B` | A が有る時だけ B | 4.5 |
| `A || B` | A が無ければ B | 4.5 |
| `a?.b` | `a` が無くても止まらない | 4.6 |
| `A ?? B` | A が `null`・`undefined` の時だけ B | 4.6 |
| `switch (…) { case 1: … }` | 値ごとに分ける | 4.8 |
| `const 名前 = (材料) => { return 結果; };` | 手順のまとまり | 5.1 |
| `(材料 = 決まった値) =>` | 材料の決まった値 | 5.2 |
| `onClick={() => …}` | その場の手順 | 5.4 |
| `async`・`await` | 返事を待つ | 6.1 |
| `try { … } catch (err) { … } finally { … }` | エラーに備える | 6.3 |
| `import 名前 from "…";` | 借りてくる | 7.3 |
| `export default 名前;` | 外に出す | 7.5 |
| `名前: string` | 値の種類の札 | 8.1 |
| `interface 名前 { … }` | ひとまとめの値の形 | 8.2 |
| `名前?: string`・`string | null` | 無くてもよい・どれか | 8.3 |
| `<Kosu[]>` | 中身の札を渡す | 8.5 |
| `as HTMLElement`・`値!` | 言い切る | 8.6 |
| `useState`・`useEffect` | 決まった道具 | 9.・05 巻 |

### 10.2 よく見るエラーの文

ブラウザの検証の画面（<kbd>F12</kbd>）の「Console」や、文字で命令する画面に出る、エラーの文の読み方です。

```javascript
const data = undefined;
console.log(data?.length);
console.log(data.length);
```

これは見本です。動かすと、2 行目は `undefined` を出し、3 行目で止まります。

```text
undefined
C:\Users\<名前>\Documents\js-renshu\renshu.js:3
console.log(data.length);
                 ^

TypeError: Cannot read properties of undefined (reading 'length')
```

下の表の上の 3 つは、見本を Node.js で動かして出た物、下の 2 つは tsc で確かめて出た物です。Chrome と Edge は、Node.js と同じしくみで JavaScript を動かすので、ブラウザでも上の 3 つと同じ文が出ます（頭に `Uncaught` が付きます）。

| エラーの文（の頭） | 意味と、よくある原因 |
|---|---|
| `Cannot read properties of undefined` | まだ無い値（`undefined`）の中を読もうとした。後ろの `(reading 'length')` が、読もうとした名前。返事が来る前のデータを使った時や、名前の打ち間違いで起きる。`?.` で防げる（4.6） |
| `ReferenceError: … is not defined` | その名前の入れ物が無い。名前の打ち間違い（`name` を `nmae` と打った、など）で起きる |
| `Assignment to constant variable.` | `const` の入れ物に入れ直そうとした。`let` にするか、入れ直さない書き方にする（2.1） |
| `error TS2322` | 札の確かめのエラー。札と違う種類の値を入れた（数の札の所に文字、など）。`Number( )` で直すか、札を直す（8.7） |
| `error TS2307` | 札の確かめのエラー。借りてくるファイルが見つからない。`import` の置き場所の書き間違い（7.5） |

<div class="box tip" markdown="1">

エラーの文には、たいてい **ファイルの名前と行の番号** が付いています（`renshu.js:3` なら 3 行目、`sample.ts(6,19)` なら 6 行目の 19 字目）。まず、その行を VS Code で開きます（<kbd>Ctrl</kbd> + <kbd>G</kbd> で行の番号を打つと移れます）。英語の文は、そのまま検索すると、同じエラーに当たった人の話がたくさん見つかります。

</div>

<div class="summary" markdown="1">

この巻のまとめ

- 画面側は全部 TypeScript（`.tsx` 66・`.ts` 3）。TypeScript は、JavaScript に値の種類の札を付けた言葉で、`npm run build` の時に `tsc --noEmit` で札を確かめてから、Vite が札を外して JavaScript にする。手元の `npm run dev` では札を確かめない
- 入れ物は `const`（入れ直せない）と `let`。等しいかは `===` で比べる。入力欄の値は文字なので、数として使う時は `Number( )` で直す
- 並び `[ ]` は 0 から数える。ひとまとめの値 `{ }` は `値.名前` で読む。`.map` で 1 件ずつ表の行を作る
- 場合分けは `if`・`? :`・`switch`。`A && B` は「A が有る時だけ B」、`A || B` は「A が無ければ B」、`a?.b` は「a が無くても止まらない」
- 手順のまとまりは、全部 `const 名前 = (材料) => { … }` の矢印の書き方。押した時の手順は `() =>` で包む
- 窓口に頼む時は `await api.get(…)` などで返事を待ち、断られたら `catch` へ飛ぶ。`finally` は最後に必ず通る。`await` を忘れると、気付きにくい不具合になる
- ファイルどうしは `import` と `export default` でつながる。`./`・`../` で始まる物はこのアプリの中、始まらない物は借りてきた部品
- 札（`: string`・`interface`・`?`・`|`）は確かめる時だけの物で、動く時には外れる。裏側から届く値までは確かめない。説明書きよりコードを信じる

</div>

<div class="nextnav" markdown="1">

[← 03 巻 画面の骨組みと見た目（HTML と CSS）](./03_Web基礎_HTML_CSS.md)

[05 巻 画面側のしくみ（React） →](./05_React_フロントエンド.md)

</div>
