<div class="kosu-style" hidden><link rel="stylesheet" href="assets/kosu.css"></div>

<div class="cover" markdown="1">

<p class="vol">06 巻</p>

# 裏側を書く言葉（Python）

<p class="lead">裏側のコード（kosu/）を読んで、小さく直せるようになるための、Python の最小限の読み方を、このアプリの本物のコードで学びます。</p>

<p class="meta">読む時間の目安: 90 分 ／ 対象のアプリ: 2026 年 12 月 15 日の版（0f85f3c）</p>

</div>

<div class="goals" markdown="1">

この巻で分かること

- 裏側のファイルを開いた時、どこからどこまでが 1 つのまとまりかが、行の頭の空白（字下げ）で分かる
- 入れ物・値の種類・並び・ひとまとめの値の書き方が読める
- 場合分け・繰り返し・手順のまとまり・設計図の書き方が読める
- うまくいかなかった時の書き方（try・except・raise）と、エラーの知らせの読み方が分かる
- 日付と日時の違い（date と datetime）が分かる
- Excel を作る・読む部品（openpyxl）が、どこでどう使われているか分かる

</div>

<div class="toc" markdown="1">

目次

- [1. この巻の読み方](#1-この巻の読み方)
    - [1.1 Python は裏側を書く言葉](#11-python-は裏側を書く言葉)
    - [1.2 裏側の Python のファイル](#12-裏側の-python-のファイル)
    - [1.3 見本を自分で動かすには](#13-見本を自分で動かすには)
- [2. 字下げが意味を持つ](#2-字下げが意味を持つ)
    - [2.1 行の頭の空白で「中」と「外」が決まる](#21-行の頭の空白で中と外が決まる)
    - [2.2 このアプリの字下げは空白 2 つが多い](#22-このアプリの字下げは空白-2-つが多い)
    - [2.3 ずれると動かない](#23-ずれると動かない)
    - [2.4 「:」と、長い行の折り返し](#24-と長い行の折り返し)
- [3. 説明書き（#）](#3-説明書き)
    - [3.1 # から行の終わりまでは動かない](#31--から行の終わりまでは動かない)
    - [3.2 ファイルの頭と、手順のまとまりの上の説明書き](#32-ファイルの頭と手順のまとまりの上の説明書き)
    - [3.3 説明書きより、コードを信じる](#33-説明書きよりコードを信じる)
- [4. 入れ物と値の種類](#4-入れ物と値の種類)
    - [4.1 入れ物に名前を付けて値を入れる](#41-入れ物に名前を付けて値を入れる)
    - [4.2 よく出る値の種類](#42-よく出る値の種類)
    - [4.3 種類を変える（int・str）](#43-種類を変えるintstr)
    - [4.4 True・False・None と「空」](#44-truefalsenone-と空)
    - [4.5 文字の一部を取り出す](#45-文字の一部を取り出す)
- [5. 文字の中に値を入れる（f"…{x}…"）](#5-文字の中に値を入れるfx)
    - [5.1 f を付けた文字](#51-f-を付けた文字)
    - [5.2 列の名前を作る使い方](#52-列の名前を作る使い方)
- [6. 並びとひとまとめの値](#6-並びとひとまとめの値)
    - [6.1 並び（list）](#61-並びlist)
    - [6.2 ひとまとめの値（dict）](#62-ひとまとめの値dict)
    - [6.3 いくつかの値を一度に返す・受け取る（組）](#63-いくつかの値を一度に返す受け取る組)
    - [6.4 並びから並びを作る 1 行の書き方](#64-並びから並びを作る-1-行の書き方)
    - [6.5 並びとひとまとめの値でよく使う物](#65-並びとひとまとめの値でよく使う物)
- [7. 場合分け（if・elif・else）](#7-場合分けifelifelse)
    - [7.1 形](#71-形)
    - [7.2 if を並べる時と elif を使う時の違い](#72-if-を並べる時と-elif-を使う時の違い)
    - [7.3 比べる記号と、and・or・not](#73-比べる記号とandornot)
    - [7.4 1 行で書く場合分け](#74-1-行で書く場合分け)
- [8. 繰り返し（for）](#8-繰り返しfor)
    - [8.1 このアプリで使われている繰り返しの数](#81-このアプリで使われている繰り返しの数)
    - [8.2 並びから 1 つずつ取り出す](#82-並びから-1-つずつ取り出す)
    - [8.3 range で番号を作る](#83-range-で番号を作る)
    - [8.4 enumerate で番号も一緒に受け取る](#84-enumerate-で番号も一緒に受け取る)
    - [8.5 zip と items](#85-zip-と-items)
    - [8.6 break と continue](#86-break-と-continue)
- [9. 手順のまとまり（def）](#9-手順のまとまりdef)
    - [9.1 def の形](#91-def-の形)
    - [9.2 呼ぶ側](#92-呼ぶ側)
    - [9.3 名前を付けて材料を渡す](#93-名前を付けて材料を渡す)
    - [9.4 @ で始まる行](#94--で始まる行)
- [10. 設計図（class）](#10-設計図class)
    - [10.1 設計図とは](#101-設計図とは)
    - [10.2 表の形の決まりも設計図](#102-表の形の決まりも設計図)
    - [10.3 窓口の処理も設計図](#103-窓口の処理も設計図)
    - [10.4 受け継ぐ（かっこの中）と super()](#104-受け継ぐかっこの中と-super)
    - [10.5 self と、設計図から作った物](#105-self-と設計図から作った物)
- [11. 借りてくる（import）](#11-借りてくるimport)
    - [11.1 import と from … import …](#111-import-と-from--import-)
    - [11.2 「.」と「..」の意味](#112-との意味)
    - [11.3 借りてくる物の 3 つの出どころ](#113-借りてくる物の-3-つの出どころ)
- [12. うまくいかなかった時（try・except・raise）](#12-うまくいかなかった時tryexceptraise)
    - [12.1 エラーで止まる](#121-エラーで止まる)
    - [12.2 try と except で受け止める](#122-try-と-except-で受け止める)
    - [12.3 raise で知らせる](#123-raise-で知らせる)
    - [12.4 何でも受け止める except Exception](#124-何でも受け止める-except-exception)
    - [12.5 エラーの知らせの読み方](#125-エラーの知らせの読み方)
- [13. 日付と時刻（datetime）](#13-日付と時刻datetime)
    - [13.1 datetime の中の 4 つの道具](#131-datetime-の中の-4-つの道具)
    - [13.2 今日の日付と、文字との行き来](#132-今日の日付と文字との行き来)
    - [13.3 timedelta で日を足し引きする](#133-timedelta-で日を足し引きする)
    - [13.4 datetime と date の違い（前の B-23）](#134-datetime-と-date-の違い前の-b-23)
    - [13.5 時差（UTC と日本時間）](#135-時差utc-と日本時間)
- [14. Excel を読み書きする部品（openpyxl）](#14-excel-を読み書きする部品openpyxl)
    - [14.1 どこで使われているか](#141-どこで使われているか)
    - [14.2 Excel を作る](#142-excel-を作る)
    - [14.3 Excel を読む](#143-excel-を読む)
    - [14.4 ブック・シート・セルの道具](#144-ブックシートセルの道具)
- [15. よく出る書き方の早見表](#15-よく出る書き方の早見表)
    - [15.1 Python の書き方](#151-python-の書き方)
    - [15.2 TypeScript との違い](#152-typescript-との違い)
    - [15.3 小さく直す時の心得](#153-小さく直す時の心得)

</div>

## 1. この巻の読み方

### 1.1 Python は裏側を書く言葉

このアプリの裏側（周りの人は「バックエンド」と呼びます）は、**Python**（パイソン。裏側を書くための言葉の名前）で書かれています。画面側（フロントエンド）が TypeScript で書かれているのに対して、裏側は全部 Python です。

裏側の Python の上には、**Django**（ジャンゴ。裏側を作るための、Python の道具一式の名前）が乗っています。「頼みを受けて返事を返す」「データの置き場に読み書きする」といった決まった仕事は、Django が用意した道具を使って書いてあります。

この巻では、**Python そのものの書き方** だけを扱います。

| 巻 | 扱うこと |
|---|---|
| 06 巻（この巻） | Python の書き方（字下げ・入れ物・場合分け・繰り返し・手順のまとまり・設計図・借りてくる・エラー・日付・Excel） |
| 07 巻「裏側のしくみ」 | Django の道具で、頼みがどう受け付けられ、返事がどう作られるか |
| 08 巻「データのしまい方」 | 表の形の決まり（`kosu/models.py`）と、データの置き場の表 |

<div class="box point" markdown="1">

この巻のゴールは、Python の先生になることではありません。**裏側のファイルを開いた時に「ここで何をしているか」を読めて、文字を 1 つ直す・条件を 1 つ足す、くらいの直しを安全にできること** です。そのために、このアプリで本当によく出てくる書き方だけを選んでいます。

</div>

### 1.2 裏側の Python のファイル

Python のファイルは、名前の終わりが `.py` です。裏側の Python のファイルは、次の所にあります（2026 年 12 月 15 日の版で数えた数）。

<div class="folder" markdown="1">

裏側の Python のファイル

アプリの保管庫（周りの人は「リポジトリ」と呼びます）の一番上から見た置き場所です。

| 置き場所 | 数 | 中身 |
|---|---|---|
| `kosu/` の直下 | 8 | 表の形の決まり（`models.py`）・行き先の表（`urls.py`）・裏で動く仕事（`tasks.py`）など |
| `kosu/views/` | 9 | 窓口の処理。画面からの頼みを受けて返事を作る |
| `kosu/utils/` | 3 | いくつもの窓口で使う共通の手順 |
| `kosu/middleware/` | 2 | 全部の頼みが通る関所 |
| `kosu/tests/` | 3 | 自動の確かめ（12 巻） |
| `kosu/migrations/` | 14 | 表の形を変える手順書（08 巻）。`__init__.py` と 0001〜0013 |
| `hozen_another/` | 6 | 裏側の全体の設定（`settings.py` など） |
| 一番上 | 1 | `manage.py`（Django に命令を出す入口） |

</div>

この巻で数を書く時は、`kosu/` の中から自動の確かめ（`tests/`）と手順書（`migrations/`）を除いた **22 個のファイル** で数えています。

<div class="box tip" markdown="1">

このアプリの裏側のファイルには、どれも **頭に説明書きの箱** があります（「ファイル名」「種別」「概要」「主な関数」「関連ファイル」など）。初めて開くファイルは、まず頭の 20〜30 行を読むと、何のファイルかが分かります。全ファイルの頭の説明書きは、001 巻「フォルダとファイルの役割」にもまとめてあります。

</div>

### 1.3 見本を自分で動かすには

この巻のコードの枠には 2 種類あります。

- **アプリの本物のコード:** 枠の上に「`kosu/utils/kosu_utils.py`（53〜62 行目）」のように、ファイルと行が書いてあります。写しから一字一句そのまま引いています。
- **見本:** 枠の上にファイル名が無い物です。この巻のために書いた、短いコードです。見本の結果は、Python 3.12 で本当に動かして出た物です（本番も、GitHub の自動の確かめと本番出しも、Python 3.12 を使っています）。

<div class="box try" markdown="1">

見本は、自分のパソコンで試せます。VS Code（マイクロソフトの、プログラムを書くための道具）で文字で命令する画面（ターミナル）を開き、`python` と打つと、`>>>` が出ます。そこに 1 行ずつ打つと、すぐに結果が出ます。終わる時は `exit()` と打ちます。

何行もある見本は、アプリのフォルダの **外**（たとえばデスクトップ）に `mihon.py` という名前で保存して、`python mihon.py` と打つと動きます。アプリのフォルダの中に置くと、間違えて保管庫に記録して（コミットして）しまうことがあるので、外に置きます。

</div>

## 2. 字下げが意味を持つ

### 2.1 行の頭の空白で「中」と「外」が決まる

Python でいちばん大事な決まりは、**行の頭の空白（字下げ）で、まとまりの「中」と「外」が決まる** ことです。04 巻で見た TypeScript は `{` と `}` でまとまりを囲みましたが、Python は囲みの記号を使いません。

本物のコードで見てみます。休憩時間の文字から、休憩の始まりと終わりの番号を求める手順です。

<div class="code-title">kosu/utils/kosu_utils.py（78〜98 行目）</div>

```python
def break_time_process(breaktime_str):
  # 休憩開始時間のインデックス取得
  #   [1:3] = 開始の時、[3:5] = 開始の分 → 時×12 + 分÷5
  break_start = int(breaktime_str[1 : 3])*12 + int(breaktime_str[3 : 5])/5
  # 休憩終了時間のインデックス取得
  #   [5:7] = 終了の時、[7:] = 終了の分
  break_end = int(breaktime_str[5 : 7])*12 + int(breaktime_str[7 :])/5

  # 休憩の日またぎ変数リセット
  break_next_day = 0
  # 休憩開始時間より終了時間の方が早い場合の処理（例: 23:35〜0:35 のように0時をまたぐ）
  if break_start > break_end:
    # 日またぎ変数に1を入れる
    break_next_day = 1

  # 休憩開始時間より終了時間の方が遅い場合の処理（開始と終了が同じ場合もこちら）
  else:
    # 日またぎ変数に0を入れる
    break_next_day = 0

  return break_start, break_end, break_next_day
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `def break_time_process(breaktime_str):` | 「break_time_process」という手順のまとまりを、ここから書きます。行の終わりの `:` は「この下に中身が続く」という印です |
| 空白 2 つで始まる行 | 全部、この手順のまとまりの **中** です |
| `if break_start > break_end:` | 「もし始まりが終わりより後なら」。この下の、空白 4 つの行が、この場合分けの中です |
| `else:` | 「そうでなければ」。この下の、空白 4 つの行が、こちらの中です |
| `return break_start, ...` | 空白 2 つに戻ったので、場合分けの外。手順のまとまりの最後の行です |

</div>

<figure class="fig"><img src="assets/fig/06-1.svg" alt="字下げの深さで、まとまりの中と外が決まる様子"><figcaption><b>図 6-1</b>字下げの深さで「中」と「外」が決まる（kosu_utils.py の break_time_process）</figcaption></figure>

字下げの深さは、入れ子になります。`def` の中に `if` があり、`if` の中にさらに行がある時は、そのたびに空白が 2 つずつ増えます。行の頭をたどって左にさかのぼると、「この行は、どのまとまりの中か」が分かります。

<div class="box example" markdown="1">

字下げは、本の目次の「章・節・項」のような物です。左に寄っている行ほど大きなまとまりで、右に下がった行は、その上の、自分より左にある行のまとまりに入ります。

</div>

### 2.2 このアプリの字下げは空白 2 つが多い

Python では、1 段の字下げを空白いくつにするかは、書く人が決めます。よく見かけるのは空白 4 つですが、このアプリの裏側は **空白 2 つ** のファイルが多く、一部のファイルは空白 4 つです。

| 字下げ | ファイルの例 |
|---|---|
| 空白 2 つ | `models.py`・`urls.py`・`permissions.py`・`signals.py`・`tasks.py`・`views/` の多く・`utils/` の 3 つ |
| 空白 4 つ | `views/asynchronous_views.py`・`apps.py`・`hozen_another/settings.py`・`tests/test_backend.py` |
| タブ | 使われていない（0 行） |

同じファイルの中でも、まとまりによって違うことがあります。たとえば `kosu_utils.py` は空白 2 つのファイルですが、次の手順のまとまりだけは空白 4 つです。

<div class="code-title">kosu/utils/kosu_utils.py（818〜830 行目）</div>

```python
def kosu_division_dictionary(def_name):
    # 現在使用している工数区分のオブジェクトを取得
    kosu_obj = kosu_division.objects.get(kosu_name=def_name)

    # 工数区分登録カウンターリセット
    n = 0
    # 工数区分登録数カウント
    #   区分名1〜50 を順に見て、空でない区分の番号で n を上書きする
    #   → 最終的に「区分名が入力されている最後の番号」が n に残る（個数を数えているわけではない）
    for kosu_num in range(1, 51):
      val = getattr(kosu_obj, f'kosu_title_{kosu_num}')
      if val not in [None, '']:
        n = kosu_num
```

Python が気にするのは「同じまとまりの行が、同じ深さにそろっているか」だけです。2 つでも 4 つでも、そろっていれば動きます。

<div class="box warn" markdown="1">

**直す時は、周りの行と同じ空白の数にそろえます。** 空白 2 つのファイルに 4 つで書き足すと、動くことはあっても、読む人が混乱します。VS Code では、画面の右下に「スペース: 2」のように、そのファイルの字下げが出ています。

</div>

### 2.3 ずれると動かない

字下げが 1 つずれるだけで、Python はそのファイルを読めなくなります。次の見本は、3 行目の頭の空白が、2 行目より 2 つ多くなっています。

```python
def add(a, b):
  total = a + b
    return total
```

動かすと、こう出て止まります（置き場所の部分は「...」に縮めています。この巻のエラーの知らせは、どれも同じように縮めています）。

```text
  File "C:\...\mihon.py", line 3
    return total
IndentationError: unexpected indent
```

`IndentationError: unexpected indent` は「思っていない所で字下げが深くなった」という知らせです。`line 3` が、ずれた行の番号です。

<div class="box danger" markdown="1">

裏側のファイルの字下げがずれたまま本番に出ると、そのファイルが読めず、**裏側が立ち上がらなくなります**（全部の画面が使えなくなる）。このアプリでは、GitHub の `master` に送ると、自動の確かめ（12 巻）が通った時だけ本番に出るので、ふつうはここで止まります。それでも、直したら必ず手元で動かして（01 巻）、自動の確かめを流してから送ります。

</div>

### 2.4 「:」と、長い行の折り返し

まとまりを始める行（`def`・`if`・`elif`・`else`・`for`・`try`・`except`・`class`・`with`）の終わりには、必ず `:` を付けます。付け忘れると `SyntaxError`（書き方が間違っている、という知らせ）で止まります。

1 行が長すぎる時は、2 つの書き方で、次の行に続けられます。

<div class="code-title">kosu/utils/kosu_utils.py（255〜259 行目）</div>

```python
  # 出勤・シフト出の場合: 作業時間から残業を引いた値が定時の 470分（7時間50分）ならOK
  if (work == '出勤' or work == 'シフト出') and \
    kosu_total - int(over_work) == 470:
    # 工数入力OK_NGをOKに切り替え
    judgement = True
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| 行の終わりの `\` | 「この行は、次の行に続く」という印です。次の行の字下げは、いくつでもかまいません |
| `( … )` の中の改行 | かっこが閉じるまでは、改行しても 1 行の続きとして読まれます |

</div>

## 3. 説明書き（#）

### 3.1 # から行の終わりまでは動かない

`#` から行の終わりまでは、**説明書き**（周りの人は「コメント」と呼びます）です。Python はこの部分を読み飛ばすので、何を書いても動きには関係しません。このアプリは、ほとんどの行に日本語の説明書きが付いています。

<div class="code-title">kosu/utils/kosu_utils.py（119〜127 行目）</div>

```python
def kosu_write(start_ind, end_ind, kosu_def, detail_list, post_data):
  # 作業内容と作業詳細を書き込むループ
  for kosu in range(start_ind, end_ind):
    # 作業内容リストに入力された工数定義区分の対応する記号を入れる
    kosu_def[kosu] = post_data.get('time_work')
    # 作業詳細リストに入力した作業詳細を入れる
    detail_list[kosu] = post_data.get('detail_work')

  return kosu_def, detail_list
```

1 行まるごとの説明書き（`# 作業内容と作業詳細を書き込むループ`）と、行の後ろに付けた説明書きの、どちらもあります。

<div class="box tip" markdown="1">

VS Code では、行を選んで <kbd>Ctrl</kbd> + <kbd>/</kbd> を押すと、行の頭に `#` を付けたり外したりできます。原因探し（デバッグ）の時に、1 行だけ動かないようにしたい時に便利です。ただし、試した後は必ず元に戻します。

</div>

### 3.2 ファイルの頭と、手順のまとまりの上の説明書き

このアプリでは、手順のまとまり（`def`）の上に、決まった形の説明書きがあります。

<div class="code-title">kosu/utils/kosu_utils.py（45〜62 行目）</div>

```python
# "HH:MM" 形式の時刻文字列を、時と分に分ける。
#
# 引数:
#   post_time: "HH:MM" 形式の時刻文字列（例: "08:30"）
# 戻り値:
#   (時, 分): どちらも文字列のまま返す（例: ("08", "30")）。数値化は呼び出し側で int() する
# 例外:
#   ValueError: ':' が含まれていない場合（str.index が送出）
def time_index(post_time):
  # 時間の区切りのインデックス取得（':' が何文字目にあるか）
  post_index = post_time.index(':')
  # 時取得（':' より前の部分）
  time_hour = post_time[ : post_index]
  # 分取得（':' より後ろの部分）
  time_min = post_time[post_index + 1 : ]

  # 時と分返す
  return time_hour, time_min
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `# 引数:` | この手順のまとまりに渡す材料の説明です |
| `# 戻り値:` | この手順のまとまりが、終わった時に返す結果の説明です |
| `# 例外:` | うまくいかない時に、どんなエラーになるかの説明です（12 章） |

</div>

`"""` で囲んだ説明書きもあります。こちらは、設計図（10 章）や手順のまとまりの、すぐ下の行に書く決まりの説明書きです。

<div class="code-title">kosu/permissions.py（119〜130 行目）</div>

```python
class IsLoggedIn(BasePermission):
  """ログインしていること。"""
  # APIを使ってよいかを判定する（DRF がビューの処理前に自動で呼ぶ）。
  #
  # 引数:
  #   request: DRF のリクエスト
  #   view   : 呼び出されたビュー（この判定では未使用）
  # 戻り値:
  #   bool: True ならAPI利用可。request.user が人員データ（member）ならログイン済みとみなす
  def has_permission(self, request, view):
    # 未ログイン時の request.user は None なので False になる
    return isinstance(request.user, member)
```

`"""ログインしていること。"""` の行が、この設計図の一言の説明です。`#` の説明書きと同じく、動きには関係しません。

### 3.3 説明書きより、コードを信じる

説明書きは人が書いた物なので、**コードを直した時に、説明書きを直し忘れることがあります**。たとえば `kosu/models.py` の 71 行目の説明書きには「DB上の一意制約は無い」とありますが、同じファイルの 121〜124 行目で、同じ従業員番号を 2 つ入れられない決まりが足されています（08 巻）。

<div class="box warn" markdown="1">

説明書きとコードが食い違っている時は、**コードのほうが本当の動き** です。直す時に気付いたら、説明書きも一緒に直しておくと、次の人が助かります。

</div>

## 4. 入れ物と値の種類

### 4.1 入れ物に名前を付けて値を入れる

値に名前を付けて入れておく物を、この資料では **入れ物**（周りの人は「変数」と呼びます）と呼びます。`名前 = 値` と書くと、右の値が、左の名前の入れ物に入ります。

<div class="code-title">kosu/utils/kosu_utils.py（248〜253 行目）</div>

```python
  # 工数合計取得
  #   1日 1440分（288コマ × 5分）から、未入力コマ・休憩コマの分を引いた残りが作業時間（分）
  kosu_total = 1440 - (kosu_def.count('#')*5) - (kosu_def.count('$')*5)

  # 工数入力OK_NGリセット（どの条件にも当てはまらなければ NG のまま）
  judgement = False
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `kosu_total = 1440 - …` | 右の計算の答えを、`kosu_total` という入れ物に入れます |
| `kosu_def.count('#')*5` | 作業内容の中の `#`（未入力）の数に 5 を掛けます。1 文字が 5 分なので、未入力の分の時間になります |
| `judgement = False` | `judgement` に「いいえ」を入れておきます。後の場合分けで、条件に合えば `True` に入れ替えます |

</div>

`=` は「同じ」ではなく「入れる」という意味です。「同じかどうか」を比べる時は `==` を使います（7 章）。

### 4.2 よく出る値の種類

値には種類があります（周りの人は「型」と呼びます）。見本で、Python に種類を聞いてみます（`type()` は値の種類を教えてくれる手順のまとまりです）。

```python
print(type(12345))
print(type(102.0))
print(type('山田 太郎'))
print(type(True))
print(type(None))
```

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'NoneType'>
```

| 種類の名前 | ふつうの言葉で | このアプリの例 |
|---|---|---|
| `int` | 整数 | 従業員番号 `3001`、残業時間（分）`30` |
| `float` | 小数のある数 | 休憩の始まりの番号 `128.0`（`/` で割ると小数になる） |
| `str` | 文字 | 氏名 `'山田 太郎'`、休憩時間 `'#11401240'` |
| `bool` | はい・いいえ | 「権限」が `True`、工数入力 OK/NG `False` |
| `NoneType` | 何も無い（値が入っていない） | 回答の無い問い合わせの回答 `None` |

文字は `'…'` か `"…"` で囲みます。このアプリでは、どちらも使われていて、意味は同じです。

<div class="box memo" markdown="1">

`/` で割ると、割り切れても小数の種類（`float`）になります。`kosu_utils.py` の説明書きに「float になる」とあるのはこのためです。小数を切り捨てて整数にしたい時は `//` で割るか、`int()` で囲みます（`kosu_utils.py` 626 行目は `int( … / 5)` と書いています）。

</div>

### 4.3 種類を変える（int・str）

画面から届く値や、Excel から読んだ値は、数のつもりでも **文字** のことがあります。種類が違うと、足し算の意味が変わります。

```python
print('12' + '3')
print(int('12') + 3)
print(str(12) + '3')
print('12' + 3)
```

```text
123
15
123
Traceback (most recent call last):
  File "C:\...\mihon.py", line 4, in <module>
    print('12' + 3)
TypeError: can only concatenate str (not "int") to str
```

| 書き方 | 意味 |
|---|---|
| `int(値)` | 整数にします。`int('12')` は `12` |
| `str(値)` | 文字にします。`str(12)` は `'12'` |
| 文字 `+` 文字 | つなぎます。`'12' + '3'` は `'123'` |
| 文字 `+` 数 | エラーになります（`TypeError`） |

このアプリでも、よく使われています（`int(` は 76 回、`str(` は 75 回）。たとえば人員の表を文字にする所です。

<div class="code-title">kosu/models.py（130〜131 行目）</div>

```python
  def __str__(self):
    return str(self.id) + '_' + str(self.employee_no) + ':' + str(self.name)
```

`self.id`（数）と `self.employee_no`（数）を `str()` で文字にしてから、`'_'` や `':'` とつないでいます。結果は `'1_3001:山田 太郎'` のような文字になります。

### 4.4 True・False・None と「空」

`True`（はい）・`False`（いいえ）・`None`（何も無い）は、頭が大文字です。`true` や `none` と書くとエラーになります。

場合分け（7 章）の条件には、`True`・`False` 以外の値も書けます。その時、Python は **「空っぽの物」をいいえ、それ以外をはい** と見なします。

```python
for v in ['', '2026-11-10', 0, 5, None, [], ['A']]:
  print(repr(v), bool(v))
```

```text
'' False
'2026-11-10' True
0 False
5 True
None False
[] False
['A'] True
```

空の文字 `''`・`0`・`None`・空の並び `[]` は、いいえと見なされます。このおかげで、次のような短い書き方ができます。

<div class="code-title">kosu/views/kosu_views.py（1681〜1684 行目）</div>

```python
    day = request.data.get('date')
    if not day:
      day = str(datetime.date.today())
      request.session['day'] = day
```

`if not day:` は「`day` が空なら（`None` か `''` なら）」という意味です。画面から日付が届かなかった時に、今日の日付を使っています。

<div class="box warn" markdown="1">

`None` かどうかだけを確かめたい時は、`is None` と書きます（このアプリに 21 回）。`if not 値:` だと、`0` や `''` の時もはいになってしまうからです。たとえば残業時間が `0` の時に「入っていない」と見なすと困る所では、`is None` を使います。

</div>

### 4.5 文字の一部を取り出す

文字の後ろに `[始まり:終わり]` を付けると、文字の一部を取り出せます。番号は **0 から数え**、**終わりの番号の文字は入りません**。休憩時間の `'#11401240'`（11 時 40 分〜12 時 40 分）で試します。

```python
s = '#11401240'
print(s[1:3], s[3:5], s[5:7], s[7:])
print(int(s[1:3]) * 12 + int(s[3:5]) / 5)
print(len(s))
```

```text
11 40 12 40
140.0
9
```

| 書き方 | 取り出される所 | 意味 |
|---|---|---|
| `s[1:3]` | 1 番目と 2 番目 | 始まりの「時」`'11'` |
| `s[3:5]` | 3 番目と 4 番目 | 始まりの「分」`'40'` |
| `s[5:7]` | 5 番目と 6 番目 | 終わりの「時」`'12'` |
| `s[7:]` | 7 番目から最後まで | 終わりの「分」`'40'` |
| `len(s)` | ― | 文字の数。休憩時間は必ず 9 文字 |

2 行目は、2.1 の `break_time_process` と同じ計算です。11 時 40 分は、1 日を 5 分ずつに分けた枠の **140 番目** だと分かります（この枠の決まりは 08 巻）。

ほかにも、文字によく使う書き方があります。

| 書き方 | 意味 | このアプリの例 |
|---|---|---|
| `'#'*288` | 同じ文字を 288 個並べる | 作業内容が空の日（`kosu_views.py` 1708 行目など） |
| `文字.count('#')` | その文字がいくつあるか | 未入力の枠を数える（`kosu_utils.py` 250 行目） |
| `文字.split('$')` | `$` の所で区切って並びにする | 作業詳細を 288 個に分ける（`kosu_utils.py` 438 行目） |
| `文字.index(':')` | その文字が何番目にあるか | `'08:30'` の `:` の場所（`kosu_utils.py` 55 行目） |
| `文字.zfill(2)` | 2 桁になるまで頭に 0 を足す | `'8'` を `'08'` にする（`kosu_utils.py` 781 行目） |

## 5. 文字の中に値を入れる（f"…{x}…"）

### 5.1 f を付けた文字

文字の前に `f` を付けると、文字の中の `{ }` の所に、入れ物の値を入れられます。このアプリでは、画面に出す文・ファイルの名前・列の名前を作るのに、よく使われています（`kosu/` の中に 92 個）。

<div class="code-title">kosu/tasks.py（140〜143 行目）</div>

```python
  # ファイル名に期間を含めて保存する（同じ名前のファイルがあれば上書きされる）
  filename = f'工数データバックアップ_{start_day}_{end_day}.xlsx'
  filepath = os.path.join(media_dir, filename)
  wb.save(filepath)
```

`start_day` が `'2026-11-01'`、`end_day` が `'2026-11-07'` なら、`filename` は `'工数データバックアップ_2026-11-01_2026-11-07.xlsx'` になります。

見本で、`f` を付けた時と付けない時を比べます。

```python
member_name = '山田 太郎'
print(f'{member_name}氏の工数未入力があります。')
print('{member_name}氏の工数未入力があります。')
```

```text
山田 太郎氏の工数未入力があります。
{member_name}氏の工数未入力があります。
```

<div class="box warn" markdown="1">

`f` を付け忘れると、`{member_name}` という文字が、そのまま画面に出てしまいます。エラーにはならないので、気付きにくい間違いです。文を直す時は、頭の `f` を消さないようにします。

</div>

### 5.2 列の名前を作る使い方

このアプリの表には、`kosu_title_1`〜`kosu_title_50` や `member1`〜`member15` のように、**番号だけが違う列** がたくさんあります（08 巻）。そこで、f を付けた文字で列の名前を作り、`getattr()` で、その名前の列の値を読む書き方がよく出てきます。

<div class="code-title">kosu/utils/kosu_utils.py（822〜830 行目）</div>

```python
    # 工数区分登録カウンターリセット
    n = 0
    # 工数区分登録数カウント
    #   区分名1〜50 を順に見て、空でない区分の番号で n を上書きする
    #   → 最終的に「区分名が入力されている最後の番号」が n に残る（個数を数えているわけではない）
    for kosu_num in range(1, 51):
      val = getattr(kosu_obj, f'kosu_title_{kosu_num}')
      if val not in [None, '']:
        n = kosu_num
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `f'kosu_title_{kosu_num}'` | `kosu_num` が 1 なら `'kosu_title_1'`、2 なら `'kosu_title_2'` という文字を作ります |
| `getattr(kosu_obj, 名前)` | `kosu_obj` の、その名前の列の値を読みます。`kosu_obj.kosu_title_1` と書くのと同じです |
| `val not in [None, '']` | 値が `None` でも空の文字でもなければ |

</div>

`getattr()` の反対で、名前を指定して値を入れる `setattr()` もあります（`kosu/` の中に、`getattr(` は 21 回、`setattr(` は 10 回）。

## 6. 並びとひとまとめの値

### 6.1 並び（list）

値を順番に並べた物を、この資料では **並び**（周りの人は「リスト」「配列」と呼びます）と呼びます。`[` と `]` で囲み、`,` で区切ります。

<div class="code-title">kosu/utils/main_utils.py（154〜155 行目）</div>

```python
# 組立系ショップ（1直〜3直で、専用の休憩の並びを使う）
ASSEMBLY_SHOPS = ['W1', 'W2', 'A1', 'A2', 'J', '組長以上(W,A)']
```

並びの中の値は、`並び[番号]` で取り出せます。文字と同じく、**番号は 0 から** です。

```python
work = list('AAB$#')
print(work)
print(work[0], work[-1], len(work))
print(work.count('A'))
print('B' in work)
work.append('C')
print(work)
print(work[1:3])
```

```text
['A', 'A', 'B', '$', '#']
A # 5
2
True
['A', 'A', 'B', '$', '#', 'C']
['A', 'B']
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `list('AAB$#')` | 文字を 1 文字ずつに分けて、並びにします |
| `work[0]`・`work[-1]` | 最初の値・最後の値です（`-1` は後ろから 1 番目） |
| `len(work)` | 並びの中の値の数です |
| `'B' in work` | `'B'` が並びの中にあれば `True` です |
| `work.append('C')` | 並びの最後に `'C'` を足します |
| `work[1:3]` | 1 番目と 2 番目を取り出した、新しい並びです |

</div>

このアプリの「作業内容」は、1 日分を 288 文字の文字で持っています（08 巻）。書き換える時は、いったん `list()` で並びにしてから、番号を指定して 1 つずつ入れ替え、最後にまた文字に戻します。

<div class="code-title">kosu/utils/kosu_utils.py（434〜452 行目）</div>

```python
def kosu_sort(obj_get, member_obj):
  # 作業内容と作業詳細を取得しリストに解凍
  #   作業内容は1文字ずつのリストに、作業詳細は区切り文字 '$' で分割してリストにする
  kosu_def = list(obj_get.time_work)
  detail_list = obj_get.detail_work.split('$')

  # 作業内容と作業詳細のリストを2個連結
  #   [0:00〜23:55, 0:00〜23:55] の2日分にして、日付をまたぐ切り出しをできるようにする
  kosu_def = kosu_def*2
  detail_list = detail_list*2

  # 1直の時の処理（1直 '1' と 連1直 '5'）
  if obj_get.tyoku2 == '1' or obj_get.tyoku2 == '5':
    # 作業内容と作業詳細のリストを4時半からの表示に変える
    #   先頭54コマ（0:00〜4:25）を削除し、288コマ目以降（翌日分の余り）を削除する
    del kosu_def[:54]
    del detail_list[:54]
    del kosu_def[288:]
    del detail_list[288:]
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `list(obj_get.time_work)` | 288 文字の作業内容を、288 個の並びにします |
| `obj_get.detail_work.split('$')` | 作業詳細の文字を `$` で区切って、並びにします |
| `kosu_def*2` | 並びを 2 回つなげて、576 個（2 日分）にします |
| `del kosu_def[:54]` | 先頭から 54 個（0 時〜4 時 25 分の分）を消します |
| `del kosu_def[288:]` | 288 番目から後ろを消して、ちょうど 288 個（24 時間分）にします |

</div>

### 6.2 ひとまとめの値（dict）

「名前: 値」をいくつも束ねた物を、この資料では **ひとまとめの値**（周りの人は「辞書」「dict」と呼びます）と呼びます。`{` と `}` で囲みます。

<div class="code-title">kosu/utils/team_utils.py（110〜112 行目）</div>

```python
      # 直のコード（'1'〜'6'）を表示名に変換する。該当しない・未入力なら空文字
      #   5: 連1直 → "1直(連2)"、6: 連2直 → "2直(連2)" と表示する
      tyoku = { '1': '1直', '2': '2直', '3': '3直', '4': '常昼', '5': '1直(連2)', '6': '2直(連2)' }.get(kosu_obj.tyoku2, '')
```

`{ '1': '1直', … }` が、直の番号と、Excel に書く名前の対応表です。`.get(kosu_obj.tyoku2, '')` は「直の番号の名前を探し、無ければ `''` を使う」という意味です。

```python
tyoku = {'1': '1直', '4': '常昼'}
print(tyoku['4'])
print(tyoku.get('9', ''))
print(tyoku['9'])
```

```text
常昼

Traceback (most recent call last):
  File "C:\...\mihon.py", line 4, in <module>
    print(tyoku['9'])
KeyError: '9'
```

| 書き方 | 名前が無い時 |
|---|---|
| `ひとまとめの値['名前']` | エラーで止まる（`KeyError`） |
| `ひとまとめの値.get('名前')` | `None` を返す |
| `ひとまとめの値.get('名前', 代わりの値)` | 代わりの値を返す |

このアプリでは `.get(` が 228 回出てきます（7 章で見る表からの読み出し `objects.get(` も含みます）。画面から届いた頼みの中身（`request.data`）や、ログインの覚え書き（周りの人は「セッション」と呼びます。`request.session`）も、ひとまとめの値と同じように読めるので、`request.data.get('date')`・`request.session.get('login_No')` のような書き方がたくさんあります。

窓口の処理が画面に返す中身も、ひとまとめの値で作ります。

<div class="code-title">kosu/views/main_views.py（545〜550 行目）</div>

```python
    response_data = {
      'follow_message_list': follow_message_list,
      'member_data': serializer.data,
    }
    return Response(response_data)

```

`'follow_message_list'` などが名前、`follow_message_list` などが値です。この形のまま、画面側に、文字で書いたデータの形（JSON）として届きます。

### 6.3 いくつかの値を一度に返す・受け取る（組）

`return` の後ろに `,` で区切って値を並べると、いくつかの値を一度に返せます。受け取る側も、`,` で区切って入れ物を並べます。

<div class="code-title">kosu/utils/kosu_utils.py（622〜627 行目）</div>

```python
    time_str = '#' + start_time[0:2] + start_time[3:5] + end_time[0:2] + end_time[3:5]
    # 時と分に分けて、インデックス（時×12 + 分÷5）に変換する
    start_time_hour, start_time_min = time_index(start_time)
    end_time_hour, end_time_min = time_index(end_time)
    start_time_ind = int(int(start_time_hour) * 12 + int(start_time_min) / 5)
    end_time_ind = int(int(end_time_hour) * 12 + int(end_time_min) / 5)
```

`start_time_hour, start_time_min = time_index(start_time)` で、`time_index` が返した 2 つの値（時と分）を、2 つの入れ物に分けて受け取っています。

こうして束ねた値を **組**（周りの人は「タプル」と呼びます）と言います。`( )` で囲んで書くこともあり、並びと違って、後から中身を入れ替えられません。

<div class="box memo" markdown="1">

組の値が 1 つだけの時は、`('timestamp',)` のように、最後に `,` が要ります（`kosu/admin.py` の `readonly_fields`）。`,` が無いと、ただのかっこで囲んだ文字になってしまいます。

</div>

### 6.4 並びから並びを作る 1 行の書き方

`[ 作る物 for 1 つ in 並び if 条件 ]` と書くと、並びから、条件に合う物だけを使った新しい並びを、1 行で作れます（周りの人は「内包表記」と呼びます。`kosu/` の中に 25 個）。

<div class="code-title">kosu/utils/team_utils.py（195〜197 行目）</div>

```python
def member_number_list(team):
  numbers = [getattr(team, f'member{i}') for i in range(1, 16)]
  return [num for num in numbers if num is not None and num != '']
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `[getattr(team, f'member{i}') for i in range(1, 16)]` | `i` を 1〜15 と変えながら、`member1`〜`member15` の列の値を読み、15 個の並びにします |
| `[num for num in numbers if …]` | `numbers` から 1 つずつ取り出し、`None` でも空の文字でもない物だけを集めます |

</div>

見本で、同じことを試します。

```python
numbers = ['3001', None, '3005', '', '3010']
print([num for num in numbers if num is not None and num != ''])
print([n * 5 for n in [12, 6, 0]])
```

```text
['3001', '3005', '3010']
[60, 30, 0]
```

<div class="box tip" markdown="1">

1 行の書き方が読みにくい時は、「`for` の後ろ → `if` の後ろ → 先頭」の順に読みます。「`numbers` から `num` を 1 つずつ取り出し、`None` でも `''` でもなければ、`num` を集める」となります。

</div>

### 6.5 並びとひとまとめの値でよく使う物

| 書き方 | 意味 | このアプリでの回数・例 |
|---|---|---|
| `並び.append(値)` | 最後に足す | 39 回。`follow_message_list.append(…)` |
| `len(並び)` | 数を数える | 21 回 |
| `値 in 並び` | 中にあるか | `shop in ASSEMBLY_SHOPS` |
| `値 not in 並び` | 中に無いか | `val not in [None, '']` |
| `並び.count(値)` | その値がいくつあるか | `time_work.count(i) * 5` |
| `'区切り'.join(並び)` | 区切りを挟んで 1 つの文字にする | 14 回 |
| `ひとまとめの値.get(名前, 代わり)` | 名前で読む（無ければ代わり） | 228 回（表の読み出しも含む） |
| `ひとまとめの値[名前] = 値` | 名前で入れる | `request.session['day'] = day` |
| `{**ひとまとめA, …}` | A の中身を全部写して、別のひとまとめに入れる | `main_utils.py` の `BREAK_TIMES_ASSEMBLY` |

## 7. 場合分け（if・elif・else）

### 7.1 形

「もし〜なら」で、する事を変えることを、この資料では **場合分け**（周りの人は「if 文」「条件分岐」と呼びます）と呼びます。

```python
if 条件1:
  条件1 がはいの時にすること
elif 条件2:
  条件1 がいいえで、条件2 がはいの時にすること
else:
  どれでもない時にすること
```

（これは形を示すための見本で、このままでは動きません。）`elif` は「そうでなく、もし」、`else` は「どれでもなければ」です。`elif` と `else` は、無くてもかまいません。

本物のコードでは、工数集計の窓口が、集計の期間で場合分けしています。

<div class="code-title">kosu/views/kosu_views.py（1698〜1703 行目）</div>

```python
    # 工数データ確認（集計期間ごとに取得方法を変える）
    # 日間: 基準日の工数データ1件。無ければ作業内容が空の工数データを用意する（保存しない）
    if request.data.get('period') == '日間':
      kosu_query_set = Business_Time_graph.objects.filter(employee_no3=member_data.employee_no, work_day2=day_object)
      kosu_data = kosu_query_set.first()
      if kosu_query_set.first() is None:
```

`request.data.get('period')` が `'日間'` の時だけ、その下の空白 6 つの行が動きます。この後に `elif request.data.get('period') == '月間':` と `elif request.data.get('period') == '年間':` が続いています。

### 7.2 if を並べる時と elif を使う時の違い

`elif` は、**上の条件に当てはまったら、下の条件は見ません**。いっぽう、`if` を続けて並べると、**全部の条件を、上から順に見ます**。このアプリには、どちらの書き方もあります。

<div class="code-title">kosu/utils/kosu_utils.py（445〜452 行目）</div>

```python
  # 1直の時の処理（1直 '1' と 連1直 '5'）
  if obj_get.tyoku2 == '1' or obj_get.tyoku2 == '5':
    # 作業内容と作業詳細のリストを4時半からの表示に変える
    #   先頭54コマ（0:00〜4:25）を削除し、288コマ目以降（翌日分の余り）を削除する
    del kosu_def[:54]
    del detail_list[:54]
    del kosu_def[288:]
    del detail_list[288:]
```

`kosu_sort` は `if … elif … elif … else` の形です。直の番号は 1 つなので、最初に当てはまった所だけが動きます。

<div class="code-title">kosu/utils/kosu_utils.py（255〜264 行目）</div>

```python
  # 出勤・シフト出の場合: 作業時間から残業を引いた値が定時の 470分（7時間50分）ならOK
  if (work == '出勤' or work == 'シフト出') and \
    kosu_total - int(over_work) == 470:
    # 工数入力OK_NGをOKに切り替え
    judgement = True

  # 出勤(時短なし)の場合: 定時が 480分（8時間）ならOK
  if work == '出勤(時短なし)' and kosu_total - int(over_work) == 480:
    # 工数入力OK_NGをOKに切り替え
    judgement = True
```

工数入力 OK/NG の判定（`judgement_check`）は、`if` を並べる形です。説明書きにも「条件は上から順にすべて評価され、どれか1つでも当てはまれば True になる」と書いてあります。

<div class="box warn" markdown="1">

条件を 1 つ足す時は、まわりが `if` の並びか、`elif` の続きかを確かめます。`elif` の続きに足すと、上の条件に当てはまった時に、足した条件は見られません。

</div>

### 7.3 比べる記号と、and・or・not

| 書き方 | 意味 | 例 |
|---|---|---|
| `a == b` | 同じ | `work == '休出'` |
| `a != b` | 違う | `work_list[bt] != '#'` |
| `a > b`・`a < b` | より大きい・より小さい | `break_start > break_end` |
| `a >= b`・`a <= b` | 以上・以下 | `2000 <= year <= 2100` |
| `a in b` | b の中に a がある | `member_obj.shop in [...]` |
| `a not in b` | b の中に a が無い | `period not in ['日間', '月間', '年間']` |
| `a is None` | a が何も無い | `login_member is None` |
| `a is not None` | a に何か入っている | `member_obj is not None` |
| `条件 and 条件` | 両方とも、はい | 下の例 |
| `条件 or 条件` | どちらか、はい | `work == '出勤' or work == 'シフト出'` |
| `not 条件` | はい・いいえを逆にする | `if not day:` |

<div class="code-title">kosu/utils/kosu_utils.py（271〜275 行目）</div>

```python
  # 休出時、工数合計と残業に整合性がある場合の処理
  #   休日出勤は作業時間すべてが残業扱いなので、作業時間合計 = 残業時間（0分は不可）ならOK
  if work == '休出' and kosu_total == int(over_work) and int(over_work) != 0:
    # 工数入力OK_NGをOKに切り替え
    judgement = True
```

「就業形態が休出」「作業時間の合計と残業時間が同じ」「残業時間が 0 ではない」の 3 つが、**全部はいの時だけ**、OK にしています。

<div class="box warn" markdown="1">

**`=` と `==` を間違えない。** `=` は入れ物に入れる、`==` は比べる、です。`if work = '休出':` と書くと、`SyntaxError` で止まります。

</div>

### 7.4 1 行で書く場合分け

`はいの時の値 if 条件 else いいえの時の値` と書くと、場合分けを 1 行で書けます（`kosu/` の中に 60 個）。

<div class="code-title">kosu/signals.py（248〜249 行目）</div>

```python
  # 操作種類を決める: 新規作成なら 'CREATE'、更新なら 'UPDATE'
  operation = 'CREATE' if created else 'UPDATE'
```

`created` がはい（新しく作った時）なら `'CREATE'`、いいえ（直した時）なら `'UPDATE'` が、`operation` に入ります。

もう 1 つ、`値 or 代わりの値` という書き方もあります。

<div class="code-title">kosu/utils/team_utils.py（106〜109 行目）</div>

```python
      #   工数入力OK/NG判定を "OK" / "NG" の文字にする（未判定 None も NG 扱い）
      integrity = 'OK' if kosu_obj.judgement else 'NG'
      # 就業形態（未入力なら空文字）
      work = kosu_obj.work_time or ''
```

`kosu_obj.work_time or ''` は「就業形態が空（`None` など）なら `''` を使う」という意味です。4.4 で見た「空はいいえ」の決まりを使っています。

## 8. 繰り返し（for）

### 8.1 このアプリで使われている繰り返しの数

同じ手順を何度も行うことを、この資料では **繰り返し**（周りの人は「ループ」「for 文」と呼びます）と呼びます。`kosu/` の 22 個のファイルで数えると、次のとおりです。

| 書き方 | 数 | 使い方 |
|---|---|---|
| `for … in …:` | 81 個 | 繰り返しの全部 |
| そのうち `for … in range(…):` | 34 個 | 番号を 1 つずつ変えながら |
| そのうち `for … in enumerate(…):` | 9 個 | 番号と値を一緒に受け取りながら |
| そのうち `for … in ….items():` | 2 個 | ひとまとめの値の名前と値を一緒に |
| そのうち 並びや表の読み出し結果から | 28 個 | 1 つずつ取り出しながら |
| 1 行で並びを作る書き方の中の `for` | 25 個 | 6.4 で見た書き方 |
| `zip(…)` | 1 個 | 2 つの並びを組にしながら |
| `while`（条件が続く間くり返す） | 0 個 | このアプリでは使われていない |
| `break`（途中でやめる） | 7 個 | 8.6 |
| `continue`（この回を飛ばす） | 9 個 | 8.6 |

`while` は使われていないので、この巻では扱いません。`for` の読み方が分かれば、裏側の繰り返しは全部読めます。

### 8.2 並びから 1 つずつ取り出す

`for 入れ物 in 並び:` と書くと、並びの中の値を 1 つずつ入れ物に入れて、その下の字下げした行を、値の数だけくり返します。

<div class="code-title">kosu/tasks.py（120〜133 行目）</div>

```python

  # 工数データを1件ずつ、1行として書き込む
  for item in kosu_data:
    # 見出しと同じ順に値を並べる
    #   氏名（name）は人員データへの外部キー。人員の __str__ は「ID_従業員番号:氏名」なので、氏名の項目（.name）を書く
    #   （人員が削除済みで外部キーが空なら、空のセル）
    row = [
      item.employee_no3, item.name.name if item.name else None, item.def_ver2, item.work_day2,
      item.tyoku2, item.time_work, item.detail_work, item.over_time,
      item.breaktime, item.breaktime_over1, item.breaktime_over2,
      item.breaktime_over3, item.work_time, item.judgement,
      item.break_change,
      ]
    ws.append(row)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `for item in kosu_data:` | 工数データを 1 件ずつ `item` に入れて、下の行をくり返します |
| `row = [ … ]` | 1 件分の値を、Excel の列の順に並べた並びを作ります |
| `item.name.name if item.name else None` | 人員のデータがあれば、その氏名。人員が消されて空なら、空のセル（`None`）にします |
| `ws.append(row)` | その並びを、Excel の新しい 1 行として書きます（14 章） |

</div>

### 8.3 range で番号を作る

`range(始まり, 終わり)` は、始まりから終わりの **1 つ前** までの番号を作ります。終わりの番号は入りません。

```python
print(list(range(1, 6)))
print(list(range(3)))
print(len(range(288)))
```

```text
[1, 2, 3, 4, 5]
[0, 1, 2]
288
```

| 書き方 | 作られる番号 | このアプリの使い方 |
|---|---|---|
| `range(288)` | 0〜287 | 1 日の 288 個の枠を全部見る（`kosu_utils.py` 746 行目） |
| `range(1, 6)` | 1〜5 | お知らせの枠 1〜5（`inquiry_views.py` 222 行目など） |
| `range(1, 16)` | 1〜15 | 班員の枠 1〜15（`team_utils.py` 196 行目） |
| `range(1, 51)` | 1〜50 | 工数区分 1〜50（`kosu_utils.py` 827 行目） |
| `range(2, ws.max_row + 1)` | 2〜最後の行 | Excel の 2 行目から最後まで（`tasks.py` 229 行目など） |

「1〜5 がほしい時は `range(1, 6)`」と、**終わりに 1 を足して書く** のがこつです。8.2 の前に見た `kosu_write` は、`range(start_ind, end_ind)` で、始まりの枠から終わりの枠の 1 つ前までに書き込んでいます。終わりの時刻の枠には書き込まないので、「8 時 00 分〜10 時 00 分」の作業は、10 時 00 分〜10 時 05 分の枠には入りません。

お知らせの枠を探す所も、`range` の典型です。

<div class="code-title">kosu/views/inquiry_views.py（222〜232 行目）</div>

```python
    for i in range(1, 6):
      pop_up_field = f'pop_up{i}'
      pop_up_id_field = f'pop_up_id{i}'
      if getattr(admin_data, pop_up_field) in ["", None]:
        # 管理者設定（同じID）のレコードを更新する
        administrator_data.objects.update_or_create(
          id=admin_data.id,
          defaults={
            pop_up_id_field: new_inquiry.id,
            pop_up_field: f'{member_data.name}さんからの新しい問い合わせがあります。'
          }
```

`i` を 1〜5 と変えながら、`'pop_up1'`〜`'pop_up5'` という列の名前を作り（5.2）、空いている最初の枠を見つけたら、そこに書き込みます。

### 8.4 enumerate で番号も一緒に受け取る

`enumerate(並び)` を使うと、値と一緒に「何番目か」も受け取れます。

<div class="code-title">kosu/utils/kosu_utils.py（201〜217 行目）</div>

```python
def detail_list_summarize(detail_list):
  # 作業詳細str型定義
  detail_list_str = ''

  # 作業詳細リストをstr型に変更するループ
  for i, e in enumerate(detail_list):
    # 最終ループの処理
    if i == len(detail_list) - 1:
      # 作業詳細変数に作業詳細リストの要素をstr型で追加する（最後なので区切り文字は付けない）
      detail_list_str = detail_list_str + detail_list[i]

    # 最終ループ以外の処理
    else:
      # 作業詳細変数に作業詳細リストの要素をstr型で追加し、区切り文字の'$'も追加
      detail_list_str = detail_list_str + detail_list[i] + '$'

  return detail_list_str
```

`for i, e in enumerate(detail_list):` で、`i` に番号（0、1、2…）、`e` に値が入ります。`i == len(detail_list) - 1`（最後の 1 つ）の時だけ、区切りの `$` を付けずにつないでいます。

```python
for i, e in enumerate(['点検', '', '清掃']):
  print(i, e)
```

```text
0 点検
1 
2 清掃
```

`enumerate(keep, start=1)` のように `start=1` を付けると、番号が 1 から始まります（`inquiry_views.py` 82 行目）。

### 8.5 zip と items

`zip(並びA, 並びB)` は、2 つの並びの、同じ番号の値を組にして取り出します。このアプリでは 1 か所だけです。

<div class="code-title">kosu/utils/kosu_utils.py（695〜698 行目）</div>

```python
  time_display_list = [
    [f"{start}～{end}", def_time[k], detail_time[k]]
    for k, (start, end) in enumerate(zip(time_list_start, time_list_end))
    ]
```

始まりの時刻の並びと、終わりの時刻の並びを、`zip` で組にして、`"08:00～10:00"` のような文字を作っています（6.4 の 1 行の書き方と、8.4 の `enumerate` も一緒に使っています）。

```python
for start, end in zip(['08:00', '10:00'], ['10:00', '10:10']):
  print(f'{start}〜{end}')
```

```text
08:00〜10:00
10:00〜10:10
```

ひとまとめの値に `.items()` を付けると、名前と値を組にして、1 つずつ取り出せます。

<div class="code-title">kosu/utils/kosu_utils.py（767〜773 行目）</div>

```python
      for keys, adjustment in adjustment_dict.items():
        if obj_get.tyoku2 in keys:
          if i == 287:
            kosu_list.append(i - adjustment + 1 if i >= adjustment else i + (289 - adjustment))
          else:
            kosu_list.append(i - adjustment if i >= adjustment else i + (288 - adjustment))
          break
```

`adjustment_dict` の名前（直の番号の組）を `keys` に、値（ずらす幅）を `adjustment` に入れながら、くり返しています。

### 8.6 break と continue

| 書き方 | 意味 |
|---|---|
| `break` | 繰り返しを、そこでやめる（残りの回はしない） |
| `continue` | この回の残りを飛ばして、次の回に進む |

班員 MENU で、班員の工数の入れ忘れを探す所に `break` があります。

<div class="code-title">kosu/views/main_views.py（521〜539 行目）</div>

```python
      # 班員ごとに工数未入力確認
      for m in valid_member_numbers:
        follow_message = ''
        # 人員データが存在する班員だけを対象にする（削除済みの従業員番号は飛ばす）
        if member.objects.filter(employee_no=m).exists():
          member_name = member.objects.get(employee_no=m).name
          for d in day_list:
            # その日の工数データがある場合: 工数入力OK/NG判定が NG ならお知らせを追加して次の班員へ
            if Business_Time_graph.objects.filter(employee_no3=m, work_day2=d).exists():
              kosu_get = Business_Time_graph.objects.get(employee_no3=m, work_day2=d)
              if not kosu_get.judgement:
                follow_message = f'{member_name}氏の工数未入力があります。'
                follow_message_list.append(follow_message)
                break
            # その日の工数データが無い場合: 未入力としてお知らせを追加して次の班員へ
            else:
              follow_message = f'{member_name}氏の工数未入力があります。'
              follow_message_list.append(follow_message)
              break
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `for m in valid_member_numbers:` | 班員の従業員番号を 1 人ずつ `m` に入れてくり返します（外の繰り返し） |
| `for d in day_list:` | 昨日から 7 日前までの日付を 1 日ずつ `d` に入れてくり返します（中の繰り返し） |
| `break` | 入れ忘れの日が 1 日見つかったら、その人の残りの日は見ずに、**中の繰り返しだけ** をやめて、次の班員に進みます |

</div>

`break` がやめるのは、**いちばん内側の繰り返しだけ** です。外の繰り返し（班員ごと）は続きます。そのため、お知らせは 1 人につき 1 つまでになります。

`continue` は、Excel を読み込む所に出てきます。

<div class="code-title">kosu/tasks.py（229〜239 行目）</div>

```python
    for i in range(2, ws.max_row + 1):
      # 従業員番号（1列目）と就業日（4列目）を取得
      employee_no = ws.cell(row=i, column=1).value
      work_day2 = ws.cell(row=i, column=4).value

      # 従業員番号に対応する人員データを取得する（工数データの氏名＝外部キーに設定するため）
      try:
        member_instance = member.objects.get(employee_no=employee_no)
      # 人員データに存在しない従業員番号の場合は、警告を標準出力に出してこの行をスキップする
      except ObjectDoesNotExist:
        views_logger.info(f"警告: 従業員番号 {employee_no} (行 {i}) のメンバーが見つかりませんでした。スキップします。")
```

人員の表に無い従業員番号の行があったら、動いた記録（ログ）に知らせを書き、`continue` でその行を飛ばして、次の行に進みます。

## 9. 手順のまとまり（def）

### 9.1 def の形

いくつかの手順に名前を付けて、何度でも呼び出せるようにした物を、この資料では **手順のまとまり**（周りの人は「関数」「メソッド」と呼びます）と呼びます。`def 名前(材料):` で書き始めます。

<div class="code-title">kosu/utils/kosu_utils.py（53〜62 行目）</div>

```python
def time_index(post_time):
  # 時間の区切りのインデックス取得（':' が何文字目にあるか）
  post_index = post_time.index(':')
  # 時取得（':' より前の部分）
  time_hour = post_time[ : post_index]
  # 分取得（':' より後ろの部分）
  time_min = post_time[post_index + 1 : ]

  # 時と分返す
  return time_hour, time_min
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `def time_index(post_time):` | 名前は `time_index`。渡された値を、`post_time` という名前の **材料**（周りの人は「引数」と呼びます）として受け取ります |
| 空白 2 つの行 | この手順のまとまりの中身です |
| `return time_hour, time_min` | 時と分の 2 つを **結果**（周りの人は「戻り値」と呼びます）として返し、ここで終わります |

</div>

`kosu/` の 22 個のファイルには、`def` が 203 個あります。そのうち、設計図（10 章）の外に、ファイルの左端から書かれている物は、`tasks.py` に 20 個、`signals.py` に 19 個、`kosu_utils.py` に 15 個などです。

`return` の無い手順のまとまりもあります。その時は、最後まで動いた後に `None` が結果になります。

### 9.2 呼ぶ側

手順のまとまりは、`名前(材料)` と書くと動きます。結果は、`=` で入れ物に入れて受け取ります。見本で、`time_index` と同じ中身を写して動かしてみます。

```python
def time_index(post_time):
  post_index = post_time.index(':')
  time_hour = post_time[ : post_index]
  time_min = post_time[post_index + 1 : ]
  return time_hour, time_min

h, m = time_index('08:30')
print(h, m)
print(int(h) * 12 + int(m) // 5)
```

```text
08 30
102
```

`'08:30'` を渡すと、`'08'` と `'30'` が返ってきます。8 時 30 分は、5 分ずつの枠の 102 番目です。

<div class="box memo" markdown="1">

手順のまとまりに並びを渡すと、手順の中で並びを書き換えた時、**呼んだ側の並びも書き換わります**（同じ並びを指しているため）。`kosu_write` の説明書きにある「渡されたリストを直接書き換え、同じリストを返す」は、このことです。文字や数は、書き換えても呼んだ側には影響しません。

</div>

### 9.3 名前を付けて材料を渡す

材料は、順番で渡すほかに、`名前=値` の形で、名前を付けて渡すこともできます。08 巻で読む表の形の決まりは、ほとんどがこの形です。

<div class="code-title">kosu/models.py（108〜109 行目）</div>

```python
  pop_up1 = models.CharField('ポップアップ1', max_length=255, null=True, blank=True)  # お知らせ1の文言
  pop_up_id1 =  models.CharField('ポップアップID1', max_length=255, null=True, blank=True)  # お知らせ1に対応する問い合わせのID
```

`models.CharField('ポップアップ1', max_length=255, null=True, blank=True)` は、1 つ目の材料 `'ポップアップ1'` を順番で渡し、残りの 3 つを `max_length=255` のように名前を付けて渡しています。名前を付けた材料は、順番を入れ替えても同じ意味です。

| 書き方 | 意味 |
|---|---|
| `def 名前(a, b=0):` | `b` を渡さなかった時は `0` を使う（材料の初めの値） |
| `呼ぶ(b=1, a=2)` | 名前を付けて渡す |
| `def 名前(*args, **kwargs):` | 何個でも材料を受け取る。`models.py` の `save()` は、受け取った材料を、そのまま `super().save(*args, **kwargs)` に渡しています |

### 9.4 @ で始まる行

`def` や `class` のすぐ上に、`@` で始まる行が付いていることがあります。これは、**下の手順のまとまりに、決まった働きを足す札** です（周りの人は「デコレーター」と呼びます）。

<div class="code-title">kosu/signals.py（237〜246 行目）</div>

```python
@receiver(post_save, sender=member)
def log_create_update_member_history(sender, instance, created, **kwargs):
  # 現在処理中のHTTPリクエストを取得（middleware がスレッドローカルに保存したもの）
  request = get_current_request()
  # セッションからログイン者の従業員番号（login_No）を取得
  #   リクエストが無い場合（別スレッドで動くバックアップ復元処理などから保存された場合）は None
  session_data = request.session.get('login_No') if request else None

  # 更新前後の差分（変更内容）を作成
  changes = get_changes(instance, created)
```

`@receiver(post_save, sender=member)` が付いているので、人員の表に 1 件保存されるたびに、Django が自動で `log_create_update_member_history` を呼びます（自動で動く仕掛け。07 巻）。

| 札 | 数 | 足される働き |
|---|---|---|
| `@receiver(…)` | 16 | 表への保存・削除の時に、自動で呼ばれる（`signals.py`） |
| `@atomic_load` | 7 | Excel の読み込みを「全部入れるか、何も変えないか」にする（`tasks.py`） |
| `@api_view`・`@permission_classes`・`@parser_classes` | 3・3・1 | 手順のまとまりを、窓口として使えるようにする（`asynchronous_views.py`） |
| `@property` | 1 | 手順のまとまりを、`()` 無しで値のように読めるようにする（`models.py` 141 行目） |
| `@ensure_csrf_cookie`・`@method_decorator` | 1・1 | 返事に合言葉の覚え書きを付ける（`main_views.py`） |

札の中身を読めなくても、「この札が付いているから、こういう時に呼ばれる」と分かれば十分です。

## 10. 設計図（class）

### 10.1 設計図とは

同じ形の物をいくつも作るための型紙を、この資料では **設計図**（周りの人は「クラス」と呼びます）と呼びます。`class 名前(元にする設計図):` で書き始め、中に、値と手順のまとまりを書きます。

このアプリの裏側では、**表の形の決まりも、窓口の処理も、どちらも設計図で書かれています**。`kosu/` の 22 個のファイルにある 106 個の設計図を、元にしている物で分けると、次のとおりです。

| 元にしている設計図 | 数 | 何の設計図か | 主なファイル |
|---|---|---|---|
| `APIView` | 64 | 窓口の処理（07 巻） | `views/` の 7 つのファイル |
| `models.Model` | 9 | 表の形の決まり（08 巻） | `models.py` |
| `serializers.ModelSerializer` | 9 | 形の変換係（07 巻） | `views/serializers.py` |
| （設計図の中の）`Meta` | 13 | 設計図への追加の決まり | `models.py`・`serializers.py` |
| `admin.ModelAdmin` | 3 | 管理サイトでの見せ方（08 巻） | `admin.py` |
| そのほか | 8 | 本人の確かめ・使ってよい範囲・一覧のページ分け など | `permissions.py`・`main_utils.py` など |

### 10.2 表の形の決まりも設計図

人員の表の形の決まりの始まりです。

<div class="code-title">kosu/models.py（71〜75 行目）</div>

```python
  employee_no = models.IntegerField('従業員番号')  # 従業員番号（ログインに使う番号。重複はビュー側で確認しており、DB上の一意制約は無い）
  name = models.CharField('氏名', max_length=100)  # 氏名
  shop = models.CharField('ショップ', choices = shop_list, max_length=15)  # ショップ（上の shop_list のいずれか。最大15文字）
  authority = models.BooleanField('権限')  # 権限（True: 人員・班員の画面を使える。permissions.py の HasAuthority で判定）
  administrator = models.BooleanField('管理者')  # 管理者（True: 管理者MENU・工数区分定義の編集などを使える。IsAdministrator で判定）
```

これは `class member(models.Model):`（50 行目）の中身の一部です。`models.Model` という、Django が用意した表の設計図を元にして、「人員」という表の設計図を作っています。中の 1 行 1 行が、表の列 1 つ 1 つです。読み方は 08 巻で詳しく見ます。

### 10.3 窓口の処理も設計図

ログインの窓口も、設計図で書かれています。

<div class="code-title">kosu/views/main_views.py（145〜148 行目）</div>

```python
@method_decorator(ensure_csrf_cookie, name='dispatch')  # ログインの返事にも csrftoken の Cookie を付ける
class Login(APIView):
  # ログインしていなくても呼び出せるようにする
  permission_classes = [AllowAny]
```

<div class="code-title">kosu/views/main_views.py（164〜171 行目）</div>

```python
  def post(self, request):
    try:
      # 送られてきたデータ確認（リクエスト本文のJSONを辞書に変換し、従業員番号を数値で取り出す）
      data = json.loads(request.body)
      input_number = int(data.get('employee_no'))
    # 本文がJSONとして読めない・従業員番号が数字でない場合は 400 を返す（500 にしない）
    except (json.JSONDecodeError, TypeError, ValueError, AttributeError):
      return JsonResponse({'status': 'error', 'message': '従業員番号を数字で入力してください。'}, status=status.HTTP_400_BAD_REQUEST)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `class Login(APIView):` | Django の道具の `APIView`（窓口の設計図）を元に、「Login」という窓口の設計図を作ります |
| `permission_classes = [AllowAny]` | 設計図の中の値。この窓口は、ログインしていなくても使ってよい、という決まりです |
| `def post(self, request):` | 設計図の中の手順のまとまり。画面から「POST」という種類の頼みが来た時に、Django がこれを呼びます |
| `try:`〜`except …:` | うまくいかない時の備えです（12 章） |

</div>

窓口の設計図では、頼みの種類と同じ名前の手順のまとまり（`get`・`post`・`put`・`delete`）を書く、という決まりがあります。どの住所の頼みが、どの設計図に届くかは、07 巻で見ます。

### 10.4 受け継ぐ（かっこの中）と super()

`class 名前(元の設計図):` のかっこの中の設計図の働きは、全部、新しい設計図に **受け継がれます**。新しい設計図では、違う所だけを書けばよいのです。

<div class="code-title">kosu/permissions.py（138〜150 行目）</div>

```python
class HasAuthority(IsLoggedIn):
  """ログインしていて、「権限」が付いていること（人員・班員の画面）。"""
  # ログイン済み かつ 人員データの authority（権限）が ON かを判定する。
  #
  # 引数:
  #   request: DRF のリクエスト
  #   view   : 呼び出されたビュー（この判定では未使用）
  # 戻り値:
  #   bool: 両方満たせば True
  def has_permission(self, request, view):
    # まず親クラス（IsLoggedIn）でログイン済みかを確認し、次に権限フラグを確認する
    #   bool() で囲むのは、値が None の場合も False として扱うため
    return super().has_permission(request, view) and bool(request.user.authority)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `class HasAuthority(IsLoggedIn):` | 3.2 で見た `IsLoggedIn`（ログインしていること）を受け継いで、`HasAuthority` を作ります |
| `def has_permission(self, request, view):` | 元の設計図にも同じ名前の手順のまとまりがあります。同じ名前で書くと、こちらが使われます（上書き） |
| `super().has_permission(request, view)` | `super()` は「元の設計図」です。まず元の `IsLoggedIn` の確かめ（ログインしているか）をしてもらいます |
| `and bool(request.user.authority)` | 続けて、人員の「権限」がはいかを確かめます |

</div>

表の形の決まりでも、元の `models.Model` が持っている保存の手順（`save`）を上書きして、「保存した後に古い物を消す」働きを足している所があります（08 巻）。

### 10.5 self と、設計図から作った物

設計図の中の手順のまとまりは、1 つ目の材料に必ず `self` を受け取ります。`self` は「この設計図から作った、その 1 つ」です。

<div class="code-title">kosu/utils/main_utils.py（46〜66 行目）</div>

```python
class CustomPagination(PageNumberPagination):
  page_size = 20  # 1ページの件数の初期値（管理者設定が1件も無い場合にこの値を使う）

  # インスタンス生成時に、1ページの件数を管理者設定から読み込む。
  #
  # 管理者画面で件数を変更したらすぐ反映されるよう、クラス定義時ではなく
  # 一覧APIが呼ばれて CustomPagination() が作られるたびにデータベースから読む。
  #
  # 引数:
  #   なし
  # 戻り値:
  #   なし（self.page_size を上書きする）
  def __init__(self):
    # administrator_data から動的にページサイズを設定
    #   ID順に並べた最後の1件（＝最も新しく登録された管理者設定）を取得
    last_record = administrator_data.objects.order_by("id").last()
    # 管理者設定が存在する場合のみ「一覧表示項目数」で上書きする
    #   ※menu_row は文字列項目（CharField）のため、ここでは "20" のような文字列が入る。
    #     Django の Paginator が内部で int() に変換するのでページ分け自体は正しく動く
    if last_record is not None:
      self.page_size = last_record.menu_row
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `page_size = 20` | 設計図の中の値。1 ページの件数の初めの値です |
| `def __init__(self):` | 設計図から 1 つ作る時に、自動で呼ばれる手順のまとまりです（名前の前後に `_` が 2 つずつ付いた物は、Python が決まった時に自動で呼ぶ物） |
| `self.page_size = last_record.menu_row` | 作った「その 1 つ」の `page_size` を、管理者の設定の件数に入れ替えます |

</div>

設計図から 1 つ作るには、`設計図の名前()` と書きます。工数集計の窓口では、表の形の決まりから、保存しない工数データを 1 件作っています。

<div class="code-title">kosu/views/kosu_views.py（1703〜1707 行目）</div>

```python
      if kosu_query_set.first() is None:
        kosu_data = Business_Time_graph()
        kosu_data.employee_no3 = member_data.employee_no
        kosu_data.work_day2 = day_object
        kosu_data.def_ver2 = def_ver_session
```

`Business_Time_graph()` で空の工数データを 1 件作り、`kosu_data.employee_no3 = …` のように、`.` の後ろに列の名前を書いて値を入れています。`.` は「〜の」と読みます（`kosu_data.work_day2` は「kosu_data の就業日」）。

## 11. 借りてくる（import）

### 11.1 `import` と `from … import …`

ほかのファイルや、ほかの人が作った部品の物を、このファイルで使えるようにすることを、この資料では **借りてくる**（周りの人は「インポート」と呼びます）と呼びます。ファイルの頭に、まとめて書いてあります。

<div class="code-title">kosu/tasks.py（39〜50 行目）</div>

```python
import os  # 保存先フォルダの作成・一時ファイルの削除
from django.conf import settings  # MEDIA_ROOT（保存先フォルダ）・TIME_ZONE（タイムゾーン）の参照
import openpyxl  # Excelファイル（.xlsx）の作成・読み込み
import pytz  # タイムゾーン変換（DBに保存された日時 → 日本時間）
import datetime  # 日付の取得・文字列からの変換
# 各データのモデル（models.py）
from .models import Business_Time_graph, kosu_division, def_choice, member, team_member, \
                    inquiry_data, administrator_data, AsyncTask, History
from django.db import IntegrityError, transaction  # DBの整合性エラー / 複数の書き込みを「全部する・全部しない」にまとめる
from django.core.exceptions import ObjectDoesNotExist  # 該当するレコードが無いときの例外
import functools  # デコレーターを作る時に、元の関数の名前などを引き継ぐ
import logging  # ログ（web_console.log）に書く
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `import openpyxl` | `openpyxl` という部品を丸ごと借ります。使う時は `openpyxl.Workbook()` のように、部品の名前を頭に付けます |
| `from django.conf import settings` | Django の `django.conf` の中から、`settings` だけを借ります。使う時は `settings` だけで書けます |
| `from .models import Business_Time_graph, …` | このアプリの `models.py` から、表の形の決まりをいくつか借ります。行の終わりの `\` は、次の行に続く印です（2.4） |

</div>

`kosu/` の 22 個のファイルに、`import …` の行が 32 個、`from … import …` の行が 121 個あります。

<div class="box warn" markdown="1">

借りていない名前を使うと、`NameError: name '…' is not defined` で止まります。新しい道具をファイルで使い始める時は、頭の借りてくる行に足したかを確かめます。反対に、もう使っていない物を借りたままの行もあります（`team_utils.py` の説明書きに「このファイル内では未使用」とある物）。動きには困りませんが、消す時は、本当に使っていないか、ファイルの中を検索してから消します。

</div>

### 11.2 「.」と「..」の意味

`from` の後ろの頭の `.` は、**このファイルがあるフォルダ**、`..` は、**1 つ上のフォルダ** です。その後ろの名前は、`.py` を取ったファイルの名前です。

<figure class="fig"><img src="assets/fig/06-2.svg" alt="from の後ろの点 1 つと点 2 つが指すフォルダ"><figcaption><b>図 6-2</b>「.」はこのファイルのフォルダ、「..」は 1 つ上のフォルダ</figcaption></figure>

| 書いてある所 | 書き方 | 借りてくる先 |
|---|---|---|
| `kosu/admin.py` | `from .models import member` | 同じ `kosu/` の `models.py` |
| `kosu/utils/kosu_utils.py` | `from ..models import member, kosu_division` | 1 つ上の `kosu/` の `models.py` |
| `kosu/utils/team_utils.py` | `from .kosu_utils import kosu_sort` | 同じ `kosu/utils/` の `kosu_utils.py` |
| `kosu/views/main_views.py` | `from ..utils.main_utils import …` | 1 つ上の `kosu/` の、`utils/` の中の `main_utils.py` |

名前の間の `.` は、フォルダの区切りです。`..utils.main_utils` は「1 つ上のフォルダの、`utils` フォルダの、`main_utils.py`」と読みます。

<div class="code-title">kosu/utils/kosu_utils.py（33〜37 行目）</div>

```python
# 人員（休憩時間の取得用）・工数区分定義（区分名の取得用）のモデル
from ..models import member, kosu_division
import datetime
# calendar: 月のカレンダー（週ごとの日付の並び）を作る Python 標準ライブラリ
import calendar
```

<div class="box memo" markdown="1">

`from kosu import models as myapp_models`（`main_utils.py` 29 行目）のように、`as` を付けると、借りてきた物に別の名前を付けられます。このファイルの中では、`models` ではなく `myapp_models` という名前で使います。

</div>

### 11.3 借りてくる物の 3 つの出どころ

| 出どころ | 例 | どこにあるか |
|---|---|---|
| Python に初めから付いている物 | `datetime`・`os`・`json`・`calendar`・`threading`・`uuid`・`logging` | Python を入れると付いてくる |
| 借りてきた部品（周りの人は「ライブラリ」「パッケージ」と呼びます） | `django`・`rest_framework`・`openpyxl`・`jsonfield`・`environ`・`pytz` | `requirements.txt` に一覧がある物を、`pip`（Python の部品を入れる道具）で入れる |
| このアプリの中の物 | `.models`・`..utils.main_utils` | `kosu/` の中のファイル |

`requirements.txt` には、10 個の部品と、その版が書いてあります（11 巻）。`pytz` は一覧に無いのですが、`djangorestframework` 3.14.0 を入れると一緒に入ってくる部品で、`tasks.py` が時差の直しに使っています。

<div class="box warn" markdown="1">

新しい部品を借りて使う時は、`requirements.txt` にも書き足します。書き足さないと、手元では動いても、GitHub の自動の確かめと本番出し（周りの人は「GitHub Actions」と呼びます）では部品が入らず、自動の確かめで止まります。

</div>

## 12. うまくいかなかった時（try・except・raise）

### 12.1 エラーで止まる

数にできない文字を `int()` に渡すなど、Python が続けられない事が起きると、**エラー**（周りの人は「例外」とも呼びます）になって、そこで止まります。エラーには種類の名前があります。

| エラーの名前 | 起きる時 | この巻の例 |
|---|---|---|
| `ValueError` | 値の中身がおかしい | `int('abc')` |
| `TypeError` | 値の種類が合わない | `'12' + 3`、`int(None)` |
| `KeyError` | ひとまとめの値に、その名前が無い | `tyoku['9']` |
| `IndentationError` | 字下げがずれている | 2.3 |
| `NameError` | 借りていない・作っていない名前を使った | 11.1 |
| `〇〇.DoesNotExist` | 表から 1 件を読もうとしたら、無かった（Django の物） | 12.2 |

窓口の処理の中でエラーが起きて、だれも受け止めないと、画面には「返事の番号 500」（裏側で失敗した）が返ります。

### 12.2 try と except で受け止める

`try:` の下に、うまくいかないかもしれない手順を書き、`except エラーの名前:` の下に、うまくいかなかった時にすることを書きます。

```python
for text in ['2026', 'abc', None]:
  try:
    year = int(text)
    print('数にできた:', year)
  except (TypeError, ValueError) as e:
    print('だめだった:', type(e).__name__, e)
```

```text
数にできた: 2026
だめだった: ValueError invalid literal for int() with base 10: 'abc'
だめだった: TypeError int() argument must be a string, a bytes-like object or a real number, not 'NoneType'
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `try:` | この下の手順を試します |
| `except (TypeError, ValueError) as e:` | `TypeError` か `ValueError` が起きたら、止まらずに、この下の手順をします。起きたエラーは `e` に入ります |
| `try:` の中で、エラーの後ろの行 | 動きません（`'数にできた:'` は出ない） |

</div>

ログインの窓口（10.3）も、この形です。従業員番号が数でない時に、500 で止まる代わりに、「従業員番号を数字で入力してください。」という返事を、返事の番号 400 で返しています。

表から 1 件を読む時に「無い」ことに備える書き方も、よく出てきます。

<div class="code-title">kosu/views/team_views.py（379〜384 行目）</div>

```python
    # ログイン者の班員設定を取得
    try:
      team_data = team_member.objects.get(employee_no5=member_data.employee_no)
    except team_member.DoesNotExist:
      # 班員設定が無い場合は、班員登録を促すメッセージで 400 を返す
      return Response({'status': 'error', 'message': '班員情報を登録してください。'}, status=status.HTTP_400_BAD_REQUEST)
```

`team_member.objects.get(…)` は、表から 1 件を読む書き方で、無ければ `team_member.DoesNotExist` というエラーになります（08 巻）。それを受け止めて、「班員情報を登録してください。」と返しています。`kosu/` の 22 個のファイルに、`try:` は 65 個あります。

### 12.3 raise で知らせる

`raise エラーの名前('文')` と書くと、自分でエラーを起こせます。「この材料では続けられない」と、呼んだ側に知らせる時に使います（`kosu/` の中に 6 個）。

<div class="code-title">kosu/utils/main_utils.py（206〜221 行目）</div>

```python
# 画面から届いた年・月を確かめて、数値の (年, 月) にする。
#
# 引数:
#   data: request.data（year・month を持つ）
# 戻り値:
#   (int, int): (年, 月)
# 例外:
#   ValueError: 数字でない・月が 1〜12 でない場合（呼ぶ側で捕まえて 400 を返す）
def parse_year_month(data):
  try:
    year, month = int(data.get('year')), int(data.get('month'))
  except (TypeError, ValueError):
    raise ValueError('年・月が数字ではありません')
  if not (2000 <= year <= 2100 and 1 <= month <= 12):
    raise ValueError('年・月の範囲が正しくありません')
  return year, month
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `except (TypeError, ValueError):` | 年・月が数にできなかったら |
| `raise ValueError('年・月が数字ではありません')` | 「数字ではない」という `ValueError` を起こして、呼んだ側に知らせます |
| `if not (2000 <= year <= 2100 and 1 <= month <= 12):` | 数にはできたが、年が 2000〜2100、月が 1〜12 の外なら |
| `return year, month` | どちらも大丈夫なら、2 つの数を返します |

</div>

呼ぶ側は、この `ValueError` を `except` で受け止めて、400 の返事にしています。

<div class="code-title">kosu/views/team_views.py（489〜496 行目）</div>

```python
  def post(self, request):
    # 送信された対象年・月・ショップを取得（年・月は数字か確かめる。数字でなければ 400）
    post_data = request.data
    try:
      year, month = parse_year_month(post_data)
    except ValueError:
      return Response({'status': 'error', 'message': '年・月が正しくありません。'}, status=status.HTTP_400_BAD_REQUEST)
    shop = post_data.get('shop2')
```

「確かめる手順」と「返事を作る手順」を分けて、確かめる側は `raise` で知らせ、窓口の側が `except` で受け止める、という分担です。

### 12.4 何でも受け止める except Exception

`except Exception as e:` と書くと、ほとんど全部のエラーを受け止めます。

<div class="code-title">kosu/views/main_views.py（1225〜1241 行目）</div>

```python
    LOG_FILE_PATH = os.path.join(settings.BASE_DIR, 'web_console.log')
    try:
      # ファイルが存在するか確認（無ければエラーにせず、その旨の文字列を返す）
      if not os.path.exists(LOG_FILE_PATH):
        return JsonResponse({"log_content": "Log file not found."}, status =status.HTTP_200_OK)

      # ファイルの内容を読み込む（UTF-8 として全文を1つの文字列で読む）
      with open(LOG_FILE_PATH, 'r', encoding='utf-8') as f:
        log_content = f.read()

      # log_contentをクライアントに返す
      return JsonResponse({"log_content": log_content}, status =status.HTTP_200_OK)

    # 読み込みエラー（権限不足・文字コード不正など）が発生した場合は、エラー内容を 500 で返す
    except Exception as e:
      # 読み込みエラーが発生した場合（str(e) で例外の内容を文字列にして返す）
      return JsonResponse({"error": str(e)}, status=500)
```

ログのファイルを読む窓口では、読めなかった理由が何であっても、`str(e)`（エラーの文）を返しています。`with open(…) as f:` は、ファイルを開いて、`with` の中が終わったら必ず閉じる書き方です。

<div class="box warn" markdown="1">

`except Exception` は便利ですが、**本当の原因を隠してしまう** ことがあります。たとえば `tasks.py` の Excel の読み込みは、どんなエラーでも「エラー」として記録して終わるので、原因は、管理者 MENU の裏で動く仕事の画面の「結果」や、動いた記録を見ないと分かりません（09 巻）。新しく書く時は、起きると分かっているエラーの名前を書くほうが安全です。

</div>

### 12.5 エラーの知らせの読み方

エラーで止まると、`Traceback` で始まる知らせが出ます。手元で裏側を動かしている時は文字で命令する画面に、本番では動いた記録に出ます（09 巻）。次の見本は、手順のまとまりの中の、さらに中でエラーが起きた時の知らせです。（Python 3.12 をふつうに動かすと、エラーの行の下に `^^^^` のような印の行も出ます。この巻では、印の行を出さない設定 `python -X no_debug_ranges` で動かした結果を載せています）

```python
def parse(day):
  return int(day[0:4])

def main():
  print(parse('2026-11-10'))
  print(parse(None))

main()
```

```text
2026
Traceback (most recent call last):
  File "C:\...\mihon.py", line 8, in <module>
    main()
  File "C:\...\mihon.py", line 6, in main
    print(parse(None))
  File "C:\...\mihon.py", line 2, in parse
    return int(day[0:4])
TypeError: 'NoneType' object is not subscriptable
```

<div class="steps" markdown="1">

1. **いちばん下の行から読みます。** `TypeError: 'NoneType' object is not subscriptable` が、エラーの種類と文です。「`None` から `[0:4]` で取り出そうとした」という意味です。
2. **すぐ上の `File "…", line 2, in parse` を見ます。** エラーが起きたのは、ファイルの 2 行目、`parse` という手順のまとまりの中です。
3. **さらに上にさかのぼります。** `line 6, in main` で `parse(None)` を呼び、`line 8` で `main()` を呼んだ、という順番が分かります。「どこから `None` が来たか」は、上にたどると見つかります。
4. **アプリのファイルの行を探します。** 本物の知らせには、Django の部品の中の行もたくさん出ます。`kosu\` で始まる置き場所の行が、直す候補です。

</div>

<div class="box tip" markdown="1">

エラーの文（いちばん下の行）を、そのままインターネットで検索すると、同じ目にあった人の説明が見つかることが多いです。ただし、本番の住所や、氏名などのデータが入っている時は、その部分を消してから検索します。

</div>

## 13. 日付と時刻（datetime）

### 13.1 datetime の中の 4 つの道具

日付と時刻は、Python に初めから付いている `datetime` という部品で扱います。このアプリの裏側では、`import datetime` と借りてきて、`datetime.date` のように書いています。

| 書き方 | 何の値か | 例 |
|---|---|---|
| `datetime.date` | **日付**（年・月・日だけ） | `2026-11-10` |
| `datetime.datetime` | **日時**（年・月・日・時・分・秒） | `2026-11-10 00:00:00` |
| `datetime.timedelta` | **日数・時間の差** | 1 日、9 時間 |
| `datetime.timezone` | **時差**（世界の標準の時刻から何時間ずれているか） | 日本は 9 時間 |

<div class="box warn" markdown="1">

`datetime.datetime` は、「`datetime` という部品の中の、`datetime`（日時）という設計図」です。同じ名前が 2 回続くので、読み間違えやすい所です。1 つ目が部品の名前、2 つ目が日時の設計図の名前です。

</div>

<figure class="fig"><img src="assets/fig/06-3.svg" alt="文字・日時・日付の行き来と、それぞれの道具"><figcaption><b>図 6-3</b>文字・日時（datetime）・日付（date）の行き来</figcaption></figure>

### 13.2 今日の日付と、文字との行き来

| 書き方 | 意味 | このアプリの例 |
|---|---|---|
| `datetime.date.today()` | 今日の日付 | 29 回 |
| `str(日付)` | `'2026-11-10'` の形の文字にする | `day = str(datetime.date.today())` |
| `日付.strftime('%Y%m%d')` | 決めた形の文字にする | ファイル名の `'20261110'`（`tasks.py` 316 行目） |
| `datetime.datetime.strptime(文字, '%Y-%m-%d')` | 決めた形の文字を、**日時** にする | 画面から届いた日付（10 回） |
| `日時.date()` | 日時から、**日付** だけを取り出す | `team_views.py` 374 行目 |
| `日付.weekday()` | 曜日の番号（月曜が 0、日曜が 6） | `team_views.py` 375 行目 |

`strftime`（文字にする）と `strptime`（文字から作る）は、1 文字違いです。f は「形を整える（format）」、p は「読み取る（parse）」と覚えます。形の書き方は、次の記号を並べます。

| 記号 | 意味 | 例 |
|---|---|---|
| `%Y` | 4 桁の年 | `2026` |
| `%m` | 2 桁の月 | `11` |
| `%d` | 2 桁の日 | `10` |
| `%H` | 2 桁の時（0〜23） | `08` |
| `%M` | 2 桁の分 | `30` |
| `%S` | 2 桁の秒 | `00` |
| `%f` | 秒より細かい数 | `000000` |

班員の工数入力状況（週のカレンダー）の窓口で、文字・日時・日付・曜日・日数の差が、全部使われています。

<div class="code-title">kosu/views/team_views.py（369〜377 行目）</div>

```python
    # 表示日を含む週の日曜日を求める
    #   weekday(): 月曜=0, 火曜=1, … 土曜=5, 日曜=6
    #   (weekday + 1) % 7 で「直前の日曜から何日経ったか」になる
    #   例: 水曜(2) → 3日前が日曜 / 日曜(6) → 0日前（当日）が日曜
    datetime_object = datetime.datetime.strptime(day, '%Y-%m-%d')
    date_object = datetime_object.date()
    current_weekday = date_object.weekday()
    days_to_subtract = (current_weekday + 1) % 7
    day_sunday = date_object - datetime.timedelta(days=days_to_subtract)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `datetime.datetime.strptime(day, '%Y-%m-%d')` | `'2026-11-10'` のような文字を、日時（2026-11-10 00:00:00）にします |
| `datetime_object.date()` | 日時から日付（2026-11-10）だけを取り出します |
| `date_object.weekday()` | 曜日の番号です。2026 年 11 月 10 日は火曜なので `1` です |
| `(current_weekday + 1) % 7` | `%` は割った余りです。火曜（1）なら `2`。直前の日曜から 2 日たっている、という意味です |
| `date_object - datetime.timedelta(days=…)` | その日数を引いて、直前の日曜の日付を求めます |

</div>

### 13.3 timedelta で日を足し引きする

日付から `timedelta` を足したり引いたりすると、カレンダーどおりに日付が進みます。月の終わりや年の終わりも、正しく繰り上がります。

```python
import datetime
day = datetime.date(2026, 11, 10)
print(str(day))
print(day.strftime('%Y%m%d'))
print(day - datetime.timedelta(days=1))
print(day.weekday())
print(datetime.date(2026, 12, 1) - datetime.timedelta(days=1))
print(datetime.date(2027, 1, 1) - datetime.timedelta(days=1))
```

```text
2026-11-10
20261110
2026-11-09
1
2026-11-30
2026-12-31
```

最後の 2 行は、「次の月の 1 日から 1 日引くと、この月の最後の日」という求め方です。このアプリでも、月の最後の日をこの方法で求めています。

<div class="code-title">kosu/views/team_views.py（505〜512 行目）</div>

```python
    # 対象月の初日
    start_date = datetime.date(year, month, 1)
    # 翌月の1日から1日引いて月末日を算出
    #   12月は翌月が翌年の1月になるため、年を1つ進める
    if month == 12:
      end_date = datetime.date(year + 1, 1, 1) - datetime.timedelta(days=1)
    else:
      end_date = datetime.date(year, month + 1, 1) - datetime.timedelta(days=1)
```

12 月だけは、次の月が次の年の 1 月になるので、場合分けしています。

<div class="box memo" markdown="1">

同じ「月の最後の日」を求めるコードが、`team_views.py`・`team_utils.py` に、少しずつ違う書き方で残っています。`kosu_views.py` の 3 か所は、12 月 15 日の版で、Python に最初から入っている `calendar.monthrange(年, 月)[1]`（その月の日数を返す）にまとめられました。ほかの所も、同じ書き方にそろえると読みやすくなります。

</div>

### 13.4 datetime と date の違い（前の B-23）

**日時（datetime）と日付（date）は、見た目が似ていても、別の種類の値です。** 見本で比べます。

```python
import datetime
d = datetime.datetime.strptime('2026-11-10', '%Y-%m-%d')
print(d, type(d).__name__)
print(d.date(), type(d.date()).__name__)
print(d == datetime.date(2026, 11, 10))
print(d.date() == datetime.date(2026, 11, 10))
```

```text
2026-11-10 00:00:00 datetime
2026-11-10 date
False
True
```

<div class="explain" markdown="1">

| 結果 | 意味（ふつうの言葉で） |
|---|---|
| `2026-11-10 00:00:00 datetime` | `strptime` で作った物は、**日時** です。時刻の所は 0 時 0 分 0 秒になります |
| `2026-11-10 date` | `.date()` を付けると、**日付** になります |
| `False` | 日時と日付は、同じ日でも「同じ」とは見なされません |
| `True` | 日付どうしなら、「同じ」と見なされます |

</div>

データの置き場の「就業日」（`work_day2`）の列は、**日付** の列です（08 巻）。ここに日時を入れると、困ったことが起きます。

工数集計の窓口は、前（2026 年 12 月 9 日の版まで）は `strptime` の後ろに `.date()` が付いていませんでした。そのため `day_object` は **日時** でした。その日に工数データが無い時、この窓口は空の工数データを作り、就業日に `day_object` を入れます（10.5 で見た所）。すると、返事を作る所（形の変換係）が「日付の列に日時が入っている」として断り、画面には 500 が返っていました。これが 15 巻の B-23「工数集計で、データが無い日・月・年を選ぶと、エラー（500）になる」です。

12 月 15 日の版で直り、今は次のように `.date()` が付いています。

<div class="code-title">kosu/views/kosu_views.py（1688〜1693 行目）</div>

```python
    try:
      # .date() で、日時（datetime）ではなく日付（date）にする
      #   （日時のままだと、データが無い時に作る空の工数データの就業日に日時が入り、返事を作る所で 500 になる）
      day_object = datetime.datetime.strptime(day, '%Y-%m-%d').date()
    except (TypeError, ValueError):
      return Response({'status': 'error', 'message': '日付が正しくありません。'}, status=status.HTTP_400_BAD_REQUEST)
```

同じ「文字から日付を作る」でも、`tasks.py` では `.date()` を付けて、日付にしています。

<div class="code-title">kosu/tasks.py（1322〜1324 行目）</div>

```python
  # 開始日・終了日の文字列（"YYYY-MM-DD"）を日付型（datetime.date）に変換
  start_date = datetime.datetime.strptime(start_day, '%Y-%m-%d').date()
  end_date = datetime.datetime.strptime(end_day, '%Y-%m-%d').date()
```

<div class="box point" markdown="1">

**`strptime` で作った物は、いつも日時。日付がほしい時は、後ろに `.date()` を付ける。** 日付の列（`DateField`）に入れる値・比べる値は、日付にそろえます。

</div>

### 13.5 時差（UTC と日本時間）

画面側は、時刻を **世界の標準の時刻**（UTC。日本より 9 時間遅い）で送ってきます。`"2026-11-09T02:40:00.000Z"` の最後の `Z` が「世界の標準の時刻」という印です。裏側は、これを日本時間に直してから使います。

<div class="code-title">kosu/utils/main_utils.py（196〜200 行目）</div>

```python
def utc_to_jst_hhmm(value):
  if not isinstance(value, str):
    raise ValueError('時刻がありません')
  utc_time = datetime.datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%fZ").replace(tzinfo=datetime.timezone.utc)
  return utc_time.astimezone(datetime.timezone(datetime.timedelta(hours=9))).strftime("%H:%M")
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `strptime(value, "%Y-%m-%dT%H:%M:%S.%fZ")` | 届いた文字を日時にします。`T` と `Z` は、文字のとおりに並んでいる、という意味です |
| `.replace(tzinfo=datetime.timezone.utc)` | 「これは世界の標準の時刻です」という印を付けます |
| `datetime.timezone(datetime.timedelta(hours=9))` | 9 時間ずれた時差、つまり日本時間です |
| `.astimezone(…)` | その時差の時刻に直します |
| `.strftime("%H:%M")` | `'11:40'` のような「時:分」の文字にします |

</div>

見本で、同じ手順を 1 つずつ動かします。

```python
import datetime
value = '2026-11-09T02:40:00.000Z'
utc = datetime.datetime.strptime(value, '%Y-%m-%dT%H:%M:%S.%fZ')
utc = utc.replace(tzinfo=datetime.timezone.utc)
jst = datetime.timezone(datetime.timedelta(hours=9))
print(utc)
print(utc.astimezone(jst))
print(utc.astimezone(jst).strftime('%H:%M'))
```

```text
2026-11-09 02:40:00+00:00
2026-11-09 11:40:00+09:00
11:40
```

世界の標準の時刻の 2 時 40 分は、日本時間の 11 時 40 分です。休憩時間を直す画面で選んだ時刻は、こうして `'#11401240'` のような休憩時間の文字になります（`kosu_utils.py` の `parse_break_time`。08 巻）。

<div class="box memo" markdown="1">

`hozen_another/settings.py` で `TIME_ZONE = 'Asia/Tokyo'`・`USE_TZ = True` と決めているので、Django は、日時をデータの置き場に世界の標準の時刻でしまい、使う時に日本時間に直します。`datetime.date.today()` は、裏側のコンピューターの時計の日付です。

</div>

## 14. Excel を読み書きする部品（openpyxl）

### 14.1 どこで使われているか

**openpyxl**（オープンパイエクセル。Python で Excel のファイルを作ったり読んだりする、借りてきた部品の名前）は、このアプリの 3 つのファイルで使われています。`requirements.txt` の版は 3.1.2 です。

| ファイル | 使い方 | 呼ばれる画面 |
|---|---|---|
| `kosu/tasks.py` | バックアップの Excel を作る（`openpyxl.Workbook()` が 9 か所）・ロードで Excel を読む（`openpyxl.load_workbook()` が 7 か所） | 管理者 MENU の「データ管理」 |
| `kosu/views/team_views.py` | 工数入力状況の Excel を作る（`TeamExport`。人員 1 人に 1 枚のシート） | 班員 MENU の工数入力状況 |
| `kosu/utils/team_utils.py` | その Excel の、人員 1 人分のシートに書き込む（`excel_function`） | 同上 |

自動の確かめ（`kosu/tests/` の 2 つのファイル）でも、Excel を作って読み込みを試すのに使っています。

<figure class="fig"><img src="assets/fig/06-4.svg" alt="ブック・シート・セルと、アプリの中で使っている所"><figcaption><b>図 6-4</b>Excel のブック・シート・セルと、openpyxl の書き方</figcaption></figure>

### 14.2 Excel を作る

工数データのバックアップを作る手順です。

<div class="code-title">kosu/tasks.py（102〜114 行目）</div>

```python
def generate_kosu_backup(start_day, end_day):
  # 新しいExcelブック（ファイル）を作成し、最初のシート（active）を取得
  wb = openpyxl.Workbook()
  ws = wb.active

  # 1行目に見出し行を書き込む（工数データの各項目に対応）
  headers = [
    '従業員番号', '氏名', '工数区分定義Ver', '就業日', '直',
    '作業内容', '作業詳細', '残業時間', '昼休憩時間',
    '残業休憩時間1', '残業休憩時間2', '残業休憩時間3',
    '就業形態', '工数入力OK_NG', '休憩変更チェック',
    ]
  ws.append(headers)
```

<div class="code-title">kosu/tasks.py（135〜146 行目）</div>

```python
  # 保存先のフォルダ（settings.MEDIA_ROOT = プロジェクト直下の media）が無ければ作成する
  media_dir = settings.MEDIA_ROOT
  if not os.path.exists(media_dir):
    os.makedirs(media_dir)

  # ファイル名に期間を含めて保存する（同じ名前のファイルがあれば上書きされる）
  filename = f'工数データバックアップ_{start_day}_{end_day}.xlsx'
  filepath = os.path.join(media_dir, filename)
  wb.save(filepath)

  # 作成したファイルのパスを返す（handle_task が AsyncTask.result に保存し、画面がダウンロードに使う）
  return filepath
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `wb = openpyxl.Workbook()` | 新しいブック（Excel のファイル 1 つ）を作ります。最初から `Sheet` という名前の空のシートが 1 枚入っています |
| `ws = wb.active` | 今開いているシート（最初の 1 枚）を `ws` に入れます |
| `ws.append(headers)` | 並びの値を、シートの次の空いた行に、左の列から順に書きます。1 回目なので 1 行目が見出しになります |
| `wb.save(filepath)` | その置き場所に、ファイルとして保存します |
| `return filepath` | 作ったファイルの置き場所を結果として返します。画面は、これを使ってファイルを受け取ります |

</div>

その間の 121〜133 行目で、工数データを 1 件ずつ `ws.append(row)` しています（8.2）。

工数入力状況の Excel では、`ws.append` ではなく、`cell()` で行と列を指定して書いています。

<div class="code-title">kosu/utils/team_utils.py（77〜80 行目）</div>

```python
  # Excelに班員のシート作成
  #   シート名は人員の氏名。A1セルに見出しを書き込む
  member_sheet = wb.create_sheet(title=member_obj.name)
  member_sheet.cell(row=1, column=1, value=f"{member_obj.name}の{year}年{month}月の勤務状況")
```

`wb.create_sheet(title=…)` で人員の氏名の名前のシートを足し、`cell(row=1, column=1, value=…)` で、1 行目・1 列目（A1 のセル）に見出しを書いています。行も列も **1 から** 数えます（並びの番号が 0 からなのと違うので、注意します）。

### 14.3 Excel を読む

バックアップの Excel を読み込んで、データの置き場に戻す（ロードする）手順の始まりです。

<div class="code-title">kosu/tasks.py（203〜226 行目）</div>

```python
def load_kosu_file(file_path):
  try:
    # 1. 渡されたファイルパスを一時ファイルパスとして保持（エラー時の削除にも使う）
    temp_file_path = file_path
    # 2. Excelファイルを開き、1枚目のシートを取得
    wb = openpyxl.load_workbook(temp_file_path)
    ws = wb.worksheets[0]

    # 3. 正しいファイルの見出し行（generate_kosu_backup の headers と同じ並び）
    expected_headers = [
      '従業員番号', '氏名', '工数区分定義Ver', '就業日', '直',
      '作業内容', '作業詳細', '残業時間', '昼休憩時間',
      '残業休憩時間1', '残業休憩時間2', '残業休憩時間3',
      '就業形態', '工数入力OK_NG', '休憩変更チェック',
    ]

    # ファイルの1行目から、見出しと同じ列数ぶんのセルの値を取得
    #   ws.cell(行, 列): 指定したセルを取得する（行・列とも1始まり）
    actual_headers = [ws.cell(1, col).value for col in range(1, len(expected_headers) + 1)]

    # 見出しが一致しない場合（別データのファイル等）は、一時ファイルを削除してエラーを返す
    if actual_headers != expected_headers:
      os.remove(temp_file_path)
      return {'status': 'error', 'message': '無効なファイルフォーマットです。'}, None
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `openpyxl.load_workbook(temp_file_path)` | その置き場所の Excel を開きます |
| `wb.worksheets[0]` | 1 枚目のシートです（こちらは並びなので 0 から） |
| `ws.cell(1, col).value` | 1 行目・`col` 列目のセルの値です |
| `[… for col in range(1, len(expected_headers) + 1)]` | 1 列目から 15 列目までの見出しを、並びにします（6.4・8.3） |
| `if actual_headers != expected_headers:` | 見出しが、バックアップで作る見出しと 1 つでも違えば、読み込まずにエラーを返します |

</div>

この後、`for i in range(2, ws.max_row + 1):`（8.6 で見た所）で、2 行目から最後の行（`ws.max_row`）まで、1 行ずつ読んでいきます。

<div class="box warn" markdown="1">

**バックアップの見出しの並びと、ロードで確かめる見出しの並びは、必ず同じにしておく決まりです。** 表に列を足した時（08 巻）は、バックアップを作る手順（`generate_〇〇_backup`）とロードの手順（`load_〇〇_file`）の、両方の見出しと値の並びを直します。片方だけ直すと、それまでのバックアップがロードできなくなります。

</div>

### 14.4 ブック・シート・セルの道具

| 書き方 | 意味 | このアプリの例 |
|---|---|---|
| `openpyxl.Workbook()` | 新しいブックを作る | `tasks.py`・`team_views.py` |
| `wb.active` | 最初のシート | `tasks.py` |
| `wb.create_sheet(title='名前')` | シートを足す | `team_utils.py` 79 行目 |
| `del wb['Sheet']` | `Sheet` という名前のシートを消す | `team_views.py`（最初からある空のシートを消す） |
| `ws.append(並び)` | 次の行に、並びを書く | `tasks.py` |
| `ws.cell(row=行, column=列, value=値)` | そのセルに書く | `team_utils.py`（`cell(` は 121 回） |
| `ws.cell(row=行, column=列).value` | そのセルの値を読む | `tasks.py` |
| `ws.max_row` | 値のある最後の行の番号 | `tasks.py` |
| `wb.save(置き場所)` | ファイルに保存する | `tasks.py` |
| `openpyxl.load_workbook(置き場所)` | ファイルを開く | `tasks.py` |
| `wb.worksheets[0]` | 1 枚目のシート | `tasks.py` |

見本で、作って、保存して、読み直してみます（このパソコンの openpyxl は 3.1.5 ですが、ここで使う書き方は 3.1.2 と同じです）。

```python
import openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.append(['従業員番号', '氏名'])
ws.append([3001, '山田 太郎'])
ws.cell(row=3, column=1, value=3002)
ws.cell(row=3, column=2, value='鈴木 花子')
wb.save('mihon.xlsx')

wb2 = openpyxl.load_workbook('mihon.xlsx')
ws2 = wb2.worksheets[0]
print(ws2.title, ws2.max_row)
for i in range(1, ws2.max_row + 1):
  print(ws2.cell(row=i, column=1).value, ws2.cell(row=i, column=2).value)
```

```text
Sheet 3
従業員番号 氏名
3001 山田 太郎
3002 鈴木 花子
```

<div class="box memo" markdown="1">

openpyxl は、時差の印が付いた日時をそのままセルに書けません。そのため `tasks.py` の、裏で動く仕事の記録と操作履歴のバックアップでは、日本時間に直してから、時差の印を外して書いています（1332〜1337 行目あたり）。

</div>

## 15. よく出る書き方の早見表

### 15.1 Python の書き方

| 書き方 | 意味 | 章 |
|---|---|---|
| 行の頭の空白 | まとまりの中と外。このアプリは空白 2 つが多い | 2 |
| `:`（行の終わり） | この下に中身が続く | 2 |
| `\`（行の終わり） | 次の行に続く | 2 |
| `# …` | 説明書き | 3 |
| `名前 = 値` | 入れ物に入れる | 4 |
| `True`・`False`・`None` | はい・いいえ・何も無い | 4 |
| `int(…)`・`str(…)` | 数にする・文字にする | 4 |
| `文字[1:3]` | 1 番目から 2 番目までを取り出す | 4 |
| `f'…{x}…'` | 文字の中に値を入れる | 5 |
| `[a, b, c]` | 並び | 6 |
| `{'名前': 値}` | ひとまとめの値 | 6 |
| `.get('名前', 代わり)` | 名前で読む。無ければ代わり | 6 |
| `a, b = 手順()` | 2 つの結果を分けて受け取る | 6 |
| `[x for x in 並び if 条件]` | 並びから並びを作る | 6 |
| `if`・`elif`・`else` | 場合分け | 7 |
| `==`・`!=`・`in`・`is None` | 比べる | 7 |
| `and`・`or`・`not` | かつ・または・逆 | 7 |
| `A if 条件 else B` | 1 行の場合分け | 7 |
| `for x in 並び:` | 1 つずつくり返す | 8 |
| `range(1, 6)` | 1〜5 の番号 | 8 |
| `enumerate(並び)` | 番号と値 | 8 |
| `break`・`continue` | やめる・この回を飛ばす | 8 |
| `def 名前(材料):`・`return` | 手順のまとまり・結果を返す | 9 |
| `@…` | 下の手順のまとまりに働きを足す札 | 9 |
| `class 名前(元):` | 設計図 | 10 |
| `self` | この設計図から作った、その 1 つ | 10 |
| `super()` | 元の設計図 | 10 |
| `getattr(物, '名前')`・`setattr(物, '名前', 値)` | 名前で列を読む・入れる | 5 |
| `from .〇〇 import △△` | 同じフォルダの〇〇.py から借りる | 11 |
| `from ..〇〇 import △△` | 1 つ上のフォルダの〇〇.py から借りる | 11 |
| `try:`・`except 〇〇:` | うまくいかない時に備える | 12 |
| `raise 〇〇('文')` | エラーを起こして知らせる | 12 |
| `with open(…) as f:` | ファイルを開いて、終わったら閉じる | 12 |
| `datetime.date.today()` | 今日の日付 | 13 |
| `strptime`・`strftime` | 文字から日時を作る・日付を文字にする | 13 |
| `.date()` | 日時から日付を取り出す | 13 |
| `timedelta(days=1)` | 1 日の差 | 13 |
| `openpyxl.Workbook()`・`load_workbook()` | Excel を作る・開く | 14 |

### 15.2 TypeScript との違い

04 巻で見た TypeScript（画面側の言葉）と、同じ意味の書き方を並べます。画面側と裏側を行き来する時に、取り違えやすい所です。

| 意味 | Python（裏側） | TypeScript（画面側） |
|---|---|---|
| まとまり | 行の頭の空白 | `{ }` |
| 説明書き | `# …` | `// …` |
| はい・いいえ | `True`・`False` | `true`・`false` |
| 何も無い | `None` | `null`・`undefined` |
| かつ・または・逆 | `and`・`or`・`not` | `&&`・`||`・`!` |
| そうでなく、もし | `elif` | `else if` |
| 手順のまとまり | `def 名前(…):` | `function 名前(…) { }`・`(…) => { }` |
| 文字の中に値を入れる | `f'…{x}…'` | `` `…${x}…` `` |
| 並びの数 | `len(並び)` | `並び.length` |
| 並びに足す | `並び.append(値)` | `並び.push(値)` |
| 行の終わり | 何も付けない | `;`（付けることが多い） |

### 15.3 小さく直す時の心得

<div class="box check" markdown="1">

裏側の Python を直したら、次を確かめてから送ります（周りの人は「プッシュ」と呼びます）。

- 字下げが、周りの行と同じ数の空白でそろっている（タブを使っていない）
- まとまりを始める行の終わりに `:` がある
- `f'…'` の頭の `f` を消していない
- 新しく使う物を、ファイルの頭で借りてきている
- 手元で裏側を立ち上げ（01 巻）、直した画面を動かして確かめた
- 自動の確かめ（12 巻）を流して、全部 OK だった

</div>

<div class="box tip" markdown="1">

直す前に、似たことをしている所をアプリの中で探すと、このアプリの書き方に合わせやすくなります。VS Code で <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F</kbd> を押すと、全部のファイルの中を検索できます。「何をしたいか」から、どのファイルを開けばよいかを探す時は、14 巻「付録 やりたいことから探す」も使えます。

</div>

<div class="summary" markdown="1">

この巻のまとめ

- Python は、行の頭の空白（字下げ）で、まとまりの中と外が決まる。このアプリは空白 2 つのファイルが多く、ずれると裏側が立ち上がらない
- 値には種類（数・文字・はい/いいえ・None）があり、`int()`・`str()` で変えられる。「空」はいいえと見なされる
- 文字の頭に `f` を付けると `{ }` に値が入る。番号だけ違う列の名前を作り、`getattr()` で読む書き方がよく出る
- 並び `[ ]` とひとまとめの値 `{ }`、`.get()`・`.append()`・`range()`・`enumerate()` が、裏側の繰り返しのほとんどを占める（`while` は使われていない）
- 表の形の決まりも窓口の処理も、設計図（`class`）で書かれている。かっこの中の設計図を受け継ぎ、違う所だけを書いている
- `from .〇〇` は同じフォルダ、`from ..〇〇` は 1 つ上のフォルダから借りる
- うまくいかない時は `try`・`except` で受け止め、`raise` で知らせる。エラーの知らせは、いちばん下の行から読む
- `strptime` で作った物は日時（datetime）。日付（date）の列には `.date()` を付けた日付を使う（前の B-23。12 月 15 日に直った）

</div>

<div class="nextnav" markdown="1">

[← 05 巻 画面側のしくみ](./05_React_フロントエンド.md)

[07 巻 裏側のしくみ →](./07_Django_バックエンド.md)

</div>
