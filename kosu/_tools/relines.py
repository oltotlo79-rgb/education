"""アプリが新しくなって行がずれた引用の、行番号を付け直す。

    python kosu/_tools/relines.py --app <アプリの写し> kosu/<巻>.md [...]   # 直さずに知らせるだけ
    python kosu/_tools/relines.py --app <アプリの写し> --write kosu/<巻>.md

<div class="code-title">ファイル（N〜M 行目）</div> の直後のコードの枠を、アプリのファイルの中で探す。
- 書いてある行と同じなら、何もしない
- ほかの場所に 1 か所だけ同じ並びがあれば、行番号をそこに付け直す（--write の時）
- 見つからない・2 か所以上ある時は、知らせるだけ（中身が変わったので、手で直す）
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CODE_TITLE_RE = re.compile(r'(<div class="code-title">)(.+?)（(\d+)(?:〜(\d+))? 行目）(</div>)')


def find_all(src: list[str], body: list[str]) -> list[int]:
    n = len(body)
    want = [x.rstrip() for x in body]
    return [i for i in range(len(src) - n + 1) if [x.rstrip() for x in src[i:i + n]] == want]


def main(argv):
    write = "--write" in argv
    argv = [a for a in argv if a != "--write"]
    if "--app" not in argv:
        print(__doc__)
        return 2
    i = argv.index("--app")
    app = Path(argv[i + 1])
    files = [Path(a) for a in argv[:i] + argv[i + 2:]]
    left = 0
    for p in files:
        lines = p.read_text(encoding="utf-8").split("\n")
        changed = 0
        for idx, line in enumerate(lines):
            m = CODE_TITLE_RE.search(line)
            if not m:
                continue
            file, a = m.group(2).strip(), int(m.group(3))
            b = int(m.group(4) or m.group(3))
            j = idx + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            fm = re.match(r"^(```+|~~~+)", lines[j]) if j < len(lines) else None
            if not fm:
                continue
            k, body = j + 1, []
            while k < len(lines) and not lines[k].startswith(fm.group(1)):
                body.append(lines[k])
                k += 1
            src_p = app / file
            if not src_p.exists():
                print(f"{p.name}:{idx + 1}: アプリにファイルが無い: {file}")
                left += 1
                continue
            src = [r.rstrip("\r") for r in src_p.read_text(encoding="utf-8").split("\n")]
            if [x.rstrip() for x in src[a - 1:b]] == [x.rstrip() for x in body]:
                continue
            hits = find_all(src, body)
            if len(hits) == 1:
                na = hits[0] + 1
                nb = na + len(body) - 1
                rng = f"{na}〜{nb}" if nb != na else f"{na}"
                print(f"{p.name}:{idx + 1}: {file} {a}〜{b} → {rng} 行目")
                lines[idx] = line[:m.start()] + f"{m.group(1)}{m.group(2)}（{rng} 行目）{m.group(5)}" + line[m.end():]
                changed += 1
            else:
                print(f"{p.name}:{idx + 1}: {file} {a}〜{b} 行目: 同じ並びが {len(hits)} か所（手で直す）")
                left += 1
        if write and changed:
            p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"手で直す所: {left}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
