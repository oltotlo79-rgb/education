"""00 巻「このアプリの全体像」の図。

    python kosu/_tools/figs/fig_00.py

で kosu/assets/fig/00-1.svg 〜 00-6.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402


# ---------------------------------------------------------------- 00-1 使う人とメインメニューのボタン
f = Fig(720, 400, "使う人と、メインメニューに出るボタン")
rows = [
    (10, "全員（人員の表に登録されている人）", "従業員番号だけでログインする", "gray",
     ["工数MENU", "工数定義区分MENU", "問い合わせMENU", "ログアウト"]),
    (130, "＋「権限」の印が付いている人（班長など）", "上の 4 つに加えて、次の 2 つが出る", "teal",
     ["人員MENU", "班員MENU"]),
    (250, "＋「管理者権限」の印が付いている人（システムの担当者）", "上に加えて、次の 1 つが出る", "navy",
     ["管理者MENU"]),
]
for y, label, note, color, pills in rows:
    f.band(10, y, 700, 108, label, color, label_size=14)
    f.text(28, y + 46, note, 12.5, color="#4b5563")
    x = 28
    for p in pills:
        w = f.pill(x, y + 62, p, color, size=13)
        x += w + 12
f.text(360, 382, "「権限」と「管理者権限」は別々の印です。両方付けることも、片方だけのこともあります。", 13, anchor="middle")
f.save(FIG / "00-1.svg")


# ---------------------------------------------------------------- 00-2 画面の 7 つのまとまり
f = Fig(720, 360, "画面の 7 つのまとまり")
f.text(360, 26, "frontend/src/index.tsx の行き先の表には、49 の画面が並んでいる", 14, anchor="middle", bold=True, color="#1d3557")
groups = [
    ("ログインなど（3）", "ログイン・ヘルプ\nメインメニュー\nMainPage/"),
    ("工数（9）", "入力・履歴・編集・削除\n休憩・勤務入力・集計\nKosuPage/"),
    ("工数区分定義（11）", "作業の種類の一覧\n確認・切り替え・登録\nDefinitionPage/"),
    ("人員（5）", "従業員の名簿\n登録・一覧・編集・削除\nMemberPage/"),
    ("班員（7）", "班のメンバーの工数\n入力状況・残業・全体\nTeamPage/"),
    ("問い合わせ（5）", "要望・不具合・質問\n送る・見る・答える\nInquirPage/"),
    ("管理者（9）", "設定・データ管理\n全工数・操作履歴\nAdministratorPage/"),
]
pos = [(10, 46), (188, 46), (366, 46), (544, 46), (99, 196), (277, 196), (455, 196)]
for (x, y), (t, s) in zip(pos, groups):
    f.box(x, y, 166, 134, t, s, "blue", title_size=15)
f.text(360, 352, "（ ）の中は画面の数。フォルダは frontend/src/ の中", 12.5, anchor="middle", color="#4b5563")
f.save(FIG / "00-2.svg")


# ---------------------------------------------------------------- 00-3 全体のしくみ（レストランのたとえ）
f = Fig(720, 500, "全体のしくみ（レストランのたとえ）")
f.band(10, 10, 230, 262, "お客さんの席 ＝ ブラウザ", "gray")
a = f.box(26, 52, 198, 200, "画面側（ホール係）", "React で作った画面\nfrontend/ フォルダ\n\nメニューを見せて\n注文を聞き、運ぶ", "blue", title_size=15)
f.band(258, 10, 452, 262, "お店 ＝ 本番（現場の人が使う所）", "gray")
b = f.box(274, 52, 196, 200, "裏側（厨房）", "Django で作った部分\nkosu/・hozen_another/\n\n注文を確かめて\n料理を作る", "green", title_size=15)
c = f.box(522, 52, 174, 200, "データの置き場", "（食料庫）\nPostgreSQL\n\n9 つの表に\n材料をしまう", "amber", title_size=15)
f.line(a.right + 4, 118, b.x - 6, 118, "注文（頼み）", label_anchor="middle", label_dx=0, label_dy=-8)
f.line(b.x - 4, 190, a.right + 6, 190, "料理（返事）", label_anchor="middle", label_dx=0, label_dy=-8)
f.line(b.right + 6, 152, c.x - 8, 152, "", both=True)
f.text((b.right + c.x) / 2, 136, "読む", 12, anchor="middle", color="#4b5563")
f.text((b.right + c.x) / 2, 178, "書く", 12, anchor="middle", color="#4b5563")
d = f.box(10, 330, 210, 130, "手元（家の練習台所）", "あなたのパソコン\nVS Code で直して\n試してみる所", "teal", title_size=15)
e = f.box(255, 330, 210, 130, "保管庫（レシピ集）", "GitHub の上\nプログラムと\n変更の記録", "purple", title_size=15)
g = f.box(500, 330, 210, 130, "味見係", "自動の確かめと本番出し\n（GitHub Actions）\n全部通ったら店へ届ける", "purple", title_size=15)
f.arrow_lr(d, e, "送る")
f.arrow_lr(e, g, "自動で")
f.line(605, 326, 605, 278, "本番に出す", label_dx=8, label_dy=6)
f.text(360, 490, "実際の料理（データ）は食料庫に、レシピ（プログラム）は保管庫にある", 13, anchor="middle")
f.save(FIG / "00-3.svg")


# ---------------------------------------------------------------- 00-4 「更新」を押してから画面に出るまで
f = Fig(720, 620, "工数入力で「更新」を押してから、画面に結果が出るまで")
f.band(10, 10, 230, 600, "画面側（ブラウザの中）", "blue")
f.band(250, 10, 250, 600, "裏側（Django）", "green")
f.band(510, 10, 200, 600, "データの置き場", "amber")
s1 = f.box(24, 50, 202, 92, "「更新」を押す", "KosuNew.tsx\n入力の中身を確かめる", "blue", badge="1", title_size=14)
s2 = f.box(264, 140, 222, 92, "行き先を決める", "hozen_another/urls.py\n→ kosu/urls.py", "green", badge="2", title_size=14)
s3 = f.box(264, 252, 222, 92, "関所と本人の確かめ", "settings.py の関所\npermissions.py", "green", badge="3", title_size=14)
s4 = f.box(264, 364, 222, 92, "窓口の処理", "kosu_views.py の KosuNew\n時間帯に書き込み・休憩", "green", badge="4", title_size=14)
s5 = f.box(524, 364, 172, 92, "工数の表に保存", "Business_Time_graph\n＋ 操作履歴に 1 行", "amber", badge="5", title_size=14)
s6 = f.box(24, 430, 202, 80, "「更新が成功しました！」", "1 秒出て消える", "blue", badge="6", title_size=13)
s7 = f.box(24, 524, 202, 78, "表とグラフを出し直す", "もう一度頼んで読み直す", "blue", badge="7", title_size=14)
f.path("M226,96 L370,96 L370,134", label="頼み POST /api/kosu_new/", lx=232, ly=84)
f.arrow_tb(s2, s3)
f.arrow_tb(s3, s4)
f.arrow_lr(s4, s5, "保存")
f.path("M330,460 L330,470 L232,470", label="返事（200）", lx=246, ly=490)
f.arrow_tb(s6, s7)
f.save(FIG / "00-4.svg")


# ---------------------------------------------------------------- 00-5 本番に出る流れ
f = Fig(720, 400, "本番に出る流れ")
p1 = f.box(10, 40, 140, 100, "手元で直す", "動かして確かめる", "teal", badge="1", title_size=15)
p2 = f.box(176, 40, 150, 100, "master に送る", "記録して送る\n（コミット・プッシュ）", "purple", badge="2", title_size=15)
p3 = f.box(352, 30, 160, 120, "自動の確かめ", "裏側 349 個\n画面側 534 個\n組み立て", "purple", badge="3", title_size=15)
p4 = f.box(564, 40, 146, 100, "本番に出す", "Azure の\nApp Service", "navy", badge="4", title_size=15)
f.arrow_lr(p1, p2)
f.arrow_lr(p2, p3)
f.line(p3.right + 4, p4.cy, p4.x - 6, p4.cy, "")
f.text((p3.right + p4.x) / 2, p4.cy - 24, "全部", 12, anchor="middle", color="#4b5563")
f.text((p3.right + p4.x) / 2, p4.cy - 8, "通った", 12, anchor="middle", color="#4b5563")
p5 = f.box(352, 210, 160, 80, "止まる", "本番は前のまま", "red", title_size=15)
f.arrow_tb(p3, p5, "1 つでも失敗")
p6 = f.box(60, 210, 190, 80, "取り込みのお願い", "（Pull Request）", "purple", title_size=14, dashed=True)
f.path("M250,250 L300,250 L300,130 L346,130", dashed=True, label="確かめだけ", lx=306, ly=200)
f.text(60, 314, "取り込みのお願いの時は、確かめだけ流して、本番には出さない", 12.5, color="#4b5563")
f.text(10, 352, "・GitHub の画面から、手で流すこともできる（workflow_dispatch）", 13)
f.text(10, 378, "・表の形を変える手順書を本番に当てる（migrate）は、自動ではしない", 13)
f.save(FIG / "00-5.svg")


# ---------------------------------------------------------------- 00-6 9 つの表
f = Fig(720, 440, "9 つの表とつながり")
f.band(10, 10, 700, 200, "人と作業の記録", "gray")
m = f.box(270, 44, 180, 62, "人員", "member", "amber", title_size=15)
k = f.box(24, 130, 220, 62, "工数データ", "Business_Time_graph", "amber", title_size=15)
q = f.box(270, 130, 180, 62, "問い合わせ", "inquiry_data", "amber", title_size=15)
t = f.box(476, 130, 220, 62, "班員", "team_member", "amber", title_size=15)
f.line(k.cx + 40, k.y - 4, m.x + 30, m.bottom + 6, "", color="#8a5a12")
f.line(q.cx, q.y - 4, q.cx, m.bottom + 6, "", color="#8a5a12")
f.line(t.cx - 40, t.y - 4, m.right - 30, m.bottom + 6, "番号で", dashed=True, label_dx=6)
f.band(10, 222, 345, 208, "作業の種類", "gray")
kd = f.box(30, 258, 305, 58, "工数区分定義", "kosu_division（1 つの版に 50 まで）", "amber", title_size=15)
dc = f.box(30, 356, 305, 58, "作業詳細選択肢", "def_choice", "amber", title_size=15)
f.line(182, 352, 182, 322, "", dashed=True)
f.text(192, 342, "記号 A〜x で", 12, color="#4b5563")
f.band(365, 222, 345, 208, "設定と記録", "gray")
f.box(385, 256, 305, 46, "管理者設定", "", "amber", title_size=14, sub_lines=["administrator_data"])
f.box(385, 310, 305, 46, "裏で動く仕事の記録", "", "amber", title_size=14, sub_lines=["AsyncTask"])
f.box(385, 364, 305, 52, "操作履歴（自動で書かれる）", "", "amber", title_size=14, sub_lines=["History"])
f.path("M80,192 L80,214 L120,214 L120,252", dashed=True, label="版の名前で", lx=128, ly=240)
f.save(FIG / "00-6.svg")

print("ok")
