"""02 巻「変更の記録と共有（Git と GitHub）」の図。

    python kosu/_tools/figs/fig_02.py

で kosu/assets/fig/02-1.svg 〜 02-4.svg ができる。
"""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent          # kosu/_tools
FIG = TOOLS.parent / "assets" / "fig"                   # kosu/assets/fig
sys.path.insert(0, str(TOOLS))
from svgkit import Fig  # noqa: E402

RED = "#9b2424"
SOFT = "#4b5563"


# ---------------------------------------------------------------- 図 2-1 手元の保管庫と GitHub
def fig1():
    f = Fig(760, 440, "手元の保管庫と GitHub の関係")
    f.band(10, 10, 470, 420, "あなたのパソコン（手元の保管庫）", "teal")
    f.band(520, 10, 230, 420, "GitHub（インターネットの上）", "purple")
    w = f.box(40, 56, 250, 90, "作業中のファイル", "VS Code で開いて直す所\n（保管庫のフォルダの中）", "teal", badge="1")
    s = f.box(40, 192, 250, 90, "記録に入れる物の置き場", "git add で選んだ変更が\nここに並ぶ", "teal", badge="2")
    c = f.box(40, 328, 250, 90, "手元の記録", "git commit で残した記録\n（.git フォルダの中）", "teal", badge="3")
    f.arrow_tb(w, s, "git add（選ぶ）")
    f.arrow_tb(s, c, "git commit（記録する）")
    f.text(310, 226, "様子は git status、", size=12.5, color=SOFT)
    f.text(310, 246, "変えた所は git diff、", size=12.5, color=SOFT)
    f.text(310, 266, "記録は git log で見る", size=12.5, color=SOFT)
    g = f.box(545, 290, 185, 130, "GitHub の保管庫", "みんなで使う元の記録\nmaster ＝ 本番の流れ\n作業用の枝もここへ", "purple")
    f.line(c.right + 4, 352, g.x - 6, 352, "git push（送る）", label_anchor="middle", label_dx=0, label_dy=-10)
    f.line(g.x - 4, 396, c.right + 6, 396, "git pull（取ってくる）", label_anchor="middle", label_dx=0, label_dy=22)
    f.path(f"M{g.cx},{g.y - 4} L{g.cx},{w.cy} L{w.right + 6},{w.cy}", dashed=True)
    f.text(385, w.cy - 10, "git clone（写しを作る）", size=12, color=SOFT, anchor="middle")
    f.text(385, w.cy + 22, "最初の 1 回だけ", size=12, color=SOFT, anchor="middle")
    f.save(FIG / "02-1.svg")


# ---------------------------------------------------------------- 図 2-2 master に入ると本番に出る
def fig2():
    f = Fig(780, 490, "master に入ると本番に出る流れ")
    f.band(10, 10, 760, 206, "作業用の枝（例: fix/b16）", "teal")
    f.band(10, 234, 760, 246, "master（本番の流れ）", "purple")
    b1 = f.box(30, 52, 170, 76, "手元で直して記録", "git commit", "teal", badge="1")
    b2 = f.box(240, 52, 170, 76, "GitHub に送る", "git push", "teal", badge="2")
    b3 = f.box(450, 52, 140, 76, "取り込みのお願い", "", "purple", badge="3", title_size=14)
    t1 = f.box(620, 40, 135, 100, "自動の確かめ", "裏側・画面側\n画面の組み立て", "gray")
    f.arrow_lr(b1, b2)
    f.arrow_lr(b2, b3)
    f.arrow_lr(b3, t1)
    f.text(540, 158, "ここでは、まだ本番に出ない。", size=12.5, color=SOFT)
    f.text(540, 178, "確かめの結果と変更の中身を、", size=12.5, color=SOFT)
    f.text(540, 198, "ほかの人と見る。", size=12.5, color=SOFT)
    f.text(30, 166, "緑のチェックになって、見てもらえたら、", size=12.5, color=SOFT)
    f.text(30, 186, "合流させてよい（下へ）", size=12.5, color=SOFT)
    m = f.box(450, 276, 140, 80, "合流", "取り込みの\nお願いを閉じる", "purple", badge="4")
    f.line(520, b3.bottom + 4, 520, 270, "", color="#6b46c1")
    t2 = f.box(620, 276, 135, 80, "自動の確かめ", "もう一度、全部", "gray")
    f.arrow_lr(m, t2)
    d = f.box(620, 390, 135, 76, "本番に出す", "Azure の\nApp Service", "green", badge="5")
    f.arrow_tb(t2, d, "全部通ったら")
    f.text(30, 292, "master に入った物は、だれも", size=13, color=RED, bold=True)
    f.text(30, 312, "ボタンを押さなくても本番に出る。", size=13, color=RED, bold=True)
    f.text(30, 340, "・確かめが 1 つでも落ちたら、本番に出ない", size=12.5, color=SOFT)
    f.text(30, 362, "・手で動かすこともできる（09 巻）", size=12.5, color=SOFT)
    f.text(30, 384, "・表の形を変える手順書（migrate）は", size=12.5, color=SOFT)
    f.text(30, 404, "　自動では当てない（09 巻）", size=12.5, color=SOFT)
    x = f.box(30, 422, 380, 44, "master に直接送る（しない）", "", "red", dashed=True, title_size=13.5)
    f.path(f"M{x.right + 4},{x.cy} L{m.cx},{x.cy} L{m.cx},{m.bottom + 6}", color="#c53030", dashed=True)
    f.save(FIG / "02-2.svg")


