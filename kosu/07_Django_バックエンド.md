<div class="kosu-style" hidden><link rel="stylesheet" href="assets/kosu.css"></div>

<div class="cover" markdown="1">

<p class="vol">07 巻</p>

# 裏側のしくみ（Django）

<p class="lead">画面からの頼みが、裏側のどこを通り、どこで確かめられ、どこにしまわれるのかを、本物のコードを読みながら順にたどります。</p>

<p class="meta">読む時間の目安: 120 分 ／ 対象のアプリ: 2026 年 12 月 15 日の版（0f85f3c）</p>

</div>

<div class="goals" markdown="1">

この巻で分かること

- 裏側の 2 つのフォルダ（`hozen_another/` と `kosu/`）の役割と、中のファイルの地図が分かる
- 画面からの頼みが、関所 → 行き先の表 → 本人の確かめ → 窓口の処理 → 形の変換係 → 表 の順に通ることが分かる
- 401・403 などの返事の番号が、どこで、なぜ返るのかが分かる
- 操作履歴とバックアップが、裏でどう動いているかが分かる
- 窓口を 1 つ足す・返す項目を足す、といった小さな直しができる
- 困った時に、どのファイル・どの記録から見ればよいかが分かる

</div>

<div class="toc" markdown="1">

目次

- [1. 裏側の道具とフォルダの地図](#1-裏側の道具とフォルダの地図)
    - [1.1 Django と Django REST Framework](#11-django-と-django-rest-framework)
    - [1.2 hozen_another/ と kosu/ の役割分担](#12-hozen_another-と-kosu-の役割分担)
    - [1.3 フォルダの地図](#13-フォルダの地図)
    - [1.4 manage.py ― 裏側に命令する入口](#14-managepy--裏側に命令する入口)
- [2. 頼みの流れ](#2-頼みの流れ)
    - [2.1 頼みが通る 8 つの場所](#21-頼みが通る-8-つの場所)
    - [2.2 関所 ― MIDDLEWARE を上から順に](#22-関所--middleware-を上から順に)
    - [2.3 行き先の表を 2 枚たどる](#23-行き先の表を-2-枚たどる)
    - [2.4 本人の確かめと使ってよい範囲の初めの決まり](#24-本人の確かめと使ってよい範囲の初めの決まり)
    - [2.5 窓口の処理から返事まで](#25-窓口の処理から返事まで)
- [3. 行き先の表 ― 窓口は 85 か所](#3-行き先の表--窓口は-85-か所)
    - [3.1 数え方](#31-数え方)
    - [3.2 できることごとの数](#32-できることごとの数)
    - [3.3 窓口の一覧](#33-窓口の一覧)
    - [3.4 /api/ 以外の住所は画面の骨組みを返す](#34-api-以外の住所は画面の骨組みを返す)
    - [3.5 管理サイト（/admin/）と、そのほかの住所](#35-管理サイトadminとそのほかの住所)
- [4. 本人の確かめと使ってよい範囲](#4-本人の確かめと使ってよい範囲)
    - [4.1 permissions.py の 4 つの設計図](#41-permissionspy-の-4-つの設計図)
    - [4.2 ログインの覚え書きから本人を探す](#42-ログインの覚え書きから本人を探す)
    - [4.3 合言葉の確かめ](#43-合言葉の確かめ)
    - [4.4 ログインしていない時に 401 になる仕掛け](#44-ログインしていない時に-401-になる仕掛け)
    - [4.5 使ってよい範囲の 3 段階](#45-使ってよい範囲の-3-段階)
    - [4.6 どの窓口に、どの範囲が付いているか](#46-どの窓口にどの範囲が付いているか)
    - [4.7 ログインとログアウトの窓口](#47-ログインとログアウトの窓口)
    - [4.8 ヘルプの窓口と、呼び出し回数の上限](#48-ヘルプの窓口と呼び出し回数の上限)
- [5. 1 つの窓口を通して読む ― 人員](#5-1-つの窓口を通して読む--人員)
    - [5.1 人員の 4 つの窓口](#51-人員の-4-つの窓口)
    - [5.2 一覧 ― MemberList](#52-一覧--memberlist)
    - [5.3 登録 ― MemberNew](#53-登録--membernew)
    - [5.4 編集 ― MemberUpdate](#54-編集--memberupdate)
    - [5.5 削除 ― MemberDelete](#55-削除--memberdelete)
    - [5.6 返事の番号は、どこで返しているか](#56-返事の番号はどこで返しているか)
- [6. 形の変換係（serializers.py）](#6-形の変換係serializerspy)
    - [6.1 2 つの向きの仕事](#61-2-つの向きの仕事)
    - [6.2 9 つの変換係](#62-9-つの変換係)
    - [6.3 受け取る時の確かめ ― is_valid と save](#63-受け取る時の確かめ--is_valid-と-save)
- [7. 操作履歴が自動で残るしくみ](#7-操作履歴が自動で残るしくみ)
    - [7.1 3 つの部品の役割](#71-3-つの部品の役割)
    - [7.2 apps.py の ready で仕掛けを有効にする](#72-appspy-の-ready-で仕掛けを有効にする)
    - [7.3 今の頼みを控える関所](#73-今の頼みを控える関所)
    - [7.4 signals.py ― 保存の前と後に動く](#74-signalspy--保存の前と後に動く)
    - [7.5 操作履歴で気を付けること](#75-操作履歴で気を付けること)
- [8. 裏で動く仕事（バックアップなど）](#8-裏で動く仕事バックアップなど)
    - [8.1 なぜ裏で動かすのか](#81-なぜ裏で動かすのか)
    - [8.2 住所の名前で仕事を選ぶ ― backup](#82-住所の名前で仕事を選ぶ--backup)
    - [8.3 別の流れで動かす](#83-別の流れで動かす)
    - [8.4 仕事をして結果を残す ― handle_task](#84-仕事をして結果を残す--handle_task)
    - [8.5 画面は何度も聞きに来る ― check_task_status](#85-画面は何度も聞きに来る--check_task_status)
    - [8.6 できた Excel を渡す ― download_file](#86-できた-excel-を渡す--download_file)
    - [8.7 tasks.py の 19 の仕事](#87-taskspy-の-19-の仕事)
    - [8.8 Django-Q ではない](#88-django-q-ではない)
- [9. 共通の手順と一覧のページ分け](#9-共通の手順と一覧のページ分け)
    - [9.1 utils フォルダの 3 つのファイル](#91-utils-フォルダの-3-つのファイル)
    - [9.2 一覧のページ分け ― CustomPagination](#92-一覧のページ分け--custompagination)
    - [9.3 1 ページの件数は、どこで決まるか](#93-1-ページの件数はどこで決まるか)
- [10. 全体の設定（settings.py）](#10-全体の設定settingspy)
    - [10.1 秘密の設定と DEBUG](#101-秘密の設定と-debug)
    - [10.2 受け付ける住所（ALLOWED_HOSTS）](#102-受け付ける住所allowed_hosts)
    - [10.3 データの置き場](#103-データの置き場)
    - [10.4 ログインの覚え書きの設定](#104-ログインの覚え書きの設定)
    - [10.5 よそからの頼みと合言葉の設定](#105-よそからの頼みと合言葉の設定)
    - [10.6 画面の骨組みと部品の置き場](#106-画面の骨組みと部品の置き場)
    - [10.7 動いた記録（web_console.log）](#107-動いた記録web_consolelog)
    - [10.8 test_settings.py ― 自動の確かめの時だけの設定](#108-test_settingspy--自動の確かめの時だけの設定)
- [11. よくある直し](#11-よくある直し)
    - [11.1 窓口を 1 つ足す](#111-窓口を-1-つ足す)
    - [11.2 返す項目を足す](#112-返す項目を足す)
    - [11.3 表に列を足す](#113-表に列を足す)
    - [11.4 使ってよい範囲を変える](#114-使ってよい範囲を変える)
- [12. 困った時](#12-困った時)
    - [12.1 返事の番号から見当を付ける](#121-返事の番号から見当を付ける)
    - [12.2 動いた記録と管理者の画面を見る](#122-動いた記録と管理者の画面を見る)
    - [12.3 print の行き先](#123-print-の行き先)
    - [12.4 原因探しの順番](#124-原因探しの順番)

</div>

## 1. 裏側の道具とフォルダの地図

この巻は、業務工数システムの **裏側**（周りの人は「バックエンド」と呼びます）を引き継いだ人のための巻です。
裏側とは、画面からの頼みを受けて、中身を確かめ、計算し、データをしまったり出したりする部分です。
このアプリでは、`hozen_another/` と `kosu/` の 2 つのフォルダが裏側です。

画面側（ブラウザの中で動く部分。`frontend/` フォルダ）は 05 巻『画面側のしくみ』で、表の形とデータのしまい方は 08 巻『データのしまい方』で扱います。
Python の書き方は 06 巻『裏側を書く言葉（Python）』にあります。この巻で出てくる Python の書き方で分からない物があれば、06 巻に戻ってください。

<div class="box example" markdown="1">

この巻では、裏側を **役所** にたとえます。

- 役所の入口には **守衛の関所** がいくつも並んでいて、来た人は必ず全部を通ります
- 中に入ると **案内板（行き先の表）** があり、用事ごとに、どの窓口へ行くかが書いてあります
- 窓口では、まず **本人の確かめ** をして、その人がその窓口を **使ってよいか** を見ます
- 窓口の **担当者（窓口の処理）** が用事を片付けます
- 書類は **書式係（形の変換係）** が決まった書式に直し、**台帳（表）** に書き込みます
- 最後に、窓口から **返事** が渡されます

この巻の終わりまで、このたとえで話します。

</div>

### 1.1 Django と Django REST Framework

裏側は、**Django**（ジャンゴ。裏側を作るための、Python の道具一式の名前）で作られています。
道具一式（周りの人は「フレームワーク」と呼びます）とは、アプリの骨組みと、よく使う道具がそろった物です。
「頼みを受ける」「表を読み書きする」「ログインした人を覚えておく」といった、どのアプリにも要る事は、Django が最初から持っています。
このアプリのために書いたのは、「工数をどう計算するか」「だれに何を見せるか」といった、このアプリならではの所だけです。

もう 1 つ、**Django REST Framework**（窓口を作るための、Django に足す道具の名前）も使っています。
窓口（周りの人は「API」と呼びます）とは、画面側が裏側に頼みごとをする時の、住所ごとの受付です。このアプリの窓口の住所は、どれも `/api/` で始まります。

使っている版は、保管庫（周りの人は「リポジトリ」と呼びます）のいちばん上の `requirements.txt` に書いてあります。

| 道具 | `requirements.txt` の行 | この巻での役目 |
|---|---|---|
| Django | `Django==4.2.7` | 裏側の骨組み全部 |
| Django REST Framework | `djangorestframework==3.14.0` | 窓口・本人の確かめ・形の変換係 |
| django-environ | `django-environ==0.11.2` | 秘密の設定（`.env`）を読む |
| WhiteNoise | `whitenoise==6.6.0` | 画面側の部品のファイルを配る |
| django-cors-headers | `django-cors-headers==4.7.0` | よその窓口番号からの頼みの決まり |
| openpyxl | `openpyxl==3.1.2` | バックアップの Excel を作る・読む |
| psycopg2-binary | `psycopg2-binary==2.9.9` | PostgreSQL とつなぐ |
| gunicorn | `gunicorn==21.2.0` | 本番で裏側を動かす係（09 巻） |

<div class="box warn" markdown="1">

Django 4.2 は、作った所の手当て（安全の直し）の期間が終わっています。上げ方は [15 巻の D-8](./15_直すべき所と直し方.md#63-d-8-サポート安全の直しが終わった部品) にまとめてあります。

</div>

### 1.2 hozen_another/ と kosu/ の役割分担

Django では、裏側を **2 段** に分けて作ります。

| フォルダ | Django での呼び名 | 役目 | たとえ |
|---|---|---|---|
| `hozen_another/` | プロジェクト | 全体の設定。どのデータの置き場を使うか、どの関所を通すか、住所の入口はどこか | 役所の建物と、館内の決まり |
| `kosu/` | アプリ | このアプリの本体。表の形、窓口、確かめ、バックアップ | 建物の中の、工数の課 |

`hozen_another/settings.py` の中の「使う物の一覧」に `'kosu'` と書いてあるので、Django は立ち上がる時に `kosu/` を読み込みます。
フォルダの名前が `hozen_another`（保全の、もう 1 つの）なのは、作った時の名前のままだからです。名前を変えると、あちこちを直すことになるので、そのままにしておきます。

### 1.3 フォルダの地図

<figure class="fig"><img src="assets/fig/07-1.svg" alt="裏側のフォルダの地図。保管庫のいちばん上に manage.py・hozen_another/・frontend/・requirements.txt があり、kosu/ の中に urls.py・permissions.py・middleware/・views/・utils/・models.py・signals.py・tasks.py・migrations/・admin.py・apps.py・tests/ がある"><figcaption><b>図 7-1</b>裏側のフォルダの地図（緑＝頼みの通り道、青緑＝裏の仕掛け、黄＝データの形）</figcaption></figure>

ファイルを 1 つずつ見ていきます（行の数は、`0f85f3c` で数えた物です）。

<div class="folder" markdown="1">

`hozen_another/` ― 全体の設定

裏側全体の決まりを書いたファイルが入っています。

| ファイル | 行の数 | 役目 |
|---|---|---|
| `settings.py` | 351 | 全体の設定。データの置き場・関所の並び・ログインの覚え書き・動いた記録など（この巻の 10.） |
| `urls.py` | 48 | 住所の入口。`/api/` は `kosu/urls.py` へ、それ以外は画面の骨組みへ回す（この巻の 2.3） |
| `test_settings.py` | 71 | 自動の確かめの時だけ、`settings.py` の一部を差し替える（この巻の 10.8） |
| `wsgi.py` | 35 | 裏側を動かす係（`runserver` や本番の gunicorn）が最初に読む入口 |
| `asgi.py` | 34 | 別の動かし方のための入口。今は使っていない |
| `__init__.py` | 11 | このフォルダを Python の部品のまとまりとして扱わせるための、中身の無いファイル |

</div>

<div class="folder" markdown="1">

`kosu/` ― このアプリの本体

| ファイル・フォルダ | 行の数 | 役目 |
|---|---|---|
| `models.py` | 663 | 表の形の決まり（9 つの表。08 巻） |
| `urls.py` | 238 | 行き先の表。窓口の住所 85 か所と、窓口の処理の組（この巻の 3.） |
| `permissions.py` | 168 | 本人の確かめと、使ってよい範囲（この巻の 4.） |
| `views/` | 9 ファイル | 窓口の処理（7 つ）と形の変換係（1 つ）。下の表 |
| `utils/` | 3 ファイル | いくつもの窓口で使う、共通の手順（この巻の 9.） |
| `signals.py` | 643 | データが保存・削除された時に、操作履歴を自動で残す仕掛け（この巻の 7.） |
| `tasks.py` | 1529 | バックアップ・読み込み・期間を決めた削除の中身（この巻の 8.） |
| `middleware/` | 2 ファイル | このアプリで作った関所が 1 つ（`clear_session_middleware.py`） |
| `admin.py` | 79 | 管理サイト（`/admin/`）に出す表の一覧 |
| `apps.py` | 45 | `kosu` の立ち上げの時の設定。操作履歴の仕掛けを有効にする |
| `migrations/` | 14 ファイル | 表の形を変える手順書（`0001`〜`0013` の 13 個。08 巻） |
| `tests/` | 3 ファイル | 自動の確かめ（`test_backend.py`・`test_security.py`。12 巻） |
| `__init__.py` | 12 | 中身の無いファイル（上と同じ役目） |

</div>

<div class="folder" markdown="1">

`kosu/views/` ― 窓口の処理と形の変換係

画面からの頼みを受けて、返事を作るファイルです。できることごとに分かれています。

| ファイル | 行の数 | 中身 | 窓口の処理の数 |
|---|---|---|---|
| `main_views.py` | 1242 | ログイン・ログアウト・ヘルプ・各メニュー・管理者の画面・画面の骨組みを返す手順 | 23 |
| `kosu_views.py` | 1766 | 工数の入力・一覧・編集・削除・休憩・勤務の暦・集計 | 17 |
| `def_views.py` | 686 | 工数区分定義と、作業詳細の選択肢 | 10 |
| `member_views.py` | 304 | 人員の一覧・登録・編集・削除（この巻の 5.） | 4 |
| `team_views.py` | 760 | 班員の登録・入力状況・残業・Excel 出し | 9 |
| `inquiry_views.py` | 522 | 問い合わせの一覧・登録・中身・編集・回答 | 4 |
| `asynchronous_views.py` | 515 | バックアップなどの裏で動く仕事の入口（この巻の 8.） | 3 |
| `serializers.py` | 160 | 形の変換係 9 つ（この巻の 6.） | ― |
| `__init__.py` | 12 | 中身の無いファイル | ― |

`main_views.py` の 23 には、`/api/` の外で使う 2 つ（画面の骨組みを返す `react_view` と、`/manifest.json` を返す `manifest`）が入っています。`kosu/urls.py` に並ぶ窓口の処理は、それを除いた 67 です（この巻の 3.1）。

</div>

<div class="folder" markdown="1">

`kosu/utils/` と `kosu/middleware/` ― 共通の手順と関所

| ファイル | 行の数 | 中身 |
|---|---|---|
| `utils/kosu_utils.py` | 861 | 工数の計算（5 分刻み 288 こまの文字の並び・休憩時間・入力 OK／NG の判定など） |
| `utils/main_utils.py` | 221 | 一覧のページ分け・管理者設定を 1 件返す・休憩時間の初めの値など |
| `utils/team_utils.py` | 211 | 班員の入力状況を Excel のシートに書く・班員の番号の並び |
| `middleware/clear_session_middleware.py` | 80 | 今の頼みを控えておく関所（名前は「消す」だが、ログインの覚え書きは消さない） |

</div>

いちばん上には、もう 1 つ大事なファイルがあります。

### 1.4 manage.py ― 裏側に命令する入口

`manage.py` は、裏側に命令（周りの人は「コマンド」と呼びます）を出す時の入口です。文字で命令する画面（周りの人は「ターミナル」と呼びます）で `python manage.py ○○` と打つと、Django が `○○` の仕事をします。

<div class="code-title">manage.py（39〜54 行目）</div>

```python
def main():
    """Run administrative tasks."""
    # 使用する設定ファイルを指定する（環境変数が既にあればそちらを優先。--settings 指定でも上書きされる）
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hozen_another.settings')
    try:
        # Django のコマンド実行用関数を読み込む
        from django.core.management import execute_from_command_line
    # 読み込めない場合は、原因（インストール漏れ・仮想環境の有効化忘れ）を案内するエラーを出す
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # 引数に応じたコマンド（runserver / migrate など）を実行する
    execute_from_command_line(sys.argv)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hozen_another.settings')` | 「全体の設定は `hozen_another/settings.py` を使う」と決める。`--settings=…` を付けると、別の設定に差し替えられる |
| `from django.core.management import execute_from_command_line` | Django の、命令を受け付ける手順を借りてくる |
| `except ImportError as exc:` | Django が入っていない（または、手元の Python の部屋に入り忘れた）時に、分かりやすい言葉で止まる |
| `execute_from_command_line(sys.argv)` | 打った命令の残り（`runserver` など）を Django に渡す |

</div>

よく使う命令は、次の 4 つです。どれも保管庫のいちばん上（`manage.py` がある所）で打ちます。手元で動かすまでの準備は 01 巻『自分のパソコンで動かす』にあります。

| 命令 | すること |
|---|---|
| `python manage.py runserver` | 手元で裏側を立ち上げる（`http://localhost:8000/`。01 巻） |
| `python manage.py makemigrations` | `models.py` の変更から、表の形を変える手順書を作る（08 巻） |
| `python manage.py migrate` | 手順書を、データの置き場に当てる（08 巻） |
| `python manage.py test kosu --settings=hozen_another.test_settings` | 裏側の自動の確かめを全部流す（350 個。12 巻） |

## 2. 頼みの流れ

この節が、この巻でいちばん大事な所です。
画面で「人員一覧」を開いた時に、裏側で何が起きているかを、順にたどります。

### 2.1 頼みが通る 8 つの場所

<figure class="fig"><img src="assets/fig/07-2.svg" alt="頼みの流れ。1 ブラウザ、2 関所 10 個、3 行き先の表 2 枚、4 本人の確かめと使ってよい範囲、5 窓口の処理、6 形の変換係、7 表の形の決まり と順に下へ進み、7 からデータの置き場へ読み書きする。返事は 5 の窓口の処理が作って、ブラウザへ戻る"><figcaption><b>図 7-2</b>人員一覧を開いた時の頼みの流れ</figcaption></figure>

<div class="steps" markdown="1">

1. **ブラウザ（画面側）** が、`GET /api/member_list/` という頼み（周りの人は「リクエスト」と呼びます）を送ります。`GET` は「見せて」という頼み方です。ブラウザの覚え書き（周りの人は「Cookie」と呼びます）も一緒に送られます。
2. **関所**（周りの人は「ミドルウェア」と呼びます）を、`settings.py` に書いた順に 10 個通ります。ログインの覚え書きを読めるようにする関所も、この中にあります。
3. **行き先の表**（周りの人は「ルーティング」と呼びます）を 2 枚たどります。`hozen_another/urls.py` で「`/api/` で始まるから `kosu/urls.py` へ」、`kosu/urls.py` で「`member_list/` だから `MemberList` へ」と決まります。
4. **本人の確かめ**（周りの人は「認証」と呼びます）と **使ってよい範囲**（周りの人は「権限」と呼びます）を `kosu/permissions.py` が見ます。だめなら、ここで 401 か 403 の返事になり、窓口の処理まで進みません。
5. **窓口の処理**（周りの人は「ビュー」と呼びます）の `MemberList` が、人員を並べ、絞り込み、1 ページ分を切り出します。
6. **形の変換係**（周りの人は「シリアライザ」と呼びます）の `MemberSerializer` が、表の行を、やり取り用の文字の形に直します。
7. **表の形の決まり**（周りの人は「モデル」と呼びます）の `member` を通して、データの置き場（周りの人は「データベース」と呼びます。このアプリは PostgreSQL）から人員を読みます。
8. **返事**（周りの人は「レスポンス」と呼びます）が、関所を逆の順に通って、ブラウザへ戻ります。返事には、データと、うまくいったかを表す **返事の番号**（周りの人は「ステータスコード」と呼びます）が入っています。

</div>

返事のデータは、文字で書いたデータの形（周りの人は「JSON」と呼びます）です。`{"名前": 値}` のように、名前と値の組を並べた書き方です。

<div class="box point" markdown="1">

**どの頼みも、必ずこの順に通ります。** 何かがおかしい時は、「どこまで進んで、どこで止まったか」を考えると、見るファイルが決まります。
401・403 なら 4 の `permissions.py`、400・404 なら 5 の窓口の処理、データの中身がおかしいなら 6・7 です（この巻の 12.）。

</div>

### 2.2 関所 ― MIDDLEWARE を上から順に

関所は、どの頼みも、窓口の処理の前と後に必ず通る、共通の手順です。並びは `settings.py` の `MIDDLEWARE` に書いてあります。

<div class="code-title">hozen_another/settings.py（80〜103 行目）</div>

```python
# ミドルウェア: すべてのリクエスト/レスポンスに対して、上から順に実行される共通処理
#   （レスポンスを返すときは下から順に戻っていく）
MIDDLEWARE = [
    # CORS（別オリジンからのアクセス許可）のヘッダーを付ける。レスポンスを作る他の処理より前に置く必要がある
    'corsheaders.middleware.CorsMiddleware',
    # セキュリティ関連のヘッダーを付ける
    'django.middleware.security.SecurityMiddleware',
    # セッションを読み書きできるようにする（request.session が使えるようになる）
    'django.contrib.sessions.middleware.SessionMiddleware',
    # URL末尾の「/」の補完など、共通的な処理
    'django.middleware.common.CommonMiddleware',
    # CSRF（なりすまし送信）対策のトークン確認
    'django.middleware.csrf.CsrfViewMiddleware',
    # Django 標準ユーザーの認証（管理サイト用。API の認証は REST_FRAMEWORK の設定で別に行う）
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    # 一時メッセージ（admin 用）
    'django.contrib.messages.middleware.MessageMiddleware',
    # 他サイトの iframe 内に表示されることを防ぐ（クリックジャッキング対策）
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    # WhiteNoise: 静的ファイル（/static/〜）を URL の振り分けより前に直接返す
    'whitenoise.middleware.WhiteNoiseMiddleware',
    # 処理中のリクエストを保存し、signals.py（操作履歴の記録）から参照できるようにする独自ミドルウェア
    'kosu.middleware.clear_session_middleware.CurrentRequestMiddleware',
]
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `MIDDLEWARE = [ … ]` | 関所の並び（並び＝周りの人は「リスト」と呼ぶ、値を順に並べた物）。上から順に通る |
| `'corsheaders.middleware.CorsMiddleware'` | 「`corsheaders` という部品の、`middleware` の中の `CorsMiddleware`」という意味の、置き場所の書き方 |
| `'kosu.middleware.clear_session_middleware.CurrentRequestMiddleware'` | このアプリで作った関所。`kosu/middleware/clear_session_middleware.py` の中にある |

</div>

10 個の関所が何をしているかを、一言ずつ書きます。

| 順番 | 関所 | 何をする関所か | 出どころ |
|---|---|---|---|
| 1 | `CorsMiddleware` | よその住所（窓口番号の違う画面など）からの頼みを受けてよいかの札を、返事に付ける | 借りてきた部品 |
| 2 | `SecurityMiddleware` | 安全のための決まった札を、返事に付ける | Django |
| 3 | `SessionMiddleware` | ログインの覚え書きを、窓口の処理から読み書きできるようにする | Django |
| 4 | `CommonMiddleware` | 住所の形を整えるなど、共通の手当てをする | Django |
| 5 | `CsrfViewMiddleware` | 合言葉の確かめ。ただし `/api/` の窓口は、代わりに `permissions.py` が確かめる（この巻の 4.3） | Django |
| 6 | `AuthenticationMiddleware` | 管理サイトの本人の確かめ（窓口の本人の確かめは別。この巻の 4.） | Django |
| 7 | `MessageMiddleware` | 管理サイトで「保存しました」などの、一時的なお知らせを出す | Django |
| 8 | `XFrameOptionsMiddleware` | よそのページの枠の中に、このアプリの画面を出させない | Django |
| 9 | `WhiteNoiseMiddleware` | `/static/` で始まる住所（画面側の部品のファイル）なら、窓口まで行かずにその場でファイルを返す | 借りてきた部品 |
| 10 | `CurrentRequestMiddleware` | 今の頼みを控えに置いておく。操作履歴に「だれが変えたか」を書くため（この巻の 7.） | このアプリ |

<figure class="fig"><img src="assets/fig/07-3.svg" alt="関所の並び。1 CorsMiddleware から 10 CurrentRequestMiddleware までが上から下に並び、その下に行き先の表と窓口の処理がある。頼みは上から、返事は下から通る"><figcaption><b>図 7-3</b>関所の並び。頼みは上から下へ、返事は下から上へ通る</figcaption></figure>

<div class="box memo" markdown="1">

ログインの覚え書き（周りの人は「セッション」と呼びます）とは、ログインした人がだれかを、裏側が覚えておく物です。中身はデータの置き場の `django_session` という表にしまわれ、ブラウザには、その覚え書きの番号だけがブラウザの覚え書きとして渡されます。
3 番の関所より前の関所は、まだ覚え書きを読めません。並びを入れかえると動かなくなる物があるので、関所の並びは変えないでください。

</div>

### 2.3 行き先の表を 2 枚たどる

関所を通った頼みは、行き先の表へ進みます。1 枚目は `hozen_another/urls.py` です。`settings.py` の `ROOT_URLCONF = 'hozen_another.urls'` で、ここが入口と決めてあります。

<div class="code-title">hozen_another/urls.py（31〜42 行目）</div>

```python
urlpatterns = [
  path('admin/', admin.site.urls),  # Django 標準の管理サイト（/admin/）。下の React 用パターンより先に判定する
  # '/api/' で始まるURLを kosu/urls.py へ振り分ける（例: /api/login/ → kosu/urls.py の 'login/'）
  path('api/', include('kosu.urls')),  # '/api' パターンの処理（フロントエンドの API 呼び出しはすべてこちら）
  path('manifest.json', manifest),  # manifest.jsonへの対応（アプリ名・起動URL・テーマ色などをJSONで返す）
  # 上記のどれにも一致しないURLは、すべて React の画面（frontend/build/index.html）を返す
  #   正規表現 ^(?!admin).*$ : 「admin で始まらない」任意の文字列に一致する
  #   （(?!admin) は「直後が admin ではない」という条件だけを確認する書き方）
  #   例: /kosu-list や /member-update/123 → index.html を返し、React Router が画面を表示する
  #   ※/api/ の下に存在しないURLもここに一致するため、404 ではなく index.html が返る
  re_path(r'^(?!admin).*$', react_view),  # adminを除外してReactのビューに対応
]
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `urlpatterns = [ … ]` | 住所と行き先の組の並び。**上から順に** 比べて、最初に合った所へ回す |
| `path('admin/', admin.site.urls)` | `/admin/` で始まる住所は、Django の管理サイトへ |
| `path('api/', include('kosu.urls'))` | `/api/` で始まる住所は、残りの部分を持って `kosu/urls.py` の表へ。例: `/api/member_list/` は `member_list/` として 2 枚目の表で探す |
| `path('manifest.json', manifest)` | `/manifest.json` は、アプリの名前や色を返す手順へ |
| `re_path(r'^(?!admin).*$', react_view)` | 上のどれにも合わず、`admin` で始まらない住所は、**全部** 画面の骨組み（`index.html`）を返す手順へ（この巻の 3.4） |

</div>

2 枚目は `kosu/urls.py` です。人員の所を見てみます。

<div class="code-title">kosu/urls.py（121〜132 行目）</div>

```python
  # ---------- 人員（member_views.py） ----------
  # GET /api/member_menu/ : 人員メニュー画面の表示データ（権限ありのみ）→ MemberMenu（main_views.py）
  path('member_menu/', main_views.MemberMenu.as_view(), name='member_menu'),
  # GET /api/member_list/ : 人員一覧（権限ありのみ）→ MemberList
  path('member_list/', member_views.MemberList.as_view(), name='member_list'),
  # GET/POST /api/member_new/ : ログイン者情報の取得 / 人員の新規登録（権限ありのみ）→ MemberNew
  path('member_new/', member_views.MemberNew.as_view(), name='member_new'),
  # GET/PUT /api/member_update/<従業員番号>/ : 人員1件の取得 / 更新（権限ありのみ）→ MemberUpdate
  #   ※pk は主キーのIDではなく従業員番号
  path('member_update/<int:pk>/', member_views.MemberUpdate.as_view(), name='member_update'),
  # DELETE /api/member_delete/<従業員番号>/ : 人員1件の削除（権限ありのみ）→ MemberDelete
  path('member_delete/<int:pk>/', member_views.MemberDelete.as_view(), name='member_delete'),
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `path('member_list/', … )` | 住所 `member_list/`（本当の住所は、1 枚目の `api/` と合わせて `/api/member_list/`） |
| `member_views.MemberList` | 行き先は `kosu/views/member_views.py` の `MemberList` という設計図（周りの人は「クラス」と呼びます） |
| `.as_view()` | 設計図を「頼みを受け取れる手順」に変える、決まった書き方。設計図で書いた窓口の処理には必ず付ける |
| `name='member_list'` | この住所の呼び名。ふだんは使わないが、バックアップの窓口は、この呼び名で仕事を選ぶ（この巻の 8.2） |
| `'member_update/<int:pk>/'` | 住所の一部を数として受け取る。`/api/member_update/12345/` なら、窓口の処理に `pk=12345` が渡る |

</div>

<div class="box warn" markdown="1">

人員の住所の `<int:pk>` は **従業員番号** です（表の中の通し番号（ID）ではありません）。工数・問い合わせ・管理者の住所の `<int:pk>` は、その表の通し番号です。住所によって違うので、注意してください。

</div>

### 2.4 本人の確かめと使ってよい範囲の初めの決まり

行き先が決まると、窓口の処理が動く前に、Django REST Framework が本人の確かめと使ってよい範囲を見ます。
何も書いていない窓口にかかる「初めの決まり」は、`settings.py` の `REST_FRAMEWORK` に書いてあります。

<div class="code-title">hozen_another/settings.py（144〜146 行目）</div>

```python
    'DEFAULT_AUTHENTICATION_CLASSES': ['kosu.permissions.LoginNoAuthentication'],  # だれがログインしているか
    'DEFAULT_PERMISSION_CLASSES': ['kosu.permissions.IsLoggedIn'],                 # 最初から全部の API でログインが要る
    'UNAUTHENTICATED_USER': None,                                                 # ログインしていない時の request.user は None
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `'DEFAULT_AUTHENTICATION_CLASSES'` | だれが頼んできたかを、`kosu/permissions.py` の `LoginNoAuthentication` で確かめる |
| `'DEFAULT_PERMISSION_CLASSES'` | 何も書いていない窓口は、`IsLoggedIn`（ログインしている人だけ）にする |
| `'UNAUTHENTICATED_USER': None` | ログインしていない時、「頼んできた人」は空（`None`）にしておく |

</div>

つまり、このアプリの窓口は **最初から全部、ログインが要ります**。ログインしなくても使える窓口（ログイン・ログアウト・ヘルプ）だけ、窓口の側で外してあります。詳しくはこの巻の 4. で読みます。

### 2.5 窓口の処理から返事まで

確かめを通ると、窓口の処理の手順のまとまり（周りの人は「関数」「メソッド」と呼びます）が呼ばれます。頼み方ごとに、決まった名前の手順が呼ばれます。

| 頼み方 | 意味 | 呼ばれる手順 | このアプリでの使い方 |
|---|---|---|---|
| `GET` | 見せて | `get` | 一覧・1 件の中身・画面の初めの中身 |
| `POST` | 新しく作って・これをして | `post` | 登録・ログイン・覚え書きに入れる・バックアップを始める |
| `PUT` | 直して | `put` | 1 件をまるごと直す |
| `DELETE` | 消して | `delete` | 1 件を消す |

窓口の処理は、表の形の決まりを通してデータを読み書きし、形の変換係で返事の形に直して、`Response(…)` で返事を返します。
人員の窓口を、この巻の 5. で 1 行ずつ読みます。

## 3. 行き先の表 ― 窓口は 85 か所

ここでは、`kosu/urls.py` に並ぶ窓口を、全部見渡します。直す時に「この画面は、どの窓口を使っているか」「この窓口の処理は、どのファイルにあるか」を探すための節です。

### 3.1 数え方

`kosu/urls.py` の中で、`path(` で始まる行が 1 つの窓口です。数えると **85 行** あります。住所はどれも、1 枚目の表の `api/` が前に付くので、`/api/` で始まります。

85 のうち 19 は、データ管理（バックアップ・読み込み・期間を決めた削除）の住所で、どれも同じ `asynchronous_views.backup` に回ります（この巻の 8.2）。
ですから、窓口の処理の数は **67**（85 − 19 ＋ 1）です。

<div class="box tip" markdown="1">

窓口の数は、自分でも数えられます。VS Code で `kosu/urls.py` を開き、<kbd>Ctrl</kbd> + <kbd>F</kbd> で `  path(`（前に空白 2 つ）を探すと、右上に「1/85」のように数が出ます。窓口を足したり消したりした時の確かめに使えます。

</div>

### 3.2 できることごとの数

| できること | 窓口の数 | 窓口の処理のファイル | 使ってよい人 |
|---|---|---|---|
| ログイン・ヘルプ・メニュー | 6 | `main_views.py` | だれでも（4）・ログインした人（2） |
| 工数 | 17 | `kosu_views.py` | ログインした人 |
| 工数区分定義・作業詳細の選択肢 | 11 | `def_views.py`（メニューだけ `main_views.py`） | 見るのはログインした人・直すのは管理者 |
| 人員 | 5 | `member_views.py`（メニューだけ `main_views.py`） | 「権限」のある人 |
| 班員 | 10 | `team_views.py`（メニューだけ `main_views.py`） | 「権限」のある人 |
| 問い合わせ | 5 | `inquiry_views.py`（メニューだけ `main_views.py`） | ログインした人 |
| 管理者 | 5 | `main_views.py` | 管理者 |
| 記録の閲覧 | 5 | `main_views.py` | 管理者 |
| データ管理（バックアップなど） | 21 | `asynchronous_views.py` | 管理者 |
| 合わせて | 85 | | |

「権限」と「管理者」は、人員の画面にある 2 つの印（人員の表の `authority` と `administrator` の列）のことです。どちらも、この巻の 4.5 で読みます。

### 3.3 窓口の一覧

住所は `/api/` の後ろだけを書きます。「すること」の「A ／ B」は、`GET`（見せて）で A、`POST`・`PUT`・`DELETE`（作って・直して・消して）で B をする、という意味です（頼み方は、この巻の 2.5）。
「覚え書きに入れる」は、選んだ日などを、ログインの覚え書きにしまっておくことです。次に開いた画面が、その値を使います。

#### ログイン・ヘルプ・メニューの窓口

| 住所 | すること | 窓口の処理 | 使ってよい人 |
|---|---|---|---|
| `login/` | ログインする | `Login` | だれでも |
| `logout/` | ログアウトする | `Logout` | だれでも |
| `help/` | ヘルプ画面から、データを初めの状態に戻す | `Help` | だれでも（暗証が要る） |
| `help_pass/` | ヘルプ画面の暗証を確かめる | `HelpPass` | だれでも |
| `main_menu/` | メインメニューの中身 | `Menu` | ログインした人 |
| `kosu_menu/` | 工数メニューの中身 | `KosuMenu` | ログインした人 |

#### 工数の窓口

全部 `kosu_views.py` にあり、使えるのはログインした人です。どれも、ログインした本人の工数だけを扱います。

| 住所 | すること | 窓口の処理 |
|---|---|---|
| `kosu_new/` | 工数入力の画面の中身 ／ 工数を書く | `KosuNew` |
| `set_day/` | 選んだ就業日を覚え書きに入れる | `SetDay` |
| `over_time/` | 残業時間を書く | `OverTime` |
| `kosu_list/` | 自分の工数の一覧 | `KosuList` |
| `kosu_update/<番号>/` | 工数 1 件を見る ／ 直す | `KosuUpdate` |
| `kosu_calendar/` | 勤務入力（月の暦）の中身 | `KosuCalendar` |
| `kosu_calendar_change/` | 暦に出す年・月を覚え書きに入れる | `KosuCalendarChange` |
| `kosu_work_write/` | 就業形態・直をまとめて書く | `KosuWorkWrite` |
| `work_default/` | 就業形態の空いた日に、初めの値を入れる | `WorkDefault` |
| `tyoku_default/` | 直の空いた日に、初めの値を入れる | `TyokuDefault` |
| `kosu_link/` | 暦で押した日を覚え書きに入れる | `KosuLink` |
| `day_update/` | 工数の就業日を変える | `DayUpdate` |
| `item_delete/` | 選んだ時間帯の工数を消す | `ItemDlete` |
| `kosu_delete/<番号>/` | 工数 1 件を消す | `KosuDelete` |
| `today_break_time/` | その日だけの休憩時間 | `TodayBreakTime` |
| `break_time/` | 直ごとの休憩時間の初めの値 | `BreakTime` |
| `kosu_total/` | 工数集計 | `KosuTotal` |

`ItemDlete` は、`Delete` の `e` が 1 つ抜けた名前のまま使われています。名前を直す時は、`kosu/urls.py` と `kosu_views.py` の両方を直します。

#### 工数区分定義・作業詳細の選択肢の窓口

`def_menu/` だけ `main_views.py`、ほかは `def_views.py` です。

| 住所 | すること | 窓口の処理 | 使ってよい人 |
|---|---|---|---|
| `def_menu/` | 工数区分定義メニューの中身 | `DefMenu` | ログインした人 |
| `def_new/` | 定義を新しく作る | `DefNew` | 管理者 |
| `def_list/` | 定義の一覧 | `DefList` | 管理者 |
| `def_update/<番号>/` | 定義 1 件を見る ／ 直す | `DefUpdate` | 管理者 |
| `def_delete/<番号>/` | 定義 1 件を消す | `DefDelete` | 管理者 |
| `def_ver/` | 定義 Ver の選択肢 ／ 切り替え | `DefVer` | ログインした人 |
| `def_search/` | 選んでいる定義 Ver の中身 | `DefSearch` | ログインした人 |
| `def_detail_new/` | 作業詳細の選択肢を作る | `DefDetailNew` | 管理者 |
| `def_detail_list/` | 選択肢の一覧 | `DefDetailList` | 管理者 |
| `def_detail_update/<番号>/` | 選択肢 1 件を見る ／ 直す | `DefDetailUpdate` | 管理者 |
| `def_detail_delete/<番号>/` | 選択肢 1 件を消す | `DefDetailDelete` | 管理者 |

#### 人員の窓口

使えるのは「権限」のある人です。`member_menu/` だけ `main_views.py`、ほかは `member_views.py` です。

| 住所 | すること | 窓口の処理 |
|---|---|---|
| `member_menu/` | 人員メニューの中身 | `MemberMenu` |
| `member_list/` | 人員の一覧 | `MemberList` |
| `member_new/` | 自分の人員データ ／ 人員を登録する | `MemberNew` |
| `member_update/<従業員番号>/` | 人員 1 人を見る ／ 直す | `MemberUpdate` |
| `member_delete/<従業員番号>/` | 人員 1 人を消す | `MemberDelete` |

#### 班員の窓口

使えるのは「権限」のある人です。`team_menu/` だけ `main_views.py`、ほかは `team_views.py` です。

| 住所 | すること | 窓口の処理 |
|---|---|---|
| `team_menu/` | 班員メニューの中身（工数の入っていない班員のお知らせ） | `TeamMenu` |
| `team_new/` | 自分の班の班員を見る ／ 登録する | `TeamNew` |
| `team_list/` | 班員の工数の一覧 | `TeamList` |
| `team_detail/<番号>/` | 班員の工数 1 件の中身 | `TeamDetail` |
| `team_calendar/` | 班員の入力状況（週ごと） ／ 出す日を変える | `TeamCalendar` |
| `team_calendar_week_jump/` | 出す週を前後に動かす | `TeamCalendarWeekJump` |
| `team_export/` | 入力状況を Excel で出す | `TeamExport` |
| `team_overtime/` | 班員の残業（月ごと） ／ 出す月を変える | `TeamOverTime` |
| `team_view/` | ショップごとの入力状況 ／ 出す月を変える | `TeamView` |
| `team_shop_select/` | 出すショップを覚え書きに入れる | `TeamShopSelect` |

#### 問い合わせの窓口

使えるのはログインした人です。1 件を直す・消す・答えるのは、窓口の処理の中で、さらに確かめています（この巻の 4.6）。`inquir_menu/` だけ `main_views.py`、ほかは `inquiry_views.py` です。

| 住所 | すること | 窓口の処理 |
|---|---|---|
| `inquir_menu/` | 問い合わせメニューの中身 | `InquirMenu` |
| `inquir_new/` | 問い合わせを登録する | `InquirNew` |
| `inquir_list/` | 問い合わせの一覧 | `InquirList` |
| `inquir_detail/<番号>/` | 1 件の中身 | `InquirDetail` |
| `inquir_update/<番号>/` | 1 件を見る ／ 直す・答える・消す | `InquirUpdate` |

#### 管理者の窓口と、記録の閲覧の窓口

全部 `main_views.py` にあり、使えるのは管理者です。上の 5 つが管理者、下の 5 つが記録の閲覧です。

| 住所 | すること | 窓口の処理 |
|---|---|---|
| `manager_menu/` | 管理者メニューの中身 | `AdministratorMenu` |
| `manager_update/` | 管理者設定（一覧表示項目数・問い合わせ担当者など）を見る ／ 直す | `AdministratorUpdate` |
| `manager_loading/` | データ管理の画面の中身 | `AdministratorLoading` |
| `manager_kosu/` | 全員の工数の一覧 | `AdministratorKosuList` |
| `manager_kosu_update/<番号>/` | 工数 1 件を見る ／ 直す・消す | `AdministratorKosuUpdate` |
| `manager_task/` | 裏で動いた仕事の記録の一覧 | `AdministratorTaskList` |
| `manager_task_detail/<番号>/` | 1 件を見る ／ 消す | `AdministratorTaskDetail` |
| `manager_history/` | 操作履歴の一覧 | `AdministratorHistoryList` |
| `manager_history_detail/<番号>/` | 1 件を見る ／ 消す | `AdministratorHistoryDetail` |
| `web_console_log/` | 動いた記録 `web_console.log` の中身 | `WebConsoleLogView` |

#### データ管理の窓口

全部 `asynchronous_views.py` にあり、使えるのは管理者です。バックアップ・読み込み・削除は、どれも `POST` で、同じ `backup` に回ります。

| データ | バックアップ | 読み込み（元に戻す） | 期間を決めて消す |
|---|---|---|---|
| 工数データ | `kosu_backup/`（期間を決める） | `kosu_load/` | `kosu_delet/` |
| 工数区分定義 | `def_backup/` | `def_load/` | ― |
| 作業詳細の選択肢 | `choice_backup/` | `choice_load/` | ― |
| 人員 | `member_backup/` | `member_load/` | ― |
| 班員 | `team_backup/` | `team_load/` | ― |
| 問い合わせ | `inquiry_backup/` | `inquiry_load/` | ― |
| 管理者設定 | `setting_backup/` | `setting_load/` | ― |
| 裏で動いた仕事の記録 | `AsyncTask_backup/`（期間を決める） | ― | `AsyncTask_delet/` |
| 操作履歴 | `History_backup/`（期間を決める） | ― | `History_delet/` |

9 つのバックアップ・7 つの読み込み・3 つの削除で 19 です。消す住所は `delete` ではなく `delet` と綴られています。
このほかに、進み具合を聞く `check_backup_status`（`GET`）と、できた Excel を受け取る `download_backup`（`GET`）があります。この 2 つだけは、**住所の最後に `/` がありません**。合わせて 21 です。

### 3.4 /api/ 以外の住所は画面の骨組みを返す

`/api/` で始まらない住所（`/` や `/kosu-list` や `/member-update/12345` など）は、1 枚目の表のいちばん下の `re_path` に合い、全部 `react_view` に回ります。

<div class="code-title">kosu/views/main_views.py（109〜111 行目）</div>

```python
@ensure_csrf_cookie  # 画面を開いた時に、CSRF トークンの Cookie（csrftoken）を渡しておく
def react_view(request):
  return render(request, 'index.html')
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `@ensure_csrf_cookie` | 返事に、合言葉の入ったブラウザの覚え書き（`csrftoken`）を必ず付ける。画面は、書き込みの時にこれを使う（この巻の 4.3） |
| `def react_view(request):` | 画面の骨組みを返す手順。材料（周りの人は「引数」と呼びます）の `request` には、届いた頼みの中身が入っている |
| `return render(request, 'index.html')` | 画面側の組み立ての結果の `frontend/build/index.html` を返す |

</div>

`index.html` を受け取ったブラウザは、画面側の部品のファイル（`/static/…`）を読み込み、住所を見て、どの画面を出すかを画面側で決めます（05 巻『画面側のしくみ（React）』）。
つまり、裏側が返すのは「どの画面でも同じ骨組み」で、画面の切り替えは画面側の仕事です。

<div class="box warn" markdown="1">

**`/api/` の住所を打ち間違えても、「見つからない（404）」にはなりません。** `/api/` の表に無い住所は、1 枚目の表に戻って `re_path` に合うので、`index.html` が「うまくいった（200）」で返ります。
住所の最後の `/` を忘れた時も同じです。手元で、ログインしていないまま `/api/member_list/` を開くと 401 ですが、`/api/member_list`（最後の `/` が無い）を開くと、画面の骨組みが 200 で返ってきます。
窓口を足した時に「返事が文字で書いたデータの形ではなく、画面の骨組みが返ってくる」なら、まず住所の綴りと最後の `/` を見てください。

</div>

### 3.5 管理サイト（/admin/）と、そのほかの住所

`/admin/` は、Django に最初から付いている **管理サイト**（周りの人は「Django admin」と呼びます）です。表の中身を、ブラウザから直接見たり直したりできます。
どの表を出すかは `kosu/admin.py` に書いてあり、9 つの表が全部出ます。問い合わせ・裏で動いた仕事の記録・操作履歴は、日時の列だけを「見るだけ」にしています。

管理サイトに入る人は、人員の表の人ではなく、Django が別に持っている利用者の表の人です。`python manage.py createsuperuser` という命令で作ります。本番に管理サイトの利用者がいるかどうかは、前任者に確かめてください。

<div class="box danger" markdown="1">

管理サイトでは、本番の表の行を、確かめの窓なしに直したり消したりできます。窓口の処理の中の確かめ（従業員番号が重ならないか、など）も通りません。本番の管理サイトで直す前には、必ずデータ管理の画面でバックアップを取ってください。

</div>

そのほかの住所は、次のとおりです。

| 住所 | 行き先 | いつ使えるか |
|---|---|---|
| `/manifest.json` | `main_views.py` の `manifest`。アプリの名前「業務工数システム」や色を返す（スマートフォンのホーム画面に置く時に使われる） | いつも |
| `/static/…` | 画面側の部品のファイル。9 番の関所の WhiteNoise が、行き先の表より前に返す | いつも |
| `/api/media/…` | バックアップの Excel の置き場（`media/`）のファイル | `DEBUG` が `True`（手元）の時だけ |

## 4. 本人の確かめと使ってよい範囲

この節では、`kosu/permissions.py` を読みます。「だれが頼んできたか」と「その人がその窓口を使ってよいか」を決める、168 行の小さなファイルです。

### 4.1 permissions.py の 4 つの設計図

| 設計図 | 種類 | すること | 使われ方 |
|---|---|---|---|
| `LoginNoAuthentication` | 本人の確かめ | ログインの覚え書きの従業員番号から、人員を探す。書き込みなら合言葉も確かめる | 全部の窓口（`settings.py` の初めの決まり） |
| `IsLoggedIn` | 使ってよい範囲 | ログインしていればよい | 何も書いていない窓口（初めの決まり） |
| `HasAuthority` | 使ってよい範囲 | ログインしていて、人員の「権限」が付いている | 人員・班員の窓口 |
| `IsAdministrator` | 使ってよい範囲 | ログインしていて、人員の「管理者」が付いている | 管理者・定義を直す・データ管理の窓口 |

<figure class="fig"><img src="assets/fig/07-4.svg" alt="401 と 403 の決まり方。1 本人の確かめで人員が見つかったら 2 合言葉の確かめ。合わなければ 403。見つからない時と合っている時は 3 使ってよい範囲へ進み、ログインしていなければ 401、範囲の外なら 403、通ってよければ 4 窓口の処理へ進む"><figcaption><b>図 7-4</b>401 と 403 は、窓口の処理より前に決まる</figcaption></figure>

### 4.2 ログインの覚え書きから本人を探す

ログインに成功すると、ログインの覚え書きに `login_No`（従業員番号）が入ります（この巻の 4.7）。そのあとの頼みでは、毎回 `LoginNoAuthentication` の `authenticate` が、その番号から人員を探します。

<div class="code-title">kosu/permissions.py（59〜71 行目）</div>

```python
  def authenticate(self, request):
    # DRF の Request の中にある Django 本来のリクエスト（_request）からセッションを読み、
    # ログイン時に保存した従業員番号（login_No）を取り出す
    login_no = request._request.session.get('login_No')
    if not login_no:
      return None                      # ログインしていない → request.user は None
    # 従業員番号が一致する人員データを1件取得（見つからなければ None）
    login_member = member.objects.filter(employee_no=login_no).first()
    if login_member is None:
      return None                      # 人員から消された人 → ログインしていない扱い
    self.enforce_csrf(request)         # ログイン中の人の書き込みは、CSRF トークンも確かめる
    # (ユーザー, 認証情報) の形で返す。認証情報は使わないので None
    return (login_member, None)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `request._request.session.get('login_No')` | ログインの覚え書きから `login_No` を読む。無ければ空（`None`） |
| `if not login_no: return None` | 番号が無い＝ログインしていない。「だれでもない」と答える |
| `member.objects.filter(employee_no=login_no).first()` | 人員の表から、その従業員番号の人を 1 人探す。いなければ空 |
| `if login_member is None: return None` | ログインした後で人員から消された人も、「だれでもない」にする |
| `self.enforce_csrf(request)` | 人が見つかったら、合言葉も確かめる（次の 4.3） |
| `return (login_member, None)` | 見つかった人を返す。窓口の処理の中では `request.user` として使える |

</div>

窓口の処理の中で `request.user` と書いてあれば、それは **ログインしている人の、人員の表の 1 行** です。たとえば `request.user.administrator` は、その人の「管理者」の印です。

<div class="box warn" markdown="1">

ログインには、従業員番号のほかに確かめる物（パスワード）がありません。人員の表にある従業員番号を入れれば、その人としてログインできます。これは直すべき所として [15 巻の S-6](./15_直すべき所と直し方.md#41-s-6-ログインにパスワードが無い従業員番号だけ) にまとめてあります。

</div>

### 4.3 合言葉の確かめ

**合言葉**（周りの人は「CSRF トークン」と呼びます）は、よそのページから、ログイン中の人になりすまして書き込みを送らせるのを防ぐための物です。

<div class="code-title">kosu/permissions.py（87〜100 行目）</div>

```python
  def enforce_csrf(self, request):
    # DRF の SessionAuthentication.enforce_csrf と同じ確かめ方
    # CSRFCheck は Django の CSRF ミドルウェアを流用した判定用クラス。
    # 生成時に「次の処理」を渡す必要があるが、判定だけに使うので何もしないダミー関数を渡す
    def dummy_get_response(request):
      return None
    check = CSRFCheck(dummy_get_response)
    # リクエストに含まれる CSRF トークン（Cookie）を読み取る準備
    check.process_request(request)
    # 判定を実行。問題なければ None、問題があれば失敗理由の文字列が返る
    reason = check.process_view(request, None, (), {})
    # 失敗理由がある場合は 403（権限なし）エラーにする
    if reason:
      raise exceptions.PermissionDenied(f'CSRF Failed: {reason}')
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `check = CSRFCheck(dummy_get_response)` | Django の合言葉の関所（5 番）と同じ確かめ方を、ここで借りる |
| `reason = check.process_view(request, None, (), {})` | 確かめる。問題が無ければ空、あれば「なぜだめか」の文字が返る |
| `raise exceptions.PermissionDenied(f'CSRF Failed: {reason}')` | だめなら 403「CSRF Failed: …」の返事にする |

</div>

確かめるのは、**ログインしている人の、書き込みの頼み**（`POST`・`PUT`・`DELETE`）だけです。`GET`（見せて）は確かめません。書き込みの時は、次の 2 つがそろっている必要があります。

- ブラウザの覚え書き `csrftoken` の値と、頼みの見出し `X-CSRFToken` の値が同じ。画面側は、`frontend/src/api/axios.ts` の決まりで、この見出しを自動で付けています（05 巻）。
- 頼みの送り元が、`settings.py` の `CSRF_TRUSTED_ORIGINS` に書いた住所か、裏側と同じ住所。

`csrftoken` の覚え書きは、画面の骨組みを返す時（`react_view`）と、ログインの返事に付けて渡しています。手元で確かめると、ログインした後に見出しを付けずにログアウトを頼むと 403「CSRF Failed: CSRF token missing.」になり、見出しを付けると 200 になりました。

<div class="box memo" markdown="1">

Django REST Framework の窓口は、5 番の関所（`CsrfViewMiddleware`）を素通りする決まりです。そのため、このアプリは `permissions.py` の中で、同じ確かめをやり直しています。
ログインする前の頼み（`/api/login/` など）は、人が見つからないので、合言葉を確かめません。

</div>

<div class="box warn" markdown="1">

手元で、Vite の開発用の画面（`http://localhost:5173`）から使う時は、`.env` に 1 行足しておかないと、ログインした後の書き込みが全部 403「CSRF Failed: Origin checking failed …」になります。足す 1 行は、この巻の 10.5 にあります。

</div>

### 4.4 ログインしていない時に 401 になる仕掛け

<div class="code-title">kosu/permissions.py（108〜110 行目）</div>

```python
  def authenticate_header(self, request):
    # これを返すと、ログインしていない時に 403 ではなく 401 になる（画面はログイン画面へ戻る）
    return 'Session'
```

`authenticate_header` は、たった 1 行の手順ですが、大事な役目があります。
Django REST Framework は、「だれでもない人」が使ってよい範囲の外の窓口を頼んだ時、この手順が何か文字を返せば **401（ログインしていない）**、返さなければ **403（断られた）** にする決まりです。ここで `'Session'` を返しているので、ログインしていない時は 401 になります。

画面側は、401 を受け取るとログイン画面へ、403 を受け取るとメインメニューへ戻します（たとえば `frontend/src/MemberPage/MemberList.tsx`）。
手元で確かめた返事の中身は、次のとおりです。

| 場合 | 返事の番号 | 返事の中身 |
|---|---|---|
| ログインしないで `/api/member_list/` | 401 | `{"detail":"認証情報が含まれていません。"}` |
| 「権限」の無い人で `/api/member_list/` | 403 | `{"detail":"このアクションを実行する権限がありません。"}` |

この 2 つの文は、Django REST Framework が作る決まった文です。アプリの中を探しても見つかりません。

### 4.5 使ってよい範囲の 3 段階

<div class="code-title">kosu/permissions.py（128〜130 行目）</div>

```python
  def has_permission(self, request, view):
    # 未ログイン時の request.user は None なので False になる
    return isinstance(request.user, member)
```

<div class="code-title">kosu/permissions.py（147〜150 行目）</div>

```python
  def has_permission(self, request, view):
    # まず親クラス（IsLoggedIn）でログイン済みかを確認し、次に権限フラグを確認する
    #   bool() で囲むのは、値が None の場合も False として扱うため
    return super().has_permission(request, view) and bool(request.user.authority)
```

<div class="code-title">kosu/permissions.py（167〜169 行目）</div>

```python
  def has_permission(self, request, view):
    # まず親クラス（IsLoggedIn）でログイン済みかを確認し、次に管理者フラグを確認する
    return super().has_permission(request, view) and bool(request.user.administrator)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `def has_permission(self, request, view):` | 「使ってよいか」を、はい（`True`）か いいえ（`False`）で答える手順。窓口の処理の前に、Django REST Framework が呼ぶ |
| `isinstance(request.user, member)` | 頼んできた人が、人員の表の 1 行なら「はい」。だれでもない（`None`）なら「いいえ」 |
| `super().has_permission(request, view)` | 親の設計図（`IsLoggedIn`）の確かめ＝まずログインしているか |
| `bool(request.user.authority)` | 人員の「権限」の印が付いているか |
| `bool(request.user.administrator)` | 人員の「管理者」の印が付いているか |

</div>

`HasAuthority` と `IsAdministrator` は、`IsLoggedIn` を親にした設計図です。どちらも「ログインしている」の上に、もう 1 つ条件を足しています。
「権限」と「管理者」は別々の印です。管理者でも「権限」が付いていなければ、人員・班員の窓口は使えません。

### 4.6 どの窓口に、どの範囲が付いているか

窓口の処理の中に `permission_classes = [ … ]` と書いてあれば、その範囲になります。書いていなければ、初めの決まりの `IsLoggedIn` です。写しで全部数えると、次のとおりです。

| 範囲 | 数 | 窓口の処理 |
|---|---|---|
| だれでも（`AllowAny`） | 4 | `main_views.py` の `Login`・`Logout`・`Help`・`HelpPass` |
| ログインした人（書いていない） | 27 | `main_views.py` の `Menu`・`DefMenu`・`KosuMenu`・`InquirMenu`（4）、`kosu_views.py` の全部（17）、`def_views.py` の `DefVer`・`DefSearch`（2）、`inquiry_views.py` の全部（4） |
| 「権限」のある人（`HasAuthority`） | 15 | `main_views.py` の `MemberMenu`・`TeamMenu`（2）、`member_views.py` の全部（4）、`team_views.py` の全部（9） |
| 管理者（`IsAdministrator`） | 21 | `main_views.py` の `Administrator…` 9 つと `WebConsoleLogView`（10）、`def_views.py` の 8 つ、`asynchronous_views.py` の 3 つ |
| 合わせて | 67 | |

`asynchronous_views.py` の 3 つ（`backup`・`check_task_status`・`download_file`）は、設計図ではなく手順のまとまりで書いてあるので、`permission_classes = [ … ]` ではなく、上に `@permission_classes([IsAdministrator])` と書いて範囲を付けています。

窓口の処理の中で、さらに細かく確かめている所もあります。

| 窓口 | 中での確かめ | だめな時 |
|---|---|---|
| 人員の登録・編集・削除 | 「管理者」の付いた人を作る・直す・消すのは、管理者だけ（この巻の 5.） | 403 |
| 問い合わせ 1 件を見る（編集用）・直す・消す | 問い合わせた本人か、問い合わせ担当者（管理者設定の担当者 1〜3）だけ（`inquiry_views.py` の `inquiry_permission`） | 403 |
| 問い合わせに答える | 問い合わせ担当者だけ | 403 |
| 多くの窓口 | ログインの覚え書きに、使う工数区分定義 Ver（`input_def`）が入っているか | 401 |

<div class="box memo" markdown="1">

問い合わせの回答の欄は、画面側では「管理者権限」の人にだけ出ます。裏側は「問い合わせ担当者」からの回答だけを受け付けます。回答するには、両方が要ります。

</div>

### 4.7 ログインとログアウトの窓口

ログインは `main_views.py` の `Login` です。だれでも使えるように、範囲は `AllowAny` です。

<div class="code-title">kosu/views/main_views.py（145〜148 行目）</div>

```python
@method_decorator(ensure_csrf_cookie, name='dispatch')  # ログインの返事にも csrftoken の Cookie を付ける
class Login(APIView):
  # ログインしていなくても呼び出せるようにする
  permission_classes = [AllowAny]
```

<div class="code-title">kosu/views/main_views.py（164〜191 行目）</div>

```python
  def post(self, request):
    try:
      # 送られてきたデータ確認（リクエスト本文のJSONを辞書に変換し、従業員番号を数値で取り出す）
      data = json.loads(request.body)
      input_number = int(data.get('employee_no'))
    # 本文がJSONとして読めない・従業員番号が数字でない場合は 400 を返す（500 にしない）
    except (json.JSONDecodeError, TypeError, ValueError, AttributeError):
      return JsonResponse({'status': 'error', 'message': '従業員番号を数字で入力してください。'}, status=status.HTTP_400_BAD_REQUEST)

    # 従業員番号が人員データに無い場合は 400 を返す
    if not member.objects.filter(employee_no=input_number).exists():
      return JsonResponse({'status': 'error', 'message': '入力された従業員番号は登録がありません。ERROR048'}, status=status.HTTP_400_BAD_REQUEST)

    # ID が最大（最後に登録された）工数区分定義を「最新」として取得
    def_Ver = kosu_division.objects.order_by("id").last()
    # 工数区分定義が1件も無い場合は工数入力ができないため、ログインさせずに 400 を返す
    if not def_Ver:
      return JsonResponse({'status': 'error', 'message': '利用可能な工数区分がありません。ERROR052'}, status=status.HTTP_400_BAD_REQUEST)

    # ログインの前に、セッションIDと CSRF トークンを新しくする
    #   （ログイン前のセッションIDやトークンを他人に知られていても、ログイン後には使えないようにする。
    #     Django 標準の login() も同じことをしている）
    request.session.cycle_key()
    rotate_token(request)
    # セッションに従業員番号と工数区分定義Ver名を保存し、ログイン成功を返す
    request.session['login_No'] = input_number
    request.session['input_def'] = def_Ver.kosu_name
    return JsonResponse({'status': 'success'})
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `@method_decorator(ensure_csrf_cookie, name='dispatch')` | ログインの返事にも、合言葉の覚え書きを付ける |
| `permission_classes = [AllowAny]` | ログインしていなくても使える |
| `json.loads(request.body)` | 届いた文字で書いたデータの形を、ひとまとめの値（周りの人は「辞書」と呼びます）に直す |
| `int(data.get('employee_no'))` | 従業員番号を数に直す。数でなければ、下の `except` で 400 を返す |
| `member.objects.filter(employee_no=input_number).exists()` | 人員の表に、その番号の人がいるか |
| `kosu_division.objects.order_by("id").last()` | 工数区分定義の、いちばん後に作った物を「最新」として読む |
| `request.session.cycle_key()` と `rotate_token(request)` | ログインの覚え書きの番号と合言葉を、新しく作り直す。ログイン前の物を知られていても、ログイン後には使えないようにする |
| `request.session['login_No'] = input_number` | ログインの覚え書きに、従業員番号をしまう。これで「ログインした」ことになる |
| `request.session['input_def'] = def_Ver.kosu_name` | 使う工数区分定義 Ver の名前をしまう |

</div>

ログインの返事の番号は、うまくいけば 200、番号が数でない・人員にいない・工数区分定義が 1 つも無い時は 400 です。画面に出る「入力された従業員番号は登録がありません。ERROR048」は、ここの文です。

ログアウト（382 行目からの `Logout`）も、範囲は `AllowAny` です。中身は、ログインの覚え書きを捨てるだけです。

<div class="code-title">kosu/views/main_views.py（391〜394 行目）</div>

```python
  def post(self,request):
    # セッション削除（login_No・input_def などセッションに保存した値をすべて消す）
    request.session.flush()
    return Response({'status': 'success', 'message': 'セッションが削除されました。'})
```

`request.session.flush()` は、ログインの覚え書きの中身（`login_No`・`input_def` など）を全部消し、覚え書きそのものも捨てます。ログアウトも書き込みなので、ログインしている間は合言葉が要ります（この巻の 4.3）。

ログインの覚え書きの長さは、`settings.py` で 10 年に決めてあります（この巻の 10.4）。ログアウトしない限り、ずっとログインしたままです。

### 4.8 ヘルプの窓口と、呼び出し回数の上限

ヘルプ（`/api/help/`・`/api/help_pass/`）は、だれもログインできなくなった時に、人員・工数区分定義・管理者設定を初めの状態に戻すための窓口です。だれでも使えるので、代わりに、秘密の設定 `HELP_PATH` に入れた暗証（パスワード）を毎回確かめます。

<div class="code-title">kosu/views/main_views.py（260〜265 行目）</div>

```python
class Help(APIView):
  # ログインしていなくても呼び出せるようにする
  permission_classes = [AllowAny]
  # パスワードの総当たりを防ぐため、同じ所からの呼び出し回数を制限する（settings.py の DEFAULT_THROTTLE_RATES の 'help'）
  throttle_classes = [HelpRateThrottle]
  throttle_scope = 'help'
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `throttle_classes = [HelpRateThrottle]` | 呼び出し回数の上限（周りの人は「スロットル」と呼びます）をかける |
| `throttle_scope = 'help'` | 上限の決まりの名前。`settings.py` で、`'help'` は 1 時間に 5 回と決めてある |

</div>

<div class="code-title">hozen_another/settings.py（147〜150 行目）</div>

```python
    # 呼び出し回数の上限（throttle_scope を付けた API だけにかかる。1 時間に 5 回まで）
    'DEFAULT_THROTTLE_RATES': {
        'help': '5/hour',
    },
```

`/api/help/` と `/api/help_pass/` は同じ決まりの名前なので、2 つを合わせて数えます。同じ所から 1 時間に 6 回目を頼むと、429（頼みすぎ）が返ります。暗証の当てずっぽうを防ぐためです。手元では、`runserver` を立ち上げ直すと数え直しになります。

<div class="box danger" markdown="1">

ヘルプで人員を戻すと、人員の表が **全部消えて**、従業員番号 12345・氏名 admin（「権限」「管理者」付き）の 1 人だけになります。工数区分定義を戻すと default（A・B・C）だけに、管理者設定を戻すと一覧表示項目数 20 だけになります。本番では、使う前に必ずバックアップを取ってください。
まっさらな手元の置き場なら、`/help` で人員と工数区分定義を戻すと、12345 でログインできるようになります（01 巻）。

</div>

## 5. 1 つの窓口を通して読む ― 人員

ここまでで、頼みの通り道が分かりました。この節では、窓口の処理を 1 つ、最初から最後まで読みます。
人員の窓口（`kosu/views/member_views.py`、304 行）を選びました。一覧・登録・編集・削除がそろっていて、ほかの窓口を読む時の見本になります。

### 5.1 人員の 4 つの窓口

| 設計図 | 頼み方 | すること | 画面のファイル |
|---|---|---|---|
| `MemberList` | GET | 人員の一覧 | `MemberList.tsx` |
| `MemberNew` | GET・POST | 自分の人員データ ／ 登録 | `MemberNew.tsx` |
| `MemberUpdate` | GET・PUT | 1 人を見る ／ 直す | `MemberEdit.tsx` |
| `MemberDelete` | DELETE | 1 人を消す | `MemberDelete.tsx` |

住所は、この巻の 3.3 の「人員の窓口」の表のとおりです。画面のファイルは、どれも `frontend/src/MemberPage/` の中にあります。

4 つとも、最初に同じ 1 行があります。

<div class="code-title">kosu/views/member_views.py（39〜41 行目）</div>

```python
class MemberList(APIView):
  # このAPIを利用できるのは「権限」ありのログイン者のみ
  permission_classes = [HasAuthority]
```

`class MemberList(APIView):` は、「`MemberList` という設計図を、Django REST Framework の `APIView`（窓口の処理の元になる設計図）を元にして作る」という意味です。
`permission_classes = [HasAuthority]` で、「権限」のある人だけが使えるようにしています（この巻の 4.5）。

### 5.2 一覧 ― MemberList

<div class="code-title">kosu/views/member_views.py（54〜95 行目）</div>

```python
  def get(self, request):
    # セッションから、ログイン時に選択された工数区分定義Verを取得
    def_ver = request.session.get('input_def')

    # 工数区分定義Verが未選択の場合は 401 を返す（フロント側でログイン画面へ戻される）
    if not def_ver:
      return Response({'status': 'error', 'message': '使用する工数区分定義情報が確認できません。'}, status=status.HTTP_401_UNAUTHORIZED)

    # ログイン者の人員データ（LoginNoAuthentication がセットしたもの。この処理内では未使用）
    member_data = request.user

    # クエリパラメータから絞り込み条件を取得（指定がなければ None）
    search_number = request.query_params.get('employee_no', None)
    search_shop = request.query_params.get('shop', None)

    # 人員データを全件取得し、並び順を決める
    #   shop_order: 「異動・退社」なら 1、それ以外は 0 という並び替え用の一時的な列を追加
    #   → shop_order の昇順（在籍者が先）、次に従業員番号の昇順で並べる
    members = member.objects.annotate(
        shop_order=Case(
            When(shop='異動・退社', then=Value(1)),
            default=Value(0),
            output_field=IntegerField(),
        )
    ).order_by('shop_order', 'employee_no')

    # 絞り込み条件がある場合はフィルタリング
    #   employee_no__icontains: 従業員番号に検索文字列を含むもの（部分一致）
    if search_number:
      members = members.filter(employee_no__icontains=search_number)
    # ショップは完全一致で絞り込む
    if search_shop:
      members = members.filter(shop=search_shop)

    # ページネーション処理: 管理者設定の「一覧表示項目数」ごとに区切り、要求されたページ分だけ取り出す
    paginator = CustomPagination()
    result_page = paginator.paginate_queryset(members, request)
    # 取り出した人員データをJSONに変換できる形（辞書のリスト）にする
    serializer = MemberSerializer(result_page, many=True)

    # 件数・ページサイズ・データをまとめたレスポンスを返す
    return paginator.get_paginated_response(serializer.data)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `def get(self, request):` | `GET`（見せて）の頼みが来た時に呼ばれる手順 |
| `request.session.get('input_def')` | ログインの覚え書きから、使う工数区分定義 Ver を読む。無ければ 401 を返して、画面をログインに戻させる |
| `request.query_params.get('employee_no', None)` | 住所の `?` の後ろ（例: `/api/member_list/?employee_no=123`）から、絞り込みの値を読む |
| `member.objects.annotate( … ).order_by('shop_order', 'employee_no')` | 人員を全部読み、「異動・退社」の人を 1、ほかの人を 0 とした並べ替え用の値を付けて、在籍の人を先に、従業員番号の順に並べる |
| `members.filter(employee_no__icontains=search_number)` | 従業員番号に、探す数字を含む人だけにする（一部が合えばよい） |
| `members.filter(shop=search_shop)` | ショップが同じ人だけにする（全部が合う時だけ） |
| `paginator = CustomPagination()` | 一覧のページ分けの係を作る（この巻の 9.2） |
| `paginator.paginate_queryset(members, request)` | 住所の `?page=2` などを見て、そのページの分だけを切り出す |
| `MemberSerializer(result_page, many=True)` | 形の変換係に、何人分もまとめて渡す（`many=True`） |
| `paginator.get_paginated_response(serializer.data)` | 件数・1 ページの件数・そのページの人員を、1 つの返事にまとめて返す（200） |

</div>

返事は、次の形になります。見本です（値は例です）。

```text
{
  "count": 7,
  "page_size": "20",
  "results": [
    {"id": 1, "employee_no": 12345, "name": "山田 太郎", "shop": "P", "authority": true, "administrator": true, ...},
    ...
  ]
}
```

`count` は絞り込んだ後の全部の人数、`page_size` は 1 ページの件数、`results` はそのページの人員です。画面側は `count` と `page_size` から、ページの数を計算します。
`page_size` が `"20"` のように文字なのは、管理者設定の「一覧表示項目数」が文字の列だからです（この巻の 9.3）。

<div class="box memo" markdown="1">

`member.objects` は、人員の表を読み書きする窓口のような物で、Django が表の形の決まりごとに作ってくれます。`filter`（絞り込む）・`order_by`（並べる）・`get`（1 件だけ読む）・`exists`（あるか）・`create`（作る）などを、つないで書けます。くわしくは 08 巻『データのしまい方』にあります。

</div>

### 5.3 登録 ― MemberNew

`MemberNew` の `get` は、ログインしている人の人員データを返すだけです（登録画面の初めの表示用）。登録の本体は `post` です。

<div class="code-title">kosu/views/member_views.py（134〜157 行目）</div>

```python
  def post(self, request):
    # 画面から送信された登録内容
    data = request.data

    # 同じ従業員番号の人員がすでに存在する場合は登録不可
    if member.objects.filter(employee_no=data.get('employee_no')).exists():
      return Response({'status': 'error', 'message': '入力した従業員番号はすでに登録されています。'}, status=status.HTTP_400_BAD_REQUEST)

    # 「管理者」を付けて登録できるのは管理者だけ（「権限」だけの人が管理者を作れないようにする）
    if data.get('administrator') and not request.user.administrator:
      return Response({'status': 'error', 'message': '管理者は、管理者だけが登録できます。'}, status=status.HTTP_403_FORBIDDEN)

    # 休憩時間の初期値を設定する（組立系ショップか、それ以外かで決まる。値は main_utils.py の default_break_times）
    data.update(default_break_times(data.get('shop')))

    # 送信データ＋休憩時間初期値をシリアライザに渡し、入力チェックを行う
    serializer = MemberSerializer(data=data)
    # 入力チェックOKならデータベースに保存し、登録内容を 201（作成成功）で返す
    if serializer.is_valid():
      serializer.save()
      return Response(serializer.data, status=status.HTTP_201_CREATED)

    # 入力チェックNG（必須項目の不足・形式違いなど）の場合は 400 を返す
    return Response({'status': 'error', 'message': 'バリテーションエラー'}, status=status.HTTP_400_BAD_REQUEST)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `data = request.data` | 画面から届いた中身（従業員番号・氏名・ショップ・「権限」・「管理者」など） |
| `member.objects.filter(employee_no=…).exists()` | 同じ従業員番号の人がもういれば、400「入力した従業員番号はすでに登録されています。」 |
| `data.get('administrator') and not request.user.administrator` | 「管理者」を付けて登録しようとしたのに、頼んだ人が管理者でなければ 403 |
| `data.update(default_break_times(data.get('shop')))` | 休憩時間 24 項目の初めの値を、ショップに合わせて足す（`utils/main_utils.py`） |
| `serializer = MemberSerializer(data=data)` | 形の変換係に、届いた中身を渡す |
| `if serializer.is_valid():` | 中身を確かめる（足りない項目・形の違いが無いか。この巻の 6.3） |
| `serializer.save()` | 確かめが通ったら、人員の表に 1 行足す |
| `status=status.HTTP_201_CREATED` | 201（作れた）を返す |
| 最後の `return` | 確かめが通らなければ 400「バリテーションエラー」 |

</div>

### 5.4 編集 ― MemberUpdate

編集には、1 人を探す手順 `get_object` があります。

<div class="code-title">kosu/views/member_views.py（177〜182 行目）</div>

```python
  def get_object(self, pk):
    try:
      return member.objects.get(employee_no=pk)
    # 該当する人員がいない場合は例外を握りつぶし、None を返して呼び出し元で 404 にする
    except member.DoesNotExist:
      return None
```

`member.objects.get(employee_no=pk)` は、従業員番号が `pk` の人を 1 人だけ読みます。いなければ `member.DoesNotExist` という失敗が起きるので、`except` で受け止めて空（`None`）を返します。呼んだ側は、空なら 404 を返します。

直す本体は `put` です。

<div class="code-title">kosu/views/member_views.py（217〜254 行目）</div>

```python
  def put(self, request, pk):
    # 更新対象の人員データを取得
    member_instance = self.get_object(pk)
    # 該当する人員がいない場合は 404 を返す
    if member_instance is None:
      return Response({'status': 'error', 'message': 'レコードが見つかりません。'}, status=status.HTTP_404_NOT_FOUND)

    # 管理者の人員データを直せるのは管理者だけ
    if member_instance.administrator and not request.user.administrator:
      return Response({'status': 'error', 'message': '管理者の人員データは、管理者だけが直せます。'}, status=status.HTTP_403_FORBIDDEN)

    # 既存データと送信データをシリアライザに渡し、入力チェックの準備をする
    data = request.data
    serializer = MemberSerializer(member_instance, data=data)
    if serializer.is_valid():
      # 「管理者」を付けられるのは管理者だけ（自分を管理者にする、などを防ぐ）
      if serializer.validated_data.get('administrator') and not request.user.administrator:
        return Response({'status': 'error', 'message': '管理者は、管理者だけが付けられます。'}, status=status.HTTP_403_FORBIDDEN)
      # 従業員番号の一意性確認:
      #   送信された従業員番号が変更前（pk）と異なり、かつ他の人員がその番号を使っている場合は更新不可
      if data.get('employee_no') != pk and member.objects.filter(employee_no=data.get('employee_no')).exists():
        return Response({'status': 'error', 'message': '入力した従業員番号はすでに登録されています。'},status=status.HTTP_400_BAD_REQUEST)
      # データベースに保存する。従業員番号を変えた時は、その番号で持っている工数・問い合わせ・班のデータも
      # 新しい番号にそろえる（そろえないと、その人の工数などが見えなくなる）。途中で失敗したら全部元に戻す
      old_no = member_instance.employee_no
      with transaction.atomic():
        serializer.save()
        new_no = member_instance.employee_no
        if new_no != old_no:
          Business_Time_graph.objects.filter(employee_no3=old_no).update(employee_no3=new_no)
          inquiry_data.objects.filter(employee_no2=old_no).update(employee_no2=new_no)
          team_member.objects.filter(employee_no5=old_no).update(employee_no5=new_no)
          # 班員1〜15 は文字列の項目なので、文字列で探して文字列で書き換える
          for i in range(1, 16):
            team_member.objects.filter(**{f'member{i}': str(old_no)}).update(**{f'member{i}': str(new_no)})
      return Response(serializer.data, status=status.HTTP_200_OK)
    # 入力チェックNGの場合は 400 を返す
    return Response({'status': 'error', 'message': 'バリテーションエラー'}, status=status.HTTP_400_BAD_REQUEST)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `if member_instance is None:` | 直す人がいなければ 404 |
| `member_instance.administrator and not request.user.administrator` | 管理者の人員データを、管理者でない人が直そうとしたら 403 |
| `MemberSerializer(member_instance, data=data)` | 今の 1 行と、届いた中身を一緒に渡す。`save()` すると、新しく足すのではなく、この 1 行を直す |
| `serializer.validated_data.get('administrator')` | 確かめが通った後の中身で、「管理者」を付けようとしていないかを見る |
| `data.get('employee_no') != pk and … .exists()` | 従業員番号を変える時、変えた先の番号を、もうほかの人が使っていれば 400 |
| `with transaction.atomic():` | この中の書き込みを「全部するか、全部しないか」にまとめる。途中で失敗したら、全部元に戻る |
| `Business_Time_graph.objects.filter(employee_no3=old_no).update(employee_no3=new_no)` | 従業員番号を変えた時は、工数データの番号も新しい番号にそろえる |
| `for i in range(1, 16):` | 班員 1〜15 の列を 1 つずつ見て、古い番号を新しい番号に書きかえる（繰り返し） |
| `status=status.HTTP_200_OK` | 200（直せた）を返す |

</div>

従業員番号は、人員の表のほかに、工数データ（`employee_no3`）・問い合わせ（`employee_no2`）・班員（`employee_no5` と `member1`〜`member15`）にも、数や文字として入っています。番号を変えた時に、それらも一緒に直しているのが、この窓口の大事な所です。

### 5.5 削除 ― MemberDelete

<div class="code-title">kosu/views/member_views.py（288〜303 行目）</div>

```python
  def delete(self, request, pk):
    # 削除対象の人員データを取得
    member_instance = self.get_object(pk)
    # 該当する人員がいない場合は 404 を返す
    if member_instance is None:
      return Response({'status': 'error', 'message': 'レコードが見つかりません。'}, status=status.HTTP_404_NOT_FOUND)

    # 管理者の人員データを消せるのは管理者だけ
    if member_instance.administrator and not request.user.administrator:
      return Response({'status': 'error', 'message': '管理者の人員データは、管理者だけが消せます。'}, status=status.HTTP_403_FORBIDDEN)

    # データベースから削除し、204（成功・返すデータなし）を返す
    #   ※工数データ・問い合わせ・操作履歴の氏名(name)は on_delete=SET_NULL のため、
    #     それらのデータは削除されずに残り、name が NULL（空）になる
    member_instance.delete()
    return Response({'status': 'success', 'message': 'レコードを削除しました。'}, status=status.HTTP_204_NO_CONTENT)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `def delete(self, request, pk):` | `DELETE`（消して）の頼みが来た時に呼ばれる手順 |
| `member_instance.delete()` | 人員の表から、その 1 行を消す |
| `status=status.HTTP_204_NO_CONTENT` | 204（消せた。返す中身なし）。手元で確かめると、返事の中身は本当に空だった |

</div>

人員を消しても、その人の工数データ・問い合わせは消えません。工数データなどの「氏名」の列は人員の行を指しているので、指す先が無くなり、空になります（08 巻）。

### 5.6 返事の番号は、どこで返しているか

人員の窓口の返事の番号を、行と一緒にまとめます。「自動」と書いた物は、窓口の処理に書かなくても、Django REST Framework や Django が返します。

| 番号 | 意味 | `member_views.py` の行 | 自動で返る場合 |
|---|---|---|---|
| 200 | うまくいった | 95（一覧）・121・204（1 人を見る）・252（直した） | `Response(…)` で番号を書かなければ 200 |
| 201 | 作れた | 154 | ― |
| 204 | 消せた（中身なし） | 303 | ― |
| 400 | 送った中身がおかしい | 140・238（番号が重なる）・157・254（確かめが通らない） | ― |
| 401 | ログインしていない | 60（工数区分定義 Ver が無い） | ログインしていない（この巻の 4.4） |
| 403 | 断られた | 144・226・234・297（管理者を作る・直す・消す） | 「権限」が無い・合言葉が合わない |
| 404 | 見つからない | 200・222・293 | ― |
| 405 | その頼み方は使えない | ― | 例: `member_list/` に `POST` |
| 500 | 裏側で失敗した | 書いていない | 思いがけない失敗が起きた時に Django が返す |

`status.HTTP_201_CREATED` のような名前は、番号に名前を付けた物です（`from rest_framework import status` で借りてきています）。書く時は、数を直接書かずに、この名前を使ってください。

## 6. 形の変換係（serializers.py）

### 6.1 2 つの向きの仕事

形の変換係は、表の行と、やり取り用の文字で書いたデータの形とを、行き来させる係です。役所のたとえでは、書類を決まった書式に直す「書式係」です。

| 向き | いつ | すること | 書き方の例 |
|---|---|---|---|
| 表の行 → 文字の形 | 返事を作る時 | 行の列を、名前と値の組に直す | `MemberSerializer(member_instance).data` |
| 文字の形 → 表の行 | 届いた中身をしまう時 | 中身を確かめてから、表に足す・直す | `MemberSerializer(data=data)` → `is_valid()` → `save()` |

いちばん短い変換係は、こう書けます。

<div class="code-title">kosu/views/serializers.py（49〜53 行目）</div>

```python
class MemberSerializer(serializers.ModelSerializer):
  # 変換対象のモデルと項目の指定
  class Meta:
    model = member  # 対象モデル: 人員
    fields = '__all__'  # 全項目を対象にする
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `class MemberSerializer(serializers.ModelSerializer):` | 表の形の決まりから、項目を自動で作る変換係の設計図 |
| `class Meta:` | 設計図の中の、「何を扱うか」を書く決まった場所 |
| `model = member` | 人員の表を扱う |
| `fields = '__all__'` | 表の列を全部、返事に入れる |

</div>

表の形の決まり（`models.py`）に列が書いてあれば、変換係には何も書かなくても、その列が返事に入り、届いた中身も確かめられます。

### 6.2 9 つの変換係

| 変換係 | 扱う表 |
|---|---|
| `MemberSerializer` | 人員（`member`） |
| `DefSerializer` | 工数区分定義（`kosu_division`） |
| `DefChoiceSerializer` | 作業詳細の選択肢（`def_choice`） |
| `KosuSerializer` | 工数データ（`Business_Time_graph`） |
| `TeamSerializer` | 班員（`team_member`） |
| `InquirSerializer` | 問い合わせ（`inquiry_data`） |
| `AdministratorSerializer` | 管理者設定（`administrator_data`） |
| `TaskSerializer` | 裏で動いた仕事の記録（`AsyncTask`） |
| `HistorySerializer` | 操作履歴（`History`） |

`MemberSerializer` は、ログインしている人を返す時など、ほとんど全部の窓口の処理のファイルで使われています。
9 つとも `fields = '__all__'` です。1 つだけ、問い合わせの変換係に、足した決まりがあります。

<div class="code-title">kosu/views/serializers.py（117〜123 行目）</div>

```python
class InquirSerializer(serializers.ModelSerializer):
  # 変換対象のモデルと項目の指定
  class Meta:
    model = inquiry_data  # 対象モデル: 問い合わせ
    fields = '__all__'  # 全項目を対象にする
    # 問い合わせた人（従業員番号・氏名）は、編集の時に書き換えさせない（返すだけ）
    read_only_fields = ['employee_no2', 'name']
```

`read_only_fields = ['employee_no2', 'name']` は、「問い合わせた人の従業員番号と氏名は、返すだけにして、届いた中身では書きかえさせない」という意味です。問い合わせを直す時に、問い合わせた人を別の人にすり替えられないようにしています。

<div class="box memo" markdown="1">

`serializers.py` の頭の説明書きには「独自の入力チェックや項目の加工は行っていない」とありますが、問い合わせの変換係には `read_only_fields` があります。説明書き（周りの人は「コメント」と呼びます）は古くなっていることがあります。迷った時は、説明書きより、コードを信じてください。

</div>

### 6.3 受け取る時の確かめ ― is_valid と save

`is_valid()` は、届いた中身を、表の形の決まりに照らして確かめます。たとえば人員なら、次のような事を見ます。

- 要る項目（従業員番号・氏名・ショップ・「権限」・「管理者」・休憩時間など）がそろっているか
- 数の列に、数が入っているか
- 文字の長さが、決まりより長くないか（氏名は 100 字まで）
- ショップが、決まった選択肢のどれかか

確かめが通らない時、`serializer.errors` に「どの項目が、なぜだめか」が入ります。このアプリの窓口の処理は、それを返さずに「バリテーションエラー」とだけ返しています。どの項目がだめかを知りたい時は、手元で、窓口の処理の中に `print(serializer.errors)` を一時的に書いて確かめます（この巻の 12.3）。

`save()` は、確かめが通った後で呼びます。変換係を作る時に今の行を渡していれば（`MemberSerializer(member_instance, data=data)`）その行を直し、渡していなければ（`MemberSerializer(data=data)`）新しい行を足します。

## 7. 操作履歴が自動で残るしくみ

人員や工数データを足す・直す・消すたびに、「だれが、いつ、どの表の、どの行を、どう変えたか」が、**操作履歴**（周りの人は「監査ログ」と呼びます）の表 `History` に自動で 1 行ずつ残ります。管理者の画面の「データ操作履歴」で見られます。
窓口の処理には、履歴を書く行がありません。それでも残るのは、次の 3 つの部品が組になって動いているからです。

### 7.1 3 つの部品の役割

<figure class="fig"><img src="assets/fig/07-5.svg" alt="操作履歴が残るしくみ。関所 CurrentRequestMiddleware が今の頼みを控えに置き、窓口の処理が表に保存すると、自動で動く仕掛け signals.py が知らせを受け、控えから login_No を読んで History の表に 1 件書く。apps.py の ready が立ち上げの時に signals.py を読み込んで仕掛けを有効にする"><figcaption><b>図 7-5</b>操作履歴が自動で残るしくみ</figcaption></figure>

| 部品 | ファイル | 役目 |
|---|---|---|
| 立ち上げの時の設定 | `kosu/apps.py` | 裏側が立ち上がった時に、`signals.py` を読み込んで、仕掛けを有効にする |
| 今の頼みを控える関所 | `kosu/middleware/clear_session_middleware.py` | 頼みが通っている間、その頼みを控えに置いておく |
| 自動で動く仕掛け | `kosu/signals.py` | 表に保存・削除が起きた時に呼ばれ、控えからログインしている人の番号を読んで、`History` に書く |

**自動で動く仕掛け**（周りの人は「シグナル」と呼びます）とは、Django が「表に保存する直前」「保存した直後」「消した直後」などに、決めておいた手順を自動で呼んでくれる仕組みです。

### 7.2 apps.py の ready で仕掛けを有効にする

<div class="code-title">kosu/apps.py（43〜45 行目）</div>

```python
    def ready(self):
        # 読み込むこと自体が目的（変数としては使わない）。シグナル受信処理を登録する
        import kosu.signals
```

`ready` は、Django が全部の表の形の決まりを読み終えた直後に、1 回だけ呼ぶ手順です。ここで `signals.py` を借りてくる（周りの人は「import」と呼びます）と、`signals.py` に書いた仕掛けが Django に登録されます。
この 1 行を消すと、操作履歴は何も残らなくなります。窓口の処理は何も変わらないので、気付きにくい所です。

### 7.3 今の頼みを控える関所

自動で動く仕掛けは、表の保存の時に呼ばれます。でも、仕掛けには「今の頼み」が渡されません。そこで、10 番の関所が、頼みを控えに置いておきます。

<div class="code-title">kosu/middleware/clear_session_middleware.py（29 行目）</div>

```python
_request_local = threading.local()
```

<div class="code-title">kosu/middleware/clear_session_middleware.py（55〜65 行目）</div>

```python
  def __call__(self, request):
    # 現在のリクエストオブジェクトをスレッドローカルに保存
    _request_local.request = request
    # 次のミドルウェア（またはビュー）を呼び出してレスポンスを受け取る
    #   この間にデータが保存・削除されると signals.py が get_current_request() を呼ぶ
    response = self.get_response(request)

    # スレッドローカル内のリクエストオブジェクトを削除する
    #   （メモリリーク防止と、同じスレッドで次に処理する別リクエストに古い情報が残らないようにするため）
    _request_local.request = None
    return response
```

<div class="code-title">kosu/middleware/clear_session_middleware.py（78〜80 行目）</div>

```python
def get_current_request():
  # スレッドローカルから 'request' 属性を取り出す（一度も保存されていないスレッドでは None）
  return getattr(_request_local, 'request', None)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `_request_local = threading.local()` | 「流れごとに別々の中身を持てる」入れ物（周りの人は「変数」と呼びます）。裏側は、いくつもの頼みを同時に、別々の流れで片付けるので、ほかの人の頼みと混ざらないようにしている |
| `_request_local.request = request` | 頼みを控えに置く |
| `response = self.get_response(request)` | 次の関所へ渡す。この中で、行き先の表・窓口の処理まで全部動く |
| `_request_local.request = None` | 返事ができたら、控えを空にする |
| `getattr(_request_local, 'request', None)` | 控えを読む。控えが無ければ空（`None`） |

</div>

ファイルの名前は `clear_session_middleware.py`（覚え書きを消す関所）ですが、ログインの覚え書きを消すことはしていません。名前と中身が合っていないので、注意してください。

### 7.4 `signals.py` ― 保存の前と後に動く

人員の場合を見ます。まず、保存する **直前** に、直す前の行を控えておきます。

<div class="code-title">kosu/signals.py（201〜203 行目）</div>

```python
@receiver(pre_save, sender=member)
def cache_old_member_instance(sender, instance, **kwargs):
  set_instance_cache(instance)
```

`@receiver(pre_save, sender=member)` は、「人員の表に保存する直前に、すぐ下の手順を呼んで」という登録です。`set_instance_cache` が、直す前の行をデータの置き場から読んで、控えておきます。

次に、保存した **直後** に、履歴を書きます。

<div class="code-title">kosu/signals.py（237〜259 行目）</div>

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

  # 操作種類を決める: 新規作成なら 'CREATE'、更新なら 'UPDATE'
  operation = 'CREATE' if created else 'UPDATE'

  # 操作履歴を1件登録する
  #   table_name: 対象テーブル名 / record_id: 対象レコードのID / login_No: 操作者の従業員番号
  History.objects.create(
    operation=operation,
    table_name='member',
    record_id=instance.id,
    login_No=session_data,
    changes=changes,
  )
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `@receiver(post_save, sender=member)` | 人員の表に保存した直後に呼んでもらう登録 |
| `created` | 新しく足した時は `True`、直した時は `False`（Django が渡してくれる） |
| `request = get_current_request()` | 関所の控えから、今の頼みを読む |
| `request.session.get('login_No') if request else None` | 頼みがあれば、ログインの覚え書きから従業員番号を読む。頼みが無ければ空 |
| `changes = get_changes(instance, created)` | 何がどう変わったかを作る。足した時は全部の列の値、直した時は変わった列だけを `{'old': 前, 'new': 後}` の形で |
| `History.objects.create( … )` | 操作履歴の表に 1 行足す |

</div>

操作履歴を残す表と、仕掛けの数は次のとおりです。

| 表 | 直前に控える（`pre_save`） | 足す・直す（`post_save`） | 消す（`post_delete`） |
|---|---|---|---|
| 人員（`member`） | あり | あり | あり |
| 工数データ（`Business_Time_graph`） | あり | あり | あり |
| 班員（`team_member`） | ― | あり | あり |
| 工数区分定義（`kosu_division`） | ― | あり | あり |
| 作業詳細の選択肢（`def_choice`） | ― | あり | あり |
| 管理者設定（`administrator_data`） | ― | あり | あり |
| 問い合わせ（`inquiry_data`） | ― | あり | あり |

合わせて 16 の仕掛けがあります。裏で動いた仕事の記録（`AsyncTask`）と、操作履歴（`History`）そのものには、仕掛けがありません。

`History` の表には、操作の種類（`CREATE`＝足した・`UPDATE`＝直した・`DELETE`＝消した）・表の名前・行の番号・従業員番号（`login_No`）・変わった中身（`changes`）・日時が入ります。

### 7.5 操作履歴で気を付けること

<div class="box warn" markdown="1">

- **直前に控えるのは、人員と工数データだけです。** ほかの 5 つの表は、直した時の「前の値」を、保存した後のデータの置き場から読むので、前と後が同じに見えます。手元で管理者設定の一覧表示項目数を 20 から 30 に直すと、操作履歴には `UPDATE` の行だけが残り、変わった中身は空（`{}`）でした。
- **`.update()` でまとめて書きかえた時は、仕掛けが動きません。** たとえば、人員の従業員番号を変えた時の、工数データ・問い合わせ・班員の番号の付け替え（この巻の 5.4）は、操作履歴に残りません。
- **裏で動く仕事（バックアップの読み込み・期間を決めた削除）で変えた時は、`login_No` が空になります。** 別の流れで動くので、関所の控えが無いからです（この巻の 8.）。
- 操作履歴は 50 万件、裏で動いた仕事の記録は 1,000 件を超えると、古い物から自動で消えます（`models.py` の `MAX_RECORDS`）。

</div>

## 8. 裏で動く仕事（バックアップなど）

管理者の「データ管理」の画面では、9 種類のデータを Excel にバックアップしたり、Excel から読み込んだり、期間を決めて消したりできます。この仕事は、**裏で動く仕事**（周りの人は「非同期処理」と呼びます）として動きます。

### 8.1 なぜ裏で動かすのか

工数データを何か月分も Excel に書き出すと、時間がかかります。そのあいだ返事を待たせると、画面が固まったように見えますし、本番の手前の中継が、待ちきれずに頼みを打ち切ることもあります。
そこで、裏側は **仕事を受け付けたら、すぐに受付番号を返し**、仕事そのものは別の流れで進めます。画面は、受付番号で「もう終わった？」と何度も聞きに来ます。役所のたとえなら、「番号札を渡して、できたら呼ぶ」方式です。

<figure class="fig"><img src="assets/fig/07-6.svg" alt="裏で動く仕事の流れ。データ管理の画面が backup に頼むと、backup は AsyncTask の表に pending の行を作り、task_id をすぐ返す。別の流れの handle_task が tasks.py の仕事をして media フォルダに Excel を作り、AsyncTask を success か error に書きかえる。画面は 1 秒ごとに check_backup_status で聞き、success なら download_backup で Excel を受け取る。download_file は送り終えたら Excel を消す"><figcaption><b>図 7-6</b>バックアップの流れ（番号の順に進む）</figcaption></figure>

<div class="steps" markdown="1">

1. 画面（`frontend/src/AdministratorPage/AdministratorLoading.tsx`）が、たとえば `POST /api/member_backup/` を頼みます。
2. `backup` が仕事を選び、`AsyncTask`（裏で動いた仕事の記録の表）に「処理中（`pending`）」の行を作ります。
3. `backup` は、受付番号 `task_id` をすぐに返します。
4. 別の流れで `handle_task` が動き始めます。
5. `handle_task` が `tasks.py` の仕事をして、Excel を `media/` フォルダに作ります。
6. 終わったら、記録を「成功（`success`）」か「失敗（`error`）」に書きかえます。
7. 画面は 1 秒ごとに `GET /api/check_backup_status?task_id=…` で聞きます。
8. 成功なら、画面が `GET /api/download_backup?file_path=…` で Excel を受け取ります。裏側は、送り終えたら Excel を消します。

</div>

### 8.2 住所の名前で仕事を選ぶ ― backup

データ管理の 19 の住所は、全部 `backup` という 1 つの手順に来ます。`backup` は、どの住所から来たかを調べて、する仕事を選びます。

<div class="code-title">kosu/views/asynchronous_views.py（150〜166 行目）</div>

```python
@api_view(['POST'])  # POST のみ受け付ける DRF のAPIにする
@permission_classes([IsAdministrator])  # 管理者のみ利用可能
@parser_classes([MultiPartParser, JSONParser, FormParser])  # ファイル添付・JSON・フォームの本文を読めるようにする
def backup(request):
    # タスクIDを生成する
    #   uuid4: 重複しないランダムなID（例: "3f2b9c1e-..."）。画面はこのIDで進み具合を問い合わせる
    #   （AsyncTask のレコードは、入力チェックがすべて通った後に作る。下の「タスクを開始する」の所）
    task_id = str(uuid.uuid4())
    # リクエスト本文から開始日と終了日を取得する（期間指定のタスクでのみ使用）
    start_day = request.data.get('start_day')
    end_day = request.data.get('end_day')
    # 現在アクセスされているURLのパス（例: "/api/kosu_backup/"）を取得する
    current_path = request.path
    # パスから urls.py のURLパターン情報を逆引きする
    match = resolve(current_path)
    # URLパターンに付けた名前（path(..., name='kosu_backup') の name）を取得する
    url_name = match.url_name
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `@api_view(['POST'])` | この手順を、`POST` だけを受け付ける窓口にする。`GET` で来たら 405 |
| `@permission_classes([IsAdministrator])` | 管理者だけが使える |
| `@parser_classes([MultiPartParser, JSONParser, FormParser])` | ファイルの付いた頼みも読めるようにする（読み込みの時は Excel が付いてくる） |
| `task_id = str(uuid.uuid4())` | 重ならない受付番号を作る（例: `3f2b9c1e-…`） |
| `match = resolve(current_path)` | 届いた住所（例: `/api/member_backup/`）を行き先の表で引き直す |
| `url_name = match.url_name` | `kosu/urls.py` で付けた呼び名（例: `member_backup`）を読む |

</div>

呼び名が分かったら、する仕事（`task_function`）と、渡す材料（`args`）を決めます。呼び名と仕事の対応は、`backup` の上に、3 つの表（周りの人は「辞書」と呼びます）として書いてあります。期間を決める仕事の表を見ます。

<div class="code-title">kosu/views/asynchronous_views.py（87〜98 行目）</div>

```python
# backup が動かすタスク関数の表（URL の名前 → tasks.py の関数）
#   新しいバックアップ・削除・ロードを足す時は、kosu/urls.py に URL を足し、ここに 1 行足す。
# ------------------------------------------------------------
# 期間指定あり（start_day / end_day を確かめてから、関数(開始日, 終了日)）
PERIOD_TASKS = {
    'kosu_backup': generate_kosu_backup,
    'kosu_delet': delete_kosu_data,
    'AsyncTask_backup': generate_AsyncTask_backup,
    'AsyncTask_delet': delete_AsyncTask_data,
    'History_backup': generate_History_backup,
    'History_delet': delete_History_data,
}
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `PERIOD_TASKS = { … }` | 期間を決めて動かす仕事の表。左が呼び名、右が `tasks.py` の仕事 |
| `'kosu_backup': generate_kosu_backup,` | 呼び名が `kosu_backup` なら、工数データのバックアップの仕事をする |
| `BACKUP_TASKS`・`LOAD_TASKS` | すぐ下にある、残りの 2 つの表。全部の控えを取る仕事（6 個）と、Excel を読み込む仕事（7 個） |

</div>

`backup` の中では、呼び名がどの表にあるかで、渡す材料を変えます。

<div class="code-title">kosu/views/asynchronous_views.py（170〜181 行目）</div>

```python
    # URL名に応じて、実行するタスク関数（task_function）と渡す引数（args）を決める（表は backup の上）
    # 期間指定あり: 期間の入力チェックをしてから、関数(開始日, 終了日)
    if url_name in PERIOD_TASKS:
        # 期間の入力チェック。エラーがあれば 400 のレスポンスをそのまま返して終了
        error_response = validate_dates(start_day, end_day)
        if error_response:
            return error_response
        task_function = PERIOD_TASKS[url_name]
        args = (start_day, end_day)
    # 全件バックアップ: 関数()（引数なし）
    elif url_name in BACKUP_TASKS:
        task_function = BACKUP_TASKS[url_name]
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `if url_name in PERIOD_TASKS:` | 呼び名が、期間を決める仕事の表にあれば |
| `task_function = PERIOD_TASKS[url_name]` | 表から、する仕事を引く |
| `args = (start_day, end_day)` | 材料は、初めの日と終わりの日 |
| `args = ()` | 全部の控えを取る仕事は、材料なし |

</div>

期間を決める仕事（工数データ・裏で動いた仕事の記録・操作履歴）は、先に `validate_dates` で日付を確かめます。日付が無い・形が違う・終わりの日が今日か今日より後・初めの日が終わりの日より後なら、400 を返して、仕事は始めません。**終わりの日は、昨日までしか選べません。** 画面の期間の初めの値は今日なので、そのまま押すと「〜の開始中にネットワークエラーが発生しました。」と出ます。
読み込みの仕事は、届いた Excel を一時ファイルに書いてから、そのファイルの場所を材料にします。

<div class="box memo" markdown="1">

新しいバックアップ・削除・読み込みを足す時は、`kosu/urls.py` に住所を足し、上の表に 1 行足します。前（12 月 9 日の版まで）は、19 か所の同じ形の場合分けでしたが、12 月 15 日の版で、この 3 つの表にまとめられました。

</div>

### 8.3 別の流れで動かす

仕事が決まったら、記録の行を作って、別の流れで動かします。

<div class="code-title">kosu/views/asynchronous_views.py（219〜247 行目）</div>

```python
    AsyncTask.objects.create(
        task_id=task_id,
        status='pending',
    )
    if getattr(settings, 'TESTING', False):
        # handle_task(タスクID, タスク関数, 引数...) を直接呼ぶ（*args で引数のタプルを展開して渡す）
        handle_task(
            task_id,
            task_function,
            *args,
        )
    # 本番環境では、別スレッドで実行する（タスクの完了を待たずに画面へ応答を返すため）
    else:
        # handle_task を別スレッドで動かす準備（target: 実行する関数 / args: その関数に渡す引数）
        thread = threading.Thread(
            target=handle_task,
            args=(task_id, task_function, *args),
        )
        # デーモンスレッドにする: メイン処理（サーバー）の終了時にスレッドが残り続けないようにする
        thread.daemon = True
        # 非同期タスクを開始する（ここではタスクの完了を待たない）
        thread.start()
    # タスクIDを返し、処理開始を通知する（画面はこのIDで check_backup_status を呼び、進み具合を確認する）
    return JsonResponse(
        {
            'status': 'success',
            'task_id': task_id,
        }
    )
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `AsyncTask.objects.create(task_id=task_id, status='pending')` | 裏で動いた仕事の記録に、「処理中」の行を足す。確かめが全部通った後に作るので、日付の間違いなどでは行が残らない |
| `if getattr(settings, 'TESTING', False):` | 自動の確かめの時（`test_settings.py` で `TESTING = True`）は、別の流れにせず、その場で動かす |
| `threading.Thread(target=handle_task, args=( … ))` | `handle_task` を別の流れ（周りの人は「スレッド」と呼びます）で動かす準備 |
| `thread.daemon = True` | 裏側が止まる時に、この流れが残り続けないようにする |
| `thread.start()` | 別の流れを始める。終わるのは待たない |
| `return JsonResponse({'status': 'success', 'task_id': task_id})` | 受付番号を、すぐに返す |

</div>

### 8.4 仕事をして結果を残す ― handle_task

<div class="code-title">kosu/views/asynchronous_views.py（472〜484 行目）</div>

```python
def handle_task(task_id, task_function, *args, **kwargs):
    try:
        # タスク関数を実行し、戻り値を受け取る
        result = task_function(*args, **kwargs)
        # タスク関数が明示的にエラーを返したかを判定する
        #   条件: 戻り値がタプル かつ 要素が1つ以上 かつ 先頭が辞書 かつ その 'status' が 'error'
        #   例: ({'status': 'error', 'message': '無効なファイルフォーマットです。'}, None)
        is_explicit_error = (
            isinstance(result, tuple)
            and len(result) > 0
            and isinstance(result[0], dict)
            and result[0].get('status') == 'error'
        )
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `result = task_function(*args, **kwargs)` | 選んだ仕事（`tasks.py` の手順）を、材料を渡して動かす |
| `is_explicit_error = ( … )` | 仕事の結果（周りの人は「戻り値」と呼びます）が `({'status': 'error', …}, …)` の形なら、「仕事が失敗を知らせてきた」とみなす |

</div>

この下（485〜501 行目）で、失敗なら記録を「失敗（`error`）」にして失敗の文を、成功なら「成功（`success`）」にして結果（バックアップなら Excel の場所）をしまい、`task.save()` で書き込みます。画面は、これを聞きに来ます。
さらに下（502〜515 行目）には、仕事の途中で思いがけない失敗が起きた時に、記録を「失敗」にする手順があります。

### 8.5 画面は何度も聞きに来る ― check_task_status

画面は、`setInterval`（決まった間をあけて、同じ事を繰り返す道具）で、1 秒ごとに `check_backup_status` を頼みます。裏側は、記録を読んで答えます。

<div class="code-title">kosu/views/asynchronous_views.py（354〜382 行目）</div>

```python
        if task.status == 'success':
            return JsonResponse(
                {
                    'status': 'success',
                    'file_path': os.path.basename(task.result) if task.result else None,
                }
            )
        # タスクがエラー終了している場合: 保存されたエラー内容を message として返す
        elif task.status == 'error':
            return JsonResponse(
                {
                    'status': 'error',
                    'message': task.result,
                }
            )
        # それ以外（pending）は処理中。ただし作ってから 30 分（settings.py の Q_CLUSTER の timeout と同じ）を過ぎても
        # pending のままなら、サーバーの再起動などで別スレッドが止まったとみなして error にする
        else:
            if task.created_at < timezone.now() - datetime.timedelta(minutes=30):
                task.status = 'error'
                task.result = '処理が途中で止まりました（サーバーの再起動など）。もう一度実行してください。'
                task.save()
                return JsonResponse({'status': 'error', 'message': task.result})
            return JsonResponse(
                {
                    'status': 'pending',
                },
                status=status.HTTP_202_ACCEPTED,
            )
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `if task.status == 'success':` | 成功なら、`file_path` に Excel の **ファイルの名前だけ** を入れて返す（裏側の中のフォルダの場所は知らせない） |
| `elif task.status == 'error':` | 失敗なら、失敗の文を返す |
| `task.created_at < timezone.now() - datetime.timedelta(minutes=30)` | 作ってから 30 分を過ぎても処理中なら、止まったとみなす |
| `task.status = 'error'` | 止まった物を「失敗」にして、「処理が途中で止まりました（サーバーの再起動など）。もう一度実行してください。」を返す |
| `status=status.HTTP_202_ACCEPTED` | まだ処理中なら、202（受け付けた。まだ終わっていない）を返す |

</div>

別の流れは、裏側が立ち上げ直されると、途中でも消えてしまいます（本番に新しい版を出した時など）。その時、記録は「処理中」のまま残るので、30 分を過ぎたら「失敗」にしています。
「処理が途中で止まりました」が出たら、もう一度やり直してください。

### 8.6 できた Excel を渡す ― download_file

<div class="code-title">kosu/views/asynchronous_views.py（413〜427 行目）</div>

```python
def download_file(request):
    # バックアップの保存先（media フォルダ）の絶対パス
    backup_dir = Path(settings.MEDIA_ROOT).resolve()
    # 受け取るのはファイル名だけにする（フォルダの部分は捨てる。例: "../../.env" → ".env"）
    file_name = os.path.basename(request.GET.get('file_path') or '')
    file_path = (backup_dir / file_name).resolve()
    # 名前が空・media フォルダの直下でない・ファイルが無い場合は 404（ほかの場所のファイルは決して開かない）
    if not file_name or file_path.parent != backup_dir or not file_path.is_file():
        return JsonResponse(
            {
                'status': 'error',
                'message': 'ファイルが見つかりません。',
            },
            status=status.HTTP_404_NOT_FOUND,
        )
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `Path(settings.MEDIA_ROOT).resolve()` | バックアップの置き場（保管庫のいちばん上の `media/` フォルダ）の場所 |
| `os.path.basename(request.GET.get('file_path') or '')` | 届いた名前から、フォルダの部分を捨てて、ファイルの名前だけにする |
| `file_path.parent != backup_dir` | `media/` の真下のファイルでなければ、開かない |
| `status=status.HTTP_404_NOT_FOUND` | 名前が空・`media/` の外・ファイルが無い時は 404 |

</div>

このすぐ下（428〜447 行目）で、ファイルを「保存するファイル」として送り、**送り終えたら、裏側の Excel を消します**。同じバックアップを 2 回受け取ることはできません。もう一度要る時は、もう一度バックアップを押します。

### 8.7 tasks.py の 19 の仕事

`kosu/tasks.py`（1529 行）には、データ管理の 19 の住所に合わせて、19 の仕事が入っています。名前は、バックアップが `generate_…_backup`（例: `generate_member_backup`）、読み込みが `load_…_file`（例: `load_member_file`）、期間を決めた削除が `delete_…_data`（例: `delete_kosu_data`）の形です。

仕事の結果の決まりは、3 種類です。

| 仕事 | 結果 | `AsyncTask` の記録 |
|---|---|---|
| バックアップ（`generate_…`） | 作った Excel の場所（文字） | 成功。結果に Excel の場所 |
| 読み込み（`load_…`） | `({'status': 'success'}, None)` か `({'status': 'error', 'message': …}, None)` | 成功か失敗 |
| 削除（`delete_…`） | `None`（何も無い） | 成功 |

バックアップの Excel は、`settings.py` の `MEDIA_ROOT`（`media/` フォルダ）に保存します。工数データのバックアップの最後を見ます。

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

ファイルの名前は、工数データなら「工数データバックアップ_初めの日_終わりの日.xlsx」、人員なら「人員データバックアップ_今日の日付.xlsx」のように決まります。同じ名前のファイルがあれば、上書きされます。

読み込みの仕事には、どれも `@atomic_load` が付いています。途中で失敗した時は、それまでに消した行・足した行を **全部取り消して**、元のままにします。
読み込みの入り方は、データによって違います。

| データ | 読み込みの入り方 |
|---|---|
| 工数データ | 同じ人・同じ就業日の行だけ上書きし、ほかは足す |
| 工数区分定義 | 同じ Ver の名前の物だけ上書きする |
| 人員・班員 | もういる人は飛ばし、いない人だけ足す |
| 作業詳細の選択肢・管理者設定 | 全部消してから入れ直す |
| 問い合わせ | 全部足す |

<div class="box danger" markdown="1">

「削除開始」と「ロード開始」には、確かめの窓がありません。押すとすぐに、本番のデータが消えたり置きかわったりします。押す前に、必ずバックアップを取り、期間とファイルを確かめてください。毎日の運用での使い方は 09 巻『毎日の運用・本番に出す・困った時』にあります。

</div>

### 8.8 Django-Q ではない

<div class="box warn" markdown="1">

保管庫の `CLAUDE.md` には「`tasks.py` - Django-Q async tasks for backup/restore」とあり、`hozen_another/test_settings.py` には `Q_CLUSTER`（Django-Q という道具の設定）が残っています。`asynchronous_views.py` の 369 行目の説明書きにも「settings.py の Q_CLUSTER」とあります。
でも、**今のアプリは Django-Q を使っていません。** `requirements.txt` に Django-Q は無く、`settings.py` に `Q_CLUSTER` もありません。裏で動く仕事は、Python に最初から付いている `threading` で、別の流れとして動いています。
古い説明を信じて Django-Q の命令（`qcluster` など）を探しても、ありません。この名残の片付けは [15 巻の D-7](./15_直すべき所と直し方.md#62-d-7-画面の部品の記録lockが部品の一覧と食い違っている) にあります。

</div>

## 9. 共通の手順と一覧のページ分け

### 9.1 utils フォルダの 3 つのファイル

いくつもの窓口で使う手順は、`kosu/utils/` にまとめてあります。窓口の処理のファイルは、ここから借りてきて使います。

| ファイル | 行の数 | 中身 | 主に使う所 |
|---|---|---|---|
| `kosu_utils.py` | 861 | 工数の計算。1 日を 5 分ごとの 288 コマに分けて、作業内容・休憩を書き込む・確かめる・並べ替える手順（15 個） | `kosu_views.py`・`team_utils.py`・`tasks.py` |
| `main_utils.py` | 221 | 一覧のページ分け（`CustomPagination`）・休憩時間の初めの値・管理者設定の読み出し・日時や年月の変換 | ほとんど全部の窓口 |
| `team_utils.py` | 211 | 班員の入力状況を Excel に書く手順と、班員の従業員番号の並びを作る手順 | `team_views.py`・`main_views.py` |

`kosu_utils.py` の前提になる「288 コマ」の形は、ファイルの頭の説明書きにまとまっています。たとえば 8 時 30 分は、8 × 12 ＋ 30 ÷ 5 で 102 コマ目です。作業内容は 288 文字の文字で、1 文字が 1 コマ（5 分）を表します（`#` が未入力、`$` が休憩、`A`〜`Z`・`a`〜`x` が工数区分 1〜50）。

知らない名前の手順が出てきたら、VS Code で名前の上で <kbd>F12</kbd> を押すと、その手順の場所へ飛べます。

### 9.2 一覧のページ分け ― CustomPagination

一覧の窓口は、20 件などの決まった数ずつに分けて返します。これを **一覧のページ分け**（周りの人は「ページネーション」と呼びます）と言います。
このアプリでは、`main_utils.py` の `CustomPagination` が、その係です。

46 行目の `class CustomPagination(PageNumberPagination):` は、Django REST Framework の「ページの番号で分ける係」を元にした設計図で、47 行目で 1 ページの件数の初めの値を `page_size = 20` と決めています。その下で、件数を管理者設定から読み直します。

<div class="code-title">kosu/utils/main_utils.py（58〜66 行目）</div>

```python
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
| `def __init__(self):` | 係を作るたびに呼ばれる手順。`CustomPagination()` と書くたびに動く |
| `administrator_data.objects.order_by("id").last()` | 管理者設定の表から、いちばん後に作った 1 件を読む |
| `self.page_size = last_record.menu_row` | 管理者設定があれば、その「一覧表示項目数」を 1 ページの件数にする |

</div>

77〜83 行目の `get_paginated_response` が、返事の形（`count`・`page_size`・`results`。この巻の 5.2）を決めています。

1 ページの件数は、係を作るたびに、データの置き場から読み直します。管理者の画面で「一覧表示項目数」を変えると、次に一覧を開いた時から、すぐに変わります。

ページ分けを使っている窓口の処理は、写しで数えると 9 つです（`def_views.py` 2・`inquiry_views.py` 1・`kosu_views.py` 1・`main_views.py` 3・`member_views.py` 1・`team_views.py` 1）。どれも、この巻の 5.2 の `MemberList` と同じ 3 行の形で使っています。

```python
paginator = CustomPagination()
result_page = paginator.paginate_queryset(members, request)
return paginator.get_paginated_response(serializer.data)
```

画面から 2 ページ目を頼む時は、住所に `?page=2` を付けます（例: `/api/member_list/?page=2`）。

### 9.3 1 ページの件数は、どこで決まるか

<div class="box warn" markdown="1">

`settings.py` にも `'PAGE_SIZE': 20` と書いてありますが、**このアプリでは使われていません。** この値が自動で使われるのは、Django REST Framework の別の種類の窓口の処理だけで、このアプリの窓口の処理は、どれも `CustomPagination` を直接使っているからです。
1 ページの件数を変えたい時は、`settings.py` ではなく、管理者の画面の「一覧表示項目数」を変えてください。

</div>

| 場合 | 1 ページの件数 |
|---|---|
| 管理者設定が 1 件以上ある | いちばん後に作った管理者設定の「一覧表示項目数」 |
| 管理者設定が 1 件も無い | 20 |

「一覧表示項目数」（`menu_row`）は、表では文字の列です。そのため、返事の `page_size` も `"20"` のような文字になります。ページ分けそのものは、Django REST Framework が中で数に直すので、正しく動きます。

管理者設定を読む手順は、もう 1 つあります。

<div class="code-title">kosu/utils/main_utils.py（178〜182 行目）</div>

```python
def get_settings():
  admin_data = administrator_data.objects.order_by("id").last()
  if admin_data is None:
    admin_data = administrator_data.objects.create(menu_row='20')
  return admin_data
```

`get_settings` は、いちばん後に作った管理者設定を返し、1 件も無ければ、一覧表示項目数 20 で作ってから返します。問い合わせ担当者を調べる時などに使います。

## 10. 全体の設定（settings.py）

`hozen_another/settings.py`（351 行）は、裏側全体の設定です。ここでは、直す時や困った時に見る所だけを読みます。

### 10.1 秘密の設定と DEBUG

<div class="code-title">hozen_another/settings.py（35〜50 行目）</div>

```python
BASE_DIR = Path(__file__).resolve().parent.parent

# リポジトリ直下の .env ファイルを読み込み、中の値を環境変数（os.environ）に登録する
#   すでに同名の環境変数がある場合（Azure の構成設定など）はそちらが優先される
env = environ.Env()
env.read_env(os.path.join(BASE_DIR, '.env'))

# ============================================================
# セキュリティ・基本設定
# ============================================================

# 暗号化・署名（セッションやCSRFトークンなど）に使う秘密の鍵。.env から読み込む（未設定だと起動エラー）
SECRET_KEY=env('SECRET_KEY')

# デバッグモード（True: エラー時に詳細な画面を表示する開発用 / False: 本番用）。.env から真偽値として読み込む
DEBUG=env.bool('DEBUG')
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `BASE_DIR = Path(__file__).resolve().parent.parent` | 保管庫のいちばん上（`manage.py` がある所）の場所。ほかの設定は、ここを元にファイルの場所を決める |
| `env.read_env(os.path.join(BASE_DIR, '.env'))` | 保管庫のいちばん上の `.env` ファイルを読む。同じ名前の設定が本番の側にあれば、そちらが勝つ |
| `SECRET_KEY=env('SECRET_KEY')` | ログインの覚え書きや合言葉を作る時に使う秘密の鍵。`.env` に無いと、裏側が立ち上がらない |
| `DEBUG=env.bool('DEBUG')` | 開発用の詳しい表示にするか。`True` は手元、`False` は本番 |

</div>

`.env` には、`SECRET_KEY`・`DEBUG`・`DB_NAME`・`DB_USER`・`DB_PASSWORD`・`DB_HOST`・`HELP_PATH`（ヘルプの暗証）などを書きます。`.env` は保管庫に入れない決まりで、中の値は前任者から受け取ります（01 巻）。

<div class="box danger" markdown="1">

本番で `DEBUG` を `True` にしてはいけません。失敗した時に、コードの中身や設定の値が、だれにでも見える画面で返ってしまいます。手元の原因探しの時だけ `True` にしてください。

</div>

### 10.2 受け付ける住所（ALLOWED_HOSTS）

`ALLOWED_HOSTS`（57〜61 行目）には、「この住所あての頼みだけ受け付ける」という住所の並びが書いてあります。本番の住所と、手元の `localhost`・`127.0.0.1` です。
並びに無い住所あての頼みは、400（送った中身がおかしい）になります。12 月 15 日の版から、`env.list('ALLOWED_HOSTS', default=[…])` の形になり、`.env` や本番の設定（Azure の「環境変数」）に `ALLOWED_HOSTS` があれば、そちらが使われます。無ければ、ここに書いてある並びが使われます。すぐ下の「信頼できる送り元」（`CSRF_TRUSTED_ORIGINS`）も同じ形です。その初めの値に伏せ字が残っている事は、[15 巻の D-16](./15_直すべき所と直し方.md#65-d-16-信頼できる送信元の初めの値に伏せ字がそのまま入っている) にあります。

### 10.3 データの置き場

<div class="code-title">hozen_another/settings.py（223〜232 行目）</div>

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',  # PostgreSQL を使う
        'NAME': os.getenv('DB_NAME', ''),  # データベース名
        'USER': os.getenv('DB_USER', ''),  # 接続ユーザー名
        'PASSWORD': os.getenv('DB_PASSWORD', ''),  # 接続パスワード
        'HOST': os.getenv('DB_HOST', ''),  # データベースサーバーのホスト名
        'PORT': '5432',  # PostgreSQL の標準ポート番号
    }
}
```

データの置き場は PostgreSQL です。つなぐ先の名前・利用者・暗証・住所は、`.env`（本番では本番の側の設定）から読みます。`os.getenv('DB_NAME', '')` は、「`DB_NAME` を読む。無ければ空の文字にする」という意味です。
自動の確かめの時だけ、`test_settings.py` で、メモリの上の置き場に差し替えます（この巻の 10.8）。

### 10.4 ログインの覚え書きの設定

<div class="code-title">hozen_another/settings.py（157〜169 行目）</div>

```python
# セッションの保存先: データベース（django_session テーブル）
SESSION_ENGINE = 'django.contrib.sessions.backends.db'

# セッションCookieの有効期間（秒）
#   315,360,000秒 = 3,650日（約10年）。実質的に「ログアウトするまでログイン状態を保つ」設定
SESSION_COOKIE_AGE = 315360000

# セッションCookieは、別のサイトからのリクエストには付けさせない（Lax）
#   画面と API は同じサーバー（同じオリジン）から出しているので、Lax にしても困ることはない。
#   別のサイトに置いた罠のページから、ログイン中の人として操作されるのを防ぐ
SESSION_COOKIE_SAMESITE = 'Lax'
# HTTPS 通信のときだけセッションCookieを送る（手元の http://localhost でも、ブラウザは送る）
SESSION_COOKIE_SECURE = True
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `SESSION_ENGINE = 'django.contrib.sessions.backends.db'` | ログインの覚え書きの中身を、データの置き場の `django_session` の表にしまう。ブラウザには、覚え書きの番号だけを渡す |
| `SESSION_COOKIE_AGE = 315360000` | 覚え書きの長さ。3 億 1536 万秒＝約 10 年。ログアウトしない限り、ずっとログインしたまま |
| `SESSION_COOKIE_SAMESITE = 'Lax'` | よそのサイトから来た書き込みの頼みには、ブラウザの覚え書きを付けさせない |
| `SESSION_COOKIE_SECURE = True` | 安全なつなぎ方（`https`）の時だけ送る。手元の `http://localhost` は、ブラウザが特別に送ってくれる |

</div>

裏側を立ち上げ直しても、ログインの覚え書きはデータの置き場に残るので、ログインは切れません。

### 10.5 よそからの頼みと合言葉の設定

114〜123 行目の `CORS_ALLOWED_ORIGINS` は、「よその住所（送り元）の画面から、裏側を呼んでよいか」の並びです（周りの人は「CORS」と呼びます）。`http://localhost:3000`・`http://localhost:8000`・`http://127.0.0.1:8000` が入っていて、`CORS_ALLOW_CREDENTIALS = True` で、ブラウザの覚え書きも一緒に送れるようにしています。

`CSRF_TRUSTED_ORIGINS`（287〜294 行目）は、合言葉の確かめで「信用してよい送り元」の並びです。`.env` や本番の設定に同じ名前の値があれば、そちらが使われます。無ければ、ここに書いてある初めの値（本番の住所の代わりの伏せ字〔15 巻の D-16〕と、`http://localhost:8000`・`http://127.0.0.1:8000`）が使われます。

<div class="box warn" markdown="1">

どちらの並びの初めの値にも、Vite の開発用の画面の `http://localhost:5173` は入っていません。そのため、`.env` で決めないままだと、5173 で開いた画面からは、ログインした後の書き込み（登録・ログアウトなど）が、全部 403 になります（この巻の 4.3）。
手元の `.env` に、下の 1 行を足せば直ります（12 月 19 日に確かめました。[15 巻の D-15](./15_直すべき所と直し方.md#64-d-15-手元の画面localhost5173から書き込むと403-になる)）。

</div>

```text
CSRF_TRUSTED_ORIGINS=http://localhost:5173,http://localhost:8000,http://127.0.0.1:8000
```

`.env` に書くと初めの値は使われなくなるので、8000 番の 2 つも一緒に書きます。

<div class="code-title">hozen_another/settings.py（299〜301 行目）</div>

```python
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
# CSRF トークンの Cookie も、本番（DEBUG=False）では HTTPS の時だけ送る
CSRF_COOKIE_SECURE = not DEBUG
```

本番では、手前の中継が `https` で受けた頼みを、中のアプリへは `http` で渡します。`SECURE_PROXY_SSL_HEADER` は、中継が付ける見出しを見て「本当は `https` だった」と分かるようにする設定です。`CSRF_COOKIE_SECURE = not DEBUG` は、本番（`DEBUG` が `False`）では、合言葉の覚え書きを `https` の時だけ送る設定です。

### 10.6 画面の骨組みと部品の置き場

<div class="code-title">hozen_another/settings.py（206〜212 行目）</div>

```python
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'frontend/build/static'),
]

# Reactのbuild内のindex.htmlをテンプレートとして指定
#   main_views.py の react_view が render(request, 'index.html') でこのファイルを返す
TEMPLATES[0]['DIRS'] = [os.path.join(BASE_DIR, 'frontend/build')]
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `STATICFILES_DIRS = [ … 'frontend/build/static' … ]` | 画面側の部品のファイル（JavaScript・CSS・画像）の置き場 |
| `TEMPLATES[0]['DIRS'] = [ … 'frontend/build' … ]` | `react_view` が返す `index.html` を探すフォルダ |

</div>

どちらも `frontend/build/` で、画面側を `npm run build` で組み立てた結果です。組み立てていないと、`/` を開いた時に「`index.html` が無い」という失敗（500）になります。

本番では、`python manage.py collectstatic` という命令で、部品のファイルを `staticfiles/`（285 行目の `STATIC_ROOT`）に集めます。9 番の関所の WhiteNoise が、そこから `/static/…` のファイルを返します。305 行目の `CompressedManifestStaticFilesStorage` は、集める時にファイルを小さくし、ファイルの名前に中身の印を付ける方式です（中身が変わると名前も変わるので、ブラウザが古い部品を使い続けない）。

### 10.7 動いた記録（web_console.log）

<div class="code-title">hozen_another/settings.py（333〜351 行目）</div>

```python
    'handlers': {
        'web_console': {
            'level': 'INFO',  # INFO 以上の重要度のログを出力する
            'class': 'logging.handlers.RotatingFileHandler',  # 一定サイズでファイルを切り替える出力方式
            'formatter': 'simple',  # 上で定義した書式を使う
            'filename': os.path.join(BASE_DIR, 'web_console.log'),  # 出力先ファイル
            'maxBytes': 1024 * 1024 * 1,  # 最大ファイルサイズ (1MB)
            'backupCount': 1,  # 古いログを1世代（web_console.log.1）だけ残す
            'encoding': 'utf-8',  # 文字コード（日本語を正しく書き込むため UTF-8）
        },
    },
    # ロガー（ログを受け付ける窓口）の設定
    'loggers': {
        'views_logger': {
            'handlers': ['web_console'],  # web_console（ファイル）に出力する
            'level': 'INFO',  # INFO 以上を受け付ける
            'propagate': False,  # 上位のロガーには渡さない（同じログが二重に出力されるのを防ぐ）
        },
    },
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `'filename': os.path.join(BASE_DIR, 'web_console.log')` | 保管庫のいちばん上の `web_console.log` に書く |
| `'maxBytes'` と `'backupCount': 1` | 1MB を超えたら新しいファイルに切り替え、古い物は 1 つ（`web_console.log.1`）だけ残す |
| `'views_logger': { … }` | 書き込む時の名前。コードの中で `logging.getLogger('views_logger')` と書いて使う |

</div>

`web_console.log` に書かれるのは、`views_logger` で書いた物だけです。今のコードでは、読み込みの仕事の警告（「従業員番号 … は既に存在するためスキップしました。」など）と、裏で動いた仕事の記録が見つからなかった時の警告だけです。**裏側の失敗（500）の中身は、ここには書かれません**（この巻の 12.2）。

<div class="box memo" markdown="1">

`settings.py` の 319 行目の説明書きには「`print()` の出力を `views_logger` に送るようにしており」とありますが、これは古い説明です。今は、`main_views.py` の 81〜83 行目にあるとおり、`print` は `web_console.log` に入りません。

</div>

### 10.8 test_settings.py ― 自動の確かめの時だけの設定

自動の確かめ（`python manage.py test kosu --settings=hozen_another.test_settings`）では、23 行目の `from .settings import *` で `settings.py` を全部読んでから、合わない所だけを差し替えます。

| 差し替える所 | 中身 | わけ |
|---|---|---|
| `TESTING = True` | 自動の確かめの目印 | 裏で動く仕事を、別の流れにせず、その場で動かすため（この巻の 8.3） |
| `DATABASES` | メモリの上の SQLite（`:memory:`） | 毎回まっさらで、速い。PostgreSQL が無くても流せる |
| `MIGRATION_MODULES` | 手順書を使わない | 表の形の決まりから直接表を作るので、準備が速い |
| `REST_FRAMEWORK` | ヘルプの呼び出し回数の上限を外す | 同じ確かめの中で、何度もヘルプを呼ぶため |
| `MEDIA_ROOT` | 毎回新しい一時フォルダ | バックアップの Excel が `media/` に溜まらないように |
| `LOGGING` の書き出す先 | 毎回新しい一時フォルダ | `web_console.log` に確かめの警告が書き足されないように |

`settings.py` を読むので、自動の確かめの時も `.env` の `SECRET_KEY` と `DEBUG` は要ります。41〜46 行目の `Q_CLUSTER` は、使っていない名残です（この巻の 8.8）。
裏側の自動の確かめは 350 個（`test_backend.py` 334・`test_security.py` 16）です。`test_backend.py` の頭の「全331件」は古い数です。自動の確かめの書き方と流し方は、12 巻『自動の確かめ（テスト）』にあります。

## 11. よくある直し

ここでは、よくある 4 つの直しの手順を書きます。見本のコードは、写しの、さらに別の写しに入れて、自動の確かめを全部流して確かめました（349 個に、足した 3 個を加えた 352 個が全部うまくいった）。

<div class="box point" markdown="1">

どの直しも、最後に自動の確かめを全部流します。今の 350 個が全部うまくいっていることを確かめてから、直し始めてください。直した後に落ちる物があれば、それは直しのせいです。

</div>

### 11.1 窓口を 1 つ足す

例として、「人員の人数を返す窓口」（`/api/member_count/`、「権限」のある人だけ）を足します。順番は、**窓口の処理 → 行き先の表 → 使ってよい範囲 → 自動の確かめ** です。

<div class="steps" markdown="1">

<div class="step" markdown="1">

**窓口の処理を書く。** `kosu/views/member_views.py` のいちばん下に、次を足します。

```python
class MemberCount(APIView):
  permission_classes = [HasAuthority]

  def get(self, request):
    n = member.objects.count()
    return Response({'count': n})
```

`APIView`・`HasAuthority`・`member`・`Response` は、このファイルの頭で、もう借りてきてあります。別のファイルに書く時は、頭の `import` の行も見てください。

</div>

<div class="step" markdown="1">

**行き先の表に足す。** `kosu/urls.py` の人員の住所の並び（`member_delete` の下）に、次を足します。住所の最後の `/` を忘れないでください（この巻の 3.4）。

```python
path('member_count/',
     member_views.MemberCount.as_view(),
     name='member_count'),
```

</div>

<div class="step" markdown="1">

**使ってよい範囲を決める。** 1. の `permission_classes = [HasAuthority]` がそれです。書かなければ、ログインした人ならだれでも使えます（この巻の 4.6）。管理者だけにするなら `[IsAdministrator]` にします。

</div>

<div class="step" markdown="1">

**手元で動かして確かめる。** `python manage.py runserver` で立ち上げ、「権限」のある人でログインしてから、ブラウザで `http://localhost:8000/api/member_count/` を開きます。`{"count":7}` のような返事が出れば、つながっています。

</div>

<div class="step" markdown="1">

**自動の確かめを足す。** `kosu/tests/` に新しいファイル（例: `test_member_count.py`）を作って書きます（下の見本）。

</div>

<div class="step" markdown="1">

**自動の確かめを全部流す。** この巻の 1.4 の、自動の確かめの命令を打ち、全部うまくいくことを確かめます。

</div>

<div class="step" markdown="1">

**画面から使う。** 画面側で、この窓口を呼ぶ部品を作ります（05 巻）。

</div>

</div>

自動の確かめの見本です。`test_backend.py` の `BaseTestCase` を借りると、確かめ用の人員（従業員番号 12345 の管理者と、99999 の「権限」の無い人）と、ログインの手順が使えます。

```python
from kosu.tests.test_backend import BaseTestCase


class TestMemberCount(BaseTestCase):
    def test_count(self):
        self.login_as_admin()
        res = self.client.get('/api/member_count/')
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data['count'], 2)

    def test_count_normal(self):
        self.login_as_normal()
        res = self.client.get('/api/member_count/')
        self.assertEqual(res.status_code, 403)
```

`assertEqual(A, B)` は、「A と B が同じでなければ、失敗にする」という確かめです。1 つ目は「管理者なら 200 で、2 人と返る」、2 つ目は「『権限』の無い人なら 403」を確かめています。

### 11.2 返す項目を足す

表の列ではない値を、返事に足したい時があります。例として、人員の返事に「異動・退社しているか」（`is_retired`）を足します。形の変換係（`kosu/views/serializers.py`）を、次のように直します。

```python
class MemberSerializer(serializers.ModelSerializer):
  is_retired = serializers.SerializerMethodField()

  class Meta:
    model = member
    fields = '__all__'

  def get_is_retired(self, obj):
    return obj.shop == '異動・退社'
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `serializers.SerializerMethodField()` | 「下の手順で計算した値を返す項目」を作る。返すだけで、届いた中身からは受け取らない |
| `def get_is_retired(self, obj):` | `get_` ＋ 項目の名前、という名前の手順が、自動で呼ばれる。`obj` は人員の 1 行 |
| `return obj.shop == '異動・退社'` | ショップが「異動・退社」なら `true`、ほかは `false` |

</div>

`MemberSerializer` は、人員の一覧だけでなく、ログインしている人を返す時など、いろいろな窓口で使われています（この巻の 6.2）。足した項目は、その全部の返事に入ります。
足した後は、自動の確かめに「返事に `is_retired` がある」こと（`self.assertIn('is_retired', …)`）を足し、全部を流してください。

### 11.3 表に列を足す

表に列を足す時は、`kosu/models.py` を直し、`python manage.py makemigrations` で表の形を変える手順書を作り、`python manage.py migrate` で当てます。くわしい手順と、本番に当てる時の気を付ける事は、08 巻『データのしまい方』にあります。

変換係はどれも `fields = '__all__'` なので、列を足せば、返事にも自動で入ります。そのほかに、次の所も見てください。

| 見る所 | わけ |
|---|---|
| `kosu/tasks.py` のバックアップと読み込み | Excel の列は、手で並べて書いてある。足した列は、バックアップにも読み込みにも入らない |
| `kosu/signals.py` | 操作履歴は全部の列を見るので、直す必要は無い |
| 窓口の処理の確かめ | 人員の登録・編集のように、届いた中身を自分で確かめている所 |
| 画面側 | 新しい列を出す・入れる部品（05 巻） |

### 11.4 使ってよい範囲を変える

たとえば、問い合わせの一覧を管理者だけにしたい時は、`inquiry_views.py` の `InquirList` に、`permission_classes = [IsAdministrator]` を足します。ファイルの頭で `IsAdministrator` を借りてくる行も足します。

```python
from ..permissions import IsAdministrator
```

範囲を変えた時は、次の 2 つも直します。

- **画面側。** メインメニューのボタンを出すかどうかは、画面側で、ログインしている人の「権限」「管理者」の印を見て決めています。裏側だけ変えると、ボタンは出るのに押すと 403 で戻される、ということになります（05 巻）。
- **自動の確かめ。** 「権限」の無い人・管理者でない人で頼んで、403 になることを確かめる物を足します。今ある確かめが、範囲を変えたせいで落ちることもあります。

## 12. 困った時

### 12.1 返事の番号から見当を付ける

まず、ブラウザの開発者ツール（<kbd>F12</kbd>）の「ネットワーク」で、失敗した頼みの **返事の番号** と **返事の中身** を見ます。番号から、見る所の見当が付きます。

| 番号 | よくあるわけ | まず見る所 |
|---|---|---|
| 400 | 送った中身が足りない・形が違う。日付が正しくない。ログインの従業員番号が無い | 窓口の処理の `return Response( … status=400)` の行。返事の中身の `message` を、その文で探す |
| 401 | ログインしていない。ログインの覚え書きに工数区分定義 Ver が無い | ログインし直す。`permissions.py`（この巻の 4.4） |
| 403 | 「権限」「管理者」が無い。合言葉が合わない（`CSRF Failed`） | 人員の画面の印。`permissions.py`・窓口の処理の中の確かめ（この巻の 4.6）。5173 から使っていないか（この巻の 4.3） |
| 404 | 1 件を探したが無い | 住所の番号が正しいか。窓口の処理の `get_object` |
| 405 | 頼み方が違う（`GET` と `POST` を取り違えた） | `kosu/urls.py` の行き先と、窓口の処理の `def get`・`def post` |
| 429 | ヘルプを 1 時間に 6 回以上頼んだ | 1 時間待つ。手元なら `runserver` を立ち上げ直す（この巻の 4.8） |
| 500 | 裏側で思いがけない失敗が起きた | 下の 12.2 と 12.3。手元で同じ事をして、動いた記録を見る |
| 200 で画面の骨組みが返る | 住所の綴り違い・最後の `/` が無い | `kosu/urls.py` の住所（この巻の 3.4） |

<div class="box memo" markdown="1">

前は、工数集計でデータが無い日・月・年を選ぶと 500 になっていました（前の B-23。12 月 15 日の版で直りました）。困った時は、まず 15 巻に同じ症状が無いかを見てください。

</div>

### 12.2 動いた記録と管理者の画面を見る

管理者は、画面から次の 3 つの記録を見られます。

| 見たい物 | 管理者メニューの画面 | 窓口 | 中身 |
|---|---|---|---|
| 動いた記録 | 設定変更（「バックエンドログ表示」を入れると、設定変更とメインメニューの下に出る） | `/api/web_console_log/` | `web_console.log` の中身。画面は 5 秒ごとに読み直す |
| 裏で動いた仕事の記録 | 非同期タスクデータ管理 | `/api/manager_task/` | バックアップなどの受付番号・状態（処理中・成功・失敗）・結果 |
| 操作履歴 | データ操作履歴管理 | `/api/manager_history/` | だれが、いつ、どの表の、どの行を、どう変えたか |

バックアップや読み込みが失敗した時は、まず「裏で動いた仕事の記録」の結果を見ます。読み込みで飛ばした行があれば、「動いた記録」に警告が出ています。データがいつの間にか変わっていた時は、「操作履歴」を見ます（この巻の 7.5 の、残らない場合にも気を付けてください）。

<div class="box warn" markdown="1">

**裏側の失敗（500）の中身は、どの記録にも残りません。** `web_console.log` に書かれるのは `views_logger` で書いた物だけで（この巻の 10.7）、Django は、`DEBUG` が `False` の時、失敗の中身を画面にも記録にも出しません。手元で確かめると、本番と同じ `DEBUG=False` では、返事は「Server Error (500)」の 1 行だけで、立ち上げた画面にも何も出ませんでした。
本番の 500 は、手元で同じ操作をして、`DEBUG=True` で原因を探します。

</div>

### 12.3 print の行き先

手元で原因を探す時は、窓口の処理の中に、一時的に `print( … )` を書くのがいちばん手軽です。

| どこで動かしたか | `print` の行き先 |
|---|---|
| 手元の `python manage.py runserver` | `runserver` を打った画面（VS Code の下の、文字で命令する画面） |
| 自動の確かめ | 確かめを流した画面 |
| 本番 | 本番の側の記録。見方は 09 巻 |

`print` は、`web_console.log` には入りません（この巻の 10.7）。管理者の画面で見えるようにしたい時は、`views_logger.info( … )` で書きます。調べ終わったら、足した `print` は必ず消してください。

手元で `DEBUG=True` にしていると、500 の時に、`runserver` の画面に失敗の中身（どのファイルの何行目で、何が起きたか）が出ます。開発者ツールの「ネットワーク」で返事の中身を見ると、同じ内容が、詳しい画面として返ってきています。
いちばん下の行に失敗の種類と文（例: `ValueError: …`）が、その上に、通ってきたファイルと行が並びます。下から読んで、`kosu/` の中のファイルが出てくる最初の行が、まず見る所です。

### 12.4 原因探しの順番

<div class="steps" markdown="1">

1. **15 巻を見る。** 同じ症状があれば、直し方まで書いてあります。
2. **返事の番号と中身を見る**（この巻の 12.1）。
3. **窓口の処理を探す。** 住所を `kosu/urls.py` で探します（この巻の 3.3）。返事の文（例: `ERROR048`）で `kosu/` の中を探すのも早道です（VS Code の <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>F</kbd>）。
4. **手元で同じ事をする。** 本番のデータが要る時は、バックアップを取って手元に読み込みます（09 巻）。`print` や `DEBUG=True` で中を見ます（この巻の 12.3）。
5. **直したら、自動の確かめを足して、全部を流す**（12 巻）。

</div>

<div class="summary" markdown="1">

この巻のまとめ

- 裏側は `hozen_another/`（全体の設定）と `kosu/`（このアプリの本体）の 2 つのフォルダでできています。命令は、保管庫のいちばん上の `manage.py` から出します
- どの頼みも、関所（10 個）→ 行き先の表（2 枚）→ 本人の確かめと使ってよい範囲 → 窓口の処理 → 形の変換係 → 表 の順に通ります
- 窓口は `kosu/urls.py` の 85 か所で、どれも `/api/` で始まります。表に無い住所や、最後の `/` を忘れた住所は、404 ではなく画面の骨組み（200）が返ります
- 本人の確かめと使ってよい範囲は `permissions.py` にあります。ログインしていなければ 401、「権限」「管理者」が無い・合言葉が合わなければ 403 です
- 窓口の処理は、`request.data` で中身を受け取り、形の変換係の `is_valid()` と `save()` で確かめてしまい、`Response( … status=…)` で返事の番号を決めます
- 操作履歴は、関所の控え・`apps.py` の `ready`・`signals.py` の 3 つが組になって、自動で残ります。`.update()` や裏で動く仕事の変更は、うまく残りません
- バックアップなどは、受付番号をすぐ返して `threading` の別の流れで動き、画面が 1 秒ごとに聞きに来ます。Django-Q は使っていません
- 1 ページの件数は管理者設定の「一覧表示項目数」で決まり、500 の中身はどの記録にも残りません。困った時は、返事の番号から見当を付けて、手元で同じ事をして探します

</div>

<div class="nextnav" markdown="1">

[← 06 巻 裏側を書く言葉](./06_Python基礎.md)

[08 巻 データのしまい方 →](./08_データベースとモデル.md)

</div>
