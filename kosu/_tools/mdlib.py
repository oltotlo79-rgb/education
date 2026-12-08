"""資料（Markdown）を読むための共通の小道具。toc.py・check.py などが使う。"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path

KOSU = Path(__file__).resolve().parent.parent          # def/kosu
STYLE_LINE = '<div class="kosu-style" hidden><link rel="stylesheet" href="assets/kosu.css"></div>'

FENCE_RE = re.compile(r"^(```+|~~~+)(.*)$")


def github_slug(value: str, separator: str = "-") -> str:
    """_build_pdfs.py の github_slug と同じ（見出しの id の作り方）。"""
    value = re.sub(r"[^\w\- ]", "", value.strip().lower())
    value = "".join(c for c in value if unicodedata.category(c) != "No")
    return value.replace(" ", separator)


def heading_text(md: str) -> str:
    """見出しの Markdown から、表示される文字だけを取り出す。"""
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", md)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("**", "").replace("__", "")
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return s.strip()


def iter_lines(text: str):
    """(行番号, 行, コードの枠の中か) を順に返す。"""
    fence = None
    for i, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        if fence is None:
            m = FENCE_RE.match(s)
            if m:
                fence = m.group(1)
                yield i, line, True
                continue
            yield i, line, False
        else:
            yield i, line, True
            if s and s.strip(fence[0]) == "" and len(s) >= len(fence):
                fence = None


def headings(text: str):
    """[(行番号, 深さ, 文字, id)]。同じ id が 2 回目以降は Python-Markdown と同じく _1, _2 を付ける。"""
    out = []
    seen: dict[str, int] = {}
    for i, line, in_code in iter_lines(text):
        if in_code:
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if not m:
            continue
        t = heading_text(m.group(2))
        sid = github_slug(t)
        if sid in seen:
            seen[sid] += 1
            sid = f"{sid}_{seen[sid]}"
        else:
            seen[sid] = 0
        out.append((i, len(m.group(1)), t, sid))
    return out


def volumes() -> list[Path]:
    return sorted(p for p in KOSU.glob("*.md") if not p.name.startswith("_"))
