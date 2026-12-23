"""By Design With Joe: coloured-pencil pages for the Rotterdam episode (ep10).

Same rules as sketches.py: one mark at a time, each on its own narration cue (`a_*` = phrase, or seconds after the page
starts), so viewers follow the pencil; the page plays through to its end state.
"""
from __future__ import annotations

from channels.by_design_with_joe.pencil import Sheet, arc_pts, bezier
from channels.by_design_with_joe.ports import _move
from channels.by_design_with_joe.sketches import _at, _box, _cargo_ship, _figure, _truck

COLS = ("orange", "teal", "red", "blue", "ochre", "green", "violet")


def _wave(x0, x1, y, amp=6, step=22):
    return [(x0 + step * i, y + (amp if i % 2 else -amp)) for i in range(int((x1 - x0) / step) + 1)]


def _cue(c, s, t0, **d):
    return [_at(c, s.get(k, v), t0) for k, v in d.items()]


def p_dunecut(c, s, t0, t1):
    """Caland's idea, from above: the coast and its dunes, the old winding mouth silting up, then a straight new cut.
    a_old, a_silt, a_cut, a_name."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1001))
    to, ts, tc, tn = _cue(c, s, t0, a_old=1.6, a_silt=3.4, a_cut=5.0, a_name=7.0)
    coast = bezier((640, 60), (560, 520), (700, 1040))
    sh.line(coast, "graphite", t0 + 0.2, 0.8, w=5)
    sh.hatch([(0, 0), *[(x - 6, y) for x, y in coast], (0, 1080)], "blue", t0 + 0.9, 0.7, "left", op=0.22, solid=0.12, spacing=15)
    sh.text("North Sea", 180, 300, "blue", t0 + 1.1, size=72, weight=700, pen=False)
    dune = [(x + 14, y) for x, y in coast] + [(x + 130, y) for x, y in reversed(coast)]
    sh.hatch(dune, "ochre", t0 + 1.0, 0.6, "down", op=0.5, solid=0.25, pen=False)
    sh.text("dunes", 790, 150, "brown", t0 + 1.3, size=54, weight=700, pen=False)
    city = (1560, 470)
    sh.ring(*city, 26, 26, "red", t0 + 0.9, 0.3, w=6)
    sh.text("Rotterdam", 1600, 455, "red", t0 + 1.25, size=70, weight=700, pen=False)
    up = bezier((1534, 484), (1250, 640), (1130, 720), 20) + bezier((1130, 720), (1000, 800), (900, 860), 14)[1:] + \
        bezier((900, 860), (800, 930), (668, 905), 14)[1:]
    sh.line(up, "teal", to, 1.2, w=16, op=0.55)
    sh.text("old route", 1010, 905, "teal", to + 1.25, size=54, weight=700)
    for k, (x, y) in enumerate(((760, 912), (850, 890), (930, 835))):
        sh.hatch([(x - 34, y + 20), (x - 20, y - 18), (x + 30, y - 20), (x + 36, y + 18)], "brown", ts + 0.28 * k, 0.26, "right",
                 op=0.8, solid=0.5, spacing=6)
    sh.text("silting up", 640, 790, "brown", ts + 0.9, size=60, weight=700)
    cut = [(1530, 466), (1300, 452), (1000, 432), (612, 408)]
    sh.line(cut, "blue", tc, 1.4, w=20, amp=0.6, op=0.8)
    sh.text(s.get("cut", "New Waterway"), 860, 380, "blue", tn, size=84, weight=700)
    if s.get("year"):
        sh.text(s["year"], 1330, 380, "graphite", tn + 0.9, size=62, weight=600)
    sh.finish()


def p_west(c, s, t0, t1):
    """The port moving toward the sea: city on the right, sea on the left, one basin block per era, each on its cue.
    s.blocks [{t, y, a, color}] from the city outward; s.end {t, a}."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1011))
    X0, X1, Y = 330, 1790, 560
    sh.line([(X1, Y), (1400, Y + 10), (1000, Y - 6), (X0, Y + 4)], "blue", t0 + 0.2, 0.9, w=20, op=0.5, amp=0.8)
    sh.hatch([(0, 180), (X0 - 40, 180), (X0 - 10, 560), (X0 - 40, 960), (0, 960)], "blue", t0 + 0.9, 0.5, "left", op=0.25, solid=0.13, spacing=14)
    sh.text("North Sea", 60, 260, "blue", t0 + 1.2, size=58, weight=700, pen=False)
    bl = s["blocks"]
    n = len(bl)
    w = (X1 - X0 - 20) / n
    for k, b in enumerate(bl):
        ta = _at(c, b["a"], t0)
        x = X1 - w * (k + 1) + 14
        bw, col = w - 28, b.get("color", COLS[k % 7])
        up = k % 2 == 0
        y0, y1 = (Y - 210, Y - 34) if up else (Y + 34, Y + 210)
        q = [(x, y1), (x, y0), (x + bw, y0), (x + bw, y1)] if up else [(x, y0), (x, y1), (x + bw, y1), (x + bw, y0)]
        sh.line(q, col, ta, 0.55, w=4.6)
        sh.hatch(q, col, ta + 0.55, 0.45, "left", op=0.5, solid=0.2)
        ty = y0 - 72 if up else y1 + 66
        sh.text(b["t"], x + bw / 2, ty, col, ta + 1.0, size=b.get("size", 58), weight=700, anchor="middle")
        if b.get("y"):
            sh.text(b["y"], x + bw / 2, ty + 48, "graphite", ta + 1.45, size=42, weight=600, anchor="middle")
    if s.get("end"):
        te = _at(c, s["end"]["a"], t0)
        sh.arrow((X1 - 20, 960), (X0 + 10, 960), "red", te, 0.8, bend=0.0, w=5, head=26)
        sh.text(s["end"]["t"], (X0 + X1) / 2, 930, "red", te + 0.8, size=68, weight=700, anchor="middle")
    sh.finish()


