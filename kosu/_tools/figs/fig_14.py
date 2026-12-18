"""14 巻「やりたいことから探す」の図。

    python kosu/_tools/figs/fig_14.py

で kosu/assets/fig/14-1.svg〜14-3.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

# ---- 図 14-1 画面からコードへたどる道（工数入力の画面の例）
f = Fig(720, 500, "画面からコードへたどる道")
f.band(10, 10, 340, 480, "画面側（frontend/src/）", "blue")
f.band(370, 10, 340, 480, "裏側（kosu/）", "green")
s = f.box(30, 50, 300, 76, "ブラウザの住所", "例: /kosu-new", "gray", badge="1")
t = f.box(30, 158, 300, 76, "index.tsx の行き先の表", "/kosu-new → KosuNew の画面", "blue", badge="2")
p = f.box(30, 266, 300, 76, "KosuPage/KosuNew.tsx", "画面の文字・ボタン・頼む先", "blue", badge="3")
c = f.box(30, 386, 300, 76, "見た目の決まり", "styles/KosuPage/KosuNew.module.css\n（全部の画面に共通: styles/global.css）", "teal",
          dashed=True, sub_size=12)
u = f.box(390, 158, 300, 76, "kosu/urls.py", "kosu_new/ → KosuNew の窓口", "green", badge="4")
v = f.box(390, 266, 300, 76, "views/kosu_views.py", "窓口の処理 class KosuNew", "green", badge="5")
m = f.box(390, 386, 300, 76, "models.py・utils/", "表の形・工数の計算", "amber", badge="6")
f.arrow_tb(s, t)
f.arrow_tb(t, p)
f.line(p.cx, p.bottom + 4, c.cx, c.y - 6, "", dashed=True)
f.path(f"M {p.right + 4} {p.cy} L 360 {p.cy} L 360 {u.cy} L {u.x - 6} {u.cy}")
f.text(392, 146, "/api/kosu_new/ に頼む", 12.5, color="#374151")
f.arrow_tb(u, v)
f.arrow_tb(v, m)
f.text(540, 64, "全体の決まり:", 12.5, anchor="middle", color="#374151")
f.text(540, 84, "hozen_another/settings.py", 12.5, anchor="middle", color="#374151")
f.text(540, 112, "裏で動く仕事: kosu/tasks.py", 12.5, anchor="middle", color="#374151")
f.save(FIG / "14-1.svg")

# ---- 図 14-2 同じ決まりが、いくつもの所に書いてある
f = Fig(720, 452, "同じ決まりが、いくつもの所に書いてある")
f.text(105, 30, "決まり", 13, anchor="middle", bold=True, color="#374151")
f.text(317, 30, "裏側（kosu/）", 13, anchor="middle", bold=True, color="#15803d")
f.text(575, 30, "画面側（frontend/src/）", 13, anchor="middle", bold=True, color="#1d4ed8")
rows = [
    ("ショップの選択肢", "13 個の名前",
     "models.py の shop_list", "Components/ShopSelect.tsx"),
    ("組立系のショップ", "W1・W2・A1・A2・J など",
     "utils/main_utils.py\nutils/kosu_utils.py",
     "KosuDisplay.tsx・KosuNew.tsx\nKosuBarChart.tsx・KosuEdit.tsx"),
    ("入力 OK／NG の基準", "出勤なら 470 分 など",
     "utils/kosu_utils.py の\njudgement_check", "Components/KosuDisplay.tsx"),
    ("グラフの色", "50 色の並び",
     "（無い）", "KosuTotal.tsx・DefTable.tsx\nKosuBarChart.tsx"),
]
y = 46
for title, sub, back, front in rows:
    a = f.box(20, y, 170, 82, title, sub, "gray", title_size=14, sub_size=12)
    b = f.box(210, y, 215, 82, "", back, "green" if back != "（無い）" else "gray", sub_size=12.5, dashed=back == "（無い）")
    c = f.box(445, y, 260, 82, "", front, "blue", sub_size=12.5)
    f.line(a.right + 3, a.cy, b.x - 5, b.cy, "", arrow=False, dashed=True)
    f.line(b.right + 3, b.cy, c.x - 5, c.cy, "", arrow=False, dashed=True)
    y += 98
f.text(360, 444, "1 か所だけ直すと、画面と裏側で食い違う。名前で全部を探してから直す", 13, anchor="middle", bold=True,
       color="#b91c1c")
f.save(FIG / "14-2.svg")

# ---- 図 14-3 バックアップの種類を 1 つ足す時に直す 4 か所
f = Fig(720, 420, "バックアップの種類を 1 つ足す時に直す所")
a = f.box(20, 40, 300, 92, "画面: AdministratorLoading.tsx", "「バックアップ開始」のボタンと\n頼む先の住所を足す", "blue", badge="1",
          title_size=14)
b = f.box(400, 40, 300, 92, "kosu/urls.py", "住所を 1 行足す\n（窓口の処理は backup）", "green", badge="2", title_size=14)
c = f.box(400, 172, 300, 104, "views/asynchronous_views.py", "3 つの表のどれかに 1 行足す\nPERIOD_TASKS・BACKUP_TASKS\nLOAD_TASKS",
          "green", badge="3", title_size=14)
d = f.box(20, 172, 300, 104, "kosu/tasks.py", "仕事の中身を書く\n（Excel を作る・読み込む）", "green", badge="4", title_size=14)
e = f.box(20, 316, 300, 76, "media/ フォルダ", "できた Excel。渡した後に消える", "amber", title_size=14)
f.arrow_lr(a, b, "頼む")
f.arrow_tb(b, c, "住所の名前")
f.arrow_rl(c, d, "表で選ぶ")
f.arrow_tb(d, e)
f.box(400, 316, 300, 76, "", "表に無い名前は\n「無効なタスクタイプです。」（400）", "red", dashed=True, sub_size=12.5)
f.save(FIG / "14-3.svg")
print("ok")
