"""03 巻「画面の骨組みと見た目（HTML と CSS）」の図。

    python kosu/_tools/figs/fig_03.py

で kosu/assets/fig/03-1.svg 〜 03-5.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402


def fig1():
    """本番で、ページの住所を開いてから画面が出るまで。"""
    f = Fig(720, 420, "本番で画面が出るまで")
    a = f.box(30, 16, 230, 64, "ブラウザ", "使う人のパソコン", "blue")
    b = f.box(460, 16, 230, 64, "裏側（Django）", "本番の住所のコンピューター", "green")
    f.line(a.cx, a.bottom + 4, a.cx, 312, "", color="#94a3b8", arrow=False, dashed=True)
    f.line(b.cx, b.bottom + 4, b.cx, 312, "", color="#94a3b8", arrow=False, dashed=True)
    f.line(a.cx + 6, 122, b.cx - 8, 122, "① ページの住所を開く（例: /kosu-list）",
           label_anchor="middle", label_dx=0, label_dy=-9)
    f.line(b.cx - 6, 172, a.cx + 8, 172, "② frontend/build/index.html を返す",
           color="#2f855a", label_anchor="middle", label_dx=0, label_dy=-9)
    f.text(b.cx - 10, 194, "（/api/ と /admin/ 以外の住所は、全部これ）", size=12, color="#4b5563", anchor="end")
    f.line(a.cx + 6, 232, b.cx - 8, 232, "③ index.html に書いてある 2 つのファイルをもらう",
           label_anchor="middle", label_dx=0, label_dy=-9)
    f.line(b.cx - 6, 282, a.cx + 8, 282, "④ 動き（index-….js）と見た目（index-….css）",
           color="#2f855a", label_anchor="middle", label_dx=0, label_dy=-9)
    f.box(30, 326, 660, 80, "⑤ ブラウザが画面を描く",
          "動きのファイルが、index.html の <div id=\"root\"> の中に、\n"
          "住所に合う画面を描く（どの画面かは frontend/src/index.tsx の行き先の表で決まる）",
          "blue", title_size=14)
    f.save(FIG / "03-1.svg")


def fig2():
    """手元で npm start をした時。"""
    f = Fig(720, 330, "手元で試す時")
    a = f.box(10, 40, 180, 84, "ブラウザ", "http://localhost:5173\nを開く", "blue")
    v = f.box(290, 40, 180, 84, "Vite（npm start）", "画面側の手元用の係\n窓口番号 5173", "teal")
    d = f.box(560, 40, 150, 84, "Django", "（runserver）\n裏側の手元用の係\n窓口番号 8000", "green")
    f.line(a.right + 4, 86, v.x - 6, 86, "画面の\nファイル", label_anchor="middle", label_dx=0, label_dy=-30)
    f.line(v.x - 4, 108, a.right + 6, 108, "", color="#0f8b7d")
    f.line(v.right + 4, 86, d.x - 6, 86, "/api/ の\n頼みだけ", label_anchor="middle", label_dx=0, label_dy=-30)
    f.line(d.x - 4, 108, v.right + 6, 108, "", color="#2f855a")
    s = f.box(290, 170, 180, 130, "frontend/ の中", "index.html\n↓\nsrc/index.tsx\n↓ 借りてくる\n各画面の .tsx と .css", "gray",
              title_size=13, sub_size=12)
    f.arrow_bt(s, v, "")
    f.box(10, 186, 220, 100, "保存すると", "ファイルを保存した時に、\nブラウザの画面が\n自動で描き直される", "white",
          title_size=13, sub_size=12)
    f.box(540, 186, 170, 100, "データの置き場", "PostgreSQL\n（Django だけが読み書き）", "amber",
          title_size=13, sub_size=12)
    f.line(625, d.bottom + 4, 625, 180, "", both=True)
    f.save(FIG / "03-2.svg")


def fig3():
    """ログイン画面の入れ子。"""
    f = Fig(720, 470, "ログイン画面の入れ子")
    f.band(10, 10, 700, 450, "<div> 画面全体の外枠（login-wrapper）", "blue")
    f.box(40, 46, 300, 50, "<img> ロゴの絵", "", "teal", title_size=13)
    f.band(40, 110, 640, 290, "<form> 送る物をまとめる枠（白いカード）", "green")
    f.box(70, 146, 260, 44, "<h2> 見出し「ログイン」", "", "white", title_size=13)
    f.band(70, 204, 580, 182, "<div> 入力欄の枠（search-bar）", "gray")
    f.box(100, 240, 240, 40, "<label>「従業員番号」", "", "white", title_size=13)
    f.box(370, 240, 250, 40, "<input> 番号を打つ欄", "", "white", title_size=13)
    f.box(100, 294, 240, 76, "<div role=\"alert\">", "まちがえた時だけ出る\nエラーの文", "red", title_size=13)
    f.box(370, 310, 250, 44, "<button>「ログイン」", "", "blue", title_size=13)
    f.box(40, 412, 640, 36, "<Link> 右下の「?」（30 秒たつと出る）", "", "white", title_size=13)
    f.save(FIG / "03-3.svg")


def fig4():
    """外側の空き・枠・内側の空き。"""
    f = Fig(720, 330, "外側の空き・枠・内側の空き")
    f.band(40, 20, 420, 290, "外側の空き（margin）", "amber")
    f.parts.append('<rect x="80" y="62" width="340" height="210" rx="6" fill="#ffffff" stroke="#1d3557" stroke-width="6"/>')
    f.text(96, 92, "枠（border）", size=13, color="#1d3557", bold=True)
    f.parts.append('<rect x="100" y="104" width="300" height="150" rx="4" fill="#e6f6f3" stroke="#0f8b7d" '
                   'stroke-width="1.5" stroke-dasharray="5 4"/>')
    f.text(114, 128, "内側の空き（padding）", size=13, color="#0b6c61", bold=True)
    f.box(140, 144, 220, 90, "中身", "文字や絵", "blue", title_size=14)
    f.text(490, 60, "外から順に", size=14, color="#1f2937", bold=True)
    f.text(490, 96, "① 外側の空き（margin）", size=13)
    f.text(510, 116, "となりの物との間", size=12, color="#4b5563")
    f.text(490, 152, "② 枠（border）", size=13)
    f.text(510, 172, "線の太さ・色・種類", size=12, color="#4b5563")
    f.text(490, 208, "③ 内側の空き（padding）", size=13)
    f.text(510, 228, "枠と中身の間", size=12, color="#4b5563")
    f.text(490, 264, "④ 中身", size=13)
    f.text(510, 284, "width は、このアプリでは", size=12, color="#4b5563")
    f.text(510, 302, "②〜④を合わせた幅", size=12, color="#4b5563")
    f.save(FIG / "03-4.svg")


def fig5():
    """Login.tsx と、見た目のファイルのつながり。"""
    f = Fig(720, 430, "Login.tsx と見た目のファイルのつながり")
    f.text(30, 26, "Login.tsx（骨組みと動き）", size=14, color="#1d4f86", bold=True)
    f.text(430, 26, "見た目のファイル", size=14, color="#1f2937", bold=True)
    left = [
        ("94 行目", 'styles["login-wrapper"]'),
        ("96 行目", 'styles["login-logo"]'),
        ("111 行目", 'styles["search-bar"]'),
        ("136 行目", 'styles["help-button"]'),
        ("132 行目", 'className="blue_button"'),
    ]
    ys = [44, 104, 164, 224, 330]
    boxes = []
    for (ln, code), y in zip(left, ys):
        boxes.append(f.box(30, y, 270, 46, code, ln, "blue", title_size=13, sub_size=12))
    f.band(420, 38, 280, 250, "Login.module.css（この画面だけ）", "teal")
    rights = [(".login-wrapper", "34 行目"), (".login-logo", "61 行目"),
              (".search-bar", "50 行目"), (".help-button", "93 行目")]
    rboxes = []
    for (name, ln), y in zip(rights, [64, 118, 172, 226]):
        rboxes.append(f.box(440, y, 240, 44, name, ln, "white", title_size=13, sub_size=12))
    for lb, rb in zip(boxes[:4], rboxes):
        f.line(lb.right + 4, lb.cy, rb.x - 6, rb.cy, "")
    f.band(420, 306, 280, 110, "global.css（全部の画面）", "navy")
    g = f.box(440, 334, 240, 44, ".blue_button", "204 行目", "white", title_size=13, sub_size=12)
    f.line(boxes[4].right + 4, boxes[4].cy, g.x - 6, g.cy, "")
    f.text(440, 404, "ほかに form・h2 などの札にも効く", size=12, color="#374151")
    f.text(30, 400, "styles[\"…\"] は、同じ画面の .module.css へ", size=12, color="#374151")
    f.text(30, 418, "\"…\" と文字で書いた名札は、global.css へ", size=12, color="#374151")
    f.save(FIG / "03-5.svg")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    print("ok")