def p_draught(c, s, t0, t1):
    """Why weight needs depth. Left: a rowing boat, friends climb in, it sits lower. Right: a ship, containers go on, it
    sinks to its marks. a_boat, a_friends, a_low, a_ship, a_load, a_word."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1021))
    tb, tf, tl, tsh, tld, tw = _cue(c, s, t0, a_boat=0.3, a_friends=2, a_low=3.6, a_ship=5, a_load=6.4, a_word=9)
    W = 600
    # boat group (moves down when loaded)
    sh.raw(f'<g id="{sh.gid}boat">')
    bx = 260
    hull = [(bx, W - 70), (bx + 60, W + 10), (bx + 330, W + 10), (bx + 400, W - 70)]
    sh.line(hull + [hull[0]], "brown", tb, 0.8, w=5)
    sh.hatch(hull, "brown", tb + 0.8, 0.4, "right", op=0.5, solid=0.25)
    _figure(sh, bx + 90, W - 40, "graphite", tb + 1.2, h=150)
    for k in range(3):
        _figure(sh, bx + 165 + 66 * k, W - 40, ("red", "teal", "violet")[k], tf + 0.45 * k, h=150)
    sh.raw("</g>")
    sh.line(_wave(120, 860, W), "blue", tb + 0.1, 0.6, w=4.4, pen=False)
    sh.hatch([(120, W), (860, W), (860, W + 330), (120, W + 330)], "blue", tb + 0.4, 0.7, "down", op=0.2, solid=0.14, spacing=14, pen=False)
    _move(sh, [f"{sh.gid}boat"], 0, 46, tl, 0.9)
    sh.text("lower", 200, W + 130, "red", tl + 0.5, size=66, weight=700)
    # ship group
    sx, L = 1010, 700
    sh.raw(f'<g id="{sh.gid}ship">')
    sh.line([(sx, W - 90), (sx + L, W - 90), (sx + L - 50, W + 70), (sx + 28, W + 70), (sx, W - 90)], "blue", tsh, 0.8, w=5)
    sh.hatch([(sx, W - 90), (sx + L, W - 90), (sx + L - 50, W + 70), (sx + 28, W + 70)], "blue", tsh + 0.8, 0.45, "right", op=0.5, solid=0.28)
    sh.rect(sx + 24, W - 250, 78, 160, "graphite", tsh + 1.25, 0.4, w=4)
    for r in range(3):
        for k in range(8):
            x, y = sx + 126 + 66 * k, W - 90 - 44 * (r + 1)
            q = [(x, y + 42), (x, y), (x + 62, y), (x + 62, y + 42)]
            sh.hatch(q, COLS[(k * 3 + r) % 7], tld + 0.085 * (r * 8 + k), 0.16, "up", op=0.7, solid=0.4, spacing=7, pen=(k % 2 == 0))
    sh.raw("</g>")
    sh.line(_wave(940, 1800, W), "blue", tsh + 0.1, 0.6, w=4.4, pen=False)
    sh.hatch([(940, W), (1800, W), (1800, W + 330), (940, W + 330)], "blue", tsh + 0.4, 0.7, "down", op=0.2, solid=0.14, spacing=14, pen=False)
    _move(sh, [f"{sh.gid}ship"], 0, 92, tld + 0.4, 2.2)
    dy = W + 162
    sh.lines([[(sx + L + 20, W), (sx + L + 20, dy)], [(sx + L + 2, W + 4), (sx + L + 38, W + 4)], [(sx + L + 2, dy), (sx + L + 38, dy)]],
             "red", tw, 0.6, w=5)
    sh.text("draught", sx + L - 210, dy + 100, "red", tw + 0.65, size=84, weight=700)
    sh.finish()


def p_land(c, s, t0, t1):
    """New land in cross-section: sea to the old seabed, its depth, a dredger spraying, sand rising above sea level.
    a_sea, a_ship, a_sand, a_up."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1031))
    ts, tsp, tsa, tup = _cue(c, s, t0, a_sea=0.3, a_ship=3, a_sand=4.5, a_up=7)
    sea, bed, top = 470, 860, 356                              # 17 m = 390 px, 5 m = 114 px (same scale)
    sh.line(_wave(140, 1780, sea), "blue", t0 + 0.2, 0.7, w=4.6)
    sh.line([(140, bed), (700, bed + 10), (1200, bed - 6), (1780, bed)], "brown", t0 + 0.95, 0.6, w=5.5)
    sh.hatch([(140, sea), (1780, sea), (1780, bed), (140, bed)], "blue", t0 + 1.55, 0.6, "down", op=0.2, solid=0.15, spacing=14, pen=False)
    sh.hatch([(140, bed), (1780, bed), (1780, bed + 70), (140, bed + 70)], "brown", t0 + 1.55, 0.5, "right", op=0.5, solid=0.25)
    sh.lines([[(230, sea + 8), (230, bed - 8)], [(212, sea + 8), (248, sea + 8)], [(212, bed - 8), (248, bed - 8)]], "red", ts, 0.6, w=5)
    sh.text("17 m deep", 268, 640, "red", ts + 0.65, size=76, weight=700)
    # dredger with its sand jet
    dx = 420
    sh.line([(dx, sea - 60), (dx + 300, sea - 60), (dx + 270, sea + 14), (dx + 24, sea + 14), (dx, sea - 60)], "orange", tsp, 0.6, w=5)
    sh.hatch([(dx, sea - 60), (dx + 300, sea - 60), (dx + 270, sea + 14), (dx + 24, sea + 14)], "orange", tsp + 0.6, 0.3, "right", op=0.6, solid=0.3)
    sh.rect(dx + 26, sea - 142, 70, 82, "graphite", tsp + 0.9, 0.3, w=4)
    sh.line(bezier((dx + 298, sea - 70), (dx + 430, sea - 330), (dx + 640, sea - 60)), "ochre", tsp + 1.25, 0.5, w=13, op=0.75)
    sand = [(900, bed), (980, top + 60), (1030, top), (1700, top), (1740, bed)]
    sh.hatch(sand, "ochre", tsa, max(1.2, tup - tsa), "up", op=0.75, solid=0.5, spacing=8)
    sh.line([(900, bed), (980, top + 60), (1030, top), (1700, top), (1740, bed)], "brown", tup + 0.05, 0.6, w=5)
    sh.lines([[(1450, sea), (1450, top)], [(1432, sea), (1468, sea)], [(1432, top), (1468, top)]], "green", tup + 0.7, 0.4, w=5)
    sh.text("+5 m", 1486, top + 84, "green", tup + 1.15, size=80, weight=700)
    sh.finish()


