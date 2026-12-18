"""第6巻の curl の出力を、Topcoat 0.12 に直した web_lab で取り直して、前の出力と比べる。

使い方: python rerun06.py [出力の名前 ...]
- 前の出力: docs/superpowers/wip/2026-10-15/rust06v2/out/*.txt（### 命令 の見出し付き）
- どの例（bin）の出力かは、資料の本文で、その出力の前にある `--bin 名前` から探す
- 新しい出力: scratchpad/rs/out06/*.txt、違いの一覧: scratchpad/rs/out06/_diff.txt
"""
import os
import re
import shlex
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DEF = Path(r"C:/Users/oltot/Documents/git-projects/def")
OLD = DEF / "docs/superpowers/wip/2026-10-15/rust06v2/out"
MD = DEF / "Rust/06_Web基礎_HTTPとTopcoat_0_11完全ガイド.md"
RS = Path(r"C:/Users/oltot/AppData/Local/Temp/claude/s/006613645567/scratchpad/rs")
LAB = RS / "web_lab"
BIN = RS / "target/debug"
NEW = RS / "out06"
NEW.mkdir(exist_ok=True)
CURL = "C:/Windows/System32/curl.exe"

md = MD.read_text(encoding="utf-8")


def sections(text: str):
    parts = re.split(r"(?m)^### (.*)\n", text)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def find_bin(name: str, text: str):
    """資料の中で、この出力（の最初の数行）が出てくる所の前にある --bin を探す。"""
    secs = sections(text)
    probe = secs[0][1].strip().splitlines()[:2] if secs else text.strip().splitlines()[:2]
    probe = "\n".join(probe)
    pos = md.find(probe)
    if pos < 0 and secs:
        pos = md.find(secs[0][0].split("（")[0].strip())
    if pos < 0:
        return None
    before = md[:pos]
    m = list(re.finditer(r"--bin (\w+)", before))
    m2 = list(re.finditer(r"(?m)^cargo run\s*$", before))
    last_bin = m[-1] if m else None
    last_plain = m2[-1] if m2 else None
    if last_plain and (not last_bin or last_plain.start() > last_bin.start()):
        return "web_lab"
    return last_bin.group(1) if last_bin else None


def run_cmd(cmd: str) -> str:
    # 資料は PowerShell の書き方。curl.exe と引数に分ける
    args = shlex.split(cmd.replace("curl.exe", CURL, 1), posix=True)
    p = subprocess.run(args, cwd=LAB, capture_output=True)
    out = p.stdout.decode("utf-8", "replace") + p.stderr.decode("utf-8", "replace")
    return out.replace("\r\n", "\n")


def wait_up(port=3000, tries=40):
    for _ in range(tries):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=1)
            return True
        except urllib.error.HTTPError:
            return True
        except Exception:
            time.sleep(0.25)
    return False


def mask(s: str) -> str:
    s = re.sub(r"(?i)^date: .*$", "date: (略)", s, flags=re.M)
    s = re.sub(r"__Host-session=[A-Za-z0-9_\-]+", "__Host-session=（略）", s)
    s = re.sub(r"\d+(\.\d+)?(µs|ms|s)\b", "（時間）", s)
    return s


def main(names):
    files = sorted(OLD.glob("*.txt"))
    if names:
        files = [f for f in files if f.stem in names]
    report = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        secs = sections(text)
        if not secs or not all(c.startswith("curl.exe") for c, _ in secs):
            continue
        b = find_bin(f.stem, text)
        if not b or not (BIN / f"{b}.exe").exists():
            report.append(f"?? {f.stem}: bin が分からない（{b}）")
            continue
        proc = subprocess.Popen([str(BIN / f"{b}.exe")], cwd=LAB, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        try:
            if not wait_up():
                report.append(f"?? {f.stem}: {b} が立ち上がらない")
                continue
            out = []
            for cmd, _ in secs:
                out.append(f"### {cmd}\n{run_cmd(cmd)}\n")
            new = "\n".join(out)
            (NEW / f.name).write_text(new, encoding="utf-8")
            same = mask(new).split() == mask(text).split()
            report.append(f"{'==' if same else '!='} {f.stem} ({b})")
        finally:
            proc.kill()
            proc.wait()
            time.sleep(0.3)
    (NEW / "_diff.txt").write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))


if __name__ == "__main__":
    main(sys.argv[1:])
