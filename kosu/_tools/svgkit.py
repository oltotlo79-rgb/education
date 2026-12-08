"""図（SVG）を、全巻で同じ見た目で作るための小さな道具。

使い方（例）:
    from svgkit import Fig
    f = Fig(720, 300)
    a = f.box(20, 20, 200, 70, "ブラウザ", "使う人の画面", "blue")
    b = f.box(400, 20, 200, 70, "裏側", "Django", "green")
    f.arrow_lr(a, b, "頼む")
    f.save("assets/fig/00-1.svg")

色の名前: blue / green / amber / red / purple / teal / gray / navy
（kosu/assets/kosu.css の色と同じ）
"""
from __future__ import annotations

import html
from pathlib import Path

FONT = "BIZ UDPGothic, 'BIZ UDPゴシック', 'Yu Gothic UI', 'Yu Gothic', Meiryo, 'Noto Sans JP', sans-serif"

# (線の色, 塗りの色, 題の文字の色)
PALETTE = {
    "blue":   ("#2b6cb0", "#eaf2fb", "#1d4f86"),
    "green":  ("#2f855a", "#eaf7ef", "#22643f"),
    "amber":  ("#b7791f", "#fff6e0", "#8a5a12"),
    "red":    ("#c53030", "#fdeded", "#9b2424"),
    "purple": ("#6b46c1", "#f2eefc", "#51339a"),
    "teal":   ("#0f8b7d", "#e6f6f3", "#0b6c61"),
    "gray":   ("#64748b", "#f3f5f8", "#374151"),
    "navy":   ("#1d3557", "#e9eef5", "#1d3557"),
    "white":  ("#cbd5e1", "#ffffff", "#1f2937"),
}
MONO = "'Cascadia Mono', Consolas, 'BIZ UDGothic', monospace"
INK = "#1f2937"
SOFT = "#4b5563"
ARROW = "#475569"


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def ff(s: str) -> str:
    """英数字だけの文字（ファイル名など）は、_ や . が見やすい等幅の字にする。"""
    s = str(s)
    if s and all(0x20 <= ord(c) < 0x7f for c in s) and any(c in s for c in "/._"):
        return f' font-family="{esc(MONO)}"'
    return ""


class Box:
    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = x, y, w, h

    @property
    def cx(self):
        return self.x + self.w / 2

    @property
    def cy(self):
        return self.y + self.h / 2

    @property
    def right(self):
        return self.x + self.w

    @property
    def bottom(self):
        return self.y + self.h


