# まとめ役の引き継ぎ（2026-12-08 中断時）

## 出した物（main と wip に push）
- 見た目: kosu/assets/kosu.css、図 kosu/assets/fig/（00a-*, 001-*）
- 道具: kosu/_tools/（svgkit・words・mdlib・toc・check・figs/）
- 新しい形の巻: 001（フォルダとファイルの役割、新規）・00a（はじめての方へ）
- README の巻の表に 001 を足し、00a の説明を新しくした（README 全体の書き直しはまだ）

## まだ（手元に残っている・出していない）
- 000 引き継ぎ書: 事実は確かめ済み（下）、図 fig_000.py → assets/fig/000-1〜3.svg は作った。本文はまだ古い版
- README 全体・10（言いかえ表 words.py から）・13（各巻の explain 表とコマンドから作り直す道具）・15（見た目＋文の言いかえ。コードの枠は一字一句そのまま。S-6 の行番号 175〜221 は今の写しでは Login 146〜191 行目なので確かめる）
- 書き手の巻（handoff/<巻>.md を見る）: 00・01・02・03・04・05・06・07（1〜2 節だけ書いた）・08・09・11・12・14
- 消す: kosu/_design_test.md と html/pdf、assets/fig/_sample.svg（figs/fig_sample.py）

## 000 用に確かめた事実（6338cfa）
- ログイン: 従業員番号だけ。無い番号→「入力された従業員番号は登録がありません。ERROR048」、定義が 1 つも無い→「利用可能な工数区分がありません。ERROR052」。ログイン時の定義の版は id が一番大きい物
- ログインの覚え書き 315360000 秒（約 10 年）、SAMESITE Lax、SECURE True（settings 162・167・169 行目）
- お知らせ: 担当者向けは管理者設定の pop_up1〜5（担当者 1〜3 で共有）、本人向けは人員の pop_up1〜5。空き枠が無いと足されない。問い合わせの中身を開くとその問い合わせの物が消えて前に詰まる
- 回答: 画面の回答欄は管理者にだけ出る／裏側は問い合わせ担当者だけ受け付ける → 回答するには両方要る。編集・削除は本人か担当者
- ロード: 工数・定義=上書き、人員・班員=スキップ、作業詳細・設定=全部入れ替え、問い合わせ=足すだけ。消すのは工数・タスク履歴・操作履歴（期間）
- 記録の上限: AsyncTask 1,000 件、History 50 万件（models.py MAX_RECORDS）
- web_console.log は 1MB で 1 世代（.1）残す
- ヘルプ: 1 時間 5 回まで（同じ所から）。人員=12345/admin（管理者・権限 ON）、定義=default（A/B/C）、設定=一覧表示項目数 20
- 本番出し: push master → test（Python 3.12・Node 22、裏側 349・画面 534、組み立て）→ PR でなければ deploy（collectstatic・zip・webapps-deploy）。migrate はしない。GitHub の Secrets は発行プロファイル 1 つだけを使う（ほかの名前は使っていない）。本番のアプリの秘密の設定は App Service の環境変数（SECRET_KEY・DEBUG・DB_NAME・DB_USER・DB_PASSWORD・DB_HOST・HELP_PATH）
- 定義の Ver 名の重複は、登録・編集で防いでいる。Ver 名を変えると工数の def_ver2 もそろえる
- 班員の選べる人: 同じショップ、ただし「組長以上(P,R,T,その他)」「組長以上(W,A)」は全員（異動・退社は後ろ）
- 書かない: 本番のホスト名・発行プロファイルの名前の後ろ・保管庫の持ち主の名前（GitHub の組織名）

## 書き手からの発見（15 巻に足すか決める）
- w01: 手元で http://localhost:5173（Vite）で開くと、ログイン後の書き込みが全部 403「CSRF Failed: Origin checking failed - http://localhost:5173 does not match any trusted origins.」。settings.py の CSRF_TRUSTED_ORIGINS に 5173 が無く、Vite の中継が Host を 8000 にするため。回り道: npm run build → http://localhost:8000 で開く。D-5 とつながる
- w07: 15 巻 S-6 の Login の行番号（175〜221）は今の写しで 146〜191。admin.py の説明書きの Operation_history は今の models.py に無い。settings.py 318 行目の print の説明が古い
- w00: 工数入力のボタンは「更新」、メインメニューのボタンは「工数定義区分MENU」
