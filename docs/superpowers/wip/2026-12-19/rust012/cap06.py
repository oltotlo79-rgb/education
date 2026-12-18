"""第6巻の「実行結果」の枠を、Topcoat 0.12.1 / Rust 1.100.1 で取り直す。

使い方: python cap06.py [枠の番号 ...]   （番号は 1 から。md の ``` text の枠の順）
- 元の文: scratchpad/rs/md06.md（コードだけ 0.12 に直した写し）
- 結果: scratchpad/rs/out06c/<番号>.txt と、_log.txt
- 番号ごとの取り方は SPEC に書く。SPEC に無い枠は取り直さない（そのまま）。
"""
import json
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RS = Path(r"C:/Users/oltot/AppData/Local/Temp/claude/s/006613645567/scratchpad/rs")
LAB = RS / "web_lab"
TGT = RS / "target"
BIN = TGT / "debug"
OUT = RS / "out06c"
OUT.mkdir(exist_ok=True)
MD = RS / "md06.before_prose.md"
CURL = "C:/Windows/System32/curl.exe"
ENV = dict(os.environ, CARGO_TARGET_DIR=str(TGT), CARGO_PROFILE_DEV_DEBUG="line-tables-only", CARGO_INCREMENTAL="0")
ENV.pop("PORT", None)

LAB_WIN = str(LAB).replace("/", "\\")
TGT_WIN = str(TGT).replace("/", "\\")


def mask(s: str) -> str:
    s = re.sub(r"\x1b\[[0-9;]*m", "", s)
    s = s.replace("\r\n", "\n")
    for p in (TGT_WIN, str(TGT)):
        s = s.replace(p, LAB_WIN + "\\target")
    s = s.replace("\\\\".join(TGT_WIN.split("\\")), "...\\\\web_lab\\\\target")
    s = s.replace("\\\\".join(LAB_WIN.split("\\")), "...\\\\web_lab")
    for p in (LAB_WIN, str(LAB), "\\\\?\\" + LAB_WIN):
        s = s.replace(p, "...\\web_lab")
    s = re.sub(r"C:\\Users\\oltot\\\.cargo\\registry\\src\\index\.crates\.io-[0-9a-f]+\\[^\s:]*\\(\w+\.rs)", r"...\\\1", s)
    return s


# ---------- md の枠 ----------
def text_blocks():
    lines = MD.read_text(encoding="utf-8").split("\n")
    out, i = [], 0
    while i < len(lines):
        m = re.match(r"^```(\w*)", lines[i])
        if m:
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            if m.group(1) in ("text", "console", ""):
                out.append((i + 1, "\n".join(lines[i + 1:j])))
            i = j + 1
        else:
            i += 1
    return out


def sections(text):
    """### 見出しで分ける。[(見出し, 中身)]"""
    parts = re.split(r"(?m)^### (.*)\n?", text)
    return [(parts[i], parts[i + 1]) for i in range(1, len(parts), 2)]


# ---------- 動かす ----------
def port_open(port=3000):
    with socket.socket() as s:
        s.settimeout(0.3)
        return s.connect_ex(("127.0.0.1", port)) == 0


def wait_closed(port=3000):
    for _ in range(50):
        if not port_open(port):
            return
        time.sleep(0.1)


ASSET_BINS = {"u08_assets", "u08_dev", "u09_guard", "u09_q1", "u09_runtime", "e09_nodiscover"}


def topcoat(args, cwd=LAB):
    p = subprocess.run(["topcoat"] + args, cwd=cwd, env=ENV, capture_output=True)
    return mask((p.stdout + p.stderr).decode("utf-8", "replace")).rstrip("\n"), p.returncode


class Server:
    def __init__(self, bin, env=None, port=3000, args=None, bundle=True):
        self.bin, self.port = bin, port
        if bundle and bin in ASSET_BINS:
            out, code = topcoat(["asset", "bundle", "--bin", bin])
            assert code == 0, out
        self.log = OUT / f"_server_{bin}.log"
        e = dict(ENV)
        e.update(env or {})
        exe = [str(BIN / f"{bin}.exe")] + (args or [])
        self.fh = open(self.log, "wb")
        self.p = subprocess.Popen(exe, cwd=LAB, env=e, stdout=self.fh, stderr=subprocess.STDOUT)
        for _ in range(80):
            if port_open(port) or self.p.poll() is not None:
                break
            time.sleep(0.25)
        time.sleep(0.2)

    def stop(self):
        self.p.kill()
        self.p.wait()
        self.fh.close()
        wait_closed(self.port)
        return mask(self.log.read_bytes().decode("utf-8", "replace"))


