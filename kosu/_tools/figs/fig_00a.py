"""00a 巻「はじめての方へ ― パソコンの基本」の図。

    python kosu/_tools/figs/fig_00a.py

で kosu/assets/fig/00a-1.svg 〜 00a-3.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402


# ---------------------------------------------------------------- 00a-1 フォルダの入れ子
f = Fig(720, 430, "フォルダの中にフォルダが入っている様子")
f.band(10, 10, 700, 340, "hozen-kosu-React（アプリのいちばん外のフォルダ）", "gray", label_size=14)
f.band(30, 50, 400, 285, "frontend（画面側の物）", "blue")
f.band(50, 92, 360, 228, "src（画面のプログラム）", "blue")
f.band(70, 134, 320, 170, "KosuPage（工数の画面）", "blue")
f.box(92, 180, 276, 96, "KosuNew.tsx", "工数入力の画面のファイル", "blue", title_size=16)
f.band(450, 50, 240, 160, "kosu（裏側の物）", "green")
f.box(470, 96, 200, 92, "models.py", "表の形の決まり", "green", title_size=16)
f.box(450, 232, 240, 92, "manage.py", "裏側を動かす時の入口", "gray", title_size=16)
f.text(20, 380, "置き場所の書き方（いちばん外のフォルダから）:", 13, bold=True)
f.text(40, 408, "frontend/src/KosuPage/KosuNew.tsx", 14, color="#1d4f86")
f.text(420, 408, "kosu/models.py", 14, color="#22643f")
f.save(FIG / "00a-1.svg")


# ---------------------------------------------------------------- 00a-2 VS Code の画面の区分け
f = Fig(720, 430, "VS Code の画面の区分け")
f.box(10, 10, 500, 400, "", "", "white", radius=10)
f.box(20, 20, 480, 36, "上のメニュー（ファイル・表示・ターミナル など）", "", "gray", title_size=13, radius=6)
f.box(20, 64, 44, 290, "", "", "navy", radius=6, badge="1")
f.box(72, 64, 150, 290, "ファイルの一覧", "フォルダの中身が\n木の形で並ぶ", "teal", badge="2", title_size=14)
f.box(230, 64, 270, 180, "編集する所", "開いたファイルの中身\n上にファイルの名前の\nつまみ（タブ）が並ぶ", "blue", badge="3", title_size=14)
f.box(230, 252, 270, 102, "文字で命令する画面", "PS C:\\…> の後ろに打つ", "navy", badge="4", title_size=14)
f.box(20, 362, 480, 38, "いちばん下の帯（今の状態）", "", "gray", title_size=13, radius=6, badge="5")
# 右の説明
ys = [40, 112, 184, 268, 352]
notes = [
    ("1 左の縦の帯", "見る物を切りかえる\n（ファイル・検索 など）"),
    ("2 ファイルの一覧", "押すとファイルが開く"),
    ("3 編集する所", "ここで読む・直す\n直したら Ctrl + S で保存"),
    ("4 文字で命令する画面", "下の方に開く\n「ターミナル」のメニューから"),
    ("5 いちばん下の帯", "今の作業用の枝の名前\nなどが出る"),
]
for y, (t, s) in zip(ys, notes):
    f.text(528, y, t, 13, bold=True)
    f.text(528, y + 20, s, 12, color="#4b5563")
f.save(FIG / "00a-2.svg")


# ---------------------------------------------------------------- 00a-3 ページの住所の読み方
f = Fig(720, 300, "ページの住所の読み方")
f.text(360, 34, "http://localhost:8000/kosu-new を 4 つに分けると", 15, anchor="middle", bold=True, color="#1d3557")
parts = [
    (12, "http://", "やり取りの決まりの\n名前（暗号なし）", "gray"),
    (190, "localhost", "自分のパソコン自身\n（よそのパソコンでなく）", "blue"),
    (368, ":8000", "窓口番号\n（中のどの係に届けるか）", "amber"),
    (546, "/kosu-new", "その中のどのページか\n（ここでは工数入力）", "green"),
]
for x, title, sub, color in parts:
    f.box(x, 60, 160, 130, title, sub, color, title_size=20, sub_size=12.5)
for x in (181, 359, 537):
    f.text(x, 132, "+", 18, anchor="middle", bold=True, color="#475569")
f.text(360, 236, "本番では、localhost:8000 の所が「本番の住所」に変わります。", 13, anchor="middle")
f.text(360, 262, "/kosu-new のような後ろの部分は、手元でも本番でも同じです。", 13, anchor="middle")
f.save(FIG / "00a-3.svg")

print("ok")
