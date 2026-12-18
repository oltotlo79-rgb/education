<div class="kosu-style" hidden><link rel="stylesheet" href="assets/kosu.css"></div>

<div class="cover" markdown="1">

<p class="vol">02 巻</p>

# 変更の記録と共有（Git と GitHub）

<p class="lead">プログラムを直した跡を残し、ほかの人と分け合うための道具、Git と GitHub の使い方を、練習用の保管庫で実際に打ちながら覚えます。このアプリは master に入った物が本番に出るので、安全な進め方も一緒に見ます。</p>

<p class="meta">読む時間の目安: 80 分（手を動かしながらなら 150 分） ／ 対象のアプリ: 2026 年 12 月 15 日の版（0f85f3c）</p>

</div>

<div class="goals" markdown="1">

この巻で分かること

- Git と GitHub の違いと、手元の保管庫と GitHub の保管庫の関係が分かる
- 今の様子を見て（`git status`・`git diff`・`git log`）、変更を記録できる
- 作業用の枝を作り、GitHub に送り、取り込みのお願いから合流までの流れが分かる
- このアプリでは `master` に入った物が本番に出ることと、そのための安全な進め方が分かる
- 食い違いを直す・変更を捨てる・記録を打ち消すことができる
- `.gitignore` と `.gitattributes` が何をしているかが分かる

</div>

<div class="toc" markdown="1">

目次