def p_split(c, s, t0, t1):
    """Ten equal boxes, coloured in by group on cue: s.groups [{n, t, color, a}], s.title, s.shape box|coin."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1041))
    if s.get("title"):
        sh.text(s["title"], 150, 170, "graphite", t0 + 0.15, size=70, weight=700)
    N, w, g = s.get("n", 10), 142, 18
    X, Y = 960 - (N * w + (N - 1) * g) / 2, 430
    coin = s.get("shape") == "coin"
    td = t0 + s.get("draw", 0.9)
    for k in range(N):
        x = X + k * (w + g)
        if coin:
            sh.ring(x + w / 2, Y + 75, 66, 66, "graphite", td + 0.13 * k, 0.12, w=4)
        else:
            sh.line([(x, Y), (x + w, Y), (x + w, Y + 150), (x, Y + 150), (x, Y)], "graphite", td + 0.13 * k, 0.12, w=4)
    i = 0
    for gk, gr in enumerate(s["groups"]):
        ta, col = _at(c, gr["a"], t0), gr.get("color", COLS[gk])
        for k in range(gr["n"]):
            x = X + (i + k) * (w + g)
            q = arc_pts(x + w / 2, Y + 75, 62, 62, 0, 6.283, 30) if coin else [(x + 4, Y + 146), (x + 4, Y + 4), (x + w - 4, Y + 4), (x + w - 4, Y + 146)]
            sh.hatch(q, col, ta + 0.2 * k, 0.19, "up", op=0.8, solid=0.42, spacing=7)
        xa, xb = X + i * (w + g), X + (i + gr["n"]) * (w + g) - g
        te = ta + 0.2 * gr["n"] + 0.05
        sh.line([(xa + 6, Y + 186), (xa + 6, Y + 208), (xb - 6, Y + 208), (xb - 6, Y + 186)], col, te, 0.3, w=4.4)
        sh.text(gr["t"], (xa + xb) / 2, Y + 300, col, te + 0.32, size=gr.get("size", 74), weight=700, anchor="middle")
        i += gr["n"]
    sh.finish()


def p_queue(c, s, t0, t1):
    """One truck carries one long box (or two short); one barge carries rows of them; a line of trucks is crossed off.
    a_truck, a_one, a_two, a_barge, a_off."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1051))
    tt, t1_, t2, tb, tof = _cue(c, s, t0, a_truck=0.3, a_one=1.6, a_two=3.2, a_barge=5, a_off=8)
    # the truck: chassis and cab, then its load
    sh.line([(190, 330), (640, 330)], "graphite", tt, 0.35, w=8)
    cab = [(655, 344), (655, 220), (735, 220), (776, 280), (776, 344)]
    sh.line(cab + [cab[0]], "teal", tt + 0.35, 0.45, w=4.6)
    for wx in (250, 330, 590, 715):
        sh.ring(wx, 356, 25, 25, "graphite", tt + 0.8 + (wx - 250) / 2200, 0.13, w=5)
    _box(sh, 196, 206, 440, 116, "red", t1_, 0.9)
    sh.text("1 forty-footer", 860, 260, "red", t1_ + 0.95, size=64, weight=700)
    sh.text("or 2 twenty-footers", 860, 345, "orange", t2, size=64, weight=700)
    sh.line([(416, 200), (416, 328)], "orange", t2 + 0.9, 0.2, w=9)
    # the barge
    hull = [(150, 720), (1500, 720), (1580, 700), (1540, 800), (180, 800)]
    sh.line(hull + [hull[0]], "blue", tb, 0.7, w=5)
    sh.hatch(hull, "blue", tb + 0.7, 0.4, "right", op=0.55, solid=0.3)
    sh.rect(176, 610, 116, 108, "graphite", tb + 1.1, 0.3, w=4)
    for r in range(3):
        for k in range(12):
            x, y = 316 + 97 * k, 720 - 58 * (r + 1)
            sh.hatch([(x, y + 55), (x, y), (x + 92, y), (x + 92, y + 55)], COLS[(k * 3 + r * 2) % 7], tb + 1.4 + 0.045 * (r * 12 + k), 0.13,
                     "up", op=0.75, solid=0.42, spacing=8, pen=(k % 3 == 0))
    sh.line(_wave(100, 1820, 806), "blue", tb + 0.2, 0.5, w=4, pen=False)
    sh.text("dozens, sometimes hundreds", 316, 510, "blue", tb + 3.1, size=70, weight=700)
    for k in range(14):
        x = 130 + 122 * k
        sh.line([(x, 960), (x, 912), (x + 66, 912), (x + 66, 960), (x, 960)], "graphite", tof - 1.0 + 0.07 * k, 0.06, w=3.6, pen=(k % 4 == 0))
        sh.line([(x + 70, 960), (x + 70, 926), (x + 92, 926), (x + 98, 960), (x + 70, 960)], "graphite", tof - 0.96 + 0.07 * k, 0.05, w=3.2, pen=False)
    sh.line([(110, 990), (900, 930), (1840, 890)], "red", tof + 0.1, 0.8, w=9)
    sh.finish()


