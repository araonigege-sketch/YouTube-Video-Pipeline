"""By Design With Joe: coloured-pencil pages for the China ports episode (ep11).

Same rules as sketches.py and hub.py: one mark at a time, each on its own narration cue (`a*` = phrase, or seconds after
the page starts), so viewers follow the pencil; the page plays through to its end state.
"""
from __future__ import annotations

import math

from channels.by_design_with_joe.pencil import Sheet
from channels.by_design_with_joe.sketches import _at


def p_tree(c, s, t0, t1):
    """Who owns or pays what: labelled boxes joined by arrows, each drawn on its own cue.
    s.title, s.nodes {id: {t, sub, x, y, w, color, a}} (x, y = centre), s.edges [{f, to, t, a, color, ta, dx, dy}]
    (t = a figure written beside the arrow at ta), s.cross [{x, y, r, a}] = a red cross."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1201))
    if s.get("title"):
        _, (l, b, w) = sh.text(s["title"], 140, 150, "graphite", t0 + 0.2, size=66, weight=700)
        sh.underline(l, l + w, 172, "graphite", t0 + 0.8)
    N = s["nodes"]
    box = {}
    for k, n in N.items():
        ta, col = _at(c, n["a"], t0), n.get("color", "graphite")
        size = n.get("size", 54)
        w = n.get("w") or max(260, len(n["t"]) * size * 0.52 + 70)
        h = n.get("h", 170 if n.get("sub") else 130)
        x, y = n["x"], n["y"]
        box[k] = (x, y, w, h)
        sh.rect(x - w / 2, y - h / 2, w, h, col, ta, 0.55, w=4.6)
        sh.hatch([(x - w / 2, y + h / 2), (x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2)], col, ta + 0.45, 0.4, "up",
                 op=0.3, solid=0.13)
        sh.text(n["t"], x, y + (0 if n.get("sub") else size * 0.33), "graphite", ta + 0.3, size=size, weight=700, anchor="middle")
        if n.get("sub"):
            sh.text(n["sub"], x, y + 52, col, _at(c, n["suba"], t0) if "suba" in n else ta + 0.6, size=42, weight=600, anchor="middle")
    for e in s.get("edges", []):
        (x0, y0, w0, h0), (x1, y1, w1, h1) = box[e["f"]], box[e["to"]]
        dx, dy = x1 - x0, y1 - y0
        u = min((w0 / 2 + 14) / max(1, abs(dx)), (h0 / 2 + 14) / max(1, abs(dy)))
        v = 1 - min((w1 / 2 + 16) / max(1, abs(dx)), (h1 / 2 + 16) / max(1, abs(dy)))
        p, q = (x0 + dx * u, y0 + dy * u), (x0 + dx * v, y0 + dy * v)
        te, col = _at(c, e["a"], t0), e.get("color", "graphite")
        sh.arrow(p, q, col, te, 0.45, bend=e.get("bend", 0.0), w=5, head=22)
        if e.get("t"):
            sh.text(e["t"], (p[0] + q[0]) / 2 + e.get("dx", 30), (p[1] + q[1]) / 2 + e.get("dy", 0), col,
                    _at(c, e["ta"], t0) if "ta" in e else te + 0.4, size=e.get("size", 78), weight=700, anchor=e.get("anchor", "start"))
    for k in s.get("cross", []):
        r, tk = k.get("r", 60), _at(c, k["a"], t0)
        sh.lines([[(k["x"] - r, k["y"] - r), (k["x"] + r, k["y"] + r)], [(k["x"] + r, k["y"] - r), (k["x"] - r, k["y"] + r)]], "red", tk, 0.45, w=9)
    for n in s.get("notes", []):
        sh.text(n["t"], n["x"], n["y"], n.get("color", "red"), _at(c, n["a"], t0), size=n.get("size", 60), weight=700,
                anchor=n.get("anchor", "middle"), rot=n.get("rot", 0))
    sh.finish()


def p_dates(c, s, t0, t1):
    """A pencil time line, year by year. s.years [first, last], s.points [{y, t, sub, color, a, up}], s.title."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1211))
    a, b = s["years"]
    X0, X1, Y = 240, 1680, 560
    if s.get("title"):
        sh.text(s["title"], 140, 150, "graphite", t0 + 0.2, size=66, weight=700)
    sh.line([(X0 - 70, Y), (X1 + 90, Y)], "graphite", t0 + 0.2, 0.7, w=5)
    fx = lambda y: X0 + (X1 - X0) * (y - a) / (b - a)
    sh.lines([[(fx(y), Y - 12), (fx(y), Y + 12)] for y in range(a, b + 1)], "graphite", t0 + 0.7, 0.5, w=3.5)
    for p in s["points"]:
        ta, col, up = _at(c, p["a"], t0), p.get("color", "red"), p.get("up", True)
        x, d = fx(p["y"]), -1 if up else 1
        sh.ring(x, Y, 17, 17, col, ta, 0.3, w=7)
        sh.line([(x, Y + d * 24), (x, Y + d * 120)], col, ta + 0.25, 0.25, w=4)
        y0 = Y - 215 if up else Y + 185
        an = p.get("anchor", "middle")
        sh.text(str(p.get("yt", p["y"])), x, y0, col, ta + 0.4, size=84, weight=700, anchor=an)
        sh.text(p["t"], x, y0 + 62, "graphite", ta + 0.75, size=52, weight=600, anchor=an)
    sh.finish()