def curl(cmd, extra=None):
    args = shlex.split(cmd.replace("curl.exe", CURL, 1), posix=True)
    if extra:
        args[1:1] = extra
    p = subprocess.run(args, cwd=LAB, capture_output=True)
    out = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0:
        out += p.stderr.decode("utf-8", "replace")
    return out.replace("\r\n", "\n"), p.returncode


def fit(old_body, new_body):
    """元の枠が省いていた行（date・vary）を、新しい方からも省く。"""
    if not re.search(r"(?m)^date: ", old_body):
        new_body = re.sub(r"(?m)^date: .*\n", "", new_body)
    if not re.search(r"(?mi)^vary: ", old_body):
        new_body = re.sub(r"(?mi)^vary: .*\n", "", new_body)
    return new_body


def trail(s):
    return len(s) - len(s.rstrip("\n"))


def curl_block(old, bin, env=None, port=3000, subst=None, pre=()):
    """枠の ### 見出しの命令を、その例を動かしながら順に打つ。pre は先に打つ（記録しない）命令。"""
    srv = Server(bin, env, port)
    out = []
    try:
        for c in pre:
            curl(c)
        for head, body in sections(old):
            cmd = head
            if subst:
                for a, b in subst.items():
                    cmd = cmd.replace(a, b)
            res, _ = curl(cmd)
            res = fit(body, res).rstrip("\n")
            out.append(f"### {head}\n{res}" + "\n" * trail(body))
    finally:
        log = srv.stop()
    return "".join(out).rstrip("\n"), log


def cargo(args, cwd=LAB, env=None):
    e = dict(ENV)
    e.update(env or {})
    p = subprocess.run(["cargo"] + args, cwd=cwd, env=e, capture_output=True)
    return mask((p.stdout + p.stderr).decode("utf-8", "replace")), p.returncode


def touch(path):
    os.utime(path, None)


def build_err(bin):
    touch(LAB / "src/bin" / f"{bin}.rs")
    out, code = cargo(["build", "--bin", bin])
    return out.rstrip("\n")


def run_once(bin, env=None, timeout=10):
    e = dict(ENV)
    e.update(env or {})
    p = subprocess.run([str(BIN / f"{bin}.exe")], cwd=LAB, env=e, capture_output=True, timeout=timeout)
    return mask((p.stdout + p.stderr).decode("utf-8", "replace")).rstrip("\n")


def with_main(edit, fn):
    """src/main.rs を一時的に書き換えて fn() を呼び、元に戻す。"""
    main = LAB / "src/main.rs"
    orig = main.read_text(encoding="utf-8")
    try:
        new = edit(orig)
        assert new != orig, "書き換えが効いていない"
        main.write_text(new, encoding="utf-8", newline="\n")
        return fn()
    finally:
        main.write_text(orig, encoding="utf-8", newline="\n")
        touch(main)


# ---------- 枠ごとの取り方 ----------
SPEC = {}


def spec(*nums):
    def deco(f):
        for n in nums:
            SPEC[n] = f
        return f
    return deco


def simple_curl(bin, **kw):
    return lambda old: curl_block(old, bin, **kw)[0]


for n, b in {12: "web_lab", 13: "web_lab", 20: "u02_q1", 23: "u03_site", 24: None, 29: "e03_noslot",
             30: "u03_q1", 31: "u03_site", 32: "u03_site", 33: "u04_params", 34: "u04_params", 35: "u04_params",
             36: "u04_noteid", 37: "e04_required", 40: "u04_params", 41: "u04_params", 42: "u04_q3",
             43: "u05_view", 44: "u05_escape", 45: "u05_escape", 50: "u05_q1", 51: "u05_q2", 52: "u05_q3",
             53: "u06_form", 55: "u06_api", 56: "u06_api", 61: "u06_api",
             62: "u06_api", 63: "u07_context", 66: "e07_missing", 73: "u07_q3", 76: "u08_assets",
             90: "u09_runtime", 91: "u09_runtime", 92: "u09_guard", 93: "u09_guard", 96: "u09_runtime",
             98: "u09_q1", 99: "u09_guard", 100: "u10_errors", 101: "u10_errors", 102: "u10_errors",
             103: "u10_session", 104: "u10_session", 105: "u10_session", 106: "e10_nocookies",
             109: "e10_catchall", 110: "u10_q1"}.items():
    if b:
        SPEC[n] = simple_curl(b)