def _node(sh, x, y, text, color, t, size=46, w=None, h=96):
    from channels.by_design_with_joe.pencil import text_width
    w = w or text_width(text, size, 700) + 56
    q = [(x - w / 2, y + h / 2), (x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2)]
    sh.line(q + [q[0]], color, t, 0.35, w=4.4)
    sh.hatch(q, color, t + 0.35, 0.2, "right", op=0.35, solid=0.16)
    sh.text(text, x, y + size * 0.32, "graphite", t + 0.55, size=size, weight=700, anchor="middle", dur=0.3)
    return w


def p_web(c, s, t0, t1):
    """A shared system in the middle, each party drawn and joined to it on its own cue.
    s.centre {t, a, color}, s.nodes [{t, a, color}], s.join (cue) = lines to the centre drawn then (else with each node)."""
    import math
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1061))
    cx, cy = 960, 545
    n = len(s["nodes"])
    pos = [(cx + 640 * math.cos(a), cy + 370 * math.sin(a)) for a in (-math.pi / 2 + 2 * math.pi * (k + s.get("turn", 0)) / n for k in range(n))]
    ce = s["centre"]
    tc = _at(c, ce["a"], t0)
    col = ce.get("color", "blue")
    sh.ring(cx, cy, 200, 96, col, tc, 0.5, w=6)
    sh.text(ce["t"], cx, cy + 28, col, tc + 0.55, size=ce.get("size", 92), weight=700, anchor="middle")
    tj = _at(c, s["join"], t0) if "join" in s else None
    for k, nd in enumerate(s["nodes"]):
        ta = _at(c, nd["a"], t0)
        x, y = pos[k]
        nw = _node(sh, x, y, nd["t"], nd.get("color", COLS[k % 7]), ta, size=nd.get("size", 48))
        dx, dy = x - cx, y - cy
        u = 1 / math.hypot(dx / 208, dy / 104)
        v = 1 - min((nw / 2 + 10) / max(1, abs(dx)), 58 / max(1, abs(dy)))
        sh.line([(cx + dx * u, cy + dy * u), (cx + dx * max(v, u + 0.08), cy + dy * max(v, u + 0.08))], "graphite",
                (tj + 0.28 * k) if tj else ta + 0.9, 0.25, w=5)
    sh.finish()


