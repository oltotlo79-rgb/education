"""08 巻「データのしまい方（表と列）」の図。

    python kosu/_tools/figs/fig_08.py

で kosu/assets/fig/08-1.svg 〜 08-5.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig, PALETTE, MONO, esc  # noqa: E402

INK = "#1f2937"
SOFT = "#4b5563"


def cell(f, x, y, w, h, s, fill="#ffffff", stroke="#94a3b8", size=13, bold=False, color=INK, mono=False):
    """表の 1 つのます（四角と、真ん中の字）。"""
    f.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
    fw = ' font-weight="700"' if bold else ""
    fam = f' font-family="{esc(MONO)}"' if mono else ""
    f.parts.append(
        f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + size * 0.36:.1f}" font-size="{size}" fill="{color}" '
        f'text-anchor="middle"{fw}{fam}>{esc(s)}</text>'
    )


def grid(f, x, y, widths, rows, h=30, head_fill="#e2e8f0", mono_head=False):
    """1 行目を見出しにした小さな表。"""
    yy = y
    for r, row in enumerate(rows):
        xx = x
        for w, s in zip(widths, row):
            if r == 0:
                cell(f, xx, yy, w, h, s, fill=head_fill, bold=True, mono=mono_head, size=12.5 if mono_head else 13)
            else:
                cell(f, xx, yy, w, h, s)
            xx += w
        yy += h


# ---- 図 8-1 Excel にたとえると
f = Fig(720, 400, "Excel とデータの置き場")
f.band(10, 10, 340, 250, "Excel のブック", "gray")
grid(f, 30, 70, [100, 110, 80], [["従業員番号", "氏名", "ショップ"], ["12345", "山田 太郎", "W1"], ["23456", "鈴木 花子", "P"]])
for i, name in enumerate(["人員", "工数", "班員"]):
    fill = "#ffffff" if i == 0 else "#e2e8f0"
    cell(f, 30 + i * 64, 186, 60, 26, name, fill=fill, size=12.5, bold=(i == 0))
f.text(30, 236, "↑ シート（下のつまみで切りかえる）", 12.5, color=SOFT)

f.band(370, 10, 340, 250, "データの置き場（PostgreSQL）", "amber")
f.text(390, 58, "表 kosu_member（人員）", 13, color="#8a5a12", bold=True)
grid(f, 390, 70, [100, 110, 80], [["employee_no", "name", "shop"], ["12345", "山田 太郎", "W1"], ["23456", "鈴木 花子", "P"]],
     head_fill="#fde9b8", mono_head=True)
f.text(390, 200, "ほかに 8 つの表がある", 12.5, color=SOFT)
f.text(390, 220, "（工数データ・班員・問い合わせ など）", 12.5, color=SOFT)

bx = [12, 189, 366, 543]
items = [
    ("ブック＝データの置き場", "アプリ全体で 1 つ"),
    ("シート＝表", "このアプリは 9 つ"),
    ("見出し＝列", "値の種類が決まっている"),
    ("1 行＝行", "1 人分・1 日分など"),
]
for x, (t, s) in zip(bx, items):
    f.box(x, 290, 166, 64, t, s, "amber", title_size=13.5)
f.text(360, 384, "Excel と違い、列ごとに「数だけ」「日付だけ」などの決まりがある", 12.5, color=SOFT, anchor="middle")
f.save(FIG / "08-1.svg")


# ---- 図 8-2 1 行を読む
f = Fig(720, 300, "models.py の 1 行の読み方")
f.text(24, 30, "kosu/models.py 72 行目（後ろの説明書きは省いた）", 12.5, color=SOFT)


def chip(f, x, y, w, s, color):
    stroke, fill, tcol = PALETTE[color]
    f.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    f.parts.append(
        f'<text x="{x + w / 2:.1f}" y="{y + 25}" font-size="16" fill="{tcol}" font-weight="700" '
        f'text-anchor="middle" font-family="{esc(MONO)}">{esc(s)}</text>'
    )
    return x + w / 2


y0 = 46
c1 = chip(f, 24, y0, 62, "name", "teal")
f.text(98, y0 + 25, "=", 16, color=INK)
c2 = chip(f, 118, y0, 178, "models.CharField", "green")
f.text(300, y0 + 25, "(", 16, color=INK)
c3 = chip(f, 314, y0, 74, "'氏名'", "blue")
f.text(392, y0 + 25, ",", 16, color=INK)
c4 = chip(f, 406, y0, 160, "max_length=100", "navy")
f.text(572, y0 + 25, ")", 16, color=INK)

labels = [
    ("列の名前", "プログラムの中の呼び名\n表の列の名前にもなる", "teal"),
    ("列の種類", "CharField＝文字\n（IntegerField＝整数など）", "green"),
    ("見出し", "管理サイトなどに出る名前\n人が読むための呼び名", "blue"),
    ("決まり", "max_length＝文字数の上限\nnull・blank もここに書く", "navy"),
]
lx = [6, 184, 362, 540]
for cx, x, (t, s, col) in zip([c1, c2, c3, c4], lx, labels):
    b = f.box(x, 150, 172, 92, t, s, col)
    f.line(cx, y0 + 42, b.cx, b.y - 4, "", color=PALETTE[col][0], arrow=False)
f.text(360, 280, "この 1 行で、「氏名」という列が 1 つできる", 13, color=INK, anchor="middle", bold=True)
f.save(FIG / "08-2.svg")


# ---- 図 8-3 1 日 288 の枠
f = Fig(720, 340, "1 日 288 の枠")
f.text(24, 26, "1 日（0:00〜24:00）を、5 分ずつ 288 の枠に分ける（見本の 1 日）", 13.5, color=INK, bold=True)
X0, W = 24, 672
px = W / 288


def seg(a, b, fill, letter="", tcol="#ffffff"):
    x = X0 + a * px
    w = (b - a) * px
    f.parts.append(f'<rect x="{x:.1f}" y="40" width="{w:.1f}" height="34" fill="{fill}" stroke="#94a3b8" stroke-width="1"/>')
    if letter:
        f.parts.append(
            f'<text x="{x + w / 2:.1f}" y="62" font-size="15" font-weight="700" fill="{tcol}" text-anchor="middle" '
            f'font-family="{esc(MONO)}">{esc(letter)}</text>'
        )


TEAL, NAVY, REST, NONE = PALETTE["teal"][0], PALETTE["navy"][0], "#cbd5e1", "#ffffff"
seg(0, 96, NONE, "#", "#64748b")
seg(96, 144, TEAL, "A")
seg(144, 156, REST, "$", INK)
seg(156, 204, NAVY, "B")
seg(204, 288, NONE, "#", "#64748b")
for hour in (0, 6, 12, 18, 24):
    x = X0 + hour * 12 * px
    f.parts.append(f'<line x1="{x:.1f}" y1="74" x2="{x:.1f}" y2="80" stroke="#64748b" stroke-width="1.2"/>')
    f.text(x, 94, f"{hour}:00", 12, color=SOFT, anchor="middle")

# 11:30〜12:30 を大きく
za, zb = 138, 150
zx0, cw = 48, 52
f.line(X0 + za * px, 76, zx0, 128, "", color="#64748b", arrow=False, dashed=True)
f.line(X0 + zb * px, 76, zx0 + 12 * cw, 128, "", color="#64748b", arrow=False, dashed=True)
f.text(360, 120, "11:30〜12:30 を大きくすると", 12.5, color=SOFT, anchor="middle")
for i in range(12):
    idx = za + i
    letter = "A" if idx < 144 else "$"
    fill = TEAL if letter == "A" else REST
    tcol = "#ffffff" if letter == "A" else INK
    x = zx0 + i * cw
    f.parts.append(f'<rect x="{x}" y="132" width="{cw}" height="42" fill="{fill}" stroke="#ffffff" stroke-width="2"/>')
    f.parts.append(
        f'<text x="{x + cw / 2}" y="160" font-size="17" font-weight="700" fill="{tcol}" text-anchor="middle" '
        f'font-family="{esc(MONO)}">{letter}</text>'
    )
    hh, mm = divmod(idx * 5, 60)
    f.text(x + cw / 2, 192, f"{hh}:{mm:02d}", 12, color=SOFT, anchor="middle")
    f.text(x + cw / 2, 210, str(idx), 12, color=INK, anchor="middle", bold=True)
f.text(8, 192, "時刻", 12, color=SOFT)
f.text(8, 210, "番号", 12, color=INK, bold=True)

f.text(24, 244, "番号 ＝ 時 × 12 ＋ 分 ÷ 5　（例: 11:30 は 11 × 12 ＋ 30 ÷ 5 ＝ 138）", 13, color=INK)
lg = [("#", NONE, "#64748b", "未入力"), ("$", REST, INK, "休憩"), ("A", TEAL, "#ffffff", "工数区分 1（B は 2 … x は 50）")]
x = 24
for letter, fill, tcol, label in lg:
    f.parts.append(f'<rect x="{x}" y="262" width="26" height="24" fill="{fill}" stroke="#94a3b8" stroke-width="1"/>')
    f.parts.append(
        f'<text x="{x + 13}" y="279" font-size="14" font-weight="700" fill="{tcol}" text-anchor="middle" '
        f'font-family="{esc(MONO)}">{letter}</text>'
    )
    f.text(x + 34, 279, label, 12.5, color=INK)
    x += 34 + len(label) * 12.5 + 40
f.text(24, 318, "作業内容の列（time_work）には、この 288 の字が 1 つの文字としてしまわれる", 12.5, color=SOFT)
f.save(FIG / "08-3.svg")


# ---- 図 8-4 表どうしのつながり
f = Fig(720, 500, "表どうしのつながり")
W4, H4 = 160, 64
team = f.box(10, 30, W4, H4, "班員", "team_member", "amber")
adm = f.box(280, 30, W4, H4, "管理者設定", "administrator_data", "amber")
ses = f.box(550, 30, W4, H4, "ログインの覚え書き", "django_session", "gray")
kosu = f.box(10, 190, W4, 70, "工数データ", "Business_Time_graph", "amber")
mem = f.box(280, 190, W4, 70, "人員", "member", "amber", title_size=17)
inq = f.box(550, 190, W4, 70, "問い合わせ", "inquiry_data", "amber")
div = f.box(10, 350, W4, H4, "工数区分定義", "kosu_division", "amber")
cho = f.box(280, 350, W4, H4, "作業詳細選択肢", "def_choice", "amber")
his = f.box(550, 330, W4, 52, "操作履歴", "History", "amber", title_size=14)
asy = f.box(550, 394, W4, 52, "裏で動いた仕事", "AsyncTask", "amber", title_size=14)

RED = "#475569"
# 線（ForeignKey）
f.line(kosu.right + 4, 210, mem.x - 6, 210, "name", label_anchor="middle", label_dx=0)
f.line(inq.x - 4, 210, mem.right + 6, 210, "name", label_anchor="middle", label_dx=0)
# 値でつながる
f.line(kosu.right + 4, 242, mem.x - 6, 242, "従業員番号", dashed=True, label_anchor="middle", label_dx=0, label_dy=16)
f.line(inq.x - 4, 242, mem.right + 6, 242, "従業員番号", dashed=True, label_anchor="middle", label_dx=0, label_dy=16)
f.line(team.right + 4, 80, mem.x - 6, 196, "班長と班員の番号", dashed=True, label_dx=-60, label_dy=-14)
f.line(adm.cx, adm.bottom + 4, mem.cx, mem.y - 6, "担当者の番号", dashed=True)
f.line(ses.x - 4, 86, mem.right - 10, mem.y - 6, "", dashed=True)
f.text(500, 150, "login_No", 12, color=SOFT)
f.line(kosu.cx, kosu.bottom + 4, div.cx, div.y - 6, "Ver 名", dashed=True)
f.line(div.right + 4, div.cy, cho.x - 6, cho.cy, "記号 A〜x", dashed=True, both=True, label_anchor="middle", label_dx=0)

# 見分け方
f.parts.append(f'<line x1="20" y1="470" x2="70" y2="470" stroke="{RED}" stroke-width="2.2"/>')
f.text(78, 474, "線：データの置き場が守る", 12.5, color=INK)
f.parts.append(f'<line x1="20" y1="490" x2="70" y2="490" stroke="{RED}" stroke-width="2.2" stroke-dasharray="6 4"/>')
f.text(78, 494, "点線：値が同じだけ（アプリが合わせる）", 12.5, color=INK)
f.save(FIG / "08-4.svg")


# ---- 図 8-5 表の形を変える流れ
f = Fig(720, 360, "表の形を変える流れ")
xs = [10, 190, 370, 550]
W5 = 160
row1 = [
    ("models.py を直す", "列を 1 行足す", "green"),
    ("makemigrations", "手順書を作る命令", "green"),
    ("手順書ができる", "0014_….py", "amber"),
    ("手元で migrate", "手元の置き場に当てる", "amber"),
]
row2 = [
    ("自動の確かめ", "手順書は使わない", "green"),
    ("記録して送る", "models.py と手順書の両方", "purple"),
    ("本番に出す", "GitHub Actions\nmigrate はしない", "purple"),
    ("本番で migrate", "自動ではない\nやり方は前任者に確かめる", "red"),
]
b1, b2 = [], []
for i, (x, (t, s, c)) in enumerate(zip(xs, row1)):
    b1.append(f.box(x, 40, W5, 80, t, s, c, badge=str(i + 1)))
for i, (x, (t, s, c)) in enumerate(zip(xs, row2)):
    b2.append(f.box(x, 200, W5, 92, t, s, c, badge=str(i + 5), dashed=(c == "red")))
for a, b in zip(b1, b1[1:]):
    f.arrow_lr(a, b)
for a, b in zip(b2, b2[1:]):
    f.arrow_lr(a, b)
f.path(f"M {b1[3].cx} {b1[3].bottom + 4} L {b1[3].cx} 160 L {b2[0].cx} 160 L {b2[0].cx} {b2[0].y - 6}")
f.text(14, 24, "手元（あなたのパソコン）", 13, color="#22643f", bold=True)
f.text(14, 186, "確かめて、本番へ", 13, color="#51339a", bold=True)
f.text(360, 330, "⑦ の後、⑧ をするまでは、本番の表は古い形のまま", 13, color="#9b2424", anchor="middle", bold=True)
f.save(FIG / "08-5.svg")

print("08-1〜08-5 を作りました")
