"""資料の確かめ。書いたら必ず流す。

使い方:
    python kosu/_tools/check.py kosu/07_Django_バックエンド.md     # 1 冊
    python kosu/_tools/check.py                                   # 全巻
    python kosu/_tools/check.py --app <アプリの写しのフォルダ> …    # コードの引用をアプリと比べる

確かめること:
  [形]   先頭の 1 行（見た目のファイルを読む行）・表紙・この巻で分かること・目次・まとめ・次の巻の案内があるか
         <div … markdown="1"> の開きと閉じの数、開いた直後と閉じる直前の空の行
         字下げしたコードの枠（番号付きの箇条書きの中など。PDF で箇条書きが切れる）
  [リンク] 巻の中のリンク（#…）・ほかの巻へのリンク・画像のファイルがあるか
  [引用] <div class="code-title">ファイル（N〜M 行目）</div> の直後のコードの枠が、アプリのその行と一字一句同じか
  [言葉] 本文（コードの外・かっこの外）に出てくる専門の言葉（words.py）。かっこの中に書く・言いかえる
  [秘密] 本番のホスト名・発行プロファイルの名前・メールアドレス
"""
from __future__ import annotations

import hashlib
import os
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
from mdlib import KOSU, STYLE_LINE, headings, iter_lines, volumes  # noqa: E402
from words import jargon_terms  # noqa: E402

PROPER = {"PowerShell", "GitHub Actions", "HTML", "CSS", "Django admin", "History", "localhost", "127.0.0.1"}
JARGON = [t for t in jargon_terms() if t not in PROPER]
SECRET_PATTERNS = [
    (re.compile(r"azurewebsites\.net"), "本番のホスト名"),
    (re.compile(r"PUBLISHPROFILE_[0-9A-F]{6,}"), "発行プロファイルの名前"),
    (re.compile(r"[\w.+-]+@(?!example\.com)[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b"), "メールアドレス"),
]
# 本番のホスト名の、決まった文字の部分。文字そのものは公開の資料に書けないので、
# 指紋（sha256）だけを持ち、本文の英数字 16 字のかたまりの指紋と比べる。
SECRET_TOKEN_HASHES = {"a7acc9185931370a39776face8af5971a78efa6f339d589db4341b7c242d0db5"}
TOKEN16_RE = re.compile(r"(?<![a-z0-9])[a-z0-9]{16}(?![a-z0-9])")
CODE_TITLE_RE = re.compile(r'<div class="code-title">(.+?)（(\d+)(?:〜(\d+))? 行目）</div>')


def width(s: str) -> int:
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def prose_only(line: str) -> str:
    """本文の 1 行から、コード・リンク先・HTML のタグ・かっこの中を除く。"""
    if '<div class="code-title">' in line:
        return ""                    # コードの題（ファイル名）は本文ではない
    if re.match(r"^\s*- \[[^\]]*\]\(#[^)]*\)\s*$", line):
        return ""                    # 目次の行（見出しの字の写し。見出しの方で確かめる）
    s = re.sub(r"`[^`]*`", " ", line)
    s = re.sub(r"\]\([^)]*\)", "]", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"https?://\S+", " ", s)
    # かっこの中（入れ子も）を除く
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"（[^（）]*）", " ", s)
        s = re.sub(r"\([^()]*\)", " ", s)
    # 「」の中（画面に出る文字・メニューの名前）も除く
    s = re.sub(r"「[^「」]*」", " ", s)
    return s