def p_fan(c, s, t0, t1):
    """One big shipment into a Dutch distribution centre, many small loads out. a_big, a_dc, a_out; s.out [names]."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1071))
    tb, td, to = _cue(c, s, t0, a_big=0.3, a_dc=2, a_out=4)
    _cargo_ship(sh, 110, 640, 470, "blue", tb, 1.5)
    sh.text(s.get("big", "one big shipment"), 345, 770, "blue", tb + 1.75, size=54, weight=700, anchor="middle")
    sh.arrow((600, 580), (740, 580), "graphite", td - 0.1, 0.3, bend=0, w=5)
    roof = [(770, 660), (770, 480), (940, 390), (1110, 480), (1110, 660)]
    sh.line(roof + [roof[0]], "orange", td + 0.25, 0.7, w=5.4)
    sh.hatch(roof, "orange", td + 0.95, 0.4, "up", op=0.45, solid=0.2)
    sh.text(s.get("dc", "Dutch distribution centre"), 940, 770, "orange", td + 1.4, size=54, weight=700, anchor="middle")
    out = s["out"]
    for k, nm in enumerate(out):
        y = 540 + (k - (len(out) - 1) / 2) * 190
        ta = to + 0.62 * k
        sh.arrow((1130, 560), (1400, y), "green", ta, 0.3, bend=0.05 * (1 if k < len(out) / 2 else -1), w=4.6, head=18)
        _box(sh, 1424, y - 32, 100, 58, COLS[k % 7], ta + 0.3, 0.2, ribs=False, door=False)
        sh.text(nm, 1548, y + 18, "graphite", ta + 0.42, size=54, weight=700, dur=0.2)
    sh.finish()


def p_effect(c, s, t0, t1):
    """The Rotterdam effect: China to Austria through the Netherlands, written into the Dutch books twice.
    a_from, a_in, a_out, a_name (optional)."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1081))
    ta, ti, to = _cue(c, s, t0, a_from=0.3, a_in=2, a_out=4)
    for x, nm, col, t in ((330, "China", "red", ta), (960, "Netherlands", "orange", ta + 1.0), (1590, "Austria", "violet", ta + 2.0)):
        sh.ring(x, 430, 190, 112, col, t, 0.45, w=5.5)
        sh.text(nm, x, 452, col, t + 0.48, size=70, weight=700, anchor="middle", dur=0.4)
    sh.arrow((530, 430), (756, 430), "graphite", ti, 0.4, bend=0, w=6, head=24)
    book = [(690, 640), (690, 920), (1230, 920), (1230, 640)]
    sh.line(book + [book[0]], "graphite", ti + 0.45, 0.45, w=4.4)
    sh.text("Dutch trade figures", 700, 990, "graphite", ti + 1.5, size=54, weight=700, dur=0.5)
    sh.text("+ import", 740, 745, "green", ti + 0.95, size=82, weight=700)
    sh.arrow((1164, 430), (1390, 430), "graphite", to, 0.4, bend=0, w=6, head=24)
    sh.text("+ export", 740, 860, "green", to + 0.45, size=82, weight=700)
    if "a_name" in s:
        sh.text("The Rotterdam effect", 960, 190, "red", _at(c, s["a_name"], t0), size=110, weight=700, anchor="middle")
    sh.finish()