@spec(54, 60)
def _(old):
    # 例6-1で「買い物」を保存したあとの続き
    return curl_block(old, "u06_form", pre=['curl.exe -s -d "title=%E8%B2%B7%E3%81%84%E7%89%A9" http://127.0.0.1:3000/'])[0]


@spec(11)
def _(old):
    touch(LAB / "src/main.rs")
    out, _ = cargo(["build", "--bin", "web_lab"])
    return out.rstrip("\n")


@spec(14)
def _(old):
    srv = Server("u02_serve")
    try:
        second = run_once("u02_serve")
    finally:
        first = srv.stop()
    (OUT / "15.txt").write_text(second, encoding="utf-8")
    return first.rstrip("\n")


@spec(15)
def _(old):
    return (OUT / "15.txt").read_text(encoding="utf-8")


@spec(16)
def _(old):
    return with_main(lambda s: s.replace("        .await\n        .expect(", "        .expect(", 1),
                     lambda: cargo(["build", "--bin", "web_lab"])[0].rstrip("\n"))


@spec(17)
def _(old):
    return with_main(lambda s: s.replace("Router, RouterBuilderDiscoverExt, page", "Router, page", 1),
                     lambda: cargo(["build", "--bin", "web_lab"])[0].rstrip("\n"))


@spec(12)
def _(old):
    srv = Server("web_lab")
    try:
        res, _ = curl("curl.exe -i http://127.0.0.1:3000/")
    finally:
        srv.stop()
    return fit(old, res).rstrip("\n")


@spec(18)
def _(old):
    return "\n" + run_once("web_lab", {"PORT": "abc"}).lstrip("\n")


@spec(19)
def _(old):
    # src/main.rs と u02_serve の2つだけのプロジェクトで試す（今の web_lab は例が多い）
    d = RS / "two_bins"
    if d.exists():
        shutil.rmtree(d)
    (d / "src/bin").mkdir(parents=True)
    shutil.copy(LAB / "Cargo.toml", d / "Cargo.toml")
    shutil.copy(LAB / "rust-toolchain.toml", d / "rust-toolchain.toml")
    shutil.copy(LAB / "Cargo.lock", d / "Cargo.lock")
    shutil.copy(LAB / "src/main.rs", d / "src/main.rs")
    shutil.copy(LAB / "src/bin/u02_serve.rs", d / "src/bin/u02_serve.rs")
    out, _ = cargo(["run"], cwd=d)
    return out.rstrip("\n")


@spec(21)
def _(old):
    srv = Server("web_lab", {"PORT": "3001"}, port=3001)
    try:
        a, _ = curl('curl.exe -s -o NUL -w "%{http_code}" http://127.0.0.1:3001/')
        b, code = curl('curl.exe -s -o NUL -w "%{http_code}" http://127.0.0.1:3000/')
    finally:
        srv.stop()
    return ('### curl.exe -s -o NUL -w "%{http_code}" http://127.0.0.1:3001/\n' + a.strip() +
            '\n### curl.exe -s -o NUL -w "%{http_code}" http://127.0.0.1:3000/\n' + b.strip() +
            f"\n(curl の終了コード: {code})")


@spec(22)
def _(old):
    srv = Server("u02_q1")
    try:
        res, _ = curl("curl.exe -i --compressed http://127.0.0.1:3000/about")
    finally:
        srv.stop()
    head = res.split("\n\n", 1)[0]
    return fit(old, head + "\n")  .rstrip("\n")


@spec(24)
def _(old):
    srv = Server("u03_nested")
    out = []
    try:
        for head, body in sections(old):
            res, _ = curl(f"curl.exe -i http://127.0.0.1:3000{head.strip()}")
            out.append(f"### {head}\n" + fit(body, res).rstrip("\n") + "\n" * trail(body))
    finally:
        log = srv.stop()
    (OUT / "25.txt").write_text(log.rstrip("\n"), encoding="utf-8")
    return "".join(out).rstrip("\n")


@spec(25)
def _(old):
    return (OUT / "25.txt").read_text(encoding="utf-8")


@spec(26)
def _(old):
    return "\n" + run_once("e03_conflict").lstrip("\n")


