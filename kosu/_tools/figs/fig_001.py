"""001 巻「フォルダとファイルの役割」の図。  python kosu/_tools/figs/fig_001.py"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
FIG = TOOLS.parent / "assets" / "fig"
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

# ---- 図 001-1 フォルダの地図
f = Fig(760, 560, "フォルダの地図")
f.band(10, 10, 740, 540, "kosu_react フォルダ（前任者のパソコンの置き場所）", "gray")
f.band(30, 50, 700, 420, "hozen-kosu-React（保管庫。GitHub と同じ中身）", "navy", label_size=13)
fe = f.box(50, 95, 210, 150, "frontend/", "画面側\n（ブラウザの中で動く）\n画面 49 個・部品 16 個", "blue", badge="1")
ko = f.box(275, 95, 210, 150, "kosu/", "裏側の本体\n窓口の処理・表の形\n裏で動く仕事・確かめ", "green", badge="2")
ho = f.box(500, 95, 210, 150, "hozen_another/", "裏側の全体の設定\n（秘密の設定の読み方・\nデータの置き場など）", "teal", badge="3")
f.box(50, 265, 325, 90, "一番上のファイル", "manage.py・requirements.txt・\n.github/（本番に出す手順）・CLAUDE.md など", "purple", badge="4")
f.box(390, 265, 320, 90, "自動でできた物・道具の物", "staticfiles/・frontend/build/・\nnode_modules/・.vs/ など（手で直さない）", "gray", badge="5")
f.box(50, 370, 660, 80, "手元にだけある物（保管庫には入らない）", ".env（秘密の設定）・media/（バックアップの Excel）・frontend/node_modules/（画面側の部品）", "amber", badge="6")
f.box(30, 482, 700, 56, "venv/（保管庫の外。このアプリ専用の Python の部品の箱）",
      "", "white", title_size=13.5)
f.save(FIG / "001-1.svg")

# ---- 図 001-2 1 つの画面にかかわるファイル
f = Fig(760, 430, "1 つの画面にかかわるファイル")
f.band(10, 10, 360, 410, "画面側（frontend/src/）", "blue")
f.band(390, 10, 360, 410, "裏側（kosu/）", "green")
tsx = f.box(40, 55, 300, 78, "KosuPage/KosuList.tsx", "画面そのもの（骨組みと動き）", "blue", badge="1")
css = f.box(40, 160, 300, 78, "styles/KosuPage/KosuList.module.css", "この画面だけの見た目", "blue", badge="2")
tst = f.box(40, 265, 300, 78, "tests/KosuPage/KosuList.test.tsx", "この画面の自動の確かめ", "blue", badge="3")
f.text(40, 380, "※ index.tsx の行き先の表に\n　「/kosu-list ならこの画面」と書いてある", 12.5, "#4b5563")
url = f.box(420, 55, 300, 78, "urls.py", "/api/kosu_list/\nを KosuList の処理へ", "green", badge="4")
vw = f.box(420, 160, 300, 78, "views/kosu_views.py", "KosuList: 頼みを受けて返事を作る", "green", badge="5")
md = f.box(420, 265, 300, 78, "models.py", "工数の表\nBusiness_Time_graph", "amber", badge="6")
f.line(342, 94, 416, 94, "頼む", label_anchor="middle", label_dx=0)
f.arrow_tb(url, vw)
f.arrow_tb(vw, md, "読む")
f.line(190, 137, 190, 156, "", dashed=True, arrow=False)
f.line(190, 242, 190, 261, "", dashed=True, arrow=False)
f.save(FIG / "001-2.svg")
print("ok")
