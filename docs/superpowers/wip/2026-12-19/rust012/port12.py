"""Topcoat 0.11 のコードを 0.12 の書き方に直す（決まった形だけ）。

使い方:
    python port12.py file.rs ...        # ファイルを直す
    import port12; port12.port(text)    # 文字列を直す（資料のコードの枠に使う）
"""
import re
import sys

HANDLER_ATTR = re.compile(r"(?m)^[ \t]*#\[(page|route|component|procedure|shard|layout|layer)\b[^\]]*\]")


def snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def add_cx_param(text: str) -> str:
    """#[page]・#[route]・#[component] の関数に、1 番目の引数 `cx: &Cx` を足す。"""
    out = []
    pos = 0
    done = set()
    for m in HANDLER_ATTR.finditer(text):
        # 属性の後ろの、最初の `fn 名前(` を探す
        fm = re.compile(r"(?:pub(?:\([^)]*\))?\s+)?async\s+fn\s+\w+\s*(?:<[^>]*>)?\s*\(").search(text, m.end())
        if not fm or text[m.end():fm.start()].count("\n") > 4:
            continue
        open_paren = fm.end()
        if open_paren in done:
            continue
        done.add(open_paren)
        rest = text[open_paren:]
        stripped = rest.lstrip()
        if re.match(r"(_?cx)\s*:", stripped):
            continue
        out.append(text[pos:open_paren])
        if stripped.startswith(")"):
            out.append("cx: &Cx")
        elif rest.startswith("\n"):
            indent = re.match(r"\n([ \t]*)", rest).group(1)
            out.append("\n" + indent + "cx: &Cx,")
        else:
            out.append("cx: &Cx, ")
        pos = open_paren
    out.append(text[pos:])
    return "".join(out)


COOKIE_ATTR = {"Path": "path", "Domain": "domain", "MaxAge": "max_age", "Expires": "expires"}
COOKIE_FLAG = {"HttpOnly": "http_only", "Secure": "secure", "Partitioned": "partitioned"}


def _fix_cookie_import(inner: str, whole: str) -> str:
    names = [n.strip() for n in inner.split(",") if n.strip() and n.strip() != "cookie"]
    if "Cookie::build" in whole and "Cookie" not in names:
        names.insert(0, "Cookie")
    if "SameSite::" in whole and "SameSite" not in names:
        idx = next((i for i, n in enumerate(names) if n.startswith(("cookies", "time"))), len(names))
        names.insert(idx, "SameSite")
    return ", ".join(names)


def _cookie_macro_text(indent: str, inner: str) -> str:
    body = [s.strip() for s in inner.split(";") if s.strip()]
    name, value = [x.strip() for x in body[0].split("=", 1)]
    calls = []
    for item in body[1:]:
        if "=" in item:
            k, v = [x.strip() for x in item.split("=", 1)]
            if k == "SameSite":
                calls.append(f".same_site(SameSite::{v})")
            else:
                calls.append(f".{COOKIE_ATTR[k]}({v})")
        else:
            calls.append(f".{COOKIE_FLAG[item]}(true)")
    inner = indent + "    "
    lines = [f"Cookie::build(({name}, {value}))"] + [inner + "    " + c for c in calls]
    return "\n".join(lines)


def port(text: str) -> str:
    t = text
    # cookie! { "名前" = 値; 属性; ... } → Cookie::build((名前, 値)).属性(...)
    t = re.sub(r"(?m)^([ \t]*)([^\n]*?)cookie!\s*\{(.*?)\}", lambda m: m.group(1) + m.group(2) + _cookie_macro_text(m.group(1), m.group(3)), t, flags=re.S)
    t = re.sub(r"cookie::\{([^}]*)\}", lambda m: "cookie::{" + _fix_cookie_import(m.group(1), t) + "}", t)
    t = add_cx_param(t)
    # view! の先頭の `cx =>` は要らない（まわりの cx を使う）
    t = re.sub(r"(view!\s*\{\s*\n)[ \t]*cx\s*=>[ \t]*\n", r"\1", t)
    t = re.sub(r"view!\s*\{\s*cx\s*=>\s*", "view! { ", t)
    # 共有の値: app_context → with / context
    t = re.sub(r"\.app_context\(", ".with(", t)
    t = re.sub(r"\bapp_context::<", "context::<", t)
    t = re.sub(r"\bapp_context\(", "context(", t)
    t = re.sub(r"\btry_app_context\b", "try_context", t)
    t = re.sub(r"context::\{([^}]*)\}", lambda m: "context::{" + _fix_ctx_import(m.group(1)) + "}", t)
    # クッキー・セッション・runtime: 拡張のメソッド → layer
    t = t.replace(".cookies()", ".layer(CookieLayer::new())")
    t = t.replace(".runtime()", ".layer(RuntimeLayer::new())")
    t = re.sub(r"\n[ \t]*\.sessions\(SessionConfig::default\(\)\)", "", t)
    t = t.replace("RouterBuilderCookieExt", "CookieLayer")
    t = t.replace("RouterBuilderRuntimeExt", "RuntimeLayer")
    t = re.sub(r"session::\{\s*RouterBuilderSessionExt,\s*SessionConfig\s*\},?\s*\n?", "", t)
    t = re.sub(r",\s*session::\{\s*RouterBuilderSessionExt,\s*SessionConfig\s*\}", "", t)
    t = re.sub(r"session::\{([^}]*)\}", lambda m: "session::{" + ", ".join(n.strip() for n in m.group(1).split(",") if n.strip() and n.strip() not in ("RouterBuilderSessionExt", "SessionConfig")) + "}", t)
    # 道の値: `, error = x)` → ` else x)`
    t = re.sub(r"((?:module|path)_param!\([^)]*?),\s*error\s*=\s*(\w+)\)", r"\1 else \2)", t)
    # path_param::<Type>(cx) → type(cx)
    t = re.sub(r"\bpath_param::<(?:[\w:]+::)?(\w+)>\(", lambda m: snake(m.group(1)) + "(", t)
    # href!(x, Type(v)) / href!(x, mod::Type(v)) → href!(x, type: v)
    t = re.sub(r"(href!\([^,()]+),\s*(?:[\w]+::)*([A-Z]\w*)\(([^()]*(?:\([^()]*\))?[^()]*)\)\)",
               lambda m: f"{m.group(1)}, {snake(m.group(2))}: {m.group(3)})", t)
    # import から path_param を外す（関数ができるので要らない）
    t = re.sub(r",\s*path_param\b(?!!)", "", t)
    t = re.sub(r"\bpath_param,\s*", "", t)
    t = ensure_cx_import(t)
    return t


