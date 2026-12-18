"""第6巻の本文の「### curl.exe ...」の出力の枠を、Topcoat 0.12 の web_lab で取り直して比べる。

使い方: python rerun06b.py            # 全部
        python rerun06b.py 4146 6045   # 本文の行番号（その行より後の最初の枠）だけ
結果: scratchpad/rs/out06b/blocks.json（行番号・例・前の出力・新しい出力）と _report.txt
"""
import json
import re
import shlex
import socket
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DEF = Path(r"C:/Users/oltot/Documents/git-projects/def")
MD = DEF / "Rust/06_Web基礎_HTTPとTopcoat_0_11完全ガイド.md"
RS = Path(r"C:/Users/oltot/AppData/Local/Temp/claude/s/006613645567/scratchpad/rs")
LAB = RS / "web_lab"
BIN = RS / "target/debug"
OUT = RS / "out06b"
OUT.mkdir(exist_ok=True)
CURL = "C:/Windows/System32/curl.exe"

FIXTURES = {
    "memo.json": '{"title":"milk"}',
    "empty.json": "{}",
    "broken.json": '{"title":',
    "big.json": '{"title":"' + "a" * 3145728 + '"}',
    "args21.json": '[{"t":"usize","bits":64,"v":"21"}]',
    "argsbig.json": '[{"t":"usize","bits":64,"v":"18446744073709551615"}]',
    "noargs.json": "[]",
}


def blocks(lines):
    """(開始行の番号, 種類, 中身の行) を返す。番号は 1 から。"""
    out, i = [], 0
    while i < len(lines):
        m = re.match(r"^```(\w*)\s*$", lines[i])
        if m:
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append((i + 1, m.group(1), lines[i + 1:j]))
            i = j + 1
        else:
            i += 1
    return out


def find_bin(blist, idx):
    for k in range(idx - 1, -1, -1):
        _, kind, body = blist[k]
        text = "\n".join(body)
        hits = re.findall(r"cargo run(?: --bin (\w+))?", text)
        if hits:
            return hits[-1] or "web_lab"
    return None


def port_open(port=3000):
    with socket.socket() as s:
        s.settimeout(0.3)
        return s.connect_ex(("127.0.0.1", port)) == 0


def run_curl(cmd):
    args = shlex.split(cmd.replace("curl.exe", CURL, 1), posix=True)
    p = subprocess.run(args, cwd=LAB, capture_output=True)
    out = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0:
        out += p.stderr.decode("utf-8", "replace")
    return out.replace("\r\n", "\n")


def main(only):
    for name, body in FIXTURES.items():
        (LAB / name).write_text(body, encoding="ascii")
    lines = MD.read_text(encoding="utf-8").split("\n")
    blist = blocks(lines)
    results, report = [], []
    for idx, (start, kind, body) in enumerate(blist):
        if kind != "text" or not any(l.startswith("### curl.exe") for l in body):
            continue
        if only and not any(start >= o and all(not (o <= s2 < start) for s2, k2, b2 in blist if k2 == "text" and any(x.startswith("### curl.exe") for x in b2) and s2 != start) for o in only):
            continue
        cmds = [l[4:] for l in body if l.startswith("### ")]
        b = find_bin(blist, idx)
        if any(not c.startswith("curl.exe") or "（" in c for c in cmds):
            report.append(f"-- {start}: 手で打つ物を含む（{b}）")
            continue
        exe = BIN / f"{b}.exe"
        if not exe.exists():
            report.append(f"?? {start}: 例が無い（{b}）")
            continue
        proc = subprocess.Popen([str(exe)], cwd=LAB, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        try:
            for _ in range(60):
                if port_open():
                    break
                time.sleep(0.25)
            else:
                report.append(f"?? {start}: {b} が立ち上がらない")
                continue
            new_lines = []
            for c in cmds:
                new_lines.append(f"### {c}")
                new_lines.extend(run_curl(c).rstrip("\n").split("\n"))
                new_lines.append("")
            old = "\n".join(body)
            new = "\n".join(new_lines).rstrip("\n")
            norm = lambda s: re.sub(r"(?m)^date: .*\n", "", s).split()
            same = norm(old) == norm(new)
            report.append(f"{'==' if same else '!='} {start}: {b}")
            results.append({"line": start, "bin": b, "old": old, "new": new, "same_but_date": same})
        finally:
            proc.kill()
            proc.wait()
            for _ in range(40):
                if not port_open():
                    break
                time.sleep(0.1)
    (OUT / "blocks.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "_report.txt").write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
