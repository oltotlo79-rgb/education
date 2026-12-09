"""07 巻「裏側のしくみ（Django）」の図。

    python kosu/_tools/figs/fig_07.py

で kosu/assets/fig/07-1.svg 〜 07-6.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402


# ---------------------------------------------------------------- 図 7-1 フォルダの地図
def fig1():
    f = Fig(760, 470, "裏側のフォルダの地図")
    f.band(10, 10, 740, 450, "保管庫 hozen-kosu-React のいちばん上", "gray")
    f.box(30, 50, 210, 66, "manage.py", "裏側に命令する入口", "gray")
    f.box(30, 130, 210, 118, "hozen_another/", "全体の設定\nsettings.py・urls.py\ntest_settings.py\nwsgi.py・asgi.py", "green")
    f.box(30, 262, 210, 78, "frontend/", "画面側（05 巻）\n組み立ての結果は build/", "blue", dashed=True)
    f.box(30, 354, 210, 78, "requirements.txt", "借りてきた部品の一覧\n（Django など）", "gray")
    f.band(262, 40, 478, 408, "kosu/ ― このアプリの本体", "green")
    cols = [276, 431, 586]
    rows = [74, 166, 258, 350]
    items = [
        ("urls.py", "行き先の表", "green"),
        ("permissions.py", "本人の確かめ\n使ってよい範囲", "green"),
        ("middleware/", "関所（1 つ）", "green"),
        ("views/", "窓口の処理\n（8 つのファイル）", "green"),
        ("utils/", "共通の手順\n（3 つのファイル）", "teal"),
        ("models.py", "表の形の決まり", "amber"),
        ("signals.py", "自動で動く仕掛け\n（操作履歴）", "teal"),
        ("tasks.py", "裏で動く仕事\n（バックアップなど）", "teal"),
        ("migrations/", "表の形を変える\n手順書（13 個）", "amber"),
        ("admin.py", "管理サイトに\n出す表", "gray"),
        ("apps.py", "立ち上げの時の\n設定", "gray"),
        ("tests/", "自動の確かめ\n（2 つのファイル）", "gray"),
    ]
    for i, (t, s, c) in enumerate(items):
        f.box(cols[i % 3], rows[i // 3], 142, 78, t, s, c, title_size=14, sub_size=12)
    f.save(FIG / "07-1.svg")


# ---------------------------------------------------------------- 図 7-2 頼みの流れ
def fig2():
    f = Fig(760, 560, "頼みの流れ")
    steps = [
        ("ブラウザ（画面側）", "「/api/member_list/ を見せて」と頼む", "blue"),
        ("関所（10 個）", "settings.py の MIDDLEWARE。上から順に通る", "green"),
        ("行き先の表（2 枚）", "hozen_another/urls.py → kosu/urls.py", "green"),
        ("本人の確かめ・使ってよい範囲", "permissions.py（だめなら ここで 401・403）", "green"),
        ("窓口の処理", "views/member_views.py の MemberList", "green"),
        ("形の変換係", "views/serializers.py の MemberSerializer", "green"),
        ("表の形の決まり", "models.py の member", "amber"),
    ]
    boxes = []
    for i, (t, s, c) in enumerate(steps):
        boxes.append(f.box(40, 20 + i * 76, 440, 56, t, s, c, badge=str(i + 1), title_size=15, sub_size=12.5))
    for a, b in zip(boxes, boxes[1:]):
        f.arrow_tb(a, b)
    db = f.box(540, 20 + 6 * 76, 190, 56, "データの置き場", "PostgreSQL", "amber")
    f.arrow_lr(boxes[6], db, "読む・書く", label_dy=-8)
    # 返事の道
    y5 = boxes[4].cy
    y1 = boxes[0].cy
    f.path(f"M484,{y5} L620,{y5} L620,{y1} L486,{y1}", color="#2f855a")
    f.text(632, (y1 + y5) / 2 - 30, "返事", size=14, color="#22643f", bold=True)
    f.text(632, (y1 + y5) / 2 - 8, "窓口の処理が作り、\n関所を逆の順に\n通ってブラウザへ", size=12, color="#4b5563")
    f.save(FIG / "07-2.svg")


# ---------------------------------------------------------------- 図 7-3 関所の並び
def fig3():
    mids = [
        ("CorsMiddleware", "よその窓口番号の画面からの頼みを受けてよいか、札を付ける", "teal"),
        ("SecurityMiddleware", "安全のための決まった札を、返事に付ける", "gray"),
        ("SessionMiddleware", "ログインの覚え書きを、読み書きできるようにする", "gray"),
        ("CommonMiddleware", "住所の形を整えるなど、共通の手当て", "gray"),
        ("CsrfViewMiddleware", "合言葉の確かめ（窓口は permissions.py が代わりにする）", "gray"),
        ("AuthenticationMiddleware", "管理サイトの本人の確かめ", "gray"),
        ("MessageMiddleware", "管理サイトの一時的なお知らせ", "gray"),
        ("XFrameOptionsMiddleware", "よそのページの枠の中に、画面を出させない", "gray"),
        ("WhiteNoiseMiddleware", "/static/ のファイル（画面側の部品）を、その場で返す", "teal"),
        ("CurrentRequestMiddleware", "今の頼みを控えておく（操作履歴のため）", "green"),
    ]
    f = Fig(760, 640, "関所の並び")
    f.text(130, 26, "灰色＝Django に最初から付いている物　青緑＝借りてきた部品　緑＝このアプリで作った物", size=12, color="#4b5563")
    y0 = 44
    for i, (t, s, c) in enumerate(mids):
        f.badge(98, y0 + i * 52 + 15, str(i + 1), c)
        f.box(130, y0 + i * 52, 530, 44, t, s, c, align="start", title_size=14, sub_size=12, radius=8)
    last = y0 + 9 * 52 + 44
    v = f.box(130, last + 18, 530, 46, "行き先の表 → 窓口の処理", "ここで返事が作られる", "navy", align="start", title_size=14, sub_size=12, radius=8)
    f.line(70, y0, 70, v.bottom, "", color="#2b6cb0")
    f.text(56, y0 + 120, "頼\nみ\nは\n上\nか\nら", size=13, color="#1d4f86", anchor="end", bold=True)
    f.line(700, v.bottom, 700, y0, "", color="#2f855a")
    f.text(712, y0 + 300, "返\n事\nは\n下\nか\nら", size=13, color="#22643f", bold=True)
    f.save(FIG / "07-3.svg")


# ---------------------------------------------------------------- 図 7-4 返事の番号の決まり方
def fig4():
    f = Fig(760, 410, "401 と 403 の決まり方")
    b1 = f.box(20, 20, 230, 86, "① 本人の確かめ", "LoginNoAuthentication\n覚え書きの login_No → 人員", "green")
    b2 = f.box(310, 20, 200, 86, "② 合言葉の確かめ", "人員が見つかって\n書き込みの時だけ", "green")
    b3 = f.box(565, 20, 175, 86, "403", "CSRF Failed\n（合言葉が無い・違う）", "red")
    f.arrow_lr(b1, b2, "見つかった", label_dy=-8)
    f.arrow_lr(b2, b3, "合わない", label_dy=-8)
    b4 = f.box(20, 168, 230, 96, "③ 使ってよい範囲", "permission_classes\n（AllowAny は だれでも通す）", "green")
    f.line(80, b1.bottom + 4, 80, b4.y - 6, "見つからない", label_dx=8, label_dy=4)
    f.path(f"M410,{b2.bottom + 4} L410,140 L190,140 L190,{b4.y - 6}", label="合っている・読むだけ", lx=300, ly=133, label_anchor="middle")
    b5 = f.box(330, 160, 190, 52, "401", "ログインしていない", "red", title_size=15)
    b6 = f.box(330, 222, 190, 52, "403", "範囲の外（権限が無い）", "red", title_size=15)
    f.line(b4.right + 4, 196, b5.x - 6, b5.cy, "")
    f.line(b4.right + 4, 238, b6.x - 6, b6.cy, "")
    f.box(565, 168, 175, 96, "画面側では", "401 → ログイン画面へ\n403 → メニューへ", "blue")
    b7 = f.box(20, 316, 720, 76, "④ 窓口の処理", "中の確かめで 200・201・204・400・404 などを返す。思いがけない失敗は Django が 500 を返す", "navy")
    f.line(135, b4.bottom + 4, 135, b7.y - 6, "通ってよい", label_dx=8, label_dy=4)
    f.save(FIG / "07-4.svg")


# ---------------------------------------------------------------- 図 7-5 操作履歴が残るしくみ
def fig5():
    f = Fig(760, 400, "操作履歴が自動で残るしくみ")
    b1 = f.box(20, 30, 200, 84, "関所", "CurrentRequestMiddleware\n今の頼みを控えに置く", "green")
    b2 = f.box(280, 30, 200, 84, "窓口の処理", "save()・delete() で\n表を書き換える", "green")
    b3 = f.box(540, 30, 200, 84, "表に保存", "人員・工数データなど\n7 つの表", "amber")
    f.arrow_lr(b1, b2, "頼みを渡す", label_dy=-8)
    f.arrow_lr(b2, b3, "保存・削除", label_dy=-8)
    b4 = f.box(280, 176, 200, 96, "自動で動く仕掛け", "signals.py\npre_save・post_save\npost_delete", "teal")
    b5 = f.box(540, 176, 200, 96, "History の表", "操作の種類・表の名前・ID\n従業員番号・変更内容", "amber")
    f.path(f"M640,{b3.bottom + 4} L640,148 L380,148 L380,{b4.y - 6}", label="保存の前と後に知らせる", lx=510, ly=141, label_anchor="middle")
    f.arrow_lr(b4, b5, "1 件書く", label_dy=-8)
    f.path(f"M120,{b1.bottom + 4} L120,224 L{b4.x - 6},224", dashed=True, label="控えから login_No", lx=130, ly=216)
    b6 = f.box(20, 300, 200, 80, "apps.py の ready()", "立ち上げの時に\nsignals.py を読み込む", "gray")
    f.path(f"M{b6.right + 4},340 L380,340 L380,{b4.bottom + 6}", label="仕掛けを有効にする", lx=232, ly=332)
    f.box(540, 300, 200, 80, "裏で動く仕事の時", "控えが無いので\nlogin_No は空になる", "gray")
    f.save(FIG / "07-5.svg")


# ---------------------------------------------------------------- 図 7-6 裏で動く仕事
def fig6():
    f = Fig(780, 500, "裏で動く仕事（バックアップ）の流れ")
    b1 = f.box(20, 30, 180, 74, "データ管理の画面", "AdministratorLoading.tsx", "blue")
    b2 = f.box(340, 30, 180, 74, "backup", "住所の名前で\n仕事を選ぶ", "green")
    b3 = f.box(620, 30, 135, 74, "AsyncTask の表", "status＝pending", "amber")
    f.line(b1.right + 4, 52, b2.x - 6, 52, "① 頼む（POST）", label_anchor="middle", label_dx=0, label_dy=-8)
    f.line(b2.x - 4, 84, b1.right + 6, 84, "③ 受付番号を返す", label_anchor="middle", label_dx=0, label_dy=18, dashed=True)
    f.arrow_lr(b2, b3, "② 1 行作る", label_dy=-8)
    b4 = f.box(340, 160, 180, 84, "handle_task", "別の流れ（threading）で\ntasks.py の仕事をする", "teal")
    b5 = f.box(620, 160, 135, 84, "media/ フォルダ", "Excel を保存", "amber")
    f.line(b2.cx, b2.bottom + 4, b4.cx, b4.y - 6, "④ 別の流れで始める", label_dx=8, label_dy=4)
    f.line(b4.right + 4, 214, b5.x - 6, 214, "⑤ Excel を作る", label_anchor="middle", label_dx=0, label_dy=-8)
    f.path(f"M{b4.right + 4},176 L565,176 L565,128 L680,128 L680,{b3.bottom + 6}", label="⑥ success・error", lx=572, ly=150)
    b6 = f.box(20, 290, 180, 80, "1 秒ごとに聞く", "GET /api/\ncheck_backup_status", "blue")
    b7 = f.box(340, 290, 180, 80, "check_task_status", "AsyncTask を見て答える\n30 分を過ぎたら error", "green")
    f.arrow_lr(b6, b7, "⑦", label_dy=-8)
    f.path(f"M{b7.right + 4},310 L768,310 L768,67 L{b3.right + 6},67", label="読む", lx=760, ly=300, label_anchor="end")
    f.line(b1.cx, b1.bottom + 4, b6.cx, b6.y - 6, "画面は待つ", label_dx=8, label_dy=4)
    b8 = f.box(20, 410, 180, 74, "ダウンロード", "GET /api/\ndownload_backup", "blue")
    b9 = f.box(340, 410, 180, 74, "download_file", "Excel を送り、\n送り終えたら消す", "green")
    f.arrow_tb(b6, b8, "success なら")
    f.arrow_lr(b8, b9, "⑧", label_dy=-8)
    f.path(f"M{b9.right + 4},447 L700,447 L700,{b5.bottom + 6}", label="読んで消す", lx=708, ly=400)
    f.save(FIG / "07-6.svg")


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5, fig6):
        fn()
    print("ok")
