"""000 巻「引き継ぎ書」の図。  python kosu/_tools/figs/fig_000.py"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
FIG = TOOLS.parent / "assets" / "fig"
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

# ---- 図 000-1 全体を 1 枚で
f = Fig(760, 440, "全体を 1 枚で")
f.band(10, 10, 230, 190, "現場（毎日使う）", "amber")
f.band(265, 10, 485, 190, "本番（Azure）", "navy")
f.band(10, 240, 230, 190, "あなたの手元のパソコン", "teal")
f.band(265, 240, 485, 190, "GitHub", "purple")
br = f.box(25, 60, 200, 110, "現場の人のブラウザ", "工数を入れる・見る\n（従業員番号だけで\nログイン）", "gray", badge="1")
ap = f.box(285, 60, 215, 110, "裏側のコンピューター", "App Service\n裏側（Django）と\n組み立てた画面を配る", "green", badge="2")
db = f.box(565, 60, 170, 110, "データの置き場", "PostgreSQL\n9 つの表", "amber", badge="3")
lo = f.box(25, 290, 200, 110, "保管庫の写し", "VS Code で直す\n手元で動かして\n確かめる", "teal", badge="4")
rp = f.box(285, 290, 195, 110, "保管庫", "hozen-kosu-React\nmaster＝本番の流れ", "purple", badge="5")
ac = f.box(545, 290, 190, 110, "自動の確かめと本番出し", "GitHub Actions\n確かめが全部通ったら\n本番に出す", "purple", badge="6", title_size=14)
f.arrow_lr(br, ap, "使う")
f.arrow_lr(ap, db, "読み書き")
f.arrow_lr(lo, rp, "送る")
f.arrow_lr(rp, ac, "動き出す")
f.path(f"M {ac.cx} {ac.y - 4} L {ac.cx} 220 L {ap.cx} 220 L {ap.cx} {ap.bottom + 6}",
       label="通ったら本番に出す", lx=(ac.cx + ap.cx) / 2, ly=214, label_anchor="middle")
f.save(FIG / "000-1.svg")

# ---- 図 000-2 最初の 1 か月
f = Fig(760, 250, "最初の 1 か月の進め方")
s1 = f.box(20, 20, 220, 210, "1 日目: 見るだけ", "", "amber", badge="1",
           sub_lines=["受け取る物を確かめる", "000・00a・00 巻を読む", "本番に自分の番号で", "ログインして一回りする", "（消す・ロード・初期化は", "押さない）"])
s2 = f.box(270, 20, 220, 210, "1 週目: 手元で動かす", "", "teal", badge="2",
           sub_lines=["01・02 巻で、自分の", "パソコンに道具を入れる", "保管庫の写しを作り", "手元でアプリを動かす", "本番のバックアップを", "1 回ずつ取ってみる"])
s3 = f.box(520, 20, 220, 210, "1 か月目: 本番に出す練習", "", "green", badge="3",
           sub_lines=["03〜12 巻を読む", "文字を 1 か所直して", "前任者といっしょに", "本番に出してみる", "問い合わせに 1 件答える", "前任者に確かめる表を埋める"])
f.arrow_lr(s1, s2)
f.arrow_lr(s2, s3)
f.save(FIG / "000-2.svg")

# ---- 図 000-3 変更が本番に出るまで
f = Fig(760, 360, "変更が本番に出るまで")
f.band(10, 10, 740, 150, "練習・相談の流れ（本番は変わらない）", "teal")
f.band(10, 180, 740, 170, "本番の流れ（master に入ると、そのまま本番に出る）", "navy")
a1 = f.box(25, 55, 200, 85, "① 作業用の枝で直す", "手元で直して、確かめて\n記録して、GitHub に送る", "teal")
a2 = f.box(280, 55, 200, 85, "② 取り込みのお願い", "Pull Request を出し\n前任者に見てもらう", "teal")
a3 = f.box(535, 55, 200, 85, "③ 自動の確かめだけ", "GitHub Actions が\n確かめを流す（本番に出ない）", "teal")
b1 = f.box(25, 225, 200, 85, "④ master に合流", "お願いが OK になったら\n合流させる", "blue")
b2 = f.box(280, 225, 200, 85, "⑤ 自動の確かめ", "裏側 349 個・画面 534 個の\n確かめと、画面の組み立て", "blue")
b3 = f.box(535, 225, 200, 85, "⑥ 本番（Azure）に出す", "全部通った時だけ\n数分で本番が新しくなる", "green")
f.arrow_lr(a1, a2)
f.arrow_lr(a2, a3)
f.path(f"M {a3.cx} {a3.bottom + 4} L {a3.cx} 170 L {b1.cx} 170 L {b1.cx} {b1.y - 6}",
       label="OK なら", lx=(a3.cx + b1.cx) / 2, ly=166, label_anchor="middle")
f.arrow_lr(b1, b2)
f.arrow_lr(b2, b3, "OK")
f.text(b2.cx, b2.bottom + 26, "1 つでも NG なら、そこで止まる（本番は前の版のまま）", size=12.5, color="#9b2424", anchor="middle", bold=True)
f.save(FIG / "000-3.svg")
print("ok")