def p_coins(c, s, t0, t1):
    """Two one-euro coins, a slice of each coloured in on cue. s.coins [{t, cents, color, a, ra}], s.title."""
    import math
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1091))
    if s.get("title"):
        sh.text(s["title"], 960, 150, "graphite", t0 + 0.1, size=64, weight=700, anchor="middle")
    for k, co in enumerate(s["coins"]):
        cx, cy, R = 520 + 880 * k, 500, 225
        ta, tr = _at(c, co["a"], t0), _at(c, co["ra"], t0)
        sh.ring(cx, cy, R, R, "ochre", ta, 0.55, w=7)
        sh.ring(cx, cy, R - 24, R - 24, "ochre", ta + 0.6, 0.45, w=3.4)
        sh.text(co["t"], cx, 850, "graphite", ta + 1.1, size=60, weight=700, anchor="middle")
        a1 = -math.pi / 2 + 2 * math.pi * co["cents"] / 100
        pie = [(cx, cy)] + arc_pts(cx, cy, R - 26, R - 26, -math.pi / 2, a1, 60)
        sh.line(pie + [(cx, cy)], co.get("color", "green"), tr - 0.35, 0.35, w=5)
        sh.hatch(pie, co.get("color", "green"), tr, 0.6, "up", op=0.8, solid=0.42, spacing=7)
        sh.text(f"{co['cents']} cents", cx, 965, co.get("color", "green"), tr + 0.62, size=104, weight=700, anchor="middle")
    sh.finish()


