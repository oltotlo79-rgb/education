# Rust 資料の Topcoat 0.12.1 への更新（作業用。main には無い）

- `port12.py`: 0.11 のコードを 0.12 の書き方に直す道具（`python port12.py <ファイル>...`）
- `cap06.py`・`cap06u01.py`: 第6巻の表示（text の枠）を、実際に動かして取り直す道具。出力は `out06c/`
- `apply06.py`: `out06c/` の表示を第6巻の写し（md06.before_prose.md）に書き込む
- `prose06.py`: 第6巻の本文の言い回しを直す（元: md06.before_prose.md → md06.md）
- `web_lab`・`errs12`・`http_lab`・`two_bins`: 第6巻の例のコード（0.12.1 で動かした物）。`web_lab/big.json` は大きいので入れていない（UNIT 06 の例で作る）
- `rn12`: RustNote を 0.12.1 に直した物（README・Dockerfile・ci.yml は、まだ 0.11 のまま）
- 2026-12-19 時点。作業場所は scratchpad の `rs/`（CARGO_TARGET_DIR=rs/target、CARGO_PROFILE_DEV_DEBUG=line-tables-only、CARGO_INCREMENTAL=0）