def build_fit(old, new):
    """元の枠が途中までの抜き出しなら、同じ行数で切る。"""
    if "could not compile" in old:
        return new
    return "\n".join(new.split("\n")[:len(old.split("\n"))]).rstrip("\n")


for n, b in {27: "e03_href", 28: "e03_noslot", 38: "e04_type", 39: "e04_display", 47: "e05_noquote",
             48: "e05_noclose", 49: "e05_moved", 57: "e06_noderive", 58: "e06_twobody", 59: "e06_okredirect",
             69: "e07_rc", 94: "e09_struct"}.items():
    SPEC[n] = (lambda b: lambda old: build_fit(old, build_err(b)))(b)


@spec(46)
def _(old):
    srv = Server("u05_escape")
    try:
        curl('curl.exe -i "http://127.0.0.1:3000/name?attr=onclick%3Dalert(1)%20x"')
        time.sleep(0.3)
    finally:
        log = srv.stop()
    return log.rstrip("\n")


@spec(64)
def _(old):
    body, log = curl_block(old, "u07_memo")
    (OUT / "65.txt").write_text(log.rstrip("\n"), encoding="utf-8")
    return body


@spec(65)
def _(old):
    return (OUT / "65.txt").read_text(encoding="utf-8")


@spec(67)
def _(old):
    _, log = curl_block("### curl.exe -s http://127.0.0.1:3000/\n", "e07_missing")
    return log.rstrip("\n")


@spec(68)
def _(old):
    return curl_block("### curl.exe -s http://127.0.0.1:3000/\n", "e07_twice")[0]


@spec(70)
def _(old):
    body, log = curl_block(old, "u07_q1")
    (OUT / "71.txt").write_text(log.rstrip("\n"), encoding="utf-8")
    return body


@spec(71)
def _(old):
    return (OUT / "71.txt").read_text(encoding="utf-8")


@spec(72)
def _(old):
    return run_once("u07_q2")


@spec(95)
def _(old):
    return curl_block(old, "e09_nodiscover")[0]


@spec(97)
def _(old):
    _, log = curl_block('### curl.exe -i -H "Content-Type: application/json" --data-binary "@argsbig.json" http://127.0.0.1:3000/api/double\n', "u09_runtime")
    return log.rstrip("\n")


@spec(107)
def _(old):
    _, log = curl_block("### curl.exe -i http://127.0.0.1:3000/\n", "e10_nocookies")
    return log.rstrip("\n")


def session_token(srv_port=3000):
    res, _ = curl('curl.exe -i -d "name=alice" http://127.0.0.1:3000/login')
    m = re.search(r"__Host-session=([^;\s]+)", res)
    return m.group(1)


@spec(104)
def _(old):
    srv = Server("u10_session")
    out = []
    try:
        tok = None
        for head, body in sections(old):
            cmd = head
            if tok:
                bad = ("A" if tok[0] != "A" else "B") + tok[1:]
                cmd = (cmd.replace("（上の __Host-session=…）", f"__Host-session={tok}")
                          .replace("（トークンの1文字目を変えたもの）", f"__Host-session={bad}")
                          .replace("（__Host-session=…）", f"__Host-session={tok}")
                          .replace("（ログアウトの前のトークン）", f"__Host-session={tok}"))
            res, _ = curl(cmd)
            if tok is None:
                m = re.search(r"__Host-session=([^;\s]+)", res)
                tok = m.group(1) if m else None
            out.append(f"### {head}\n" + fit(body, res).rstrip("\n") + "\n" * trail(body))
    finally:
        srv.stop()
    return "".join(out).rstrip("\n")


@spec(108)
def _(old):
    srv = Server("e10_getlogout")
    out = []
    try:
        tok = session_token()
        ck = f"__Host-session={tok}"
        for head, body in sections(old):
            cmd = re.sub(r"^（[^）]*）", "", head)
            cmd = cmd.replace("（alice の __Host-session=…）", ck).replace("（同じトークン）", ck)
            res, _ = curl(cmd)
            out.append(f"### {head}\n" + fit(body, res).rstrip("\n") + "\n" * trail(body))
    finally:
        srv.stop()
    return "".join(out).rstrip("\n")


@spec(111)
def _(old):
    _, log = curl_block("### curl.exe -i http://127.0.0.1:3000/boom\n", "u10_q1")
    return log.rstrip("\n")


