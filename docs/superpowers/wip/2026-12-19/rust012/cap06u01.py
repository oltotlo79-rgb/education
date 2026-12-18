"""第6巻 UNIT 01（標準ライブラリだけのサーバー）の枠 [1]〜[9] を取り直す。"""
import re, subprocess, sys, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
import cap06 as c
c.LAB = c.RS / "http_lab"


class QuietServer(c.Server):
    """ポートにつないで確かめず、起動を待つだけ（つなぐと、サーバーがそれも要求として表示するため）。"""
    def __init__(self, bin, env=None, port=3000, args=None, bundle=True):
        import os
        self.bin, self.port = bin, 3000
        self.log = OUT_ / f"_server_{bin}.log"
        self.fh = open(self.log, "wb")
        self.p = subprocess.Popen([str(c.BIN / f"{bin}.exe")], cwd=c.LAB, env=c.ENV, stdout=self.fh, stderr=subprocess.STDOUT)
        time.sleep(2)


OUT_ = c.OUT
c.Server = QuietServer
blocks = c.text_blocks()
OUT = c.OUT
def save(k, s):
    (OUT / f"{k}.txt").write_text(s.rstrip("\n"), encoding="utf-8")
    old = blocks[k - 1][1]
    print(("==" if re.sub(r"\s+", " ", old).strip() == re.sub(r"\s+", " ", s).strip() else "!=") + f" [{k}]")

def logclean(s):
    return "\n".join(l for l in s.split("\n") if l.strip())

# [1] [2] [3] [8] u01_raw
srv = c.Server("u01_raw")
try:
    a, _ = c.curl('curl.exe -i "http://127.0.0.1:3000/hello?name=ada"')
    b, _ = c.curl('curl.exe -i -d "title=shopping&body=milk" http://127.0.0.1:3000/notes')
    p = subprocess.run([c.CURL, "-s", "-v", "http://127.0.0.1:3000/hello?name=ada", "-o", "NUL"], capture_output=True)
    v = p.stderr.decode("utf-8", "replace").replace("\r", "")
    time.sleep(0.3)
finally:
    log = srv.stop()
save(1, a); save(2, b); save(3, logclean(log)); save(8, v)
# [4] [5] u01_status
body, log = c.curl_block(blocks[3][1], "u01_status")
save(4, body); save(5, log)
# [6] len bug
srv = c.Server("u01_len_bug")
try:
    a, _ = c.curl("curl.exe -i http://127.0.0.1:3000/")
finally:
    srv.stop()
save(6, a)
# [7] 誰も待っていない
a, code = c.curl("curl.exe -i http://127.0.0.1:3000/")
save(7, a)
# [9] u01_q1
body, _ = c.curl_block(blocks[8][1], "u01_q1")
save(9, body)