def check_file(p: Path, app: Path | None, problems: list, jargon_report: dict):
    text = p.read_text(encoding="utf-8")
    lines = text.split("\n")
    name = p.name

    def bad(kind, line_no, msg):
        problems.append(f"{name}:{line_no}: [{kind}] {msg}")

    # ---- 形
    if lines[0].strip() != STYLE_LINE:
        bad("形", 1, "先頭の行が、見た目のファイルを読む行になっていない")
    for cls in ("cover", "goals", "toc", "summary", "nextnav"):
        if name == "README.md" and cls in ("goals", "toc", "summary", "nextnav"):
            continue
        if f'<div class="{cls}" markdown="1">' not in text:
            bad("形", 0, f'<div class="{cls}" markdown="1"> が無い')
    opens = closes = 0
    for i, line, in_code in iter_lines(text):
        if in_code:
            if line.startswith((" ", "\t")) and re.match(r"\s+(```|~~~)", line):
                bad("形", i, "字下げしたコードの枠（箇条書きの中に入れない。手順は <div class=\"step\"> で）")
            continue
        bare = re.sub(r"`[^`]*`", "", line)        # `…` の中の <div> は数えない
        o = len(re.findall(r"<div\b", bare))
        c = len(re.findall(r"</div>", bare))
        opens += o
        closes += c
        if re.match(r'^<div [^>]*markdown="1"[^>]*>$', line.strip()):
            if i < len(lines) and lines[i].strip() != "":
                bad("形", i, "markdown=\"1\" の <div> の次の行は空にする")
        if line.strip() == "</div>" and i >= 2 and lines[i - 2].strip() != "" and not lines[i - 2].strip().endswith(">"):
            bad("形", i, "</div> の前の行は空にする")
    if opens != closes:
        bad("形", 0, f"<div> が {opens} 個、</div> が {closes} 個（数が合わない）")

    # ---- リンク
    ids = {h[3] for h in headings(text)}
    for i, line, in_code in iter_lines(text):
        if in_code:
            continue
        for m in re.finditer(r"\]\(([^)\s]+)\)", line):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path, _, frag = target.partition("#")
            if path:
                f = (p.parent / path).resolve()
                if not f.exists():
                    bad("リンク", i, f"ファイルが無い: {target}")
                    continue
                if frag and f.suffix == ".md":
                    other = {h[3] for h in headings(f.read_text(encoding="utf-8"))}
                    if frag not in other:
                        bad("リンク", i, f"{path} に見出し #{frag} が無い")
            elif frag and frag not in ids:
                bad("リンク", i, f"この巻に見出し #{frag} が無い")
        for m in re.finditer(r'<img [^>]*src="([^"]+)"', line):
            if not (p.parent / m.group(1)).exists():
                bad("リンク", i, f"画像が無い: {m.group(1)}")

    # ---- 引用
    for idx, line in enumerate(lines):
        m = CODE_TITLE_RE.search(line)
        if not m:
            continue
        file, a, b = m.group(1).strip(), int(m.group(2)), int(m.group(3) or m.group(2))
        j = idx + 1
        while j < len(lines) and lines[j].strip() == "":
            j += 1
        if j >= len(lines) or not re.match(r"^(```+|~~~+)", lines[j]):
            bad("引用", idx + 1, "code-title の直後にコードの枠が無い")
            continue
        fence = re.match(r"^(```+|~~~+)", lines[j]).group(1)
        k = j + 1
        body = []
        while k < len(lines) and not lines[k].startswith(fence):
            body.append(lines[k])
            k += 1
        if app is None:
            continue
        src = app / file
        if not src.exists():
            bad("引用", idx + 1, f"アプリにファイルが無い: {file}")
            continue
        real = src.read_text(encoding="utf-8").split("\n")[a - 1:b]
        real = [r.rstrip("\r") for r in real]
        if [x.rstrip() for x in body] != [x.rstrip() for x in real]:
            # どこが違うか
            for n, (x, y) in enumerate(zip(body, real)):
                if x.rstrip() != y.rstrip():
                    bad("引用", idx + 1, f"{file} {a}〜{b} 行目と違う（{n + 1} 行目: 資料「{x.strip()[:40]}」/ アプリ「{y.strip()[:40]}」）")
                    break
            else:
                bad("引用", idx + 1, f"{file} {a}〜{b} 行目と行の数が違う（資料 {len(body)} 行 / アプリ {len(real)} 行）")

    # ---- 言葉・秘密
    in_term_box = False
    for i, line, in_code in iter_lines(text):
        for pat, what in SECRET_PATTERNS:
            if pat.search(line):
                bad("秘密", i, f"{what}が書いてある")
        for tok in TOKEN16_RE.findall(line.lower()):
            if hashlib.sha256(tok.encode()).hexdigest() in SECRET_TOKEN_HASHES:
                bad("秘密", i, "本番のホスト名（の一部）が書いてある")
        if in_code:
            continue
        if '<div class="box term"' in line:
            in_term_box = True
        if in_term_box and line.strip() == "</div>":
            in_term_box = False
            continue
        if in_term_box or name.startswith("10_"):
            continue
        prose = prose_only(line)
        for t in JARGON:
            if re.search(r"[A-Za-z]", t):
                hit = re.search(r"(?<![A-Za-z0-9_])" + re.escape(t) + r"(?![A-Za-z0-9_])", prose)
            elif re.fullmatch(r"[ァ-ヶー・]+", t):
                # カタカナの言葉は、前後もカタカナなら別の言葉の一部（パス ⊂ パスワード）
                hit = re.search(r"(?<![ァ-ヶー])" + re.escape(t) + r"(?![ァ-ヶー])", prose)
            else:
                hit = t in prose
            if hit:
                jargon_report.setdefault(name, []).append((i, t))
                prose = prose.replace(t, " ")


def main(argv):
    app = None
    files = []
    it = iter(argv)
    for a in it:
        if a == "--app":
            app = Path(next(it))
        else:
            files.append(Path(a))
    if app is None and os.environ.get("KOSU_APP"):
        app = Path(os.environ["KOSU_APP"])
    if not files:
        files = volumes() + [KOSU / "README.md"]
        files = list(dict.fromkeys(files))
    problems: list[str] = []
    jargon: dict = {}
    for p in files:
        check_file(p, app, problems, jargon)
    for msg in problems:
        print(msg)
    for name, hits in jargon.items():
        words = {}
        for line_no, t in hits:
            words.setdefault(t, []).append(line_no)
        print(f"{name}: [言葉] 本文のかっこの外に出ている専門の言葉 {len(hits)} か所:")
        for t, ls in sorted(words.items(), key=lambda kv: -len(kv[1])):
            print(f"    {t}: {len(ls)} 回（行 {', '.join(map(str, ls[:12]))}{' …' if len(ls) > 12 else ''}）")
    if app is None:
        print("（--app を付けなかったので、コードの引用はアプリと比べていない）")
    print(f"問題 {len(problems)} 件、言葉 {sum(len(v) for v in jargon.values())} か所")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