@spec(112)
def _(old):
    srv = Server("u10_q2")
    try:
        res, _ = curl("curl.exe -i -X POST http://127.0.0.1:3000/theme")
        line = next(l for l in res.split("\n") if l.lower().startswith("set-cookie: theme="))
        val = line.split(":", 1)[1].strip().split(";")[0]
        a, _ = curl(f'curl.exe -s -H "Cookie: {val}" http://127.0.0.1:3000/')
        b, _ = curl('curl.exe -s -H "Cookie: theme=dark" http://127.0.0.1:3000/')
    finally:
        srv.stop()
    heads = [h for h, _ in sections(old)]
    return (f"### {heads[0]}\n{line}\n\n### {heads[1]}\n{a.strip()}\n\n### {heads[2]}\n{b.strip()}")


def set_h1(color):
    css = LAB / "assets/site.css"
    s = css.read_text(encoding="utf-8")
    css.write_text(re.sub(r"color: #[0-9a-f]{6};", f"color: {color};", s), encoding="utf-8", newline="\n")


def page_link():
    res, _ = curl("curl.exe -s http://127.0.0.1:3000/")
    m = re.search(r'<link rel="stylesheet" href="[^"]*">', res)
    return m.group(0) if m else res


def css_names(kind="debug"):
    d = TGT / kind / "assets"
    return sorted(os.listdir(d)) if d.exists() else []


U08 = {}


def u08_all():
    if 74 in U08:
        return
    set_h1("#1e40af")
    # [74] [75] 束を作り、中を見る
    U08[74], _ = topcoat(["asset", "bundle", "--bin", "u08_assets"])
    names = css_names()
    U08[75] = "\n".join(names)
    (OUT / "75_manifest.toml").write_text((TGT / "debug/assets/manifest.toml").read_text(encoding="utf-8"), encoding="utf-8")
    css = next(n for n in names if n.endswith(".css"))
    U08["css"] = css
    # [76]
    old76 = U08["old"][76]
    old_css = re.search(r"site-[0-9a-f]{16}\.css", old76).group(0)
    U08[76], _ = curl_block(old76, "u08_assets", subst={old_css: css}) if False else (None, None)
    srv = Server("u08_assets", bundle=False)
    try:
        out = []
        for head, body in sections(old76):
            head2 = head.replace(old_css, css)
            res, _ = curl(head2)
            out.append(f"### {head2}\n" + fit(body, res).rstrip("\n") + "\n" * trail(body))
        U08[76] = "".join(out).rstrip("\n")
    finally:
        srv.stop()
    # [77]〜[79] topcoat dev
    logf = OUT / "_topcoat_dev.log"
    fh = open(logf, "wb")
    dev = subprocess.Popen(["topcoat", "dev", "--bin", "u08_dev"], cwd=LAB, env=ENV, stdout=fh, stderr=subprocess.STDOUT)
    try:
        for _ in range(240):
            if port_open():
                break
            time.sleep(0.5)
        time.sleep(1)
        res, _ = curl("curl.exe -s http://127.0.0.1:3000/")
        U08[78] = "### curl.exe -s http://127.0.0.1:3000/\n" + res.strip()
        first = page_link()
        set_h1("#047857")
        changed = first
        for _ in range(240):
            time.sleep(0.5)
            try:
                changed = page_link()
            except Exception:
                continue
            if changed != first and "stylesheet" in changed:
                break
        set_h1("#1e40af")
        back = changed
        for _ in range(240):
            time.sleep(0.5)
            try:
                back = page_link()
            except Exception:
                continue
            if back != changed and "stylesheet" in back:
                break
        heads = [h for h, _ in sections(U08["old"][79])]
        U08[79] = f"### {heads[0]}\n{changed}\n### {heads[1]}\n{back}"
        time.sleep(1)
    finally:
        subprocess.run(["taskkill", "/PID", str(dev.pid), "/T", "/F"], capture_output=True)
        dev.wait()
        fh.close()
        wait_closed()
    U08[77] = mask(logf.read_bytes().decode("utf-8", "replace")).rstrip("\n")
    # [80] 本番用の束
    a, _ = topcoat(["asset", "bundle", "--release", "--bin", "u08_assets"])
    U08[80] = ("### topcoat asset bundle --release --bin u08_assets\n" + a +
               "\n### Get-ChildItem target\\release\\assets -Name\n" + "\n".join(css_names("release")) +
               "\n### Get-ChildItem target\\debug\\assets -Name\n" + "\n".join(css_names()))
    # [81] 束を消して起動
    a, _ = topcoat(["asset", "clean"])
    b = run_once("u08_assets")
    U08[81] = "### topcoat asset clean\n" + a + "\n### cargo run --bin u08_assets\n\n" + b.lstrip("\n")
    # [82] パスの打ち間違い
    touch(LAB / "src/bin/e08_typo.rs")
    a, _ = topcoat(["asset", "bundle", "--bin", "e08_typo"])
    U08[82] = "### topcoat asset bundle --bin e08_typo\n" + a
    # [83] [84] 束が古い
    pc = LAB / "assets/print.css"
    pc.write_text("/* 印刷用の見た目 */\nbody {\n  color: black;\n}\n", encoding="utf-8", newline="\n")
    try:
        topcoat(["asset", "bundle", "--bin", "u08_assets"])
        cargo(["build", "--bin", "e08_stale"])
        srv = Server("e08_stale", bundle=False)
        try:
            res, _ = curl("curl.exe -i http://127.0.0.1:3000/")
            U08[83] = "### curl.exe -i http://127.0.0.1:3000/\n" + fit(U08["old"][83], res).rstrip("\n")
            time.sleep(0.3)
        finally:
            U08[84] = srv.stop().rstrip("\n")
    finally:
        pc.unlink()
    # [85] asset list
    U08[85], _ = topcoat(["asset", "list", "--bin", "u08_assets"])
    # [86] [87] 色を変えて束を作り直す
    set_h1("#b91c1c")
    try:
        a, _ = topcoat(["asset", "bundle", "--bin", "u08_assets"])
        U08[86] = ("### （h1 の色を変えてから）topcoat asset bundle --bin u08_assets\n" + a +
                   "\n### Get-ChildItem target\\debug\\assets -Name\n" + "\n".join(css_names()))
        srv = Server("u08_assets", bundle=False)
        try:
            link = page_link()
            code, _ = curl(f'curl.exe -s -o NUL -w "%{{http_code}}" http://127.0.0.1:3000/_topcoat/assets/{css}')
        finally:
            srv.stop()
        U08[87] = ("### curl.exe -s http://127.0.0.1:3000/\n" + link +
                   f'\n### curl.exe -s -o NUL -w "%{{http_code}}" http://127.0.0.1:3000/_topcoat/assets/{css}\n' + code.strip())
    finally:
        set_h1("#1e40af")
    # [88] ほかの実行ファイルの束
    topcoat(["asset", "bundle", "--bin", "u02_serve"])
    srv = Server("u08_assets", bundle=False)
    try:
        curl("curl.exe -s http://127.0.0.1:3000/")
        time.sleep(0.3)
    finally:
        U08[88] = srv.stop().rstrip("\n")
    topcoat(["asset", "bundle", "--bin", "u08_assets"])


