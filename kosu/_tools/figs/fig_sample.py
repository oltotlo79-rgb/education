"""図の作り方の見本（svgkit の使い方）。

    python kosu/_tools/figs/fig_sample.py

で kosu/assets/fig/_sample.svg ができる。巻ごとの図は fig_<巻の番号>.py に、同じ形で書く。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

f = Fig(720, 330, "図の見本")
f.band(10, 10, 700, 310, "このアプリの全体", "gray")
a = f.box(40, 60, 190, 90, "画面側", "ブラウザの中で動く\n（frontend/）", "blue", badge="1")
b = f.box(280, 60, 190, 90, "裏側", "注文を受けて計算する\n（kosu/）", "green", badge="2")
c = f.box(520, 60, 170, 90, "データの置き場", "PostgreSQL", "amber", badge="3")
f.arrow_lr(a, b, "頼む")
f.arrow_lr(b, c, "読む・書く")
d = f.box(40, 200, 650, 90, "GitHub", "プログラムの保管場所。master に送ると、自動で確かめてから本番に出る", "purple", dashed=True)
f.line(365, 154, 365, 196, "", dashed=True)
f.save(FIG / "_sample.svg")
print("ok")
