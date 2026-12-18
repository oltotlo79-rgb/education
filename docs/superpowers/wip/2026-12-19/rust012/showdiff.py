import re,sys,difflib
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0,".")
import cap06
blocks=cap06.text_blocks()
for a in sys.argv[1:]:
    k=int(a); line,old=blocks[k-1]
    f=Path(f"out06c/{k}.txt")
    if not f.exists(): print(f"[{k}] なし"); continue
    new=f.read_text(encoding="utf-8")
    d=list(difflib.unified_diff(old.split("\n"),new.split("\n"),lineterm="",n=0))[2:]
    print(f"===== [{k}] L{line}")
    print("\n".join(x[:230] for x in d[:40]))