for n in range(74, 89):
    SPEC[n] = (lambda n: lambda old: (u08_all(), U08[n])[1])(n)


def main(nums):
    for name, body in {"memo.json": '{"title":"milk"}', "empty.json": "{}", "broken.json": '{"title":',
                       "big.json": '{"title":"' + "a" * 3145728 + '"}',
                       "args21.json": '[{"t":"usize","bits":64,"v":"21"}]',
                       "argsbig.json": '[{"t":"usize","bits":64,"v":"18446744073709551615"}]',
                       "noargs.json": "[]"}.items():
        # PowerShell の Set-Content と同じく、最後に CRLF が付く
        (LAB / name).write_bytes((body + "\r\n").encode("ascii"))
    blocks = text_blocks()
    U08["old"] = {k: b for k, (_, b) in enumerate(blocks, 1)}
    log = []
    for k, (line, old) in enumerate(blocks, 1):
        if nums and k not in nums:
            continue
        f = SPEC.get(k)
        if not f:
            continue
        try:
            new = f(old)
        except Exception as e:  # noqa
            log.append(f"!! [{k}] L{line}: {type(e).__name__}: {e}")
            print(log[-1], flush=True)
            continue
        (OUT / f"{k}.txt").write_text(new, encoding="utf-8")
        same = re.sub(r"\s+", " ", new).strip() == re.sub(r"\s+", " ", old).strip()
        log.append(f"{'==' if same else '!='} [{k}] L{line}")
        print(log[-1], flush=True)
    with open(OUT / "_log.txt", "a", encoding="utf-8") as fh:
        fh.write("\n".join(log) + "\n")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