class Fig:
    def __init__(self, width: int, height: int, title: str = ""):
        self.w, self.h = width, height
        self.title = title
        self.parts: list[str] = []
        self._markers: set[str] = set()

    # ---------- 部品 ----------
    def box(self, x, y, w, h, title, sub="", color="blue", *, title_size=15, sub_size=12.5,
            align="center", dashed=False, radius=12, sub_lines=None, badge=None) -> Box:
        """角の丸い箱。title は太字、sub は小さい説明（\\n で改行）。badge は左上の丸い番号。"""
        stroke, fill, tcol = PALETTE[color]
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="2"{dash}/>'
        )
        lines = [l for l in (sub.split("\n") if sub else [])]
        if sub_lines:
            lines = sub_lines
        n_sub = len(lines)
        block_h = title_size * 1.25 + (n_sub * sub_size * 1.45 if n_sub else 0)
        ty = y + (h - block_h) / 2 + title_size * 0.95
        if align == "center":
            tx, anchor = x + w / 2, "middle"
        else:
            tx, anchor = x + 16, "start"
        if title:
            self.parts.append(
                f'<text x="{tx}" y="{ty:.1f}" font-size="{title_size}" font-weight="700" fill="{tcol}" '
                f'text-anchor="{anchor}"{ff(title)}>{esc(title)}</text>'
            )
        else:
            ty -= title_size * 1.1
        for i, line in enumerate(lines):
            yy = ty + title_size * 0.35 + (i + 1) * sub_size * 1.45
            self.parts.append(
                f'<text x="{tx}" y="{yy:.1f}" font-size="{sub_size}" fill="{SOFT}" '
                f'text-anchor="{anchor}"{ff(line)}>{esc(line)}</text>'
            )
        if badge is not None:
            self.badge(x + 2, y + 2, badge, color)
        return Box(x, y, w, h)

    def badge(self, x, y, label, color="blue", r=13):
        stroke, _, _ = PALETTE[color]
        self.parts.append(f'<circle cx="{x + r - 6}" cy="{y + r - 6}" r="{r}" fill="{stroke}"/>')
        self.parts.append(
            f'<text x="{x + r - 6}" y="{y + r - 1.5}" font-size="{r * 1.05:.1f}" font-weight="700" fill="#fff" '
            f'text-anchor="middle">{esc(label)}</text>'
        )

    def band(self, x, y, w, h, label, color="gray", label_size=13):
        """背景の薄い帯（まとまりを示す）。左上に名前。"""
        stroke, fill, tcol = PALETTE[color]
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" fill-opacity="0.55" '
            f'stroke="{stroke}" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="5 4"/>'
        )
        if label:
            self.parts.append(
                f'<text x="{x + 14}" y="{y + label_size + 8}" font-size="{label_size}" font-weight="700" '
                f'fill="{tcol}">{esc(label)}</text>'
            )

    def text(self, x, y, s, size=13, color=INK, anchor="start", bold=False):
        fw = ' font-weight="700"' if bold else ""
        for i, line in enumerate(str(s).split("\n")):
            self.parts.append(
                f'<text x="{x}" y="{y + i * size * 1.45:.1f}" font-size="{size}" fill="{color}" '
                f'text-anchor="{anchor}"{fw}{ff(line)}>{esc(line)}</text>'
            )

    def pill(self, x, y, s, color="blue", size=12):
        stroke, _, _ = PALETTE[color]
        w = max(36, len(s) * size * 0.98 + 18)
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{size + 10}" rx="{(size + 10) / 2}" fill="{stroke}"/>')
        self.parts.append(
            f'<text x="{x + w / 2:.1f}" y="{y + size + 2.5}" font-size="{size}" font-weight="700" fill="#fff" '
            f'text-anchor="middle">{esc(s)}</text>'
        )
        return w

    def _marker(self, color):
        mid = "ah" + color.strip("#")
        if mid not in self._markers:
            self._markers.add(mid)
        return mid

    def line(self, x1, y1, x2, y2, label="", color=ARROW, arrow=True, dashed=False, both=False,
             label_dx=8, label_dy=-6, label_anchor="start", label_size=12):
        mid = self._marker(color)
        end = f' marker-end="url(#{mid})"' if arrow else ""
        start = f' marker-start="url(#{mid})"' if both else ""
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        self.parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.2"{dash}{end}{start}/>'
        )
        if label:
            lx = (x1 + x2) / 2 + label_dx
            ly = (y1 + y2) / 2 + label_dy
            for i, l in enumerate(label.split("\n")):
                self.parts.append(
                    f'<text x="{lx:.1f}" y="{ly + i * label_size * 1.4:.1f}" font-size="{label_size}" fill="{SOFT}" '
                    f'text-anchor="{label_anchor}" paint-order="stroke" stroke="#ffffff" stroke-width="4">{esc(l)}</text>'
                )

    def path(self, d, color=ARROW, arrow=True, dashed=False, label="", lx=0, ly=0, label_anchor="start"):
        mid = self._marker(color)
        end = f' marker-end="url(#{mid})"' if arrow else ""
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.2"{dash}{end}/>')
        if label:
            self.parts.append(
                f'<text x="{lx}" y="{ly}" font-size="12" fill="{SOFT}" text-anchor="{label_anchor}" '
                f'paint-order="stroke" stroke="#ffffff" stroke-width="4">{esc(label)}</text>'
            )

    # 箱と箱を結ぶ
    def arrow_lr(self, a: Box, b: Box, label="", **kw):
        """a の右から b の左へ（横に並んだ箱）。"""
        self.line(a.right + 4, a.cy, b.x - 6, b.cy, label, label_anchor="middle", label_dx=0, **kw)

    def arrow_rl(self, a: Box, b: Box, label="", **kw):
        self.line(a.x - 4, a.cy, b.right + 6, b.cy, label, label_anchor="middle", label_dx=0, **kw)

    def arrow_tb(self, a: Box, b: Box, label="", **kw):
        """a の下から b の上へ（縦に並んだ箱）。"""
        self.line(a.cx, a.bottom + 4, b.cx, b.y - 6, label, **kw)

    def arrow_bt(self, a: Box, b: Box, label="", **kw):
        self.line(a.cx, a.y - 4, b.cx, b.bottom + 6, label, **kw)

    # ---------- 書き出し ----------
    def svg(self) -> str:
        defs = "".join(
            f'<marker id="{m}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#{m[2:]}"/></marker>'
            for m in sorted(self._markers)
        )
        title = f"<title>{esc(self.title)}</title>" if self.title else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
            f'height="{self.h}" font-family="{esc(FONT)}">{title}<defs>{defs}</defs>'
            f'<rect x="0" y="0" width="{self.w}" height="{self.h}" fill="#ffffff"/>'
            + "\n".join(self.parts)
            + "</svg>\n"
        )

    def save(self, path: str | Path):
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(self.svg(), encoding="utf-8")
        return p
