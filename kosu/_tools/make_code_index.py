"""13 巻「出てくるコードと命令の一覧」（kosu/13_付録_出てくるコードとコマンドの一覧.md）を、各巻から作る。

各巻のコードの下にある「書いてあることの意味」の表（<div class="explain">）を全部集めて、
種類（打つ命令・裏側・画面側・見た目・設定）ごとに並べ、初めて出てくる所へのリンクを付ける。

使い方:
    python kosu/_tools/make_code_index.py
    python kosu/_tools/toc.py --depth 2 kosu/13_付録_出てくるコードとコマンドの一覧.md

この巻は手で直さない。各巻の表を直してから、作り直す。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
from mdlib import FENCE_RE, KOSU, STYLE_LINE, github_slug, heading_text  # noqa: E402

OUT = KOSU / "13_付録_出てくるコードとコマンドの一覧.md"
APP = "対象のアプリ: 2026 年 12 月 15 日の版（0f85f3c）"

# 読む順番（初めて出てくる所は、この順で決める）。10・13・14 は表を持たないので入れない。
ORDER = [
    ("000", "000_引き継ぎ書_最初に読む.md"),
    ("00a", "00a_はじめての方へ_超入門.md"),
    ("00", "00_導入と全体像.md"),
    ("001", "001_フォルダとファイルの役割.md"),
    ("01", "01_環境構築.md"),
    ("02", "02_Git_GitHub.md"),
    ("03", "03_Web基礎_HTML_CSS.md"),
    ("04", "04_JavaScript_TypeScript.md"),
    ("05", "05_React_フロントエンド.md"),
    ("06", "06_Python基礎.md"),
    ("07", "07_Django_バックエンド.md"),
    ("08", "08_データベースとモデル.md"),
    ("09", "09_運用_保守_デプロイ.md"),
    ("11", "11_使用技術ライブラリ全カタログ.md"),
    ("12", "12_テストの書き方と実行.md"),
    ("15", "15_直すべき所と直し方.md"),
]

KINDS = [
    ("cmd", "打つ命令（PowerShell）",
     "PowerShell（文字で命令する画面。周りの人は「ターミナル」と呼びます）に打つ命令と、その中の書き方です。"),
    ("py", "裏側のコード（Python）",
     "裏側（`kosu/`・`hozen_another/` の `.py` のファイル）に出てくる書き方です。"),
    ("ts", "画面側のコード（TypeScript・TSX）",
     "画面側（`frontend/src/` の `.tsx`・`.ts` のファイル）に出てくる書き方です。"),
    ("css", "見た目の決まり（CSS）",
     "見た目の決まりのファイル（`.css`・`.module.css`）に出てくる書き方です。"),
    ("cfg", "設定のファイルとその他",
     "設定のファイル（`.json`・`.yml`・`.txt`・`.env`・`.gitignore` など）と、画面や命令の結果に出る文字です。"),
]

CMD_LANGS = {"powershell", "ps1", "bash", "sh", "shell", "console", "cmd", "bat"}
TS_LANGS = {"tsx", "ts", "typescript", "javascript", "js", "jsx"}
CELL_SPLIT = re.compile(r"(?<!\\)\|")
CODE_TITLE_RE = re.compile(r'<div class="code-title">(.*?)</div>')


def kind_of(title: str | None, lang: str) -> str:
    if title:
        path = re.sub(r"[（(].*$", "", heading_text(title)).strip()
        ext = path.rsplit(".", 1)[-1].lower() if "." in path.split("/")[-1] else ""
        if ext == "py":
            return "py"
        if ext in {"tsx", "ts", "mts", "js", "jsx"}:
            return "ts"
        if ext == "css":
            return "css"
        if path.endswith(("PowerShell", "ターミナル")):
            return "cmd"
        if ext:
            return "cfg"
    lang = lang.lower()
    if lang in CMD_LANGS:
        return "cmd"
    if lang == "python":
        return "py"
    if lang in TS_LANGS:
        return "ts"
    if lang == "css":
        return "css"
    return "cfg"


def cells(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip() for c in CELL_SPLIT.split(s)]


def sec_label(text: str) -> str:
    m = re.match(r"^(\d+(?:\.\d+)*)\.?\s", text)
    return m.group(1) if m else text


def collect():
    """{key: entry}。entry = {"code","mean","kind","places":[(vol,file,label,anchor)]}"""
    entries: dict[str, dict] = {}
    order: list[str] = []
    stats = {}
    for vol, name in ORDER:
        p = KOSU / name
        if not p.exists():
            continue
        lines = p.read_text(encoding="utf-8").split("\n")
        seen_ids: dict[str, int] = {}
        cur = ("", "")                 # (表示, id)
        last_title, last_lang = None, ""
        fence = None
        in_explain = False
        header_seen = False
        n_rows = 0
        for line in lines:
            s = line.strip()
            if fence is not None:
                if s and s.strip(fence[0]) == "" and len(s) >= len(fence):
                    fence = None
                continue
            m = FENCE_RE.match(s)
            if m:
                fence = m.group(1)
                last_lang = m.group(2).strip()
                continue
            hm = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
            if hm:
                t = heading_text(hm.group(2))
                sid = github_slug(t)
                if sid in seen_ids:
                    seen_ids[sid] += 1
                    sid = f"{sid}_{seen_ids[sid]}"
                else:
                    seen_ids[sid] = 0
                if len(hm.group(1)) >= 2:
                    cur = (sec_label(t), sid)
                last_title = None
                continue
            tm = CODE_TITLE_RE.search(line)
            if tm:
                last_title = tm.group(1)
                continue
            if s.startswith('<div class="explain"'):
                in_explain, header_seen = True, False
                continue
            if in_explain and s == "</div>":
                in_explain = False
                last_title, last_lang = None, ""
                continue
            if not in_explain or not s.startswith("|"):
                continue
            if not header_seen:
                header_seen = True       # 見出しの行
                continue
            if re.match(r"^\|[\s:|-]+\|?$", s):
                continue                 # 区切りの行
            c = cells(line)
            if len(c) < 2 or not c[0]:
                continue
            code, mean = c[0], " ".join(x for x in c[1:] if x)
            mean = re.sub(r"\]\(#", f"](./{name}#", mean)
            key = re.sub(r"\s+", " ", code)
            kind = kind_of(last_title, last_lang)
            place = (vol, name, cur[0], cur[1])
            n_rows += 1
            if key in entries:
                pl = entries[key]["places"]
                if all(x[0] != vol or x[3] != cur[1] for x in pl):
                    pl.append(place)
                continue
            entries[key] = {"code": code, "mean": mean, "kind": kind, "places": [place]}
            order.append(key)
        stats[vol] = n_rows
    return entries, order, stats


def sort_key(code: str):
    s = re.sub(r"[`*]", "", code).strip()
    s = re.sub(r"^[^\w぀-ヿ一-鿿]+", "", s) or s
    return (0 if re.match(r"[A-Za-z_]", s) else 1, s.lower())


def link(place) -> str:
    vol, name, label, anchor = place
    text = f"{vol} 巻 {label}".strip()
    return f"[{text}](./{name}#{anchor})" if anchor else f"[{vol} 巻](./{name})"


def main():
    entries, order, stats = collect()
    by_kind = {k: [] for k, _, _ in KINDS}
    for key in order:
        by_kind[entries[key]["kind"]].append(entries[key])
    total = len(order)
    L = [STYLE_LINE, "", '<div class="cover" markdown="1">', "", '<p class="vol">13 巻</p>', "",
         "# 出てくるコードと命令の一覧", "",
         f'<p class="lead">各巻のコードの下にある「書いてあることの意味」の表を、全部ここに集めました（{total} 個）。'
         "コードや命令を見て意味が分からない時に引いてください。初めて出てくる所へのリンクから、くわしい説明に飛べます。</p>", "",
         f'<p class="meta">読む時間の目安: 引く時に使います ／ {APP}</p>', "", "</div>", "",
         '<div class="goals" markdown="1">', "", "この巻で分かること", "",
         "- 資料に出てくるコードの書き方・命令の、ふつうの言葉での意味",
         "- その書き方が、どの巻のどの節で初めて出てくるか（リンクで飛べる）",
         "- 打つ命令・裏側・画面側・見た目・設定の、どの種類の物か", "", "</div>", "",
         '<div class="toc" markdown="1">', "", "目次", "", "</div>", "",
         "## 1. この巻の使い方", "",
         "### 1.1 引き方", "",
         "知りたいコードや命令が、どの種類の物かで節を選びます。各節の中は、英字の物が先（ABC の順）、"
         "その後に記号やかなで始まる物の順に並べています。ブラウザやPDFを開く道具の検索（`Ctrl` ＋ `F`）で、そのままの字を探すのがいちばん早く引けます。", "",
         "| 節 | 何が載っているか |", "|---|---|"]
    for i, (k, title, desc) in enumerate(KINDS, start=2):
        L.append(f"| [{i}. {title}](#{github_slug(f'{i}. {title}')}) | {desc}（{len(by_kind[k])} 個） |")
    L += ["",
          "### 1.2 表の見方", "",
          "| 列 | 意味 |", "|---|---|",
          "| 書いてあること | コードや命令の一部。各巻の表と同じ字 |",
          "| 意味（ふつうの言葉で） | 各巻の表に書いた意味。同じ物が何度か出てくる時は、初めて出てくる所の説明を載せた |",
          "| 初めて出てくる所 | 巻と節の番号。押すとその節に飛ぶ。ほかの巻にも出てくる時は、後ろに 2 つまで並べた |", "",
          '<div class="box memo" markdown="1">', "",
          "この巻は、各巻の表から道具（`kosu/_tools/make_code_index.py`）で作っています。手では直しません。"
          "各巻の表を直したら、道具でこの巻を作り直します。", "", "</div>", ""]
    for i, (k, title, desc) in enumerate(KINDS, start=2):
        items = sorted(by_kind[k], key=lambda e: sort_key(e["code"]))
        L += [f"## {i}. {title}", "", desc, ""]
        if not items:
            L += ["（まだありません）", ""]
            continue
        L += ['<div class="gl gl-code" markdown="1">', "",
              "| 書いてあること | 意味（ふつうの言葉で） | 初めて出てくる所 |", "|---|---|---|"]
        for e in items:
            pl = e["places"]
            where = link(pl[0])
            if len(pl) > 1:
                more = "・".join(link(x) for x in pl[1:3])
                rest = f" ほか {len(pl) - 3} か所" if len(pl) > 3 else ""
                where += f'<br><span class="use">ほかに: {more}{rest}</span>'
            L.append(f"| {e['code']} | {e['mean']} | {where} |")
        L += ["", "</div>", ""]
    L += ['<div class="summary" markdown="1">', "", "この巻のまとめ", "",
          "- 各巻のコードの下の「書いてあることの意味」の表を、種類ごとに集めた",
          "- 意味が分からない時は、ここで引いて、初めて出てくる所のリンクから、くわしい説明を読む",
          "- この巻は道具で作る。各巻の表を直したら、`kosu/_tools/make_code_index.py` で作り直す", "",
          "</div>", "",
          '<div class="nextnav" markdown="1">', "",
          "[← 12 巻 自動の確かめ](./12_テストの書き方と実行.md)", "",
          "[14 巻 やりたいことから探す →](./14_付録_逆引き_やりたいことからコードを探す.md)", "",
          "</div>", ""]
    OUT.write_text("\n".join(L), encoding="utf-8", newline="\n")
    print("作った:", OUT.name, f"（{total} 個）", " ".join(f"{k}:{len(v)}" for k, v in by_kind.items()))
    print("巻ごとの行:", " ".join(f"{v}={n}" for v, n in stats.items()))


if __name__ == "__main__":
    main()