def p_low(c, s, t0, t1):
    """A barge on a river that drops: water falls, the keel nears the bed, boxes come off, a second and third barge follow.
    a_barge, a_drop, a_scrape, a_less, a_more."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1101))
    tb, td, tsc, tl, tm = _cue(c, s, t0, a_barge=0.3, a_drop=3, a_scrape=4.5, a_less=6, a_more=8)
    g = sh.gid
    W, bed, drop = 430, 790, 170
    sh.line([(90, bed), (500, bed + 16), (1100, bed - 4), (1830, bed + 8)], "brown", t0 + 0.15, 0.5, w=6)
    sh.hatch([(90, bed + 6), (1830, bed + 6), (1830, bed + 86), (90, bed + 86)], "brown", t0 + 0.65, 0.4, "right", op=0.5, solid=0.28)
    sh.raw(f'<clipPath id="{g}wc"><rect id="{g}wr" x="60" y="{W}" width="1800" height="{bed - W}"/></clipPath>'
           f'<rect x="90" y="{W}" width="1740" height="{bed - W}" fill="#2C5FB0" fill-opacity=".2" clip-path="url(#{g}wc)"/>'
           f'<g id="{g}surf">')
    sh.line(_wave(90, 1830, W), "blue", t0 + 0.3, 0.5, w=5, pen=False)
    sh.raw(f'</g><g id="{g}bg">')
    x0, L = 330, 1120
    hull = [(x0, W - 60), (x0 + L, W - 60), (x0 + L + 60, W - 74), (x0 + L + 20, W + 130), (x0 + 24, W + 130)]
    sh.line(hull + [hull[0]], "teal", tb, 0.7, w=5.4)
    sh.hatch(hull, "teal", tb + 0.7, 0.35, "right", op=0.55, solid=0.34)
    sh.rect(x0 + 20, W - 176, 110, 114, "graphite", tb + 1.05, 0.3, w=4.4)
    boxes = []
    for r in range(2):
        for k in range(9):
            x, y = x0 + 158 + 102 * k, W - 60 - 62 * (r + 1)
            gid = sh.id("bx")
            sh.raw(f'<g id="{gid}">')
            sh.hatch([(x, y + 58), (x, y), (x + 96, y), (x + 96, y + 58)], COLS[(k * 3 + r * 2) % 7], tb + 1.4 + 0.05 * (r * 9 + k), 0.14, "up",
                     op=0.75, solid=0.42, spacing=8, pen=(k % 3 == 0))
            sh.raw("</g>")
            boxes.append((r, k, gid))
    sh.raw("</g>")
    c.tw(f'tl.to("#{g}wr",{{attr:{{y:{W + drop},height:{bed - W - drop}}},duration:1.4,ease:"sine.inOut"}},{td:.3f});')
    _move(sh, [f"{g}surf", f"{g}bg"], 0, drop, td, 1.4)
    kx = x0 + L / 2
    zz = sh.line([(kx - 460 + 40 * k, bed + (14 if k % 2 else -16)) for k in range(24)], "red", tsc, 0.6, w=8, amp=0.5)
    sh.dim(f"#{zz}", tl + 0.7, 0.0)
    k = 0
    for r, kk, gid in boxes:
        if r == 1 or kk % 3 == 1:
            c.tw(f'tl.to("#{gid}",{{y:-150,opacity:0,duration:0.45,ease:"power2.in"}},{tl + 0.06 * k:.3f});')
            k += 1
    c.tw(f'tl.to("#{g}bg",{{y:{drop - 40},duration:0.9,ease:"sine.inOut"}},{tl + 0.6:.3f});')
    sh.text(s.get("less", "less cargo"), 1240, 240, "red", tl + 0.2, size=84, weight=700)
    for k in range(3):
        x = 330 + 440 * k
        sh.line([(x, 950), (x + 300, 950), (x + 284, 1000), (x + 14, 1000), (x, 950)], "teal", tm + 0.45 * k, 0.28, w=4.6)
        sh.hatch([(x + 60, 948), (x + 60, 922), (x + 280, 922), (x + 280, 948)], COLS[k], tm + 0.45 * k + 0.28, 0.15, "right", op=0.7, solid=0.4)
    sh.finish()


def p_porthos(c, s, t0, t1):
    """CO2 from port factories, by pipe under the sea, into an empty gas field. a_fac, a_pipe, a_field, a_store."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1111))
    tf, tp, tg, tq = _cue(c, s, t0, a_fac=0.3, a_pipe=2, a_field=4, a_store=7)
    sh.line([(1830, 420), (1190, 420), (1110, 520), (90, 545)], "brown", t0 + 0.15, 0.6, w=5.5)
    sh.line(_wave(90, 1180, 430), "blue", t0 + 0.75, 0.4, w=4.6)
    sh.hatch([(90, 430), (1180, 430), (1110, 520), (90, 545)], "blue", t0 + 1.1, 0.4, "left", op=0.3, solid=0.18, pen=False)
    for k, (x, h) in enumerate(((1300, 150), (1470, 210), (1640, 170))):
        sh.line([(x, 418), (x, 418 - h), (x + 40, 418 - h), (x + 40, 340), (x + 130, 340), (x + 130, 418)], "graphite", tf + 0.4 * k, 0.38, w=5)
    sh.text("CO₂", 1500, 130, "red", tf + 1.25, size=84, weight=700)
    pipe = [(1400, 424), (1380, 560), (1180, 610), (700, 625), (500, 640), (470, 740)]
    sh.line(pipe, "red", tp, 1.3, w=12, amp=0.6)
    field = arc_pts(470, 850, 330, 92, 0, 6.283, 50)
    sh.line(field, "graphite", tg, 0.7, w=5)
    sh.text("empty gas field", 850, 870, "graphite", tg + 0.75, size=70, weight=700)
    sh.hatch(field, "red", tq - 0.9, 1.4, "up", op=0.6, solid=0.32)
    sh.text("2.5 million tonnes a year", 850, 965, "red", tq + 0.55, size=70, weight=700)
    sh.finish()


