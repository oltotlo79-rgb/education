"""09 巻「毎日の運用・本番に出す・困った時」の図。  python kosu/_tools/figs/fig_09.py"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
FIG = TOOLS.parent / "assets" / "fig"
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

RED = "#9b2424"

# ---- 図 9-1 本番の全体
f = Fig(760, 490, "本番の全体")
br = f.box(410, 14, 320, 60, "現場の人のブラウザ", "本番の住所を開いて使う", "gray")
f.band(390, 92, 360, 388, "Azure（本番）", "navy")
app = f.box(410, 130, 320, 100, "App Service（裏側のコンピューター）",
            "裏側（Django）と、組み立てた画面を\nいっしょに配る", "green", badge="3")
env = f.box(410, 256, 210, 64, "「環境変数」", "秘密の設定 7 つ", "green", dashed=True)
db = f.box(410, 362, 320, 100, "データの置き場（PostgreSQL）",
           "9 つの表。Azure が自動で取る\nバックアップもある（日数は前任者に）", "amber", badge="4")
f.band(10, 92, 360, 236, "GitHub", "purple")
rp = f.box(30, 130, 140, 100, "保管庫", "hozen-kosu-React\nmaster＝\n本番の流れ", "purple", badge="1")
ac = f.box(210, 130, 145, 100, "GitHub Actions", "確かめが全部\n通ったら\n本番に出す", "purple", badge="2")
sec = f.box(210, 256, 145, 60, "秘密の控え", "本番に出す鍵 1 つ", "purple", dashed=True)
f.band(10, 346, 360, 134, "あなたの手元のパソコン", "teal")
lo = f.box(30, 384, 320, 78, "保管庫の写し", "VS Code で直し、手元で確かめてから送る", "teal", badge="5")
f.line(570, 78, 570, 124, "使う")
f.arrow_lr(rp, ac, "動く")
f.arrow_lr(ac, app, "出す")
f.line(282, sec.y - 4, 282, ac.bottom + 6, "鍵を使う", dashed=True)
f.line(515, env.y - 4, 515, app.bottom + 6, "読む", dashed=True)
f.line(690, app.bottom + 4, 690, db.y - 6, "読み書き")
f.line(100, lo.y - 4, 100, rp.bottom + 6, "送る")
f.save(FIG / "09-1.svg")

# ---- 図 9-2 本番に出す流れ（GitHub Actions）
f = Fig(760, 430, "本番に出す流れ")
t1 = f.box(20, 40, 200, 74, "master に送る", "合流させた時も同じ", "purple")
t2 = f.box(20, 134, 200, 74, "取り込みのお願い", "確かめだけ流す", "purple")
t3 = f.box(20, 228, 200, 74, "手で動かす", "Actions の画面の\n「Run workflow」", "purple")
test = f.box(262, 30, 200, 282, "1. test（確かめ）", "", "teal",
             sub_lines=["写しを取ってくる", "Python 3.12 と", "Node.js 22 を用意", "裏側の確かめ 349 個",
                        "画面側の確かめ 534 個", "画面の組み立て"])
dep = f.box(530, 30, 210, 282, "2. build-and-deploy", "", "green",
            sub_lines=["写しを取ってくる", "画面の組み立て", "裏側の部品を入れる", "collectstatic",
                       "zip にまとめる", "Azure に送る"])
for t in (t1, t2, t3):
    f.line(t.right + 4, t.cy, test.x - 6, t.cy)
f.arrow_lr(test, dep, "全部 OK")
f.text(test.cx, test.bottom + 24, "1 つでも落ちたら、ここで止まる", size=12.5, color=RED, anchor="middle", bold=True)
f.text(dep.cx, dep.bottom + 24, "お願いの時は動かない", size=12.5, color=RED, anchor="middle", bold=True)
f.box(20, 352, 720, 62, "しないこと", "migrate（表の形を変える手順書を本番に当てる）・Azure の設定を変える",
      "gray", dashed=True)
f.save(FIG / "09-2.svg")

# ---- 図 9-3 データ管理のバックアップの流れ
f = Fig(760, 410, "データ管理のバックアップの流れ")
f.band(10, 10, 740, 150, "画面側（データ管理の画面）", "blue")
f.band(10, 178, 740, 170, "裏側（App Service）", "green")
a1 = f.box(30, 52, 210, 88, "① ボタンを押す", "「バックアップ開始」\nなど", "blue")
a2 = f.box(275, 52, 210, 88, "④ 1 秒ごとに聞く", "「終わった？」と\n受付番号で聞く", "blue")
a3 = f.box(520, 52, 210, 88, "⑤ ダウンロード", "パソコンに\nExcel が入る", "blue")
b1 = f.box(30, 222, 210, 104, "② 受付番号を返す", "裏で動いた仕事の表に\n「処理中」と書き\nすぐに返す", "green")
b2 = f.box(275, 222, 210, 104, "③ 裏で動く仕事", "Excel を作って\nmedia に置き\n「成功」と書く", "green")
b3 = f.box(520, 222, 210, 104, "⑥ ファイルを消す", "送り終わったら\n裏側の Excel を消す", "green")
f.arrow_tb(a1, b1, "頼む")
f.arrow_lr(b1, b2)
f.line(a2.cx - 30, a2.bottom + 4, a2.cx - 30, b2.y - 6, "聞く", label_anchor="end", label_dx=-8)
f.line(a2.cx + 30, b2.y - 4, a2.cx + 30, a2.bottom + 6, "答える")
f.arrow_lr(a2, a3, "成功")
f.arrow_tb(a3, b3)
f.text(380, 376, "30 分たっても「処理中」のままなら、止まったとみなして「エラー」にする",
       size=12.5, color=RED, anchor="middle", bold=True)
f.save(FIG / "09-3.svg")

# ---- 図 9-4 困った時の流れ
f = Fig(760, 330, "困った時の流れ")
s1 = f.box(20, 20, 220, 120, "1. 何が起きたか聞く", "だれが・いつ・どの画面で\n何を押して・何が出たか", "amber", badge="1")
s2 = f.box(270, 20, 220, 120, "2. 本番を開いてみる", "自分でも同じことが\n起きるか確かめる", "amber", badge="2")
s3 = f.box(520, 20, 220, 120, "3. 見当を付ける", "出た文と返事の番号\n（400・401・403・500 など）", "amber", badge="3")
s4 = f.box(20, 190, 220, 120, "4. 記録を見る", "動いた記録・操作履歴\n裏で動いた仕事・Actions", "teal", badge="4")
s5 = f.box(270, 190, 220, 120, "5. 直すか戻すか", "データを直す・ロードで戻す\n前の版に戻す・直して出す", "red", badge="5")
s6 = f.box(520, 190, 220, 120, "6. 連絡する", "使う人と関係者に\n起きたこと・したこと", "green", badge="6")
f.arrow_lr(s1, s2)
f.arrow_lr(s2, s3)
f.path(f"M {s3.cx} {s3.bottom + 4} L {s3.cx} 165 L {s4.cx} 165 L {s4.cx} {s4.y - 6}")
f.arrow_lr(s4, s5)
f.arrow_lr(s5, s6)
f.save(FIG / "09-4.svg")
print("ok")
