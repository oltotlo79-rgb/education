# まとめ役の引き継ぎ（2026-12-08 から。12-19 に全巻を新しい形にして終わった。いちばん下が今の状態）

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

## 2026-12-17 の中断（ユーザー「続けて。プロジェクトを更新したので注意。15 分ほど進めて切りのいいとこでプッシュして中断」）

- **アプリは 0f85f3c（2026-12-15）**。3e05202 から 3 コミット（1529994・eab007e・0f85f3c）。手元の kosu_react も同じで、まだ記録していない変更は無し。
  - 直った: B-22（tasks.py の氏名の列 → `item.name.name if item.name else None`）・B-23（KosuTotal の `.date()`）・D-5（ALLOWED_HOSTS・CSRF_TRUSTED_ORIGINS を `env.list(…, default=[…])` に）・D-12（①メニュー → `LoginMemberMenu`、②バックアップの入口 → `PERIOD_TASKS`・`BACKUP_TASKS`・`LOAD_TASKS`、③月末 → `calendar.monthrange`。kosu_views の 3 か所だけ。team_views 510・512 行・team_utils 75 行は前の書き方のまま）。テスト `TestKosuTotalNoData` が test_security.py に足された（裏側のテストは 350 個のはず。数えて確かめる）。
  - **新しく見つけた事:** settings.py の CSRF_TRUSTED_ORIGINS の初めの値に、15 巻の伏せ字 `'https://<本番のホスト名>'` がそのまま入った（本物の名前に戻されていない）。同じ住所からの頼みは Django が通すので今すぐ壊れはしないが、意味の無い値。15 巻に新しい項目として足す。
  - 一番上に README.md（手元で動かす手順。PowerShell・`..\.venv-hozen-kosu`・`npm.cmd run dev`・5173 を開く）と `docs/工数データ保存方式と本番移行手順.pdf` が足された（.gitignore に docs があるのに記録されている）。まだ中を読んでいない。
  - 残っている 15 巻の項目: S-6・S-9・B-16・D-3・D-7・D-8・D-15（＋上の伏せ字）。D-15 は CSRF_TRUSTED_ORIGINS を .env で変えられるようになったので、直し方が「.env に足す」で済むかもしれない（確かめていない）。
- **一時フォルダ（scratchpad）は 12-09〜12-17 の間に丸ごと消えた。** 書き手の下書き（v05・w07・w34・w11 の記録など）も無い。残っているのは作業フォルダの kosu/ の中だけ（ユーザーが 12-09 22:55 に「修正中」2395eb9 として wip に記録。12-17 に私の送信で origin の wip にも出た）。写し `scratchpad/app` は 0f85f3c で作り直した（3e05202 の写しは無い）。main-wt も作り直した。publish.sh は kosu/_handoff/publish.sh から写す。
- **出した（main e38f5e5）:** 00・06・11 の引用を 0f85f3c に合わせた（_tools/relines.py）、00 の表と 000 の 8.6 から直った物を外した、06 の B-23・月末の説明を直った後の形に。表紙のメタはまだ「3e05202」のまま → 全巻をそろえる時に 0f85f3c にする。
- **再開の時にすること:** STYLE.md の対象を 0f85f3c に。書き手 8 人（a5ed…01/02・af57…04・a585…05・a1128…07・ac48…08・a6b2…09/12・a775…14・a52b…15）は 12-09 に週の上限で止まった。続けるなら SendMessage で「0f85f3c に変わった」ことと上の事実を伝えてから。書き手の下書きが消えたので、作業フォルダの巻を元に続けてもらう。15 巻は上の変化が大きいので、書き手への指示を直してから。

## 2026-12-18 の中断（ユーザー「続けて。30 分ほど進めて切りのいいとこでプッシュして中断」＋途中で「直すべきところと直し方も更新しておいてね」）

- **出した（main）:** 85156e1（05・08 を新しい形で。引用は 0f85f3c と一致、B-22・B-23 は「前は…12 月 15 日に直った」）・6abdae4（15 を 0f85f3c に。B-22・B-23・D-5・D-12 を外し、D-15〔.env の CSRF_TRUSTED_ORIGINS に 5173 を足す〕・D-16〔初めの値の伏せ字〕・D-8 の pytz を足した。「今」の 11 か所を照合〔scratchpad/check15.py〕。15 はまだ古い形のまま＝新しい形への書き直しは残り。見出しの番号が変わった: D-7 は 6.2、D-8 は 6.3、D-15 は 6.4、D-16 は 6.5）。
- **まだ出していない途中の巻で直すこと:** 07（0f85f3c と引用 9 か所が違う〔relines で 3 か所は付け直せる〕・B-23・D-5・D-12 の 15 巻へのリンク〔1689・2064・2401 行あたり〕）、09（引用 5 か所・言葉 13 か所・D-5〔403 行〕・B-22〔1242 行〕・B-23〔1500 行〕のリンク）。01・02・04・12・14 は古い形のまま。
- 表紙のメタ: 05・08 は「2026 年 12 月 15 日の版（0f85f3c）」。000・00a・00・001・03・06・10・11 はまだ「3e05202」。

