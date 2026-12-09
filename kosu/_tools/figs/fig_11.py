"""11 巻「使っている部品の一覧」の図。

    python kosu/_tools/figs/fig_11.py

で kosu/assets/fig/11-1.svg 〜 11-3.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

# ---- 図 11-1 一覧のファイルと、部品が入る所
f = Fig(720, 420, "一覧のファイルと、部品が入る所")
f.text(20, 26, "保管庫の中の一覧のファイル", 13, bold=True)
f.text(450, 26, "部品が入る所", 13, bold=True)
a = f.box(20, 40, 250, 74, "requirements.txt", "裏側の部品 10 個（版はちょうど）", "green", title_size=14)
b = f.box(20, 140, 250, 74, "frontend/package.json", "画面側の部品 23 個（版の範囲）", "blue", title_size=14)
c = f.box(20, 232, 250, 74, "frontend/package-lock.json", "実際に入れる版の記録", "blue", title_size=14)
d = f.box(20, 334, 250, 64, "一番上の package.json", "chart.js など 2 個", "gray", title_size=14, dashed=True)
A = f.box(450, 40, 250, 74, "Python の部屋", "連れてくる物も入れて 16 個\n（Windows で数えた数）", "green", title_size=14)
B = f.box(450, 166, 250, 92, "frontend/node_modules/", "記録のとおり 247 個\n画面側の道具（Vite など）も\nここに入る", "blue", title_size=14)
C = f.box(450, 334, 250, 64, "一番上の node_modules/", "保管庫に入っているだけ", "gray", title_size=14, dashed=True)
f.arrow_lr(a, A, "pip install -r")
f.line(b.right + 4, b.cy, B.x - 6, B.cy - 14, "npm ci", label_anchor="middle", label_dx=0, label_dy=-10)
f.line(c.right + 4, c.cy, B.x - 6, B.cy + 14, "記録の版で入れる", label_anchor="middle", label_dx=0, label_dy=22)
f.line(d.right + 4, d.cy, C.x - 6, C.cy, "だれも使っていない", arrow=False, dashed=True, label_anchor="middle", label_dx=0)
f.save(FIG / "11-1.svg")

# ---- 図 11-2 版の数の読み方
f = Fig(720, 420, "版の数の読み方")
f.text(360, 28, "Django 4.2.7 の場合", 14, anchor="middle", bold=True)
n1 = f.box(110, 44, 120, 74, "4", "", "red", title_size=34)
n2 = f.box(300, 44, 120, 74, "2", "", "amber", title_size=34)
n3 = f.box(490, 44, 120, 74, "7", "", "green", title_size=34)
f.text(265, 96, ".", 34, anchor="middle", bold=True)
f.text(455, 96, ".", 34, anchor="middle", bold=True)
f.text(170, 142, "1 つ目", 13, anchor="middle", bold=True)
f.text(170, 162, "大きな作り替え", 13, anchor="middle")
f.text(170, 181, "前の書き方が使えないことも", 12, anchor="middle", color="#4b5563")
f.text(360, 142, "2 つ目", 13, anchor="middle", bold=True)
f.text(360, 162, "できることが増えた", 13, anchor="middle")
f.text(360, 181, "前の書き方はたいてい使える", 12, anchor="middle", color="#4b5563")
f.text(550, 142, "3 つ目", 13, anchor="middle", bold=True)
f.text(550, 162, "不具合・安全の直し", 13, anchor="middle")
f.text(550, 181, "ふつうは、そのまま上げてよい", 12, anchor="middle", color="#4b5563")
f.box(20, 212, 680, 56, "", "", "white", radius=10)
f.text(40, 246, "==4.2.7", 15, bold=True)
f.text(150, 246, "（裏側）ちょうど 4.2.7 だけを入れる", 13)
f.box(20, 282, 680, 124, "", "", "white", radius=10)
f.text(40, 314, "^19.1.0", 15, bold=True)
f.text(150, 314, "（画面側）19.1.0 以上で、1 つ目の数が 19 のままの版なら、どれでもよい", 13)
y = 368
f.line(60, y, 680, y, "", arrow=False)
for x, label, mark, col in [(110, "18.3.1", "×", "#9b2424"), (260, "19.1.0", "○", "#22643f"),
                            (430, "19.2.8", "○", "#22643f"), (600, "20.0.0", "×", "#9b2424")]:
    f.parts.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
    f.text(x, y - 14, f"{mark} {label}", 13, anchor="middle", bold=True, color=col)
f.text(430, y + 26, "今の記録で入る版", 12, anchor="middle", color="#4b5563")
f.parts.append(f'<rect x="260" y="{y - 4}" width="300" height="8" rx="4" fill="#2f855a" fill-opacity="0.35"/>')
f.save(FIG / "11-2.svg")

# ---- 図 11-3 部品の版を上げる流れ
f = Fig(720, 330, "部品の版を上げる流れ")
s1 = f.box(20, 50, 155, 92, "作業用の枝", "master のままでは\n書き換えない", "gray", title_size=14, badge="1")
s2 = f.box(195, 50, 155, 92, "1 つだけ書き換え", "一覧の 1 行だけ\n版を変える", "teal", title_size=14, badge="2")
s3 = f.box(370, 50, 155, 92, "入れ直す", "pip install -r …\nnpm install 名前@版", "teal", title_size=14, badge="3")
s4 = f.box(545, 50, 155, 92, "自動の確かめ", "裏側 349 個\n画面側 534 個", "green", title_size=14, badge="4")
s5 = f.box(545, 206, 155, 92, "組み立てと画面", "npm run build\n画面を開いて触る", "blue", title_size=14, badge="5")
s6 = f.box(300, 206, 200, 92, "取り込みのお願い", "Actions が同じ確かめを\nもう一度流す", "purple", title_size=14, badge="6")
s7 = f.box(40, 206, 215, 92, "合流＝本番に出る", "master に入ると\n本番に出る", "purple", title_size=14, badge="7")
f.arrow_lr(s1, s2)
f.arrow_lr(s2, s3)
f.arrow_lr(s3, s4)
f.arrow_tb(s4, s5)
f.arrow_rl(s5, s6)
f.arrow_rl(s6, s7)
f.path(f"M {s4.cx} {s4.y - 4} L {s4.cx} 32 L {s2.cx} 32 L {s2.cx} {s2.y - 6}", color="#c53030", dashed=True)
f.text(360, 20, "落ちたら、書き換えを戻す（1 つずつなので、原因がすぐ分かる）", 12.5, anchor="middle", color="#9b2424")
f.save(FIG / "11-3.svg")
print("ok")
