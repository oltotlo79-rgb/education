"""06 巻「裏側を書く言葉（Python）」の図。

    python kosu/_tools/figs/fig_06.py

で kosu/assets/fig/06-1.svg 〜 06-4.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

MONO = 13.5

# ---- 図 6-1 字下げで中と外が決まる
f = Fig(720, 360, "字下げで中と外が決まる")
f.text(24, 34, "def break_time_process(breaktime_str):", MONO, bold=True)
f.band(44, 48, 660, 262, "def の中（空白 2 つ）", "green")
f.text(64, 92, "break_start = …", MONO)
f.text(64, 120, "break_end = …", MONO)
f.text(64, 152, "if break_start > break_end:", MONO, bold=True)
f.box(86, 162, 600, 36, "", "", "amber", radius=8)
f.text(104, 186, "break_next_day = 1", MONO)
f.text(420, 186, "← if の中（空白 4 つ）", 12.5, color="#8a5a12")
f.text(64, 224, "else:", MONO, bold=True)
f.box(86, 234, 600, 36, "", "", "amber", radius=8)
f.text(104, 258, "break_next_day = 0", MONO)
f.text(420, 258, "← else の中（空白 4 つ）", 12.5, color="#8a5a12")
f.text(64, 296, "return break_start, break_end, break_next_day", MONO)
f.text(24, 340, "（ここから下は、空白 0 の行。def の外）", 13, color="#4b5563")
f.save(FIG / "06-1.svg")

# ---- 図 6-2 「.」と「..」
f = Fig(720, 380, "点 1 つと点 2 つ")
f.band(10, 10, 700, 360, "kosu/", "green")
m = f.box(40, 50, 170, 56, "models.py", "表の形の決まり", "green")
a = f.box(40, 160, 170, 56, "admin.py", "", "gray")
f.band(260, 44, 440, 150, "kosu/utils/", "teal")
k = f.box(280, 84, 180, 56, "kosu_utils.py", "", "teal")
t = f.box(500, 84, 180, 56, "team_utils.py", "", "teal")
f.band(260, 214, 440, 140, "kosu/views/", "navy")
v = f.box(280, 256, 180, 56, "main_views.py", "", "navy")
f.arrow_bt(a, m, "")
f.text(50, 140, "from .models … （同じフォルダ）", 12, color="#374151")
f.line(k.x - 4, k.cy, m.right + 6, m.cy + 4, "")
f.text(226, 36, "from ..models … （1 つ上のフォルダ）", 12, color="#374151")
f.line(t.x - 4, t.cy, k.right + 6, k.cy, "")
f.text(366, 166, "from .kosu_utils …（同じフォルダ）", 12, color="#374151")
f.path(f"M {v.right + 4} {v.cy} L 600 {v.cy} L 600 {t.bottom + 6}", label="")
f.text(470, 334, "from ..utils.main_utils …", 12, color="#374151")
f.text(470, 350, "（1 つ上の utils/ の中）", 12, color="#374151")
f.save(FIG / "06-2.svg")

# ---- 図 6-3 文字・日時・日付
f = Fig(720, 330, "文字と日時と日付")
s = f.box(10, 40, 180, 80, "文字（str）", "'2026-11-10'", "gray")
d = f.box(270, 40, 180, 80, "日時（datetime）", "2026-11-10 00:00:00", "navy")
e = f.box(530, 40, 180, 80, "日付（date）", "2026-11-10", "teal")
f.arrow_lr(s, d, "strptime")
f.arrow_lr(d, e, ".date()")
f.path(f"M {e.cx} {e.bottom + 4} L {e.cx} 160 L {s.cx} 160 L {s.cx} {s.bottom + 8}", label="str() ・ strftime('%Y%m%d')", lx=230, ly=154)
c = f.box(530, 200, 180, 70, "就業日（work_day2）", "日付の列（DateField）", "amber")
f.arrow_tb(e, c, "入れてよい")
r = f.box(270, 200, 180, 70, "日時を入れると", "500 になる（15 巻 B-23）", "red")
f.line(d.cx, d.bottom + 4, r.cx, r.y - 6, "", color="#c53030", dashed=True)
f.box(10, 200, 180, 70, "timedelta(days=1)", "日数の差。足す・引く", "gray")
f.text(10, 310, "日時と日付は、同じ日でも == で比べると False になる", 13, color="#374151")
f.save(FIG / "06-3.svg")

# ---- 図 6-4 openpyxl
f = Fig(720, 340, "ブック・シート・セル")
f.band(10, 10, 330, 320, "ブック（wb）＝ Excel のファイル 1 つ", "teal")
f.text(30, 62, "シート（ws）", 13, bold=True)
x0, y0, cw, ch = 30, 74, 90, 34
heads = ["", "A（column=1）", "B（column=2）", "C"]
for r in range(5):
    for c in range(3):
        f.parts.append(f'<rect x="{x0 + c * cw}" y="{y0 + r * ch}" width="{cw}" height="{ch}" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>')
f.text(x0 + 6, y0 + 22, "従業員番号", 12)
f.text(x0 + cw + 6, y0 + 22, "氏名", 12)
f.text(x0 + 6, y0 + ch + 22, "3001", 12)
f.text(x0 + cw + 6, y0 + ch + 22, "山田 太郎", 12)
f.text(30, 270, "行（row）も列（column）も 1 から数える", 12.5, color="#0b6c61")
f.text(30, 292, "ws.append(並び) → 次の行に書く", 12.5, color="#374151")
f.text(30, 312, "ws.cell(row=, column=, value=) → 1 つのセル", 12.5, color="#374151")
f.box(370, 20, 330, 90, "kosu/tasks.py", "バックアップの Excel を作る（Workbook）\nロードで Excel を読む（load_workbook）", "green", align="left")
f.box(370, 125, 330, 90, "kosu/views/team_views.py", "工数入力状況の Excel を作る（TeamExport）\n人員 1 人に 1 枚のシート", "green", align="left")
f.box(370, 230, 330, 90, "kosu/utils/team_utils.py", "excel_function: 1 人分のシートに\ncell() で日ごとに書き込む", "green", align="left")
f.save(FIG / "06-4.svg")
print("ok")
