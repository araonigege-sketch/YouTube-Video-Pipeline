"""Typography for every on-screen text (owner 2026-12-18: smart/curly quotes and apostrophes for all texts in the videos).

curly(text)        straight ' and " (and their HTML entities) → ‘ ’ “ ”
curly_html(page)   the same for the text nodes of a built page, leaving tags, attributes, <script> and <style> alone
"""
from __future__ import annotations

import re

_ENT = {"&#x27;": "'", "&#39;": "'", "&apos;": "'", "&quot;": '"', "&#34;": '"', "&#x22;": '"'}
_OPEN_BEFORE = set(" \t\n\r([{—–-/\u00a0“‘") | {""}


def curly(s: str) -> str:
    for k, v in _ENT.items():
        s = s.replace(k, v)
    out = []
    for i, ch in enumerate(s):
        prev = s[i - 1] if i else ""
        nxt = s[i + 1] if i + 1 < len(s) else ""
        if ch == "'":
            if prev in _OPEN_BEFORE and not (nxt.isdigit() and re.match(r"'\d\ds\b|'\d\d\b", s[i:i + 4])):
                out.append("‘")            # opening single quote
            else:
                out.append("’")            # apostrophe, closing quote, or '90s
        elif ch == '"':
            out.append("“" if prev in _OPEN_BEFORE else "”")
        else:
            out.append(ch)
    return "".join(out)


_SKIP = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<[^>]*>)", re.S | re.I)


def curly_html(page: str) -> str:
    parts = _SKIP.split(page)
    for k in range(0, len(parts), 2):          # even indexes are text between tags
        if "'" in parts[k] or '"' in parts[k] or "&#" in parts[k] or "&quot;" in parts[k] or "&apos;" in parts[k]:
            parts[k] = curly(parts[k])
    return "".join(parts)


if __name__ == "__main__":
    for t in ["Barcelona's \"economic levers\"", "the '90s", "'Real Madrid is not for sale'", "don&#x27;t", "&quot;Mes que&quot;"]:
        print(t, "→", curly(t))
