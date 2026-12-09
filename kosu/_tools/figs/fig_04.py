"""04 巻「画面を動かす言葉（JavaScript と TypeScript）」の図。

    python kosu/_tools/figs/fig_04.py

で kosu/assets/fig/04-1.svg 〜 04-3.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402


def fig1():
    """.tsx から、本番で動く JavaScript になるまで。"""
    f = Fig(720, 340, ".tsx から本番で動く JavaScript まで")
    f.band(168, 14, 388, 162, "npm run build（組み立て）", "navy")
    a = f.box(10, 60, 150, 104, "書いたファイル", "frontend/src/ の\n.tsx と .ts", "blue", badge="1", title_size=14)
    b = f.box(184, 60, 150, 104, "札の確かめ", "tsc --noEmit\n値の種類の札が\n合っているか", "teal", badge="2",
              title_size=14)
    c = f.box(394, 60, 150, 104, "札を外して直す", "vite build\nJavaScript だけの\n1 つのファイルに", "teal", badge="3",
              title_size=14)
    d = f.box(564, 60, 146, 104, "できた物", "frontend/build/\nstatic/\nindex-….js", "blue", badge="4", title_size=14)
    f.arrow_lr(a, b)
    f.arrow_lr(b, c, "通った", label_dy=-10)
    f.arrow_lr(c, d)
    e = f.box(120, 226, 290, 100, "札の間違いがあると、ここで止まる",
              "エラーの場所（ファイル・行）が出る\n本番に出す時も、ここで止まり\n本番には出ない", "red",
              title_size=13, sub_size=12)
    f.line(b.cx, b.bottom + 4, b.cx, e.y - 6, "間違い", color="#c53030", label_dx=8, label_dy=4)
    f.box(436, 226, 274, 100, "ブラウザが読むのは 4 だけ",
          "ブラウザは TypeScript の札を\n読めないので、札を外した\nJavaScript を読む", "white",
          title_size=13, sub_size=12)
    f.save(FIG / "04-1.svg")


def fig2():
    """窓口に頼んで、返事を待つ流れ（Login.tsx の handleSubmit）。"""
    f = Fig(720, 420, "窓口に頼んで返事を待つ")
    a = f.box(20, 14, 260, 64, "画面側（Login.tsx）", "handleSubmit の中", "blue")
    b = f.box(440, 14, 260, 64, "裏側の窓口", "/api/login/", "green")
    f.line(a.cx, a.bottom + 4, a.cx, 330, "", color="#94a3b8", arrow=False, dashed=True)
    f.line(b.cx, b.bottom + 4, b.cx, 330, "", color="#94a3b8", arrow=False, dashed=True)
    f.line(a.cx + 6, 116, b.cx - 8, 116, "① await api.post(…) で頼む", label_anchor="middle", label_dx=0, label_dy=-9)
    f.box(30, 136, 240, 56, "② 返事が来るまで、ここで待つ", "（その間も画面は止まらない）", "white", title_size=13, sub_size=12)
    f.line(b.cx - 6, 226, a.cx + 8, 226, "③ うまくいった返事（200）", color="#2f855a",
           label_anchor="middle", label_dx=0, label_dy=-9)
    f.line(b.cx - 6, 286, a.cx + 8, 286, "④ 断られた返事（400・401 など）", color="#c53030",
           label_anchor="middle", label_dx=0, label_dy=-9)
    f.box(20, 340, 220, 66, "try の続きへ", "navigate(\"/\") でメニューへ", "green", title_size=13, sub_size=12)
    f.box(250, 340, 220, 66, "catch へ飛ぶ", "エラーの文を出す・\nログイン画面へ", "red", title_size=13, sub_size=12)
    f.box(480, 340, 220, 66, "finally（あれば）", "どちらの時も、最後に通る", "gray", title_size=13, sub_size=12)
    f.save(FIG / "04-2.svg")


def fig3():
    """Login.tsx が借りてくる物。"""
    f = Fig(760, 390, "Login.tsx が借りてくる物")
    f.band(10, 10, 220, 262, "借りてきた部品（node_modules）", "gray")
    r1 = f.box(22, 44, 196, 60, "react", "useState など", "white", title_size=13, sub_size=12)
    r2 = f.box(22, 122, 196, 60, "react-router-dom", "Link・useNavigate", "white", title_size=13, sub_size=12)
    r3 = f.box(22, 200, 196, 60, "axios", "isAxiosError", "white", title_size=13, sub_size=12)
    f.band(530, 10, 220, 262, "このアプリの中（./ や ../）", "blue")
    l1 = f.box(542, 44, 196, 60, "../api/axios", "api（窓口に頼む係）", "white", title_size=13, sub_size=12)
    l2 = f.box(542, 122, 196, 60, "../img/TitleRogo.png", "ロゴの絵の住所", "white", title_size=13, sub_size=12)
    l3 = f.box(542, 200, 196, 60, "Login.module.css", "styles（名札の表）", "white", title_size=13, sub_size=12)
    c = f.box(290, 112, 180, 80, "Login.tsx", "ログインの画面\nexport default Login", "blue", title_size=15)
    for r in (r1, r2, r3):
        f.line(r.right + 4, r.cy, c.x - 6, c.cy + (r.cy - c.cy) / 4, "")
    for l in (l1, l2, l3):
        f.line(l.x - 4, l.cy, c.right + 6, c.cy + (l.cy - c.cy) / 4, "")
    i = f.box(290, 300, 180, 70, "index.tsx", "import Login from\n'./MainPage/Login'", "blue", title_size=14, sub_size=12)
    f.line(c.cx, c.bottom + 4, c.cx, i.y - 6, "")
    f.text(c.cx + 12, 244, "外に出した Login を", size=12, color="#374151")
    f.text(c.cx + 12, 262, "index.tsx が借りる", size=12, color="#374151")
    f.text(24, 300, "axios.ts も、この axios を", size=12, color="#374151")
    f.text(24, 318, "借りて api を作っている", size=12, color="#374151")
    f.save(FIG / "04-3.svg")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("ok")