def _mod_spans(t: str):
    """`mod 名前 {` ... `}` の範囲（入れ子も）を返す。"""
    spans = []
    for m in re.finditer(r"(?m)^[ \t]*(?:pub(?:\([^)]*\))?\s+)?mod\s+\w+\s*\{", t):
        depth = 0
        for i in range(m.end() - 1, len(t)):
            if t[i] == "{":
                depth += 1
            elif t[i] == "}":
                depth -= 1
                if depth == 0:
                    spans.append((m.end(), i))
                    break
    return spans


def _add_cx_to_use(t: str, m: re.Match) -> str:
    inner = m.group(1)
    cm = re.search(r"context::\{([^}]*)\}", inner)
    if cm:
        new_inner = inner.replace(cm.group(0), "context::{Cx, " + cm.group(1).strip() + "}")
    elif re.search(r"\bcontext::(\w+)", inner):
        cm2 = re.search(r"\bcontext::(\w+)", inner)
        new_inner = inner.replace(cm2.group(0), "context::{Cx, " + cm2.group(1) + "}", 1)
    elif "\n" in inner:
        lines = inner.split("\n")
        indent = re.match(r"[ \t]*", lines[1]).group(0) if len(lines) > 1 else "    "
        idx = 2 if lines[1].strip() == "Result," else 1
        lines.insert(idx, indent + "context::Cx,")
        new_inner = "\n".join(lines)
    else:
        new_inner = inner.replace("Result, ", "Result, context::Cx, ", 1) if "Result, " in inner else "context::Cx, " + inner.lstrip()
    return t[:m.start(1)] + new_inner + t[m.end(1):]


def ensure_cx_import(t: str) -> str:
    """cx: &Cx を使っているのに Cx を import していないモジュールがあれば、use topcoat::{ ... } に足す。"""
    if "&Cx" not in t:
        return t
    # 後ろの use から直す（前の位置がずれないように）
    uses = list(re.finditer(r"(?s)use topcoat::\{(.*?)\};", t))
    spans = _mod_spans(t)
    for m in reversed(uses):
        # この use が入っている、いちばん内側の mod
        owner = None
        for s, e in spans:
            if s <= m.start() < e and (owner is None or s > owner[0]):
                owner = (s, e)
        lo, hi = owner if owner else (0, len(t))
        region = t[lo:hi]
        # 内側の mod を除いた範囲で、&Cx と、Cx を持ち込む use を探す
        inner_spans = [(s - lo, e - lo) for s, e in spans if lo <= s and e <= hi and (s, e) != owner]
        own = "".join(ch for i, ch in enumerate(region) if not any(s <= i < e for s, e in inner_spans))
        if "&Cx" not in own:
            continue
        own_uses = re.findall(r"(?s)use [^;]*;", own)
        if any(re.search(r"\bCx\b", u) for u in own_uses):
            continue
        t = _add_cx_to_use(t, m)
    # { } を使わない `use topcoat::router::route;` だけのモジュール
    spans = _mod_spans(t)
    for s, e in reversed(spans):
        region = t[s:e]
        inner = [(a - s, b - s) for a, b in spans if s < a and b <= e and (a, b) != (s, e)]
        own = "".join(ch for i, ch in enumerate(region) if not any(a <= i < b for a, b in inner))
        if "&Cx" not in own or any(re.search(r"\bCx\b", u) for u in re.findall(r"(?s)use [^;]*;", own)):
            continue
        if re.search(r"use super(?:::super)*::\*;", own):
            outside = t[:s] + t[e:]
            if any(re.search(r"\bCx\b", u) for u in re.findall(r"(?s)use [^;]*;", outside)):
                continue
        m = re.search(r"use topcoat::([\w:]+);", region)
        if m:
            t = t[:s + m.start()] + f"use topcoat::{{context::Cx, {m.group(1)}}};" + t[s + m.end():]
    return t


def _fix_ctx_import(inner: str) -> str:
    names = ["context" if n.strip() == "app_context" else n.strip() for n in inner.split(",") if n.strip()]
    seen = []
    for n in names:
        if n not in seen:
            seen.append(n)
    return ", ".join(seen)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        src = open(path, encoding="utf-8").read()
        dst = port(src)
        if dst != src:
            open(path, "w", encoding="utf-8", newline="\n").write(dst)
            print("直した:", path)
