"""14 巻「やりたいことから探す」の図。

    python kosu/_tools/figs/fig_14.py

で kosu/assets/fig/14-1.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

# ---- 図 14-1 画面からコードへたどる道
f = Fig(720, 470, "画面からコードへたどる道")
f.band(10, 10, 340, 450, "画面側（frontend/src/）", "blue")
f.band(370, 10, 340, 450, "裏側（kosu/）", "green")
s = f.box(30, 52, 300, 70, "画面の住所・文字", "例: /kosu-new・「更新」ボタン", "gray", badge="1")
t = f.box(30, 152, 300, 70, "index.tsx の <Route>", "住所 → 画面のファイルの名前", "blue", badge="2")
p = f.box(30, 252, 300, 70, "〇〇Page/〇〇.tsx", "画面の文字・ボタン・頼む先の住所", "blue", badge="3")
c = f.box(30, 362, 300, 70, "見た目は styles/", "〇〇Page/〇〇.module.css・global.css", "teal", dashed=True)
u = f.box(390, 152, 300, 70, "kosu/urls.py", "/api/〇〇/ → 窓口の処理の名前", "green", badge="4")
v = f.box(390, 252, 300, 70, "kosu/views/〇〇_views.py", "窓口の処理（class 〇〇）", "green", badge="5")
m = f.box(390, 362, 300, 70, "models.py・utils/", "表の形・計算の手順", "amber", badge="6")
f.arrow_tb(s, t)
f.arrow_tb(t, p)
f.line(p.cx, p.bottom + 4, c.cx, c.y - 6, "", dashed=True)
f.path(f"M {p.right + 4} {p.cy} L 360 {p.cy} L 360 {u.cy} L {u.x - 6} {u.cy}")
f.text(392, 140, "画面から /api/〇〇/ へ頼む", 12.5, color="#374151")
f.arrow_tb(u, v)
f.arrow_tb(v, m)
f.text(540, 96, "ほかに: tasks.py（バックアップ）", 12.5, anchor="middle", color="#374151")
f.text(540, 68, "settings.py（全体の決まり）", 12.5, anchor="middle", color="#374151")
f.save(FIG / "14-1.svg")
print("ok")
