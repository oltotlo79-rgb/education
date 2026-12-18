"""out06c/<番号>.txt を md06.md の text の枠に入れる。"""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
MD = Path("md06.before_prose.md")
SKIP = {77, 78, 79, 90}          # topcoat dev は 0.12.1 で動かせなかった / 90 は表示部分が同じ
lines = MD.read_text(encoding="utf-8").split("\n")
out, i, k, applied = [], 0, 0, []
while i < len(lines):
    m = re.match(r"^```(\w*)", lines[i])
    if m:
        j = i + 1
        while not lines[j].startswith("```"):
            j += 1
        body = lines[i + 1:j]
        if m.group(1) in ("text", "console", ""):
            k += 1
            f = Path(f"out06c/{k}.txt")
            if f.exists() and k not in SKIP:
                new = f.read_text(encoding="utf-8").rstrip("\n")
                if k in (92, 99):
                    new = re.sub(r"(?m)^<head><script[^\n]*?(<p>メモは \d+ 件</p>)[^\n]*$", r"\1", new)
                if new.split("\n") != body:
                    applied.append(k)
                body = new.split("\n")
        out += [lines[i]] + body + [lines[j]]
        i = j + 1
    else:
        out.append(lines[i]); i += 1
MD.write_text("\n".join(out), encoding="utf-8", newline="\n")
print("blocks", k, "changed", len(applied), applied)