# ---------------------------------------------------------------- 図 2-3 作業用の枝と合流
def fig3():
    f = Fig(760, 300, "作業用の枝と合流")
    y_m, y_b = 100, 200
    f.text(20, y_m + 5, "master", size=15, color="#51339a", bold=True)
    f.line(90, y_m, 730, y_m, "", color="#6b46c1", arrow=False)
    f.badge(150 - 7, y_m - 7, "1", "purple", r=14)
    f.text(150, y_m - 50, "メインメニューの\n一覧を作る", size=12, color=SOFT, anchor="middle")
    f.badge(290 - 7, y_m - 7, "2", "purple", r=14)
    f.text(290, y_m - 50, "班員MENU を\n足す", size=12, color=SOFT, anchor="middle")
    # 枝
    f.text(20, y_b + 5, "toiawase", size=15, color="#0b6c61", bold=True)
    f.text(20, y_b + 27, "（作業用の枝）", size=12.5, color="#0b6c61")
    f.path(f"M300,{y_m + 10} L370,{y_b} L560,{y_b}", color="#0f8b7d", arrow=False)
    f.badge(465 - 7, y_b - 7, "3", "teal", r=14)
    f.text(465, y_b + 38, "問い合わせMENU を足す", size=12, color=SOFT, anchor="middle")
    f.text(465, y_b + 72, "枝で記録している間、master は変わらない", size=12.5, color=SOFT, anchor="middle")
    f.path(f"M560,{y_b} L628,{y_m + 16}", color="#0f8b7d")
    f.badge(640 - 7, y_m - 7, "★", "purple", r=14)
    f.text(640, y_m - 36, "master にも 3 が入る", size=12, color=SOFT, anchor="middle")
    f.text(350, 150, "git switch -c", size=12.5, color=SOFT)
    f.text(350, 168, "（枝を作る）", size=12.5, color=SOFT)
    f.text(612, 156, "git merge", size=12.5, color=SOFT)
    f.text(612, 174, "（合流）", size=12.5, color=SOFT)
    f.save(FIG / "02-3.svg")


# ---------------------------------------------------------------- 図 2-4 毎日の流れ
def fig4():
    f = Fig(780, 380, "毎日の流れ")
    f.band(10, 10, 760, 170, "手元", "teal")
    f.band(10, 196, 760, 174, "GitHub", "purple")
    a1 = f.box(30, 50, 165, 112, "取ってくる", "git switch master\ngit pull", "teal", badge="1", sub_size=12)
    a2 = f.box(215, 50, 165, 112, "作業用の枝を作る", "git switch -c\n枝の名前", "teal", badge="2", title_size=14, sub_size=12)
    a3 = f.box(400, 50, 165, 112, "直して確かめる", "VS Code で直す\n手元で動かす\n自動の確かめ", "teal", badge="3", sub_size=12)
    a4 = f.box(585, 50, 165, 112, "記録する", "git status\ngit add\ngit commit", "teal", badge="4", sub_size=12)
    b5 = f.box(585, 236, 165, 112, "送る", "git push -u\norigin 枝の名前", "purple", badge="5", sub_size=12)
    b6 = f.box(400, 236, 165, 112, "取り込みのお願い", "確かめが緑か\n中身を見てもらう", "purple", badge="6", title_size=14, sub_size=12)
    b7 = f.box(215, 236, 165, 112, "合流", "ここで本番に出る\n（図 2-2）", "red", badge="7", sub_size=12)
    f.arrow_lr(a1, a2)
    f.arrow_lr(a2, a3)
    f.arrow_lr(a3, a4)
    f.arrow_tb(a4, b5)
    f.arrow_rl(b5, b6)
    f.arrow_rl(b6, b7)
    f.path(f"M{b7.x - 4},{b7.cy} L112,{b7.cy} L112,{a1.bottom + 6}", label="次の作業は 1 から", lx=34, ly=b7.cy + 22)
    f.save(FIG / "02-4.svg")


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
    print("ok")
