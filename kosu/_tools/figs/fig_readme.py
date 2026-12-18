"""入口（README）の図。  python kosu/_tools/figs/fig_readme.py"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
FIG = TOOLS.parent / "assets" / "fig"
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

# ---- 図 R-1 読む順番の地図
f = Fig(760, 640, "読む順番の地図")

# ① 最初に読む
f.band(10, 10, 740, 122, "① 最初に読む（1〜2 日）", "amber")
W, H, Y = 150, 72, 44
xs = [25, 215, 405, 595]
row1 = [
    ("000 引き継ぎ書", "受け取る物と最初の月"),
    ("00a はじめての方へ", "パソコンの基本"),
    ("00 全体像", "何をするアプリか"),
    ("001 ファイルの役割", "どこに何があるか"),
]
b1 = [f.box(x, Y, W, H, t, s, "amber", title_size=13.5) for x, (t, s) in zip(xs, row1)]
for a, b in zip(b1, b1[1:]):
    f.arrow_lr(a, b)

# ② 手元で動かす
f.band(10, 147, 740, 122, "② 手元で動かす（1 週目）", "teal")
c1 = f.box(25, 181, 225, H, "01 自分のパソコンで動かす", "道具を入れて、アプリを立ち上げる", "teal", title_size=13.5)
c2 = f.box(295, 181, 215, H, "02 変更の記録と共有", "Git と GitHub。直した物を送る", "teal", title_size=13.5)
f.arrow_lr(c1, c2)
f.text(540, 208, "ゴール:", size=13, bold=True, color="#0f5f5a")
f.text(540, 228, "手元でアプリが動き、\n12345 でログインできる", size=12.5, color="#0f5f5a")

# ③〜⑤ 3 つの列
cols = [
    (10, "③ 画面側を読む", "blue", [("03 HTML と CSS", "画面の骨組みと見た目"),
                                    ("04 JavaScript・TypeScript", "画面を動かす言葉"),
                                    ("05 React", "画面側のしくみ")]),
    (260, "④ 裏側を読む", "green", [("06 Python", "裏側を書く言葉"),
                                   ("07 Django", "裏側のしくみ"),
                                   ("08 表と列", "データのしまい方")]),
    (510, "⑤ 運用と直し", "purple", [("09 毎日の運用", "本番に出す・困った時"),
                                    ("12 自動の確かめ", "壊していないかを確かめる"),
                                    ("15 直すべき所", "場所と直し方")]),
]
for x0, label, color, items in cols:
    f.band(x0, 284, 240, 262, label, color)
    prev = None
    for i, (t, s) in enumerate(items):
        b = f.box(x0 + 15, 316 + i * 78, 210, 54, t, s, color, title_size=13.5, sub_size=12)
        if prev:
            f.arrow_tb(prev, b)
        prev = b

# いつでも引く
f.band(10, 561, 740, 70, "いつでも引く", "gray")
x = 47
for s, c in [("10 言葉の言いかえ表", "gray"), ("11 使っている部品", "gray"),
             ("13 コードと命令の一覧", "gray"), ("14 やりたいことから探す", "gray")]:
    x += f.pill(x, 588, s, c, size=12.5) + 14
f.save(FIG / "readme-1.svg")
print("ok")
