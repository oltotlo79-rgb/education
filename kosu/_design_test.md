<div class="kosu-style" hidden><link rel="stylesheet" href="assets/kosu.css"></div>

<div class="cover" markdown="1">

<p class="vol">第 7 巻</p>

# 裏側のしくみ（Django）

<p class="lead">画面で「登録」を押した後、データがどこを通って、どこにしまわれるのかを、ふつうの言葉で順に見ていきます。</p>

<p class="meta">読む時間の目安: 60 分 ／ 対象のアプリ: 2026 年 11 月 27 日の版（6338cfa）</p>

</div>

<div class="goals" markdown="1">

この巻で分かること

- 画面からの頼みが、裏側のどのファイルに届くか
- データを保存する前に、だれが中身を確かめているか
- 困った時に、どこから読めばよいか

</div>

<div class="toc" markdown="1">

目次


- [1. 全体の流れ](#1-全体の流れ)
    - [1.1 箱の見本](#11-箱の見本)
- [2. 手順の見本](#2-手順の見本)

</div>

## 1. 全体の流れ

ふつうの文章です。**太字**や `kosu/models.py` のようなファイル名、<kbd>Ctrl</kbd> + <kbd>C</kbd> のようなキーも使います。[次の巻へのリンク](./08_データベースとモデル.md)。

<figure class="fig"><img src="assets/fig/_sample.svg" alt="全体の図"><figcaption><b>図 7-1</b>画面側・裏側・データの置き場の関係</figcaption></figure>

### 1.1 箱の見本

<div class="box point" markdown="1">

大事なことは、この青い箱に書きます。

</div>

<div class="box tip" markdown="1">

知っていると楽になることです。

</div>

<div class="box warn" markdown="1">

気を付けることです。**ここを間違えると、画面が出なくなります。**

</div>

<div class="box danger" markdown="1">

本番のデータが消える操作です。必ずバックアップを取ってから押します。

</div>

<div class="box example" markdown="1">

裏側は、レストランの厨房のような所です。

</div>

<div class="box try" markdown="1">

手元のパソコンで、実際に動かしてみましょう。

</div>

<div class="box memo" markdown="1">

細かい話です。読み飛ばしてもかまいません。

</div>

<div class="box term" markdown="1">

**セッション**: ログインした人を、裏側が覚えておくための覚え書きです。

</div>

## 2. 手順の見本

<div class="steps" markdown="1">

<div class="step" markdown="1">

**黒い画面を開きます。** VS Code の上のメニューから「ターミナル」→「新しいターミナル」を選びます。

</div>

<div class="step" markdown="1">

**次の命令を打ちます。**

```powershell
cd hozen-kosu-React
python manage.py runserver
```

</div>

<div class="step" markdown="1">

**ブラウザで開きます。** `http://localhost:8000/` を開きます。

</div>

</div>

<div class="steps" markdown="1">

1. コードの無い手順は、ふつうの番号付きの箇条書きで書けます。
2. 番号は自動で付きます。

</div>

<div class="code-title">kosu/models.py（30〜34 行目）</div>

```python
class member(models.Model):
    # 従業員番号（ログインに使う）
    employee_no = models.IntegerField('従業員番号', primary_key=True)
    name = models.CharField('氏名', max_length=100)
```

<div class="explain" markdown="1">

| 書いてあること | 意味（ふつうの言葉で） |
|---|---|
| `class member(models.Model):` | 「人員」という表の形を、ここから決めます |
| `employee_no = ...` | 従業員番号の列。同じ番号の人は 2 人いられません |

</div>

| 画面 | 開くファイル | 窓口 |
|---|---|---|
| 工数入力 | `frontend/src/KosuPage/KosuNew.tsx` | `/api/kosu_new/` |
| 工数一覧 | `frontend/src/KosuPage/KosuList.tsx` | `/api/kosu_list/` |
| 人員一覧 | `frontend/src/MemberPage/MemberList.tsx` | `/api/member_list/` |

<div class="folder" markdown="1">

`kosu/views/` ― 窓口の処理

画面からの頼みを受けて、返事を作るファイルが入っています。

| ファイル | 役割 |
|---|---|
| `kosu_views.py` | 工数の入力・一覧・集計の窓口 |
| `member_views.py` | 人員の登録・一覧の窓口 |

</div>

<span class="tag must">すぐ</span> <span class="tag should">早めに</span> <span class="tag easy">かんたん</span> <span class="tag info">情報</span>

> 引用の見本です。

<div class="summary" markdown="1">

この巻のまとめ

- 画面からの頼みは、`kosu/urls.py` で行き先が決まります
- データの形は `kosu/models.py` に書いてあります

</div>

<div class="nextnav" markdown="1">

[← 第 6 巻 Python の読み方](./06_Python基礎.md)

[第 8 巻 データのしまい方 →](./08_データベースとモデル.md)

</div>
