"""各巻の目次（<div class="toc" markdown="1"> の中）を、見出しから作り直す。

使い方:
    python kosu/_tools/toc.py kosu/07_Django_バックエンド.md      # 1 冊
    python kosu/_tools/toc.py                                    # 全巻
    python kosu/_tools/toc.py --depth 2 kosu/10_用語集.md         # ## だけ（### を入れない）

目次の箱は、次の形で書いておく（中身はこの道具が書き換える）:
    <div class="toc" markdown="1">

    目次

    </div>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
from mdlib import headings, volumes  # noqa: E402

# 目次の箱の中身（「目次」の行から、箱の </div> まで）。中身は箇条書きと空の行だけ。
# （前の版は「目次」の後の空の行を食べてしまい、空の箱の時に、後ろの別の箱の </div> まで消していた）
TOC_RE = re.compile(
    r'(<div class="toc" markdown="1">[ \t]*\n[ \t]*\n目次[ \t]*\n)'
    r'((?:[ \t]*\n|[ \t]*- \[[^\n]*\n)*?)'
    r'(</div>)'
)


def build_toc(text: str, depth: int) -> str:
    m = TOC_RE.search(text)
    if not m:
        return text
    after = text[m.end():]
    start_line = text[:m.end()].count("\n") + 1
    items = []
    for line_no, level, title, sid in headings(text):
        if line_no <= start_line or level < 2 or level > depth:
            continue
        indent = "    " * (level - 2)
        items.append(f"{indent}- [{title}](#{sid})")
    body = "\n" + "\n".join(items) + "\n\n"
    return text[:m.start()] + m.group(1) + body + m.group(3) + after


def main(argv):
    depth = 3
    files = []
    it = iter(argv)
    for a in it:
        if a == "--depth":
            depth = int(next(it))
        else:
            files.append(Path(a))
    if not files:
        files = volumes()
    for p in files:
        text = p.read_text(encoding="utf-8")
        new = build_toc(text, depth)
        if new != text:
            p.write_text(new, encoding="utf-8", newline="\n")
            print("目次を作り直した:", p.name)


if __name__ == "__main__":
    main(sys.argv[1:])
