"""05 巻「画面側のしくみ（React）」の図。

    python kosu/_tools/figs/fig_05.py

で kosu/assets/fig/05-1.svg 〜 05-6.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402


# ---------------------------------------------------------------- 05-1 frontend の地図
def fig1():
    f = Fig(760, 560, "frontend フォルダの地図")
    f.band(10, 10, 740, 540, "frontend/ フォルダ（画面側のすべて）", "gray", label_size=14)
    f.band(26, 48, 432, 488, "src/ ― 画面のもと（直すのは、ほとんどここ）", "blue", label_size=13)
    f.box(44, 84, 396, 52, "index.tsx", "入口と、住所ごとの行き先の表", "navy",
          title_size=14, sub_size=12.5)
    cells = [
        ("MainPage", "ログイン・メニュー（3）", "blue"),
        ("KosuPage", "工数の画面（9）", "blue"),
        ("DefinitionPage", "工数区分定義の画面（11）", "blue"),
        ("MemberPage", "人員の画面（5）", "blue"),
        ("TeamPage", "班員の画面（7）", "blue"),
        ("InquirPage", "問い合わせの画面（5）", "blue"),
        ("AdministratorPage", "管理者の画面（9）", "blue"),
        ("Components", "共通の部品（16）", "teal"),
        ("styles", "見た目のファイル（60）", "gray"),
        ("tests", "自動の確かめ（65）", "navy"),
        ("api", "窓口に頼む道具（1）", "green"),
        ("img", "画像（10）", "gray"),
    ]
    for i, (t, s, c) in enumerate(cells):
        col, row = i % 2, i // 2
        f.box(44 + col * 204, 150 + row * 62, 192, 52, t, s, c, title_size=13.5, sub_size=12)
    f.text(242, 526, "かっこの中の数は、ファイルの数", 12, "#4b5563", anchor="middle")
    right = [
        ("index.html", "最初に読む画面の骨組み", "white", False),
        ("package.json", "使う部品と、命令の一覧", "white", False),
        ("vite.config.mts", "立ち上げ・組み立ての決まり", "white", False),
        ("tsconfig.json", "TypeScript の確かめの決まり", "white", False),
        ("public/", "そのまま配る物（印の絵など）", "white", False),
        ("build/", "組み立てた結果。裏側が配る", "green", False),
        ("dist/", "古い組み立ての結果（使わない）", "gray", True),
    ]
    for i, (t, s, c, d) in enumerate(right):
        f.box(476, 52 + i * 69, 258, 58, t, s, c, title_size=14, sub_size=12, dashed=d)
    f.save(FIG / "05-1.svg")


# ---------------------------------------------------------------- 05-2 住所を開いてから画面が出るまで
def fig2():
    f = Fig(760, 470, "住所を開いてから画面が出るまで")
    a = f.box(20, 30, 220, 92, "ブラウザ", "/member-list を開く", "blue", badge="1")
    b = f.box(270, 30, 220, 92, "裏側（Django）", "/api/ でなければ\nindex.html を返す", "green", badge="2")
    c = f.box(520, 30, 220, 92, "index.tsx", "行き先の表で\nMemberList を選ぶ", "blue", badge="3")
    f.arrow_lr(a, b, "頼む")
    f.arrow_lr(b, c, "読み込む")
    d = f.box(520, 180, 220, 92, "MemberList", "/api/member_list/ に\n一覧を頼む", "blue", badge="4")
    e = f.box(270, 180, 220, 92, "裏側の窓口", "ログインしているか\n使ってよい人か確かめる", "green", badge="5")
    f.arrow_tb(c, d)
    f.arrow_rl(d, e, "頼む")
    r1 = f.box(20, 340, 220, 100, "200（うまくいった）", "返ってきた一覧で\n表を描く", "teal")
    r2 = f.box(270, 340, 220, 100, "401（ログインしていない）", "navigate(\"/login\")\nログインの画面へ移る", "navy")
    r3 = f.box(520, 340, 220, 100, "403（使ってよい人でない）", "navigate(\"/\")\nメインメニューへ移る", "gray")
    f.line(330, 276, 130, 334, "返事の番号", label_anchor="end", label_dx=-6)
    f.arrow_tb(e, r2)
    f.line(430, 276, 630, 334, "")
    f.save(FIG / "05-2.svg")


# ---------------------------------------------------------------- 05-3 部品が部品を使う
def fig3():
    f = Fig(760, 450, "人員一覧の画面と、中で使う部品")
    f.box(20, 30, 250, 390, "MemberList", "", "blue", title_size=17,
          sub_lines=[
              "（人員一覧の画面。親）",
              "",
              "覚えている値:",
              "data（表に出す人員）",
              "searchNumber・searchShop",
              "（入力中の検索の条件）",
              "currentPage（今のページ）",
              "totalPages（全部のページ数）",
              "loading（読み込み中か）",
              "error（エラーの文）",
          ], sub_size=13)
    kids = [
        ("ShopSelect", "value・onChange", "ショップを選ぶ欄"),
        ("TableContainer", "searchBarRef・\nheaderRef・中身", "表の外枠（高さを合わせる）"),
        ("Pagination", "currentPage・totalPages・\nsetCurrentPage・\nボタンの色 2 つ", "最初・前・次・最後のボタン"),
        ("Loading", "isLoading", "読み込み中の絵"),
    ]
    ys = [20, 128, 236, 344]
    for (name, props, what), y in zip(kids, ys):
        k = f.box(440, y, 300, 88, name, what, "teal", title_size=15)
        n = props.count("\n")
        f.line(274, y + 44, 434, y + 44, props, label_anchor="middle", label_dx=0,
               label_dy=-8 - n * 17)
    f.line(434, 86, 278, 86, "選んだら知らせる", dashed=True, label_anchor="middle", label_dx=0, label_dy=16)
    f.line(434, 304, 278, 304, "押したら知らせる", dashed=True, label_anchor="middle", label_dx=0, label_dy=16)
    f.save(FIG / "05-3.svg")


# ---------------------------------------------------------------- 05-4 人員一覧の画面の流れ
def fig4():
    f = Fig(760, 560, "人員一覧の画面が動く順番")
    steps = [
        ("1", "画面が出る", "覚える値を最初の値にする。loading が true なので、読み込み中の絵だけ出す"),
        ("2", "useEffect が動く", "読み込んだ直後と、見張っている値が変わった時に fetchData を呼ぶ"),
        ("3", "窓口に頼む", "api.get(\"/api/member_list/\") にページの番号と検索の条件を付ける"),
        ("4", "返事を覚える", "results を setData、count と page_size から全部のページ数を計算"),
        ("5", "表を描き直す", "loading が false になり、覚えた値で表とボタンを描く"),
        ("6", "「検索」・ページのボタン", "条件やページの番号を覚え直す（setCurrentPage など）"),
    ]
    boxes = []
    for i, (n, t, s) in enumerate(steps):
        y = 20 + i * 88
        boxes.append(f.box(70, y, 460, 70, t, s, "blue", badge=n, align="left", title_size=14.5, sub_size=12))
    for a, b in zip(boxes, boxes[1:]):
        f.arrow_tb(a, b)
    srv = f.box(590, 196, 150, 158, "裏側の窓口", "member_list\n人員の表から\n1 ページ分を\n選んで返す", "green")
    f.line(534, 231, 584, 231, "頼み", label_anchor="middle", label_dx=0)
    f.line(584, 319, 534, 319, "返事", label_anchor="middle", label_dx=0, label_dy=-8)
    f.path("M 66 515 L 30 515 L 30 143 L 62 143", label="もう一度", lx=36, ly=330)
    f.save(FIG / "05-4.svg")


# ---------------------------------------------------------------- 05-5 手元と本番
def fig5():
    f = Fig(760, 520, "手元と本番で、画面がどこから来るか")
    f.band(10, 10, 740, 230, "手元（npm start と python manage.py runserver）", "gray")
    a = f.box(30, 60, 170, 150, "ブラウザ", "localhost:5173\nを開く", "blue")
    v = f.box(270, 46, 200, 84, "Vite（5173 番）", "src/ をその場で\n組み立てて渡す", "blue")
    d = f.box(270, 146, 200, 80, "中継", "/api/ で始まる頼みは\n8000 番へ回す", "white")
    j = f.box(540, 60, 190, 150, "Django（8000 番）", "窓口の処理\n↓\nデータの置き場", "green")
    f.line(204, 100, 264, 88, "画面", label_anchor="middle", label_dx=0)
    f.line(204, 170, 264, 186, "/api/…", label_anchor="middle", label_dx=0, label_dy=16)
    f.arrow_lr(d, j, "")
    f.band(10, 260, 740, 250, "本番（Azure の上で Django が全部を配る）", "gray")
    b = f.box(30, 320, 170, 150, "ブラウザ", "本番の住所\nを開く", "blue")
    p1 = f.box(270, 300, 460, 56, "/api/ でも /static/ でもない住所", "frontend/build/index.html を返す", "green", title_size=14)
    p2 = f.box(270, 368, 460, 56, "/static/…", "frontend/build/static/ の組み立てた JS・CSS・画像", "green", title_size=14)
    p3 = f.box(270, 436, 460, 56, "/api/…", "窓口の処理 → データの置き場", "green", title_size=14)
    for p in (p1, p2, p3):
        f.line(204, 395, 264, p.cy, "")
    f.save(FIG / "05-5.svg")


# ---------------------------------------------------------------- 05-6 工数入力の画面
def fig6():
    f = Fig(760, 600, "工数入力の画面の部品と、頼む窓口")
    f.band(14, 14, 440, 572, "工数入力の画面（KosuNew.tsx）", "blue")
    rows = [
        ("就業日", "日付の欄 ・ 横に OK / NG"),
        ("勤務・直", "WorkSelect ・ TyokuSelect"),
        ("作業内容", "DefSelect（工数区分を選ぶ）"),
        ("作業詳細", "選ぶ欄、または手入力の欄"),
        ("作業時間", "MobileTimePicker 2 つ・「現在時刻」"),
        ("残業時間", "－ － ［数］ ＋ ＋ ・「残業のみ登録」"),
        ("休憩時間工数入力可", "切り替えのスイッチ"),
        ("「更新」ボタン", "入力を確かめてから送る"),
    ]
    for i, (t, s) in enumerate(rows):
        f.box(30, 48 + i * 50, 408, 42, "", "", "white", radius=8)
        f.text(44, 74 + i * 50, t, 13, "#1d4f86", bold=True)
        f.text(190, 74 + i * 50, s, 12.5, "#4b5563")
    f.box(30, 458, 408, 116, "下に出る物（登録済みの工数）", "", "teal", title_size=13.5,
          sub_lines=["KosuDisplay（時間帯ごとの表）",
                     "KosuBarChart（色分けの帯のグラフ）",
                     "DefTable（色と工数区分名の対応）"], sub_size=12.5)
    apis = [
        (24, "開いた時", "GET /api/kosu_new/"),
        (106, "就業日を変えた時", "POST /api/set_day/"),
        (318, "「残業のみ登録」", "POST /api/over_time/"),
        (412, "「更新」を押した時", "POST /api/kosu_new/"),
    ]
    for y, t, s in apis:
        f.box(520, y, 220, 70, t, s, "green", title_size=13.5)
    f.line(442, 69, 514, 59, "")
    f.line(442, 69, 514, 141, "")
    f.line(442, 319, 514, 353, "")
    f.line(442, 419, 514, 447, "")
    f.box(520, 196, 220, 104, "ブラウザのメモ帳", "localStorage の time1・time2 に\n前回の時刻を残す", "gray",
          dashed=True, sub_size=12)
    f.line(442, 269, 514, 252, "", dashed=True)
    f.text(630, 520, "緑の箱 = 頼む窓口", 12, "#4b5563", anchor="middle")
    f.save(FIG / "05-6.svg")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    fig6()
    print("ok")
