"""01 巻「自分のパソコンで動かす」の図。

    python kosu/_tools/figs/fig_01.py

で kosu/assets/fig/01-1.svg 〜 01-3.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402


# ---- 図 1-1 全体の流れ
f = Fig(720, 340, "手元で動かすまでの流れ")
b1 = f.box(20, 30, 210, 112, "道具を入れる", "VS Code・Git・Python\nNode.js・PostgreSQL\n（この巻の 2.）", "gray", badge="1")
b2 = f.box(255, 30, 210, 112, "写しを作る", "GitHub の保管庫を\n自分のパソコンへ写す\n（この巻の 3.）", "purple", badge="2")
b3 = f.box(490, 30, 210, 112, "裏側の準備", "部品の箱（venv）と\n秘密の設定（.env）\n（この巻の 4.・5.）", "green", badge="3")
b4 = f.box(490, 200, 210, 112, "データの置き場", "空の置き場を作り\n表を作る（migrate）\n（この巻の 6.）", "amber", badge="4")
b5 = f.box(255, 200, 210, 112, "2 つの係を立ち上げる", "裏側 8000・画面側 5173\n文字で命令する画面を 2 つ\n（この巻の 8.・9.）", "blue", badge="5")
b6 = f.box(20, 200, 210, 112, "ログイン", "ヘルプで最初の人を入れ\nメインメニューが出たら成功\n（この巻の 10.）", "teal", badge="6")
f.arrow_lr(b1, b2)
f.arrow_lr(b2, b3)
f.arrow_tb(b3, b4)
f.arrow_rl(b4, b5)
f.arrow_rl(b5, b6)
f.save(FIG / "01-1.svg")


# ---- 図 1-2 フォルダの置き方
f = Fig(720, 330, "フォルダの置き方")
f.band(10, 10, 700, 310, "kosu_react（自分で作るフォルダ。例: C:\\Users\\yamada\\Documents\\kosu_react）", "gray")
repo = f.box(30, 50, 400, 250, "", "", "purple", dashed=True)
f.text(48, 78, "hozen-kosu-React", size=15, color="#51339a", bold=True)
f.text(48, 100, "保管庫の写し（git clone で、GitHub から写す）", size=12.5, color="#4b5563")
f.box(48, 116, 170, 70, "manage.py など", "裏側・画面側の\nプログラム", "white", title_size=13.5)
f.box(236, 116, 176, 70, ".vscode/", "VS Code の決まり\n（../venv を使う）", "white", title_size=13.5)
f.box(48, 204, 364, 80, ".env", "秘密の設定。自分で作る\n保管庫には入れない（.gitignore にある）", "amber", title_size=14)
venv = f.box(460, 50, 230, 120, "venv", "このアプリ専用の\n部品の箱\n（保管庫の外に置く）", "green")
f.box(460, 190, 230, 110, "保管庫の外に置くわけ", ".gitignore に venv が無い\n中に置くと、何千もの\nファイルが記録されかける", "gray", title_size=13, sub_size=12)
f.line(412, 151, 456, 110, "", dashed=True)
f.save(FIG / "01-2.svg")


# ---- 図 1-3 手元で動かす 2 つの係
f = Fig(720, 400, "手元で動かす 2 つの係")
br = f.box(20, 40, 160, 90, "ブラウザ", "Chrome など", "gray")
vite = f.box(250, 30, 200, 110, "画面側の係（Vite）", "localhost:5173\n画面 2 で npm start\n直すとすぐ映る", "blue", badge="2")
dj = f.box(250, 210, 200, 110, "裏側の係（Django）", "localhost:8000\n画面 1 で runserver\n頼みを受けて読み書き", "green", badge="1")
pg = f.box(520, 210, 180, 110, "データの置き場", "PostgreSQL\nlocalhost:5432\n（Windows と一緒に動く）", "amber")
f.arrow_lr(br, vite, "開く")
f.line(350, 144, 350, 204, "/api で始まる\n頼みだけ中継", label_dx=10, label_dy=-8)
f.arrow_lr(dj, pg, "読む・書く")
f.path("M 100 134 L 100 265 L 244 265", dashed=True, label="8000 を直接開く", lx=108, ly=255)
f.text(520, 60, "5173 の画面:", size=13, bold=True)
f.text(520, 82, "見る・ログインは OK", size=12.5, color="#4b5563")
f.text(520, 104, "ログインした後の書き込みは", size=12.5, color="#4b5563")
f.text(520, 126, "今は断られる（15 巻 D-15）", size=12.5, color="#9b2424")
f.text(20, 352, "8000 を直接開くと、組み立て済みの画面（frontend/build/）が出ます。", size=12.5, color="#4b5563")
f.text(20, 374, "書き込みまで試す時は、npm run build をしてから 8000 を開きます。", size=12.5, color="#4b5563")
f.save(FIG / "01-3.svg")

print("ok")
