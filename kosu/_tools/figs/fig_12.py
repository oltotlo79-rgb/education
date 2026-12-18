"""12 巻「自動の確かめ（テスト）」の図。

    python kosu/_tools/figs/fig_12.py

で kosu/assets/fig/12-1.svg 〜 12-3.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402


# ---------------------------------------------------------------- 図 12-1 直してから本番に出るまで
def fig1():
    f = Fig(760, 470, "直してから本番に出るまで、どこで自動の確かめが流れるか")
    steps = [
        ("直す", "作業用の枝で、コードを直す。確かめも足す", "gray"),
        ("手元で流す", "裏側 350 個・画面側 534 個・組み立て（この巻）", "green"),
        ("記録して、GitHub に送る", "取り込みのお願い、または master へ", "purple"),
        ("GitHub Actions が同じ 3 つを流す", "裏側・画面側・組み立て（Python 3.12・Node.js 22）", "purple"),
        ("全部通った時だけ、本番に出す", "master に送った時だけ。取り込みのお願いの時は出さない", "purple"),
    ]
    boxes = []
    for i, (t, s, c) in enumerate(steps):
        boxes.append(f.box(110, 20 + i * 92, 420, 64, t, s, c, badge=str(i + 1), title_size=15, sub_size=12.5))
    for a, b in zip(boxes, boxes[1:]):
        f.arrow_tb(a, b)
    # 手元で落ちたら直しに戻る
    b1, b2 = boxes[0], boxes[1]
    f.path(f"M{b2.x - 4},{b2.cy} L60,{b2.cy} L60,{b1.cy} L{b1.x - 6},{b1.cy}", color="#c53030")
    f.text(52, (b1.cy + b2.cy) / 2 - 2, "落ちたら\n直す", size=12, color="#9b2424", anchor="end", bold=True)
    # Actions で落ちたら止まる
    b4 = boxes[3]
    stop = f.box(580, b4.y - 4, 165, 72, "止まる", "本番は前の版のまま\n（09 巻）", "red", title_size=15, sub_size=12)
    f.arrow_lr(b4, stop, "落ちた", label_dy=-8)
    f.save(FIG / "12-1.svg")


# ---------------------------------------------------------------- 図 12-2 1 つの確かめの形
def fig2():
    f = Fig(760, 400, "1 つの確かめは、準備・頼む（押す）・確かめる の 3 つでできている")
    heads = [("① 準備", 150), ("② 頼む・押す", 360), ("③ 確かめる", 570)]
    for label, x in heads:
        f.box(x, 14, 180, 40, label, "", "navy", title_size=15, radius=20)
    f.text(18, 120, "裏側", size=15, color="#22643f", bold=True)
    f.text(18, 142, "ログアウト\nの確かめ", size=12, color="#4b5563")
    r1 = [
        ("12345 でログイン", "self.login(12345)"),
        ("ログアウトを頼む", "post('/api/logout/')"),
        ("返事が 200 で、\nその後のメニューが 401", "assertEqual(…, 401)"),
    ]
    row1 = []
    for (t, s), (_, x) in zip(r1, heads):
        lines = t.split("\n")
        row1.append(f.box(x, 80, 180, 112, "", "", "green", sub_lines=lines + ["", s], sub_size=12.5))
    f.text(18, 280, "画面側", size=15, color="#1d4f86", bold=True)
    f.text(18, 302, "ログイン失敗\nの確かめ", size=12, color="#4b5563")
    r2 = [
        ("置き換え役の答えを\n決めて、画面を出す", "render(…)"),
        ("番号を入れて、\n「ログイン」を押す", "fireEvent.click(…)"),
        ("「従業員が見つかりません」\nが出ている", "expect(…)"),
    ]
    row2 = []
    for (t, s), (_, x) in zip(r2, heads):
        lines = t.split("\n")
        row2.append(f.box(x, 236, 180, 112, "", "", "blue", sub_lines=lines + ["", s], sub_size=12.5))
    for row in (row1, row2):
        for a, b in zip(row, row[1:]):
            f.arrow_lr(a, b)
    f.text(380, 384, "③ で、思ったとおりでなければ、その確かめは「落ちた」になる", size=12.5, color="#4b5563", anchor="middle")
    f.save(FIG / "12-2.svg")


# ---------------------------------------------------------------- 図 12-3 2 組の道具
def fig3():
    f = Fig(760, 470, "裏側と画面側の、自動の確かめの道具")
    # 裏側
    f.band(10, 10, 360, 450, "裏側（保管庫のいちばん上で打つ）", "green")
    a1 = f.box(30, 46, 320, 58, "manage.py test kosu", "--settings=hozen_another.test_settings", "green", title_size=14, sub_size=12)
    a2 = f.box(30, 132, 320, 58, "test_backend.py・test_security.py", "350 個の確かめ（Django の道具で書く）", "green", title_size=14, sub_size=12)
    a3 = f.box(30, 218, 320, 58, "疑似ブラウザ（APIClient・Client）", "本物の窓口に、本当に頼む", "green", title_size=14, sub_size=12)
    a4 = f.box(30, 304, 320, 58, "本物の窓口の処理（kosu/views/）", "置き換え役は、ほとんど使わない", "green", title_size=14, sub_size=12)
    a5 = f.box(30, 390, 320, 58, "メモリの上の仮の置き場（SQLite）", "毎回まっさら。本番の置き場には触らない", "amber", title_size=14, sub_size=12)
    for a, b in ((a1, a2), (a2, a3), (a3, a4), (a4, a5)):
        f.arrow_tb(a, b)
    # 画面側
    f.band(390, 10, 360, 450, "画面側（frontend フォルダで打つ）", "blue")
    b1 = f.box(410, 46, 320, 58, "npm run test:run", "Vitest（画面側の確かめの道具）が流す", "blue", title_size=14, sub_size=12)
    b2 = f.box(410, 132, 320, 58, "src/tests/ の 65 ファイル", "534 個の確かめ（画面 1 つに 1 ファイル）", "blue", title_size=14, sub_size=12)
    b3 = f.box(410, 218, 320, 58, "jsdom（ブラウザのふり）", "本物のブラウザを開かずに画面を作る", "blue", title_size=14, sub_size=12)
    b4 = f.box(410, 304, 320, 58, "画面の部品（Login.tsx など）", "Testing Library で探す・押す", "blue", title_size=14, sub_size=12)
    b5 = f.box(410, 390, 320, 58, "置き換え役（api の代わり）", "裏側には頼まず、決めた答えを返す", "gray", title_size=14, sub_size=12, dashed=True)
    for a, b in ((b1, b2), (b2, b3), (b3, b4), (b4, b5)):
        f.arrow_tb(a, b)
    f.save(FIG / "12-3.svg")


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3):
        fn()
    print("ok")
