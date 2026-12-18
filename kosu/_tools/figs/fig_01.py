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
b3 = f.box(490, 30, 210, 112, "裏側の部品を入れる", "Python の部品の箱\n（venv）を作って入れる\n（この巻の 4.）", "green", badge="3")
b4 = f.box(490, 200, 210, 112, "置き場と秘密の設定", "データの置き場を作り\n.env を書く\n（この巻の 5.・6.）", "amber", badge="4")
b5 = f.box(255, 200, 210, 112, "2 つの係を立ち上げる", "表を作り（migrate）\n裏側 8000・画面側 5173\n（この巻の 7.・8.）", "blue", badge="5")
b6 = f.box(20, 200, 210, 112, "ログイン", "ヘルプの画面で初めの\nデータを作り 12345 で入る\n（この巻の 9.）", "teal", badge="6")
f.arrow_lr(b1, b2)
f.arrow_lr(b2, b3)
f.arrow_tb(b3, b4)
f.arrow_rl(b4, b5)
f.arrow_rl(b5, b6)
f.save(FIG / "01-1.svg")


# ---- 図 1-2 フォルダの置き方
f = Fig(720, 350, "フォルダの置き方")
f.band(10, 10, 700, 330, "kosu_react（自分で作るフォルダ。自分のフォルダの中の Documents に置く）", "gray")
f.box(30, 50, 400, 270, "", "", "purple", dashed=True)
f.text(48, 78, "hozen-kosu-React", size=15, color="#51339a", bold=True)
f.text(48, 100, "保管庫の写し（git clone で GitHub から写す）", size=12.5, color="#4b5563")
f.box(48, 116, 170, 76, "manage.py など", "裏側・画面側の\nプログラム", "white", title_size=13.5)
f.box(236, 116, 176, 76, ".vscode/", "VS Code の決まり\n（../venv を使う）", "white", title_size=13.5)
f.box(48, 206, 170, 96, ".env", "秘密の設定\n自分で作る\n保管庫に入れない", "amber", title_size=14)
f.box(236, 206, 176, 96, "frontend/node_modules", "画面側の部品\nnpm.cmd ci で入る\n保管庫に入れない", "blue", title_size=12.5)
f.box(460, 50, 230, 130, "venv", "Python の部品の箱\npip install で入れる\n保管庫の外に置く", "green")
f.box(460, 196, 230, 124, "保管庫の外に置くわけ", ".gitignore に venv が無い\n中に置くと、何千もの\nファイルを記録しかける", "gray", title_size=13, sub_size=12)
f.line(412, 154, 456, 115, "", dashed=True)
f.save(FIG / "01-2.svg")


# ---- 図 1-3 手元で動かす 2 つの係
f = Fig(720, 410, "手元で動かす 2 つの係")
br = f.box(20, 40, 160, 90, "ブラウザ", "Chrome など", "gray")
vite = f.box(250, 30, 210, 110, "画面側の係（Vite）", "localhost:5173\n2 つ目の画面で\nnpm.cmd run dev", "blue", badge="2")
dj = f.box(250, 210, 210, 110, "裏側の係（Django）", "localhost:8000\n1 つ目の画面で\npython manage.py runserver", "green", badge="1", sub_size=12)
pg = f.box(530, 210, 170, 110, "データの置き場", "PostgreSQL\nlocalhost:5432\nWindows と一緒に動く", "amber")
f.arrow_lr(br, vite, "開く")
f.line(355, 144, 355, 204, "/api で始まる\n頼みだけ中継", label_dx=10, label_dy=-8)
f.arrow_lr(dj, pg, "読む・書く")
f.path("M 100 134 L 100 265 L 244 265", dashed=True, label="8000 を直接開く", lx=108, ly=255)
f.text(530, 52, "開く住所:", size=13, bold=True)
f.text(530, 74, "http://localhost:5173", size=12.5, color="#1d4f86")
f.text(530, 96, "127.0.0.1:5173 では", size=12.5, color="#4b5563")
f.text(530, 118, "開けない", size=12.5, color="#4b5563")
f.text(20, 356, "5173 の画面から書き込むには、.env の CSRF_TRUSTED_ORIGINS に 5173 が要ります（この巻の 6.）。", size=12.5, color="#4b5563")
f.text(20, 380, "8000 を直接開くと、保管庫に入っている組み立て済みの画面（frontend/build/）が出ます。", size=12.5, color="#4b5563")
f.save(FIG / "01-3.svg")

print("ok")