## 2026-12-18 2 回目の中断（30 分）

- **出した（main）:** 1d697e6（07 新しい形・0f85f3c。バックアップの入口を PERIOD_TASKS などの表で書き直し、ファイルの行の数〔改行の数で数える＝wc -l〕も直した）・14d6829（09 新しい形・0f85f3c。古い版の本番の住所は消えた）。
- **残り:** 01・02・04・12・14（古い形のまま・一から）、15（中身は 0f85f3c、見た目が古い形）、13（make_code_index.py で作り直す）、README 全体、表紙のメタを 0f85f3c に（000・00a・00・001・03・06・10・11 がまだ 3e05202）、_design_test.* などの片付け。

## 2026-12-19（ユーザー「完了まで実装して」）

- 作業用の写し `scratchpad/run/hozen-kosu-React`（0f85f3c）と部品入りの Python `scratchpad/run/venv312` を作った。`scratchpad/run2/app` は自分用（裏側の確かめ 350 個 OK を確かめた）。
- **D-15 を確かめた:** `.env` に `CSRF_TRUSTED_ORIGINS=http://localhost:5173,http://localhost:8000,http://127.0.0.1:8000` が無いとログアウトが 403、あると 200（scratchpad/d15/try.py。確かめ用の設定で、Origin 5173・Host 8000 の頼みを本物の窓口に送った）。
- **決めた事:** Python の部品の箱は全巻 `..\venv`（.vscode/settings.json に合わせる。README の `..\.venv-hozen-kosu` は「名前が違うだけ」と添える）。`npm start` と `npm run dev` は同じ。
- **出した（main e607123）:** 出した 12 冊を 0f85f3c にそろえた（版の表示・350 個・本文の行番号〔scratchpad/prosefix.py で 3e05202 との対応を取った〕・403 は .env に 1 行・001 に README と docs の PDF・図 4 枚の数）。STYLE.md の 7. に 0f85f3c の事実。
- **書き手 6 人（12-19 に頼んだ）:** 01・02・04・12・14（一から）と 15（形と言葉だけ。コードの枠は scratchpad/codeblocks.py で 15_before.md と同じか確かめる）。共通の頼みは scratchpad/brief_common.md。
- **README は新しい形で書いた（まだ出していない）。** 図 readme-1（fig_readme.py）。01・02・04・12・15 の読む時間は、巻ができたら合わせる。
- **残り:** 書き手の巻を見て出す → 13 を make_code_index.py で作る（`toc.py --depth 2`）→ README を出す → _design_test.*・_sample.svg・fig_sample.py を消す（STYLE.md の見本の行も直す）→ 全部の確かめ。

## 2026-12-19 終わり（全巻を新しい形にした）

- **出した（main）:** a8f0662（02・14 を一から・09 の写しの置き場所）・6ba3432（01・12 を一から・000 の npm.cmd run dev・check.py がメールを英字の終わりだけで見る〔`frontend@0.1.0` を除く〕）・3412435（04 を一から・15 を新しい形に＋D-17〔manifest が読まれていない〕・D-18〔KosuEdit の「行削除」の確かめが時々落ちる。待つ 4 行を足すと 3 回とも 39 個 OK〕・03 に npm.cmd の一言・05 の api.get 48 か所）・16bedce（README を一から・13 を作り直し・12→D-18 と 14→D-17 のリンク・STYLE.md）。
- **全巻の確かめ（12-19）:** check.py は全 20 ファイルで問題 0 件。言葉の残り: 00a に 1 か所・15 に 3 か所（15 は、ほかの巻がリンクしている見出しの中の「リポジトリ」「コミット」。見出しを変えるとリンクが切れるので、そのまま）。秘密の文字は無い（000 の秘密の控えの名前は後ろを「…」で伏せた形だけ）。
- **wip だけ:** _design_test.*・_sample.svg・fig_sample.py を消した（main にはもともと無い）。_handoff/ のメモは wip だけにある。publish.sh は一覧の「rm <ファイル>」で消せるようにした。
- **確かめていない事（資料にもそう書いた）:** 0f85f3c が本番に出たか（Actions の画面を見ていない）・PostgreSQL につないでの migrate／runserver（01 は 12-08 の出力）・Node 22 そのものでの画面側の確かめ・スマートフォンでの manifest・D-16 の直した後のコード。
- **次にアプリが新しくなったら:** STYLE.md の 0.・7. と、各巻の表紙の版を直し、scratchpad の prosefix.py の考え方（前の版と今の版のファイルを比べて、本文の行番号を付け直す）で行番号を合わせる。13 は make_code_index.py、10 は make_glossary.py で作り直す。
