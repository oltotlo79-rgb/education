"""15 巻「直すべき所と直し方」の図。  python kosu/_tools/figs/fig_15.py"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
FIG = TOOLS.parent / "assets" / "fig"
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

RED = "#9b2424"

# ---- 図 15-1 直してから本番に出るまで
f = Fig(760, 380, "直してから本番に出るまで")
f.band(10, 10, 740, 150, "手元のパソコン", "teal")
a1 = f.box(28, 48, 160, 92, "1. 枝を作る", "master を新しくして\n作業用の枝を作る", "teal")
a2 = f.box(210, 48, 160, 92, "2. 直す", "1 つの番号だけ\n直す", "teal")
a3 = f.box(392, 48, 160, 92, "3. 確かめる", "自動の確かめを流し\n手元で画面を動かす", "teal")
a4 = f.box(574, 48, 160, 92, "4. 記録して送る", "説明に番号を書く\n（例: B-16: …）", "teal")
f.band(10, 178, 740, 150, "GitHub と本番", "purple")
b1 = f.box(574, 216, 160, 92, "5. お願いを出す", "取り込みのお願い。\n確かめだけ流れる", "purple")
b2 = f.box(392, 216, 160, 92, "6. master に合流", "確かめが緑なのを\n見てから", "purple")
b3 = f.box(210, 216, 160, 92, "7. 本番に出る", "確かめが全部\n通った時だけ", "green")
b4 = f.box(28, 216, 160, 92, "8. 本番で確かめる", "ログイン・工数の\n入力など一通り", "green")
f.arrow_lr(a1, a2)
f.arrow_lr(a2, a3)
f.arrow_lr(a3, a4)
f.arrow_tb(a4, b1)
f.arrow_rl(b1, b2)
f.arrow_rl(b2, b3)
f.arrow_rl(b3, b4)
f.text(380, 356, "master に直接送らない（送ると、確かめが通れば、そのまま本番に出る）",
       size=13, color=RED, anchor="middle", bold=True)
f.save(FIG / "15-1.svg")

# ---- 図 15-2 手元の画面（5173 番）から書き込むと 403 になるわけ（D-15）
f = Fig(760, 400, "手元の画面から書き込むと 403 になるわけ")
br = f.box(15, 30, 195, 118, "ブラウザ", "localhost:5173 を開く\n送り元（Origin）は\nlocalhost:5173", "blue")
vi = f.box(283, 30, 195, 118, "Vite（5173 番）", "/api の頼みを中継する\n宛先（Host）を\nlocalhost:8000 に変える", "blue")
dj = f.box(550, 30, 195, 118, "裏側 Django（8000 番）", "送り元を、宛先と\n「信頼できる送信元の\n一覧」と比べる", "green")
f.arrow_lr(br, vi, "書き込む")
f.arrow_lr(vi, dj, "中継")
ng = f.box(20, 210, 345, 140, "今（.env に何も無い）", "送り元 5173 は、宛先（8000）とも\n一覧（本番の住所・8000 番）とも違う\n→ ログインの後の書き込みが\n403 で断られる", "red")
ok = f.box(395, 210, 345, 140, ".env に 1 行足した後", "一覧に 5173 番が入る\n→ 書き込みが通る（200）\n12 月 19 日に、ログアウトで\n403 → 200 を確かめた", "teal")
f.line(dj.cx - 40, dj.bottom + 4, ng.right - 40, ng.y - 6, "足さないと", label_anchor="end", label_dx=-10)
f.line(dj.cx + 20, dj.bottom + 4, dj.cx + 20, ok.y - 6, "足すと", label_dx=8)
f.text(380, 384, "本番は、画面と窓口が同じ住所なので、この 403 は起きない", size=12.5, color="#4b5563",
       anchor="middle")
f.save(FIG / "15-2.svg")

# ---- 図 15-3 直す順番のおすすめ
f = Fig(760, 470, "直す順番のおすすめ")
cols = [
    ("段 1　すぐ（数日）", "red", [("S-9 の 1〜3", "履歴の Excel を\n確かめて知らせる")]),
    ("段 2　1〜2 週", "amber", [("S-6 の C", "ログインの覚え書き\nを短くする"),
                               ("D-7", "部品の記録を\n作り直す"),
                               ("D-15", "手元の .env に\n1 行足す")]),
    ("段 3　1 か月", "teal", [("D-3", "保管庫の整理"),
                             ("B-16", "集計に注意を出す"),
                             ("D-16", "初めの値の伏せ字"),
                             ("D-18", "時々落ちる確かめ")]),
    ("段 4　余裕の時", "blue", [("D-8", "部品を新しくする"),
                               ("S-6 の A か B", "ログインの方式"),
                               ("D-17", "manifest を\n読ませるか決める")]),
]
W, GAP, X0, Y0, H = 168, 22, 13, 10, 406
prev = None
for i, (label, color, items) in enumerate(cols):
    x = X0 + i * (W + GAP)
    f.band(x, Y0, W, H, label, color)
    for j, (t, s) in enumerate(items):
        bh = 78 if "\n" in s else 62
        f.box(x + 11, Y0 + 44 + j * 96, W - 22, bh, t, s, color, title_size=14, sub_size=12)
    if prev is not None:
        f.line(prev + 3, Y0 + H / 2, x - 4, Y0 + H / 2)
    prev = x + W
f.text(380, 452, "どの段も、作業用の枝で直す → 自動の確かめ → 取り込みのお願い → master の順に出す",
       size=13, color="#1f2937", anchor="middle", bold=True)
f.save(FIG / "15-3.svg")
print("ok")