- [1. Git と GitHub](#1-git-と-github)
    - [1.1 なぜ変更の記録をとるのか](#11-なぜ変更の記録をとるのか)
    - [1.2 Git と GitHub は別の物](#12-git-と-github-は別の物)
    - [1.3 手元の保管庫と GitHub の保管庫](#13-手元の保管庫と-github-の保管庫)
    - [1.4 このアプリの保管庫と master](#14-このアプリの保管庫と-master)
    - [1.5 この巻で使う言葉と命令](#15-この巻で使う言葉と命令)
- [2. 練習の準備](#2-練習の準備)
    - [2.1 練習は、アプリとは別のフォルダで](#21-練習はアプリとは別のフォルダで)
    - [2.2 Git が入っているかを見る](#22-git-が入っているかを見る)
    - [2.3 名前とメールを決める](#23-名前とメールを決める)
    - [2.4 練習用の保管庫を作る](#24-練習用の保管庫を作る)
- [3. 記録の基本](#3-記録の基本)
    - [3.1 今の様子を見る ― git status](#31-今の様子を見る--git-status)
    - [3.2 ファイルを作って、様子を見る](#32-ファイルを作って様子を見る)
    - [3.3 記録に入れる物を選ぶ ― git add](#33-記録に入れる物を選ぶ--git-add)
    - [3.4 記録する ― git commit](#34-記録する--git-commit)
    - [3.5 変えた所を見る ― git diff](#35-変えた所を見る--git-diff)
    - [3.6 記録を見る ― git log](#36-記録を見る--git-log)
- [4. 作業用の枝](#4-作業用の枝)
    - [4.1 枝とは](#41-枝とは)
    - [4.2 枝を作って移る ― git switch -c](#42-枝を作って移る--git-switch--c)
    - [4.3 枝で記録する](#43-枝で記録する)
    - [4.4 枝を行き来する ― git switch](#44-枝を行き来する--git-switch)
    - [4.5 手元で合流する ― git merge](#45-手元で合流する--git-merge)
    - [4.6 終わった枝を消す ― git branch -d](#46-終わった枝を消す--git-branch--d)
- [5. GitHub とやり取りする](#5-github-とやり取りする)
    - [5.1 練習用の「GitHub の代わり」を作る](#51-練習用のgithub-の代わりを作る)
    - [5.2 送る ― git push](#52-送る--git-push)
    - [5.3 写しを作る ― git clone](#53-写しを作る--git-clone)
    - [5.4 取ってくる ― git pull](#54-取ってくる--git-pull)
    - [5.5 GitHub の保管庫に入れてもらう・ログインする](#55-github-の保管庫に入れてもらうログインする)
- [6. 毎日の流れ](#6-毎日の流れ)
    - [6.1 全体の流れ](#61-全体の流れ)
    - [6.2 作業を始める前](#62-作業を始める前)
    - [6.3 直している間](#63-直している間)
    - [6.4 記録して送る](#64-記録して送る)
    - [6.5 取り込みのお願いを出す](#65-取り込みのお願いを出す)
    - [6.6 合流させる](#66-合流させる)
    - [6.7 master に直接送らない](#67-master-に直接送らない)
- [7. 食い違いを直す](#7-食い違いを直す)
    - [7.1 食い違いが起きるわけ](#71-食い違いが起きるわけ)
    - [7.2 起こしてみる](#72-起こしてみる)
    - [7.3 印を読む](#73-印を読む)
    - [7.4 いったん取りやめる ― git merge --abort](#74-いったん取りやめる--git-merge---abort)
    - [7.5 直して記録する](#75-直して記録する)
    - [7.6 取り込みのお願いで食い違いが出た時](#76-取り込みのお願いで食い違いが出た時)
- [8. 戻す](#8-戻す)
    - [8.1 どの戻し方を使うか](#81-どの戻し方を使うか)
    - [8.2 記録していない変更を捨てる ― git restore](#82-記録していない変更を捨てる--git-restore)
    - [8.3 選んだのを取りやめる ― git restore --staged](#83-選んだのを取りやめる--git-restore---staged)
    - [8.4 直前の記録の説明を直す ― git commit --amend](#84-直前の記録の説明を直す--git-commit---amend)
    - [8.5 記録した変更を打ち消す ― git revert](#85-記録した変更を打ち消す--git-revert)
    - [8.6 使わない命令](#86-使わない命令)
- [9. 保管庫に入れない物](#9-保管庫に入れない物)
    - [9.1 .gitignore を読む](#91-gitignore-を読む)
    - [9.2 .gitignore の効き方を試す](#92-gitignore-の効き方を試す)
    - [9.3 もう記録された物には効かない](#93-もう記録された物には効かない)
    - [9.4 Python の部品の箱（venv）は保管庫の外に](#94-python-の部品の箱venvは保管庫の外に)
    - [9.5 入れなくてよい物・入れてはいけない物](#95-入れなくてよい物入れてはいけない物)
    - [9.6 .gitattributes ― 行の終わりの印](#96-gitattributes--行の終わりの印)
- [10. VS Code で Git を使う](#10-vs-code-で-git-を使う)
    - [10.1 ソース管理の画面](#101-ソース管理の画面)
    - [10.2 命令とどちらを使うか](#102-命令とどちらを使うか)
- [11. 困った時](#11-困った時)
    - [11.1 まず見ること](#111-まず見ること)
    - [11.2 fatal: not a git repository](#112-fatal-not-a-git-repository)
    - [11.3 Your local changes … would be overwritten by checkout](#113-your-local-changes--would-be-overwritten-by-checkout)
    - [11.4 Author identity unknown](#114-author-identity-unknown)
    - [11.5 ! [rejected] … (fetch first)](#115--rejected--fetch-first)
    - [11.6 Need to specify how to reconcile divergent branches](#116-need-to-specify-how-to-reconcile-divergent-branches)
    - [11.7 説明の文を書く画面が開いた](#117-説明の文を書く画面が開いた)
    - [11.8 日本語の名前のファイルが記号で出る](#118-日本語の名前のファイルが記号で出る)

</div>

## 1. Git と GitHub

### 1.1 なぜ変更の記録をとるのか

プログラムは、少しずつ直しながら育てていく物です。ファイルを上書きで保存するだけだと、次のことで困ります。

- 直した後で動かなくなった時に、**前の形に戻せない**
- **いつ、だれが、何のために** 変えたのかが分からない
- 2 人が同じファイルを直すと、**片方の直しが消える**
- 本番（現場の人が実際に使っている所）で動いているのが、**どの形なのか** が分からない

この困りごとを片付ける道具が **Git**（ギット。ファイルの変更の記録をとる道具の名前）と **GitHub**（ギットハブ。Git の記録を、インターネットの上で預かって分け合う場所の名前）です。

<div class="box example" markdown="1">

Git の記録は、ゲームの **セーブ** に似ています。

- 区切りのよい所でセーブしておけば、失敗しても、そこからやり直せます
- セーブには、「ボスの前」のような **説明** を付けておきます
- セーブは消えずに並んで残るので、前のどのセーブにも戻れます

Git では、このセーブのことを「記録する」（周りの人は「コミット」と呼びます）と言います。

</div>

### 1.2 Git と GitHub は別の物

名前が似ていますが、2 つは別の物です。

| | Git | GitHub |
|---|---|---|
| 何か | 変更の記録をとる **道具** | 記録を預かる、インターネットの上の **場所** |
| どこにあるか | 自分のパソコンに入れる（01 巻） | ブラウザで開く。アカウントが要る |
| すること | 記録する・作業用の枝を作る・戻す | 預かる・ほかの人と分け合う・取り込みのお願い・自動の確かめと本番出し |
| ネットにつながっていないと | 使える | 使えない |

記録をしまっておく入れ物のことを **保管庫**（周りの人は「リポジトリ」と呼びます）と言います。保管庫は、GitHub の上に 1 つあり、それを写した物が、使う人それぞれのパソコンにあります。GitHub の保管庫を自分のパソコンに丸ごと写すことを **写しを作る**（周りの人は「クローン」と呼びます）と言います。

### 1.3 手元の保管庫と GitHub の保管庫

<figure class="fig"><img src="assets/fig/02-1.svg" alt="手元の保管庫と GitHub の関係。手元には、作業中のファイル、記録に入れる物の置き場、手元の記録の 3 つの場所がある。git add で 1 から 2 へ、git commit で 2 から 3 へ進む。手元の記録は git push で GitHub に送り、git pull で GitHub から取ってくる。最初の 1 回は git clone で写しを作る"><figcaption><b>図 2-1</b>手元の保管庫の 3 つの場所と、GitHub とのやり取り</figcaption></figure>

手元の保管庫の中には、3 つの場所があります。

| 場所 | 何か | 進める命令 |
|---|---|---|
| 1 作業中のファイル | VS Code で開いて直している、ふつうのファイル | ― |
| 2 記録に入れる物の置き場 | 「次の記録に入れる」と選んだ変更が並ぶ所 | `git add` |
| 3 手元の記録 | 説明を付けて残した記録。保管庫のいちばん上の `.git` フォルダにしまわれる | `git commit` |

2 の置き場があるのは、直したファイルのうち **一部だけを選んで記録できる** ようにするためです。たとえば、試しに書き換えた設定のファイルは記録に入れず、直したプログラムだけを記録する、ということができます。

手元の記録は、そのままでは自分のパソコンの中だけにあります。GitHub に **送る**（周りの人は「プッシュ」と呼びます）と、ほかの人も見られるようになります。反対に、ほかの人が GitHub に送った記録を、自分のパソコンに **取ってくる**（周りの人は「プル」と呼びます）こともできます。

### 1.4 このアプリの保管庫と master

このアプリの保管庫は、GitHub の上にある `hozen-kosu-React` です。住所は、前任者から受け取ります。形は、次のような物です（`<持ち主>` の所は、前任者から聞いた名前に変わります）。

```text
https://github.com/<持ち主>/hozen-kosu-React.git
```

保管庫をだれが見られるか（公開の範囲）は、前任者と確かめてください。

保管庫の中の記録は、枝のように分かれて伸びていきます。その中で、**`master`** という名前の枝が、このアプリの **本番の流れ** です。この資料の表紙にある「0f85f3c」は、2026 年 12 月 15 日に `master` に入った記録の番号です。

`master` に記録が入った時に何が起きるかは、保管庫の `.github/workflows/master_hozen-kosu-react.yml` に書いてあります。これは、**自動の確かめと本番出し**（周りの人は「GitHub Actions」と呼びます）の手順書です。

<div class="code-title">.github/workflows/master_hozen-kosu-react.yml（1〜12 行目）</div>

```yaml
name: Deploy Django + React to Azure
on:
  push:
    branches:
      - master
  pull_request:            # PR を出した時は、テストだけ流す（本番には出さない）
    branches:
      - master
  workflow_dispatch:
jobs:
  # ---- 1. テスト（失敗したら、ここで止まり、本番には出ない）
  test:
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `on:` | この手順書が動く **きっかけ** を、下に並べる |
| `push:` ＋ `- master` | `master` に記録が送られた時（合流させた時も含む）に動く |
| `pull_request:` ＋ `- master` | `master` への取り込みのお願いを出した時・送り足した時に動く |
| `workflow_dispatch:` | GitHub の画面から、手で動かせる（09 巻） |
| `test:` | 1 つ目の仕事。裏側と画面側の自動の確かめ（12 巻）を流し、画面を組み立てる |

</div>

<div class="code-title">.github/workflows/master_hozen-kosu-react.yml（39〜42 行目）</div>

```yaml
  # ---- 2. 本番へ出す（テストが全部通った時だけ。PR の時は出さない）
  build-and-deploy:
    needs: test
    if: github.event_name != 'pull_request'
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `build-and-deploy:` | 2 つ目の仕事。本番（Azure の App Service）に出す |
| `needs: test` | `test` が全部通った時だけ動く。1 つでも落ちたら、本番には出ない |
| `if: github.event_name != 'pull_request'` | きっかけが取り込みのお願いの時は動かない（確かめだけで終わる） |

</div>

まとめると、次の図のようになります。

<figure class="fig"><img src="assets/fig/02-2.svg" alt="master に入ると本番に出る流れ。作業用の枝で記録して GitHub に送り、取り込みのお願いを出すと、自動の確かめだけが動く。合流させると master に入り、もう一度自動の確かめが動き、全部通ったら Azure の App Service に出る。master に直接送るのはしない"><figcaption><b>図 2-2</b>取り込みのお願いの時は確かめだけ。master に入ると、確かめが通った時に本番に出る</figcaption></figure>

<div class="box danger" markdown="1">

**`master` に入った物は、だれもボタンを押さなくても、確かめが通れば本番に出ます。** 練習のつもりでも、`master` に送ると本番が変わります。

だから、このアプリを直す時は、必ず次の順にします。

1. **作業用の枝** で直して記録する（この巻の 4.）
2. GitHub に送り、**取り込みのお願い** を出す。確かめが通るのを見て、ほかの人に見てもらう（この巻の 6.）
3. **合流** させる。ここで本番に出る

直す前の準備（本番のデータのバックアップなど）は、[15 巻の「3. 直す前の準備」](./15_直すべき所と直し方.md#3-直す前の準備) にまとめてあります。表の形を変える手順書（`migrate`）は、自動では本番に当たりません。くわしくは 09 巻『毎日の運用・本番に出す・困った時』にあります。

</div>

### 1.5 この巻で使う言葉と命令

この巻では、次の言い方を使います。右の列の命令は、この巻で 1 つずつ打ってみます。

| この資料での言い方 | 周りで聞く言葉 | 打つ命令（この巻で見る所） |
|---|---|---|
| 保管庫 | 「リポジトリ」 | `git init`（2.4） |
| 記録する | 「コミット」 | `git add`・`git commit`（3.） |
| 作業用の枝 | 「ブランチ」 | `git switch -c`（4.） |
| 合流 | 「マージ」 | `git merge`（4.5） |
| 送る | 「プッシュ」 | `git push`（5.2） |
| 写しを作る | 「クローン」 | `git clone`（5.3） |
| 取ってくる | 「プル」 | `git pull`（5.4） |
| 取り込みのお願い | 「プルリクエスト」 | GitHub の画面（6.5） |
| 食い違い | 「コンフリクト」 | ―（7.） |

## 2. 練習の準備

### 2.1 練習は、アプリとは別のフォルダで

この巻の命令は、**アプリの保管庫では練習しません**。アプリの保管庫で間違えて送ると、本番に出てしまうことがあるからです。

代わりに、自分のパソコンの `ドキュメント` フォルダの中に、練習用の保管庫を作ります。GitHub の代わりも、パソコンの中に作ります（この巻の 5.1）。だから、この巻の練習で何を打っても、GitHub にも本番にも、何も起きません。

<div class="box point" markdown="1">

- 練習用の保管庫は `C:\Users\<自分の名前>\Documents\renshu` に作ります。壊れたら、フォルダごと消して作り直せば大丈夫です。
- この巻に出てくる結果は、2026 年 12 月 19 日に、Git 2.53.0（Git for Windows）で、この巻のとおりに打って出た物です。置き場所の所は、例の名前（`yamada`）に変えています。記録の番号（`13bffb8` のような英数字）と日時は、打つたびに変わります。
- Git が出す文は、英語です（この巻を書いたパソコンの Git では、英語で出ました）。この巻では、出た文を 1 つずつ、ふつうの言葉で読みます。

</div>

文字で命令する画面（周りの人は「ターミナル」と呼びます）の開き方と、`cd`・`ls` の打ち方は、00a 巻『はじめての方へ ― パソコンの基本』にあります。この巻の命令は、どれも Windows の PowerShell で打ちます。VS Code の中の文字で命令する画面でも、同じです。

### 2.2 Git が入っているかを見る

Git は、01 巻『自分のパソコンで動かす』で入れています。入っているかは、次の命令で分かります。

```powershell
git --version
```

```text
git version 2.53.0.windows.2
```

`git version` の後ろに数字が出れば、入っています。数字は、入れた時期で変わります。`git` が見つからないという赤い文が出た時は、01 巻に戻って Git を入れます。

### 2.3 名前とメールを決める

記録には、「だれが記録したか」として、名前とメールアドレスが付きます。初めて記録する前に、1 回だけ決めておきます。

```powershell
git config --global user.name "山田 太郎"
git config --global user.email "taro.yamada@example.com"
git config --global core.quotepath false
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `git config` | Git の決まりを書く・読む |
| `--global` | このパソコンの自分の分、全部の保管庫で使う決まりにする |
| `user.name "山田 太郎"` | 記録に付く名前。自分の名前に変えて打つ |
| `user.email "taro.yamada@example.com"` | 記録に付くメールアドレス。自分の物に変えて打つ |
| `core.quotepath false` | 日本語の名前のファイルを、そのまま日本語で見せる（この巻の 11.8） |

</div>

何も出なければ、決まりが書けています。決めた値は、名前だけを打つと見られます。

```powershell
git config --global user.name
git config --global user.email
```

```text
山田 太郎
taro.yamada@example.com
```

<div class="box tip" markdown="1">

- メールアドレスは、GitHub に登録した物と同じにしておくと、GitHub の画面で、記録とあなたのアカウントが結び付きます。会社で決まった物があれば、それに従います。
- 01 巻で、もう決めてあれば、ここは確かめるだけで大丈夫です。
- この 3 行は、このパソコンの自分の分の決まりを書き換えます。決まりは `C:\Users\<自分の名前>\.gitconfig` というファイルにしまわれます。

</div>

### 2.4 練習用の保管庫を作る

<div class="steps" markdown="1">

<div class="step" markdown="1">

**ドキュメントのフォルダに移り、`renshu` フォルダを作って、その中に移ります。**

```powershell
cd "$HOME\Documents"
mkdir renshu
cd renshu
```

`$HOME` は、自分のフォルダ（`C:\Users\<自分の名前>`）を表す PowerShell の書き方です。`mkdir` はフォルダを作る命令です。

</div>

<div class="step" markdown="1">

**このフォルダを、保管庫にします。**

```powershell
git init
```

</div>

</div>

```text
Initialized empty Git repository in C:/Users/yamada/Documents/renshu/.git/
```

「空の保管庫を作った」という意味です。`renshu` フォルダの中に、隠れた `.git` フォルダができました。ここに記録がしまわれます。`.git` フォルダの中は、手で触りません（見え方は 00a 巻）。

<div class="box memo" markdown="1">

アプリの保管庫は、`git init` では作りません。GitHub の保管庫の写しを作ります（`git clone`。01 巻と、この巻の 5.3）。写しにも、同じように `.git` フォルダがあります。

</div>

## 3. 記録の基本

ここからは、`renshu` フォルダで打ちます。練習では、アプリのメインメニューのボタンの名前を書いた `menu.txt` を育てていきます。

### 3.1 今の様子を見る ― `git status`

いちばんよく使う命令です。迷ったら、まずこれを打ちます。

```powershell
git status
```

```text
On branch master

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

<div class="explain" markdown="1">

| 出た文 | 意味（ふつうの言葉で） |
|---|---|
| `On branch master` | 今いる枝は `master` |
| `No commits yet` | まだ 1 つも記録が無い |
| `nothing to commit` | 記録する物が無い。「ファイルを作って、`git add` で選んでください」という案内が付いている |

</div>

### 3.2 ファイルを作って、様子を見る

VS Code で `renshu` フォルダを開き、`menu.txt` というファイルを作って、次の 2 行を書いて保存します。

```text
工数MENU
人員MENU
```

もう一度、様子を見ます。

```powershell
git status
```

```text
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        menu.txt

nothing added to commit but untracked files present (use "git add" to track)
```

`Untracked files` は「Git がまだ見張っていないファイル」です。`menu.txt` は、作っただけでは、まだ記録の外にあります。

### 3.3 記録に入れる物を選ぶ ― `git add`

```powershell
git add menu.txt
git status
```

```text
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   menu.txt

```

`Changes to be committed` は「次の記録に入る変更」、`new file` は「新しいファイル」です。`menu.txt` が、図 2-1 の 2「記録に入れる物の置き場」に移りました。

<div class="box warn" markdown="1">

`git add .`（点は「このフォルダの中の全部」）と打つと、変えたファイルが全部選ばれます。楽ですが、記録してはいけない物（試しに書き換えた設定・Excel など）まで入りやすくなります。慣れるまでは、**ファイルの名前を 1 つずつ書く** か、`git add .` の後に必ず `git status` で中身を見てください。

</div>

### 3.4 記録する ― `git commit`

選んだ変更を、説明を付けて記録します。`-m` の後ろの `"…"` が説明の文です。

```powershell
git commit -m "メインメニューの一覧を作る"
```

```text
[master (root-commit) 13bffb8] メインメニューの一覧を作る
 1 file changed, 2 insertions(+)
 create mode 100644 menu.txt
```

<div class="explain" markdown="1">

| 出た文 | 意味（ふつうの言葉で） |
|---|---|
| `[master (root-commit) 13bffb8]` | `master` の枝に、最初の記録ができた。`13bffb8` が、この記録の番号 |
| `1 file changed, 2 insertions(+)` | 1 つのファイルが変わり、2 行増えた |
| `create mode 100644 menu.txt` | `menu.txt` が新しく記録に入った（`100644` はふつうのファイルという印） |

</div>

記録の番号は、本当は 40 文字の長い英数字です。ふだんは、前の 7 文字ほどで呼びます。

もう一度 `git status` を打つと、記録する物が無くなったことが分かります。

```text
On branch master
nothing to commit, working tree clean
```

`working tree clean` は「作業中のファイルは、最後の記録と同じ」という意味です。これが、いちばん落ち着いた状態です。

<div class="box point" markdown="1">

**説明の文の書き方**

- **何をしたか** を、短く書きます（「〜を足す」「〜を直す」）。日本語で大丈夫です。
- 1 つの記録には、1 つのことだけを入れます。2 つ直したら、2 回に分けて記録します。
- このアプリを直す時は、15 巻の番号を頭に付けます（例: `B-16: 月間・年間の集計を、工数データごとの定義 Ver で数える`）。15 巻によると、今の保管庫の記録の説明は、ほとんどが「バグ修正」で、後から何を直したのかを探せません。

</div>

### 3.5 変えた所を見る ― `git diff`

`menu.txt` の最後に `班員MENU` の行を足して保存し、様子を見ます。

```powershell
git status
```

```text
On branch master
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   menu.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

`modified` は「変えた」、`Changes not staged for commit` は「変えたが、まだ記録に入れる物として選んでいない」です。**どこを** 変えたかは、`git diff` で見ます。

```powershell
git diff
```

```text
diff --git a/menu.txt b/menu.txt
index bbca395..6b2e6a3 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1,2 +1,3 @@
 工数MENU
 人員MENU
+班員MENU
```

<div class="explain" markdown="1">

| 出た文 | 意味（ふつうの言葉で） |
|---|---|
| `--- a/menu.txt` と `+++ b/menu.txt` | 変える前（a）と、変えた後（b）の `menu.txt` を比べている |
| `@@ -1,2 +1,3 @@` | 前の 1 行目から 2 行分が、後では 1 行目から 3 行分になった |
| 頭が空白の行 | 変わっていない行（前後の様子が分かるように出る） |
| 頭が `+` の行 | 足した行（文字で命令する画面では緑） |
| 頭が `-` の行 | 消した行（赤）。書き換えた行は、`-` の古い行と `+` の新しい行の 2 行で出る |

</div>

選んだ後の変更は、`git diff` では出なくなります。選んだ物は、`--staged` を付けて見ます。

```powershell
git add menu.txt
git diff --staged
```

出る文は、上の `git diff` と同じです。見終わったら、記録します。

```powershell
git commit -m "班員MENU を足す"
```

```text
[master 7967a99] 班員MENU を足す
 1 file changed, 1 insertion(+)
```

<div class="box tip" markdown="1">

記録する前に、毎回 `git diff`（または `git diff --staged`）で中身を見る癖を付けると、関係ない変更や、消し忘れた試しの行が入るのを防げます。

</div>

### 3.6 記録を見る ― `git log`

これまでの記録は、`git log` で見ます。`--oneline` を付けると、1 つの記録が 1 行になります。

```powershell
git log --oneline
```

```text
7967a99 (HEAD -> master) 班員MENU を足す
13bffb8 メインメニューの一覧を作る
```

新しい記録が上です。`(HEAD -> master)` は「今いるのは `master` の枝で、その先頭がこの記録」という印です。

`--oneline` を付けないと、だれが、いつ記録したかも出ます。

```powershell
git log
```

```text
commit 7967a999036a010610d72ed864e095905cfd59cb
Author: 山田 太郎 <taro.yamada@example.com>
Date:   Sat Dec 19 02:08:42 2026 +0900

    班員MENU を足す

commit 13bffb8e3ffbe602c80617dba7575683fcfa6b7b
Author: 山田 太郎 <taro.yamada@example.com>
Date:   Sat Dec 19 02:08:41 2026 +0900

    メインメニューの一覧を作る
```

`Author` が記録した人（2.3 で決めた名前とメール）、`Date` が記録した日時です。

<div class="box tip" markdown="1">

アプリの保管庫のように記録が多いと、`git log` は 1 画面に収まらず、いちばん下に `:` が出て止まります。<kbd>Space</kbd> で次の画面、<kbd>q</kbd> で終わります。最近の物だけを見たい時は、`git log --oneline -10`（最近の 10 個）のように数を付けます。

</div>

## 4. 作業用の枝

### 4.1 枝とは

**作業用の枝**（周りの人は「ブランチ」と呼びます）は、記録の流れを途中から分けて、本筋とは別に記録を重ねていく物です。

<figure class="fig"><img src="assets/fig/02-3.svg" alt="作業用の枝と合流。master に記録 1 と 2 がある。2 から作業用の枝 toiawase を分けて、記録 3 を足す。その間 master は変わらない。最後に git merge で、master にも 3 が入る"><figcaption><b>図 2-3</b>枝を分けて記録し、終わったら合流させる</figcaption></figure>

- 枝の上で何を記録しても、`master` は変わりません。だから、本番の流れを汚さずに、安心して直せます。
- 直し終わって確かめたら、枝の記録を `master` に取り込みます。これを **合流**（周りの人は「マージ」と呼びます）と言います。
- 使い終わった枝は、消します。

### 4.2 枝を作って移る ― `git switch -c`

今ある枝は、`git branch` で見ます。

```powershell
git branch
```

```text
* master
```

`*` が付いているのが、今いる枝です。新しい枝 `toiawase` を作って、そこに移ります。

```powershell
git switch -c toiawase
git branch
```

```text
Switched to a new branch 'toiawase'
  master
* toiawase
```

`Switched to a new branch` は「新しい枝に移った」です。`-c` は「作ってから移る」という印です。

<div class="box tip" markdown="1">

**枝の名前の付け方**

- 半角の英小文字・数字・`-`・`/` を使います（空白と日本語は避けます）。
- 何のための枝かが分かる名前にします。このアプリでは、15 巻の番号を入れると分かりやすいです（例: `fix/b16`）。

</div>

### 4.3 枝で記録する

`menu.txt` の最後に `問い合わせMENU` の行を足して保存し、記録します。

```powershell
git add menu.txt
git commit -m "問い合わせMENU を足す"
git log --oneline
```

```text
[toiawase a09482e] 問い合わせMENU を足す
 1 file changed, 1 insertion(+)
a09482e (HEAD -> toiawase) 問い合わせMENU を足す
7967a99 (master) 班員MENU を足す
13bffb8 メインメニューの一覧を作る
```

`toiawase` の先頭は新しい記録 `a09482e` に進みましたが、`master` は `7967a99` のままです。

### 4.4 枝を行き来する ― `git switch`

`master` に戻ります。

```powershell
git switch master
git log --oneline
```

```text
Switched to branch 'master'
7967a99 (HEAD -> master) 班員MENU を足す
13bffb8 メインメニューの一覧を作る
```

このとき VS Code で `menu.txt` を見ると、`問い合わせMENU` の行が消えています。枝を移ると、**作業中のファイルが、その枝の最後の記録の形に入れ替わる** からです。消えたのではなく、`toiawase` の枝にしまわれています。`git switch toiawase` で戻れば、また出てきます。

<div class="box warn" markdown="1">

- 枝を移る前に、変えたファイルは **記録してから** 移ります。記録していない変更があると、移れずに止まることがあります（この巻の 11.3）。
- VS Code で開いたままのファイルも、枝を移ると中身が入れ替わります。保存していない変更がある時は、先に保存してください。

</div>

### 4.5 手元で合流する ― `git merge`

`master` にいる状態で、`toiawase` の記録を取り込みます。

```powershell
git merge toiawase
```

```text
Updating 7967a99..a09482e
Fast-forward
 menu.txt | 1 +
 1 file changed, 1 insertion(+)
```

`Fast-forward` は「`master` の先頭を、`toiawase` の先頭まで進めるだけで済んだ」という意味です。`master` が分かれた所から進んでいなかったので、新しい記録を作らずに合流できました。

```powershell
git log --oneline
```

```text
a09482e (HEAD -> master, toiawase) 問い合わせMENU を足す
7967a99 班員MENU を足す
13bffb8 メインメニューの一覧を作る
```

<div class="box warn" markdown="1">

これは手元の練習です。**アプリの保管庫では、手元の `master` に合流させてから送ることはしません**。それは `master` に直接送るのと同じで、そのまま本番に出るからです。アプリでは、合流は GitHub の取り込みのお願いの画面でします（この巻の 6.6）。手元で `git merge` を使うのは、`master` の新しい記録を、自分の作業用の枝に取り込む時です（この巻の 7.）。

</div>

### 4.6 終わった枝を消す ― `git branch -d`

```powershell
git branch -d toiawase
```

```text
Deleted branch toiawase (was a09482e).
```

`-d` は、もう合流させた枝だけを消します。合流させていない枝を消そうとすると、止まって知らせてくれます。記録は `master` に入っているので、枝を消しても記録は消えません。

## 5. GitHub とやり取りする

### 5.1 練習用の「GitHub の代わり」を作る

本物の GitHub に送る練習はしません。代わりに、パソコンの中に「送り先だけの保管庫」を作り、それを GitHub に見立てます。送る・取ってくるの命令と出る文は、本物の GitHub とほとんど同じです。

<div class="steps" markdown="1">

<div class="step" markdown="1">

**ドキュメントのフォルダに、GitHub の代わりの保管庫を作ります。**

```powershell
cd "$HOME\Documents"
git init --bare github-no-kawari\renshu.git
```

`--bare` は「作業中のファイルを持たない、預かるだけの保管庫」という印です。GitHub の上の保管庫も、この形です。

</div>

<div class="step" markdown="1">

**練習用の保管庫に戻り、送り先として登録します。**

```powershell
cd renshu
git remote add origin "$HOME\Documents\github-no-kawari\renshu.git"
git remote -v
```

</div>

</div>

```text
origin  C:\Users\yamada\Documents\github-no-kawari\renshu.git (fetch)
origin  C:\Users\yamada\Documents\github-no-kawari\renshu.git (push)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `git remote add origin 住所` | 送り先・取ってくる先を、`origin` という名前で登録する |
| `git remote -v` | 登録した送り先を見る。`(fetch)` は取ってくる先、`(push)` は送り先 |

</div>

アプリの保管庫は、GitHub から写しを作っているので、`origin` に GitHub の住所（1.4）が最初から登録されています。自分で `git remote add` を打つことはありません。

### 5.2 送る ― `git push`

手元の `master` の記録を、GitHub の代わりに送ります。

```powershell
git push -u origin master
```

```text
Enumerating objects: 9, done.
Counting objects: 100% (9/9), done.
Delta compression using up to 12 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (9/9), 860 bytes | 860.00 KiB/s, done.
Total 9 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To C:\Users\yamada\Documents\github-no-kawari\renshu.git
 * [new branch]      master -> master
branch 'master' set up to track 'origin/master'.
```

<div class="explain" markdown="1">

| 書いてあること・出た文 | 意味（ふつうの言葉で） |
|---|---|
| `git push -u origin master` | 手元の `master` を、`origin` に送る |
| `-u` | 「この枝の送り先は `origin` の同じ名前の枝」と覚えさせる。初めて送る時だけ付ける。次からは `git push` だけで送れる |
| `Enumerating objects` から `Total` まで | 送る物を数えて、まとめて、送った様子。数字は送る物で変わる |
| `* [new branch]      master -> master` | 送り先に、新しく `master` の枝ができた |
| `set up to track 'origin/master'` | この枝と、送り先の `master` を結び付けた |

</div>

この練習では、ここで初めて送ったので、`master` を送っています。**アプリの保管庫では、`master` を送ることはしません**。送るのは、自分の作業用の枝だけです（この巻の 6.4）。

<div class="box memo" markdown="1">

本物の GitHub に送る時は、次のことが違います（この巻を書く時には、本物の GitHub への送り受けは試していません）。

- 初めて送る時・写しを作る時に、GitHub へのログインを求める窓が出ることがあります（この巻の 5.5）。
- 出る文に、`remote:` で始まる行が足されることがあります。

</div>

### 5.3 写しを作る ― `git clone`

もう 1 人の人（佐藤さん）が、GitHub の代わりから写しを作った、という練習をします。

```powershell
cd "$HOME\Documents"
git clone "$HOME\Documents\github-no-kawari\renshu.git" renshu-sato
```

```text
Cloning into 'renshu-sato'...
done.
```

`renshu-sato` フォルダに、記録ごと全部が写されました。佐藤さんの名前は、この保管庫の中だけで決めます（`--global` を付けないと、その保管庫だけの決まりになります）。

```powershell
cd renshu-sato
git config user.name "佐藤 花子"
git config user.email "hanako.sato@example.com"
git log --oneline
```

```text
a09482e (HEAD -> master, origin/master, origin/HEAD) 問い合わせMENU を足す
7967a99 班員MENU を足す
13bffb8 メインメニューの一覧を作る
```

`origin/master` は「最後に取ってきた時の、送り先の `master` の先頭」という印です。

<div class="box memo" markdown="1">

アプリの保管庫の写しを作る手順（フォルダの置き方・住所）は、01 巻にあります。本物の GitHub から写す時は、`Cloning into …` の後に、受け取った量を表す行が何行か出ます。

</div>

### 5.4 取ってくる ― `git pull`

ほかの人が送った記録は、`git pull` で取ってきます。何も新しい物が無い時は、こう出ます。

```text
Already up to date.
```

新しい記録があった時の出る文は、この巻の 6.6 で見ます。

<div class="box memo" markdown="1">

`git fetch` という命令もあります。これは、送り先の新しい記録を取ってくるだけで、自分の枝には混ぜません。`git pull` は、取ってきて、今の枝に合流させるところまで、まとめてします。この巻では `git pull` だけを使います。

</div>

### 5.5 GitHub の保管庫に入れてもらう・ログインする

本物の GitHub の保管庫で作業するには、次のことが要ります。どれも、この巻を書く時には試していません。

- **GitHub のアカウント:** ブラウザで GitHub を開いて作ります。会社で決まったアカウントの作り方があれば、それに従います。
- **保管庫に入れてもらう:** 送る・取り込みのお願いを出すには、前任者（または保管庫を管理している人）に、自分のアカウントを保管庫に足してもらいます。GitHub から知らせのメールが届いたら、受け入れます。
- **パソコンからのログイン:** Windows 用の Git には、GitHub へのログインを預かる道具が入っています（この巻を書いたパソコンの Git の決まりでは `credential.helper=manager`）。初めて写しを作る時や送る時に、ブラウザなどでログインする窓が出ることがあります。一度ログインすると、Windows が覚えておきます。

GitHub の画面の見た目や、窓に出る文字は、変わることがあります。分からない時は、前任者と一緒に、最初の 1 回をやってみてください。

## 6. 毎日の流れ

### 6.1 全体の流れ

アプリを直す時の、いつもの流れです。

<figure class="fig"><img src="assets/fig/02-4.svg" alt="毎日の流れ。手元で、1 取ってくる、2 作業用の枝を作る、3 直して確かめる、4 記録する。GitHub で、5 送る、6 取り込みのお願い、7 合流。合流すると本番に出る。次の作業は 1 から"><figcaption><b>図 2-4</b>毎日の流れ。7 の合流で本番に出る</figcaption></figure>

| 順 | すること | 命令・画面 |
|---|---|---|
| 1 | `master` に戻り、GitHub の新しい記録を取ってくる | `git switch master`・`git pull` |
| 2 | 作業用の枝を作る | `git switch -c 枝の名前` |
| 3 | 直して、手元で動かし、自動の確かめを流す | VS Code・12 巻 |
| 4 | 様子と中身を見て、記録する | `git status`・`git diff`・`git add`・`git commit` |
| 5 | 作業用の枝を GitHub に送る | `git push -u origin 枝の名前` |
| 6 | 取り込みのお願いを出し、確かめの結果を見て、見てもらう | GitHub の画面 |
| 7 | 合流させる。**ここで本番に出る** | GitHub の画面 |

この節では、アプリの保管庫で打つ命令と、練習用の保管庫で同じことをした時の結果を並べて見ます。

### 6.2 作業を始める前

アプリの保管庫の写しのフォルダに移ります。フォルダは、01 巻で写しを作った所です（違う所に作った時は、読みかえてください）。

```powershell
cd "$HOME\Documents\kosu_react\hozen-kosu-React"
git switch master
git pull
git switch -c fix/b16
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `git switch master` | 本番の流れの枝に戻る |
| `git pull` | GitHub の `master` の新しい記録を取ってくる。**古い `master` から枝を作ると、後で食い違いやすい** |
| `git switch -c fix/b16` | 最新の `master` から、作業用の枝を作って移る。名前は直す物に合わせる |

</div>

練習用の保管庫（`renshu`）で、`kanri-menu` という枝を作った時の結果です。

```text
Already on 'master'
Your branch is up to date with 'origin/master'.
Already up to date.
Switched to a new branch 'kanri-menu'
```

`Already on 'master'` は「もう `master` にいた」、`up to date` は「送り先と同じ」という意味です。

### 6.3 直している間

- ときどき `git status` と `git diff` で、何を変えたかを見ます。
- 1 つの区切りごとに記録します。記録は手元にあるだけなので、何回記録しても本番には出ません。
- 直したら、手元で画面を動かし（01 巻）、自動の確かめを流します（12 巻）。
- 記録に入れてはいけない物（秘密の設定の `.env`・バックアップの Excel など）が `git status` に出ていないかを見ます（この巻の 9.）。

### 6.4 記録して送る

練習用の保管庫で、`menu.txt` の最後に `管理者MENU` を足しました。

```powershell
git status
git add menu.txt
git commit -m "管理者MENU を足す"
git push -u origin kanri-menu
```

```text
On branch kanri-menu
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   menu.txt

no changes added to commit (use "git add" and/or "git commit -a")
[kanri-menu 3168f3f] 管理者MENU を足す
 1 file changed, 1 insertion(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 12 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 340 bytes | 340.00 KiB/s, done.
Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To C:\Users\yamada\Documents\github-no-kawari\renshu.git
 * [new branch]      kanri-menu -> kanri-menu
branch 'kanri-menu' set up to track 'origin/kanri-menu'.
```

`* [new branch]      kanri-menu -> kanri-menu` は「送り先に、`kanri-menu` の枝ができた」という意味です。**送ったのは作業用の枝なので、`master` は変わらず、本番にも出ません。**

アプリの保管庫では、枝の名前を変えて、同じように送ります。

```powershell
git push -u origin fix/b16
```

### 6.5 取り込みのお願いを出す

ここからは、ブラウザで GitHub の画面を使います。

<div class="box warn" markdown="1">

この節の GitHub の画面の文字（ボタンの名前など）は、この巻を書く時に、実物を見て確かめた物ではありません。GitHub の画面の見た目や文字は、変わることがあります。見つからない時は、前任者に聞いてください。

</div>

<div class="steps" markdown="1">

1. ブラウザで、GitHub の保管庫（1.4 の住所から `.git` を除いた物）を開きます。
2. 上の「Pull requests」を押し、「New pull request」を押します。送った直後は、保管庫の上の方に、送った枝の名前と「Compare & pull request」のボタンが出ることがあります。その時は、それを押しても同じです。
3. 取り込む先（「base」）が `master`、取り込む物（「compare」）が自分の作業用の枝になっていることを見ます。
4. 題と説明を書きます（下の見本）。
5. 「Create pull request」を押します。

</div>

説明には、次のことを書いておくと、見る人が助かります。

```text
## 何を直したか
B-16: 月間・年間の集計を、工数データごとの定義 Ver で数える

## どう確かめたか
- 手元で裏側の自動の確かめを流し、全部通った
- 手元の画面で、月間の集計を開いて、数が合うことを見た

## 本番に出す時の注意
- 表の形は変えていない（migrate は要らない）
```

取り込みのお願いを出すと、自動の確かめ（`test`）が動き始めます。取り込みのお願いの画面で、次のことを見ます。

- **確かめの結果:** 動いている間は黄色の丸、通ると緑のチェック、落ちると赤のバツの印が付きます。取り込みのお願いの時は `build-and-deploy` は動かず、本番には出ません。印の見方と、落ちた時の読み方は、09 巻にあります。
- **変更の中身:** 「Files changed」を押すと、`git diff` と同じような形で、変えた所が出ます。関係ないファイル・`.env`・Excel が入っていないかを見ます。
- **見てもらう:** 前任者など、ほかの人に見てもらいます。直してほしいと言われたら、同じ枝で直して記録し、`git push` で送り足します。取り込みのお願いの中身も、自動で新しくなり、確かめがもう一度動きます。

### 6.6 合流させる

確かめが緑のチェックになり、見てもらえたら、合流させます。

<div class="box danger" markdown="1">

**合流させた時が、本番に出る時です。** 合流させると `master` に記録が入り、自動の確かめがもう一度動いて、通ったら本番に出ます。合流させる前に、09 巻の「出す前の確かめ」をしてください。業務の少ない時間を選び、出した後は Actions の画面で最後まで見守ります（09 巻）。

</div>

<div class="steps" markdown="1">

1. 取り込みのお願いの画面の下の方にある「Merge pull request」を押し、続けて「Confirm merge」を押します。
2. 合流が済むと、作業用の枝を消すボタン（「Delete branch」）が出ることがあります。押して、GitHub の上の枝を消します。
3. 手元に戻り、`master` を新しくして、手元の枝も消します（下）。

</div>

この練習では、GitHub の画面の代わりに、佐藤さんの写しで合流させて送りました（`--no-ff` は、GitHub の画面で合流させた時と同じように、合流の記録を必ず作る印です）。

```powershell
cd "$HOME\Documents\renshu-sato"
git pull
git merge --no-ff origin/kanri-menu -m "kanri-menu を合流する"
git push
```

その後、山田さんの手元（`renshu`）で `master` に戻り、新しい記録を取ってきます。

```powershell
cd "$HOME\Documents\renshu"
git switch master
git pull
```

```text
Switched to branch 'master'
Your branch is up to date with 'origin/master'.
remote: Enumerating objects: 1, done.
remote: Counting objects: 100% (1/1), done.
remote: Total 1 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
From C:\Users\yamada\Documents\github-no-kawari\renshu
   a09482e..b0e5597  master     -> origin/master
Updating a09482e..b0e5597
Fast-forward
 menu.txt | 1 +
 1 file changed, 1 insertion(+)
```

<div class="explain" markdown="1">

| 出た文 | 意味（ふつうの言葉で） |
|---|---|
| `Your branch is up to date with 'origin/master'.` | 「最後に取ってきた時の送り先と同じ」。まだ取ってきていないので、こう出る。**今の送り先と同じという意味ではない** |
| `remote:` で始まる行 | 送り先の側で、送る物をまとめた様子 |
| `a09482e..b0e5597  master     -> origin/master` | 送り先の `master` が、`a09482e` から `b0e5597` に進んでいた |
| `Fast-forward` | 手元の `master` を、そこまで進めた |

</div>

記録の流れを、枝の形のまま見るには、`--graph` を付けます。

```powershell
git log --oneline --graph
```

```text
*   b0e5597 (HEAD -> master, origin/master, origin/HEAD) kanri-menu を合流する
|\
| * 3168f3f (origin/kanri-menu, kanri-menu) 管理者MENU を足す
|/
* a09482e 問い合わせMENU を足す
* 7967a99 班員MENU を足す
* 13bffb8 メインメニューの一覧を作る
```

左の線が枝の形です。`kanri-menu` の枝で記録した `3168f3f` が、合流の記録 `b0e5597` で `master` に入ったことが分かります。最後に、手元の枝を消します。

```powershell
git branch -d kanri-menu
```

```text
Deleted branch kanri-menu (was 3168f3f).
```

### 6.7 master に直接送らない

<div class="box point" markdown="1">

- 手元の `master` では、記録しません。`master` にいる時は、`git pull` で GitHub と同じにするだけにします。
- 手元の `master` から `git push` しません。送るのは、いつも作業用の枝です。
- 前の版に戻す時も、取り込みのお願いを通します（この巻の 8.5）。

</div>

<div class="box memo" markdown="1">

**前任者に確かめること**

- GitHub の保管庫に、`master` へ直接送れないようにする決まりがあるか（09 巻にも同じ問いがあります）
- 取り込みのお願いを、だれに見てもらい、だれが合流させるか
- 保管庫の公開の範囲（だれが見られるか）

</div>

## 7. 食い違いを直す

### 7.1 食い違いが起きるわけ

2 人が **同じファイルの同じ行** を、別々の枝で別々に直して合流させると、Git はどちらを残せばよいか決められません。これを **食い違い**（周りの人は「コンフリクト」と呼びます）と言います。

違う行を直した時や、違うファイルを直した時は、Git が自動でまとめてくれます。食い違いは、こわれたわけではありません。「どちらにするか、人が決めてください」という知らせです。

### 7.2 起こしてみる

練習用の保管庫で、わざと食い違いを起こします。

<div class="steps" markdown="1">

<div class="step" markdown="1">

**山田さん（`renshu`）が、作業用の枝で 2 行目を直して記録します。** `menu.txt` の 2 行目を `人員MENU（管理者だけ）` に書き換えて保存してから、打ちます。

```powershell
git switch -c jinin-setsumei
git add menu.txt
git commit -m "人員MENU に、使える人を書く"
```

</div>

<div class="step" markdown="1">

**その間に、佐藤さん（`renshu-sato`）が、同じ 2 行目を別の文に直して、`master` に入れます。** 取り込みのお願いが先に合流した時と同じ様子を、佐藤さんの写しで作ります。`git pull` の後に、`menu.txt` の 2 行目を `人員MENU（権限が要る）` に書き換えて保存してから、残りを打ちます。

```powershell
cd "$HOME\Documents\renshu-sato"
git pull
git add menu.txt
git commit -m "人員MENU に、要る権限を書く"
git push
```

</div>

<div class="step" markdown="1">

**山田さんが、新しい `master` を自分の枝に取り込みます。** 6.2 と同じように、`master` に戻って取ってきてから、自分の枝に戻って合流させます。

```powershell
cd "$HOME\Documents\renshu"
git switch master
git pull
git switch jinin-setsumei
git merge master
```

</div>

</div>

最後の `git merge master` で、こう出ました。

```text
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
Automatic merge failed; fix conflicts and then commit the result.
```

「`menu.txt` を自動でまとめようとしたが、食い違いがあった。直してから記録してください」という意味です。`git status` も見てみます。

```text
On branch jinin-setsumei
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   menu.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

`both modified` は「両方の側で変えられた」ファイルです。ここに出たファイルを、1 つずつ直します。

### 7.3 印を読む

VS Code で `menu.txt` を開くと、Git が書き込んだ印が入っています。

```text
工数MENU
<<<<<<< HEAD
人員MENU（管理者だけ）
=======
人員MENU（権限が要る）
>>>>>>> master
班員MENU
問い合わせMENU
管理者MENU
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `<<<<<<< HEAD` から `=======` まで | 今いる枝（`jinin-setsumei`。自分の直し）の形 |
| `=======` から `>>>>>>> master` まで | 取り込もうとした側（`master`。佐藤さんの直し）の形 |
| 印の外の行 | 食い違っていない行。そのまま |

</div>

VS Code では、印の上に「現在の変更を取り込む」「入力側の変更を取り込む」「両方の変更を取り込む」のような文字が出て、押すとその形になります（VS Code の版によって、見た目は変わります）。「現在」が自分の枝、「入力側」が取り込もうとした側です。

### 7.4 いったん取りやめる ― `git merge --abort`

食い違いの直し方が分からない時は、合流そのものを取りやめて、合流する前に戻せます。ここで一度、試してみます。

```powershell
git merge --abort
git status
```

```text
On branch jinin-setsumei
nothing to commit, working tree clean
```

合流する前の、自分の枝の形に戻りました。`menu.txt` の印も消えています。もう一度 `git merge master` を打つと、同じ食い違いが出ます。

```text
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
Automatic merge failed; fix conflicts and then commit the result.
```

次は、これを直します。

### 7.5 直して記録する

どちらにするか、または両方を合わせるかを、**中身を見て決めます**。分からない時は、相手の人に聞きます。ここでは両方を合わせて、2 行目を `人員MENU（管理者だけ。権限が要る）` にし、`<<<<<<<`・`=======`・`>>>>>>>` の印の行を全部消して、保存しました。

```text
工数MENU
人員MENU（管理者だけ。権限が要る）
班員MENU
問い合わせMENU
管理者MENU
```

直したファイルを選び、様子を見ます。

```powershell
git add menu.txt
git status
```

```text
On branch jinin-setsumei
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
        modified:   menu.txt

```

「食い違いは全部直ったが、まだ合流の途中」です。記録して、合流を終えます。`--no-edit` は「説明の文は、Git が用意した物のままでよい」という印です。

```powershell
git commit --no-edit
git log --oneline --graph -5
```

```text
[jinin-setsumei c6844a2] Merge branch 'master' into jinin-setsumei
*   c6844a2 (HEAD -> jinin-setsumei) Merge branch 'master' into jinin-setsumei
|\
| * efbf804 (origin/master, origin/HEAD, master) 人員MENU に、要る権限を書く
* | 949ea0f 人員MENU に、使える人を書く
|/
*   b0e5597 kanri-menu を合流する
|\
| * 3168f3f (origin/kanri-menu) 管理者MENU を足す
|/
```

自分の記録 `949ea0f` と、佐藤さんの記録 `efbf804` が、合流の記録 `c6844a2` でまとまりました。あとは、いつもどおり `git push -u origin jinin-setsumei` で送ります。

<div class="box warn" markdown="1">

- 印の行（`<<<<<<<`・`=======`・`>>>>>>>`）を 1 つでも消し忘れると、そのまま記録に入ります。プログラムのファイルなら、動かなくなります。`git add` の前に、ファイルの中を探して確かめてください。
- 直した後は、記録する前に、手元で動かし、自動の確かめを流します。両方の直しを合わせた形は、まだだれも確かめていないからです。

</div>

### 7.6 取り込みのお願いで食い違いが出た時

自分が取り込みのお願いを出している間に、ほかの人の取り込みのお願いが先に合流して、同じ所が変わることがあります。この時、GitHub の取り込みのお願いの画面に、食い違いがあって合流できない、という知らせが出ます（文字は変わることがあります）。

直し方は、7.2 の手順 3 から 7.5 と同じです。

1. 手元で `git switch master` → `git pull` で、`master` を新しくする
2. `git switch 自分の枝` → `git merge master` で、食い違いを出す
3. 印を読んで直し、`git add` → `git commit --no-edit`
4. 手元で動かし、自動の確かめを流す
5. `git push` で送り足す

送り足すと、取り込みのお願いの中身が新しくなり、自動の確かめがもう一度動きます。

## 8. 戻す

### 8.1 どの戻し方を使うか

| したいこと | 命令 | 見る所 |
|---|---|---|
| 記録していない変更を捨てて、最後の記録の形に戻す | `git restore ファイル` | 8.2 |
| `git add` で選んだのを取りやめる（変更は残す） | `git restore --staged ファイル` | 8.3 |
| 直前の記録の説明の文を直す（まだ送っていない時だけ） | `git commit --amend -m "…"` | 8.4 |
| 記録した変更を打ち消す（送った後も使える） | `git revert 記録の番号` | 8.5 |

### 8.2 記録していない変更を捨てる ― `git restore`

練習用の保管庫で、新しい枝 `logout-menu` を作り、`menu.txt` の最後に `まちがえて書いた行` を足して保存しました。

```powershell
git status
```

```text
On branch logout-menu
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   menu.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

`git status` の案内にあるとおり、`git restore` で捨てられます。

```powershell
git restore menu.txt
git status
```

```text
On branch logout-menu
nothing to commit, working tree clean
```

`menu.txt` が、最後の記録の形に戻りました。

<div class="box danger" markdown="1">

`git restore` で捨てた変更は、**元に戻せません**（記録していないので、Git も持っていません）。捨ててよいかを、`git diff` で見てから打ってください。

</div>

### 8.3 選んだのを取りやめる ― `git restore --staged`

もう一度 `まちがえて書いた行` を足して、`git add` で選んでしまった時です。

```powershell
git add menu.txt
git restore --staged menu.txt
git status
```

```text
On branch logout-menu
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   menu.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

選んだのは取りやめになりましたが、ファイルの変更は残っています（`modified`）。変更も要らなければ、続けて `git restore menu.txt` を打ちます。

### 8.4 直前の記録の説明を直す ― `git commit --amend`

`menu.txt` の最後に `ログアウト` を足して記録したところ、説明の文を「ログアウトをたす」と打ち間違えました。直前の記録の説明は、`--amend` で直せます。

```powershell
git commit --amend -m "ログアウトを足す"
```

```text
[logout-menu de93411] ログアウトを足す
 Date: Sat Dec 19 02:08:48 2026 +0900
 1 file changed, 1 insertion(+)
```

<div class="box warn" markdown="1">

`--amend` は、直前の記録を、新しい番号の記録に **作り直し** ます（ここでも、番号が変わりました）。もう GitHub に送った記録に使うと、手元と GitHub の記録が合わなくなり、ふつうの `git push` では送れなくなります。**送った後の記録には使いません。**

</div>

### 8.5 記録した変更を打ち消す ― `git revert`

記録した変更をやめたい時は、「その変更を打ち消す、新しい記録」を作ります（周りの人は「リバート」と呼びます）。前の記録を消すわけではないので、後から何が起きたかをたどれます。GitHub に送った後でも使えます。

```powershell
git revert --no-edit HEAD
git log --oneline -3
```

```text
[logout-menu 98e7bad] Revert "ログアウトを足す"
 Date: Sat Dec 19 02:08:49 2026 +0900
 1 file changed, 1 deletion(-)
98e7bad (HEAD -> logout-menu) Revert "ログアウトを足す"
de93411 ログアウトを足す
efbf804 (origin/master, origin/HEAD, master) 人員MENU に、要る権限を書く
```

<div class="explain" markdown="1">

| 書いてあること・出た文 | 意味（ふつうの言葉で） |
|---|---|
| `git revert 記録の番号` | その記録の変更を打ち消す、新しい記録を作る。`HEAD` は「今の枝の先頭の記録」 |
| `--no-edit` | 説明の文を、Git が用意した文（`Revert "…"`）のままにする |
| `1 deletion(-)` | 足した `ログアウト` の行を消す記録になった |

</div>

`git show HEAD` で中身を見ると、打ち消す記録だということが分かります。

```text
commit 98e7badfc4e4542ec2ee75ad79ff470222c2d605
Author: 山田 太郎 <taro.yamada@example.com>
Date:   Sat Dec 19 02:08:49 2026 +0900

    Revert "ログアウトを足す"

    This reverts commit de934118cea773f1358595e8e47e85d5ee099565.

diff --git a/menu.txt b/menu.txt
index 204c4fc..b496aa0 100644
--- a/menu.txt
+++ b/menu.txt
@@ -3,4 +3,3 @@
 班員MENU
 問い合わせMENU
 管理者MENU
-ログアウト
```

本番に出した変更を前の形に戻す時も、この `git revert` を作業用の枝で使い、取り込みのお願いを通して合流させます。手順と、合流の記録を打ち消す時の注意は、09 巻の「前の版に戻す」にあります。

### 8.6 使わない命令

<div class="box danger" markdown="1">

次の命令は、記録や変更を **消してしまう** 物です。この資料の手順では使いません。調べ物をしていて見かけても、自分の判断では打たないでください。

| 命令 | 何が起きるか |
|---|---|
| `git reset --hard` | 記録していない変更を全部捨て、枝の先頭を前の記録に動かす |
| `git push --force`（`git push -f`） | GitHub の上の記録を、手元の記録で上書きする。ほかの人の記録が消えることがある |
| `git clean` | まだ記録していない新しいファイルを消す。付け方によっては `.env` も消える |

困った時は、何も打たずに、まず `git status` を見て、前任者に相談してください。

</div>

<div class="box warn" markdown="1">

**保管庫に入れた物は、後から消しても、記録の中に残ります。** 秘密の値やパスワード、氏名の入った Excel を記録してしまった時は、`git revert` で消しても、前の記録から取り出せます。このアプリの保管庫には、すでにそういう Excel が残っています（[15 巻の S-9](./15_直すべき所と直し方.md#42-s-9-リポジトリの履歴に残っている-excel)）。入れてしまった時は、すぐに前任者に知らせてください。

</div>

## 9. 保管庫に入れない物

### 9.1 .gitignore を読む

保管庫のいちばん上の `.gitignore` は、「Git に見張らせない物」の一覧です。ここに書いた物は、`git status` に出ず、`git add .` でも選ばれません。

<div class="code-title">.gitignore（1〜11 行目）</div>

```text
.env
**/__pycache__/
*.py[cod]
*$py.class
.vscode/
.claude
docs
/CLAUDE.md

node_modules/
frontend/node_modules/
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `.env` | 秘密の設定のファイル（01 巻）。**ぜったいに保管庫に入れない** |
| `**/__pycache__/` | Python が自動で作る、読み込みを速くするための控えのフォルダ。`**/` は「どの深さのフォルダの中でも」 |
| `*.py[cod]` | `.pyc`・`.pyo`・`.pyd` で終わるファイル。Python が作る、機械向けのファイル。`*` は「どんな名前でも」、`[cod]` は「c・o・d のどれか 1 字」 |
| `*$py.class` | Python 用の、よく使われる一覧の見本から写した行。このアプリでは、この形のファイルはできない |
| `.vscode/` | VS Code の決まりのフォルダ（ただし、中の 2 つのファイルは記録されている。9.3） |
| `.claude` | 前任者が使っていた、プログラムを書くのを手伝う道具（Claude Code）の設定のフォルダ |
| `docs` | 以前の引き継ぎ資料の置き場（アプリの `README.md` の表にも、記録しないと書いてある） |
| `/CLAUDE.md` | いちばん上の `CLAUDE.md`（上の道具に読ませる説明書き）。頭の `/` は「いちばん上の物だけ」 |
| `node_modules/` | 画面側の借りてきた部品の置き場（`npm ci` で入る。01 巻） |
| `frontend/node_modules/` | 同じ物。1 つ上の行だけで足りている |

</div>

10・11 行目の後ろには、見えない空白が 2 つずつ付いています。Git は行の後ろの空白を無視するので、害はありません。

画面側のフォルダには、もう 1 つ `frontend/.gitignore` があり、`frontend/` の中だけに効きます。

<div class="code-title">frontend/.gitignore（1〜15 行目）</div>

```text
# dependencies
/node_modules
# testing
/coverage

# misc
.DS_Store
npm-debug.log*
yarn-debug.log*
yarn-error.log*

.env.production

# npm install
# npm run build
```

`#` で始まる行は、人のための説明書きです。`/coverage` は、自動の確かめで「どこまで確かめたか」を測った結果、`.DS_Store` は Mac が作るファイル、`npm-debug.log*` などは部品を入れる道具が失敗した時の記録です。

### 9.2 .gitignore の効き方を試す

練習用の保管庫で、新しい枝 `gitignore-renshu` を作り、`.env` というファイルを作って、`SECRET_KEY=renshu-only` と 1 行書きました（練習用の、意味の無い値です）。

```text
On branch gitignore-renshu
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .env

nothing added to commit but untracked files present (use "git add" to track)
```

このままだと、`git add .` で `.env` が選ばれてしまいます。次に、`.gitignore` というファイルを作って、`.env` と 1 行書きました。

```text
On branch gitignore-renshu
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore

nothing added to commit but untracked files present (use "git add" to track)
```

`.env` が出なくなり、代わりに `.gitignore` が出ました。`.gitignore` 自体は、記録に入れます（みんなで同じ一覧を使うため）。

あるファイルが、なぜ見張られていないのかは、`git check-ignore -v` で分かります。

```powershell
git check-ignore -v .env
```

```text
.gitignore:1:.env       .env
```

「`.gitignore` の 1 行目の `.env` に当たったので、`.env` を見張っていない」という意味です。

### 9.3 もう記録された物には効かない

<div class="box point" markdown="1">

`.gitignore` は、**まだ記録していないファイルにだけ** 効きます。一度記録したファイルは、後から `.gitignore` に書いても、見張られ続けます。

</div>

練習用の保管庫で、`memo.md` を作って記録し、その後で `.gitignore` に `/memo.md` を足して記録しました。それから `memo.md` に 1 行足すと、こう出ました。

```text
On branch gitignore-renshu
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   memo.md

no changes added to commit (use "git add" and/or "git commit -a")
```

`.gitignore` に書いたのに、変えたことが出ています。`git check-ignore -v memo.md` を打っても、何も出ません（もう記録されているので、一覧は使われない）。

このアプリの保管庫でも、同じことが起きています。12 月 15 日の版の写しで見ると、次の物は `.gitignore` に書いてあるのに、記録されています。

| 記録されている物 | 当たる `.gitignore` の行 |
|---|---|
| `.vscode/settings.json`・`.vscode/tasks.json` | `.vscode/` |
| `CLAUDE.md` | `/CLAUDE.md` |
| `docs/工数データ保存方式と本番移行手順.pdf` | `docs` |
| いちばん上の `node_modules/` の中（171 ファイル） | `node_modules/` |

だから、これらのファイルを変えると、`git status` に出て、記録に入ります。記録から外すやり方（`git rm --cached`）は、[15 巻の D-3](./15_直すべき所と直し方.md#61-d-3-リポジトリに入れなくてよい物が-1257-ファイル175-mbある) にあります。外す時は、そのための作業用の枝と取り込みのお願いで行います。

### 9.4 Python の部品の箱（venv）は保管庫の外に

裏側を動かすための Python の部品の箱（`venv`）は、保管庫の **1 つ上** の `..\venv` に作ります。01 巻のフォルダの置き方では、次のように並びます。

```text
kosu_react\
├── hozen-kosu-React\   ← 保管庫（GitHub の写し）
└── venv\               ← Python の部品の箱（保管庫の外）
```

`.gitignore` には `venv` の行がありません。それでも、部品の箱は保管庫のフォルダの **外** にあるので、Git は見ません。

間違えて保管庫の **中** に作ると、どうなるかを、練習用の保管庫で試しました（`python -m venv venv` は、今いるフォルダに `venv` という部品の箱を作る命令です）。

```text
On branch gitignore-renshu
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        venv/

nothing added to commit but untracked files present (use "git add" to track)
```

作った直後の `venv` には 1,010 のファイルがあり、このアプリの部品（`requirements.txt` の物）を入れた部品の箱を数えると、約 8,700 ファイルありました。`git add .` を打つと、これが全部記録に入ってしまいます。もし保管庫の中に作ってしまったら、`venv` フォルダを消して、01 巻のとおりに 1 つ上に作り直してください。

<div class="box memo" markdown="1">

アプリの `README.md` は、部品の箱を `..\.venv-hozen-kosu` に作る手順になっています。この資料では、VS Code の決まり（`.vscode/settings.json` の `${workspaceFolder}/../venv`）に合わせて、`..\venv` に作ります。どちらも保管庫の外なので、記録に入らないことは同じです。

</div>

### 9.5 入れなくてよい物・入れてはいけない物

| 物 | どうするか |
|---|---|
| `.env`（秘密の設定） | ぜったいに入れない。`.gitignore` の 1 行目にある |
| 管理者の画面でダウンロードしたバックアップの Excel | 保管庫のフォルダの中に保存しない。氏名などが入っている（[15 巻の S-9](./15_直すべき所と直し方.md#42-s-9-リポジトリの履歴に残っている-excel)） |
| Python の部品の箱（`venv`） | 保管庫の外（`..\venv`）に作る（9.4） |
| 組み立ての結果・作業用のファイル（`staticfiles/`・`frontend/build/`・`.vs/` など） | 今は記録されているが、入れなくてよい。整理のしかたは [15 巻の D-3](./15_直すべき所と直し方.md#61-d-3-リポジトリに入れなくてよい物が-1257-ファイル175-mbある) |

### 9.6 .gitattributes ― 行の終わりの印

文字のファイルの 1 行の終わりには、目に見えない「行の終わりの印」が入っています。Windows は 2 文字（周りの人は「CRLF」と呼びます）、Mac や Linux などは 1 文字（「LF」）を使います。印が混ざると、`git diff` で、変えていない行まで全部変わったように見えることがあります。

これをそろえるのが、保管庫のいちばん上の `.gitattributes` です。

<div class="code-title">.gitattributes（1〜6 行目）</div>

```text
# 行末記号: 文字のファイル（テキスト）は Git が判定し、作業フォルダでは Windows の CRLF にそろえる
#   （「* text」で全部をテキスト扱いにすると、Excel・PDF・画像・フォントなどの中身が書き換わって壊れる）
* text=auto eol=crlf
# 中身をそのまま保存するファイル（行末記号を変えない・差分を文字で出さない）
*.png binary
*.jpg binary
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `* text=auto` | 全部のファイルについて、文字のファイルかどうかを Git に見分けさせる |
| `eol=crlf` | 文字のファイルは、手元のファイルを Windows の印（CRLF）にそろえる |
| `*.png binary` | 画像などは、中身を 1 文字も変えずにしまい、`git diff` でも文字で比べない |

</div>

`binary` の行は、20 行目まで続きます（`.png`・`.jpg`・`.ico`・`.gif`・`.svg`・`.pdf`・`.xlsx`・`.xls`・`.gz`・`.zip`・`.woff`・`.woff2`・`.ttf`・`.eot`・`.sqlite`・`.sqlite3` の 16 種類）。

このため、LF の印のファイルを `git add` すると、次の知らせが出ることがあります。「次に Git がこのファイルを触った時に、LF を CRLF に直します」という意味で、**害はありません**（練習用の保管庫で、同じ 1 行を `.gitattributes` に書いて試しました）。

```text
warning: in the working copy of 'lf.txt', LF will be replaced by CRLF the next time Git touches it
```

## 10. VS Code で Git を使う

### 10.1 ソース管理の画面

VS Code にも、Git を使う画面があります。左の縦の並びにある、枝分かれの形の印（「ソース管理」。<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>G</kbd>）を押すと開きます。いちばん下の帯の左には、今いる枝の名前が出ます（00a 巻）。

<div class="box warn" markdown="1">

VS Code の画面の文字と並びは、版によって変わります。ここに書いたのは、だいたいの形です。

</div>

| ソース管理の画面でできること | 命令で言うと |
|---|---|
| 変えたファイルの一覧を見る（「変更」） | `git status` |
| ファイルを押して、前と後を左右に並べて見る | `git diff` |
| ファイルの「＋」（「変更をステージ」）を押す | `git add` |
| ファイルの戻る矢印（「変更を破棄」）を押す | `git restore`（**元に戻せない**） |
| 上の欄に説明を書いて「コミット」を押す | `git commit -m "…"` |
| いちばん下の帯の枝の名前を押して、枝を選ぶ・作る | `git switch`・`git switch -c` |

### 10.2 命令とどちらを使うか

- 慣れるまでは、**文字で命令する画面で打つ** ことをすすめます。出た文が残るので、困った時に前任者に見せられます。
- 変えた所を見る（前と後を並べて見る）のは、VS Code の方が見やすいです。両方を使い分けて大丈夫です。どちらでしても、同じ保管庫の同じ記録になります。

<div class="box danger" markdown="1">

VS Code の「変更の同期」のボタン（記録した後に出ることがある）は、取ってくると送るを、まとめてします。**`master` にいる時に押すと、`master` に送ることになります。** 押す前に、いちばん下の帯で、今いる枝が作業用の枝であることを見てください。

</div>

## 11. 困った時

### 11.1 まず見ること

困ったら、何かを打つ前に、次の 2 つを見ます。

- `git status` … 今いる枝と、様子。出た文の中に、次に打つ命令の案内（`use "git …"`）が書いてあることが多いです。
- `git log --oneline -5` … 最近の記録。

それでも分からない時は、**それ以上何も打たずに**、出た文をそのまま写して、前任者に相談します。下に、この巻の練習で実際に出た文と、することを並べます。

### 11.2 fatal: not a git repository

```text
fatal: not a git repository (or any of the parent directories): .git
```

**保管庫の外で、Git の命令を打った** という意味です。`cd` で、保管庫のフォルダ（`.git` フォルダがある所、またはその中）に移ってから打ちます。今いる場所は、PowerShell の行の頭か、`pwd` で分かります（00a 巻）。

### 11.3 Your local changes … would be overwritten by checkout

```text
error: Your local changes to the following files would be overwritten by checkout:
        menu.txt
Please commit your changes or stash them before you switch branches.
Aborting
```

`git switch` で枝を移ろうとしたら、**記録していない変更が、移った先のファイルで上書きされて消えてしまう** ので止めた、という意味です。移るのは取りやめになっています。変更が要るなら記録してから、要らないなら `git restore` で捨ててから、もう一度移ります（文の中の `stash` は、変更を一時しまう別のやり方です。この資料では使いません）。

### 11.4 Author identity unknown

```text
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: unable to auto-detect email address (got 'yamada@PC-YAMADA.(none)')
```

記録に付ける名前とメールアドレスが決まっていない、という意味です。2.3 のとおりに決めてから、もう一度 `git commit` を打ちます。最後の行のかっこの中は、パソコンの名前などで変わります（ここでは例の名前に変えています）。

### 11.5 ! [rejected] … (fetch first)

```text
To C:\Users\yamada\Documents\github-no-kawari\renshu.git
 ! [rejected]        master -> master (fetch first)
error: failed to push some refs to 'C:\Users\yamada\Documents\github-no-kawari\renshu.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

送ろうとしたら断られた、という意味です。**送り先に、手元に無い新しい記録がある**（ほかの人が先に送った）ためです。`git pull` で取ってきて、自分の記録と合流させてから、もう一度 `git push` を打ちます（食い違いが出たら、この巻の 7.）。

この練習では、`master` で記録して送ろうとして出ました。アプリの保管庫では `master` から送らないので（6.7）、出るのは、同じ作業用の枝に 2 人で送った時などです。`--force` を付けて送り直すことはしません（8.6）。

### 11.6 Need to specify how to reconcile divergent branches

```text
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint:
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
hint:
hint: You can replace "git config" with "git config --global" to set a default
hint: preference for all repositories. You can also pass --rebase, --no-rebase,
hint: or --ff-only on the command line to override the configured default per
hint: invocation.
fatal: Need to specify how to reconcile divergent branches.
```

`git pull` で、手元と送り先の両方に新しい記録があった時に、「どうまとめるかが決まっていない」と止まった、という意味です。この巻を書いたパソコンの Git では、Git を入れた時の決まりに「合流でまとめる」が入っていたので、ふつうは出ませんでした（この文は、その決まりを外して打った時の物です）。出た時は、次の 1 行を 1 回だけ打ってから、もう一度 `git pull` を打ちます。この巻と同じ、合流でまとめるやり方になります。

```powershell
git config --global pull.rebase false
```

### 11.7 説明の文を書く画面が開いた

`git pull` や `git merge` で合流の記録ができる時や、`git commit` で `-m` を付けなかった時に、説明の文を書くための画面が開くことがあります。どの道具が開くかは、Git を入れた時の選び方で決まります。

- **文字で命令する画面いっぱいに、`~` の並んだ画面が出た時（Vim という道具）:** Git が用意した説明の文で良ければ、<kbd>Esc</kbd> を押してから、`:wq` と打って <kbd>Enter</kbd> を押します。保存して閉じると、Git が続きをします。
- **VS Code に `MERGE_MSG` や `COMMIT_EDITMSG` というタブが開いた時:** 説明の文を見て、保存してからタブを閉じます。

この巻の練習では、合流を終える時に `--no-edit` を付けて、この画面を出さないようにしました（7.5）。

### 11.8 日本語の名前のファイルが記号で出る

2.3 の `core.quotepath false` を決める前は、日本語の名前のファイルが、次のように数字と記号で出ます（練習用の保管庫に `工数のメモ.txt` を作った時の物です）。

```text
A  menu.txt
?? "\345\267\245\346\225\260\343\201\256\343\203\241\343\203\242.txt"
```

決めた後は、そのまま出ます。

```text
A  menu.txt
?? 工数のメモ.txt
```

（`git status --short` で出した物です。`A` は選んだ新しいファイル、`??` は見張っていないファイルの印です。）

<div class="box memo" markdown="1">

記録の説明の日本語が、`<E3><81>…` のような形に崩れて出ることがある、という話を聞きます。この巻を書いたパソコンでは起きなかったので、直し方は試していません。出た時は、前任者に相談してください。

</div>

<div class="summary" markdown="1">

この巻のまとめ

- Git は変更の記録をとる道具、GitHub は記録を預かって分け合う場所。手元の保管庫と GitHub の保管庫は、送る（`git push`）と取ってくる（`git pull`）でつながる
- 記録は「`git status` で様子を見る → `git diff` で中身を見る → `git add` で選ぶ → `git commit -m "…"` で記録する」の順。説明の文には、何をしたかと 15 巻の番号を書く
- このアプリは、`master` に入った物が、自動の確かめを通ると本番に出る。取り込みのお願いの時は確かめだけで、本番には出ない
- だから、必ず「`master` を新しくする → 作業用の枝 → 記録 → 送る → 取り込みのお願い → 合流」の順にする。手元の `master` で記録したり、`master` を送ったりしない
- 食い違いは、印（`<<<<<<<`・`=======`・`>>>>>>>`）の間を読んで直し、`git add` → `git commit` で終える。分からなければ `git merge --abort`
- 捨てるのは `git restore`、選ぶのを取りやめるのは `git restore --staged`、送った記録を打ち消すのは `git revert`。`git reset --hard`・`git push --force` は使わない
- `.gitignore` は、まだ記録していない物にだけ効く。`.env` とバックアップの Excel は保管庫に入れず、Python の部品の箱は保管庫の外（`..\venv`）に作る

</div>

<div class="nextnav" markdown="1">

[← 01 巻 自分のパソコンで動かす](./01_環境構築.md)

[03 巻 画面の骨組みと見た目（HTML と CSS） →](./03_Web基礎_HTML_CSS.md)

</div>