def p_updown(c, s, t0, t1):
    """Two arrows, one falling and one rising, each on its cue. s.items [{t, v, up, a, color, ra}]"""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1121))
    if s.get("title"):
        sh.text(s["title"], 960, 160, "graphite", t0 + 0.1, size=66, weight=700, anchor="middle")
    n = len(s["items"])
    for k, it in enumerate(s["items"]):
        x = 960 + (k - (n - 1) / 2) * 820
        ta, tr = _at(c, it["a"], t0), _at(c, it["ra"], t0)
        col = it.get("color", "green" if it["up"] else "red")
        sh.text(it["t"], x, 300, "graphite", ta, size=62, weight=700, anchor="middle")
        y0, y1 = (760, 400) if it["up"] else (400, 760)
        d = 1 if it["up"] else -1
        body = [(x - 62, y0), (x - 62, y1 + 100 * d), (x - 130, y1 + 100 * d), (x, y1 - 20 * d), (x + 130, y1 + 100 * d), (x + 62, y1 + 100 * d), (x + 62, y0)]
        sh.line(body + [body[0]], col, tr - 0.5, 0.5, w=5.4)
        sh.hatch(body, col, tr + 0.02, 0.45, "up" if it["up"] else "down", op=0.7, solid=0.35)
        sh.text(it["v"], x, 930, col, tr + 0.5, size=130, weight=700, anchor="middle")
    sh.finish()
