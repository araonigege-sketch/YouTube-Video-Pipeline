"""By Design With Joe: coloured-pencil pages for the Panama Canal expansion episode (ep15).

One mark at a time, each on its own narration cue (`a_*` = phrase, or seconds after the page starts).
"""
from __future__ import annotations

from channels.by_design_with_joe.hub import _cue, _wave
from channels.by_design_with_joe.pencil import Sheet, bezier, col as _col


def _side_ship(sh, gid, x, y, L, color, t, dur):
    """A small container ship in side view inside <g id=gid>: the hull is drawn, then the bridge and boxes fade in."""
    sh.raw(f'<g id="{gid}">')
    hull = [(x, y - 40), (x + L, y - 40), (x + L - 30, y), (x + 14, y)]
    sh.line(hull + [hull[0]], color, t, dur * 0.5, w=4.2)
    sh.hatch(hull, color, t + dur * 0.5, dur * 0.3, "right", op=0.6, solid=0.3, pen=False)
    b = sh.id("bx")
    sh.raw(f'<g id="{b}" opacity="0"><rect x="{x + 22}" y="{y - 82}" width="{L * 0.18:.0f}" height="42" fill="{_col("graphite")}" '
           f'fill-opacity=".25" stroke="{_col("graphite")}" stroke-width="2.5"/>'
           f'<rect x="{x + L * 0.26:.0f}" y="{y - 74}" width="{L * 0.58:.0f}" height="34" fill="{_col("orange")}" fill-opacity=".35" '
           f'stroke="{_col("orange")}" stroke-width="2.5"/></g></g>')
    sh.show(f"#{b}", t + dur * 0.8, 0.25)


def _water(sh, x, y, w, h, op=.2, color="blue", hidden=False):
    """A block of water whose level can be moved later; returns its id."""
    i = sh.id("wt")
    sh.raw(f'<rect id="{i}" x="{x}" y="{y}" width="{w}" height="{h}" fill="{_col(color)}" fill-opacity="{op}"' + (' opacity="0"' if hidden else "") + "/>")
    return i


def _level(sh, i, y, bottom, t, dur):
    sh.c.tw(f'tl.to("#{i}",{{attr:{{y:{y},height:{bottom - y}}},duration:{dur:.3f},ease:"sine.inOut"}},{t:.3f});')


def _slide(sh, i, x, y, t, dur):
    sh.c.tw(f'tl.to("#{i}",{{x:{x},y:{y},duration:{dur:.3f},ease:"sine.inOut"}},{t:.3f});')


def p_lift(c, s, t0, t1):
    """The canal from the side: sea, steps up, the lake, steps down. A ship climbs, crosses and comes down.
    a_sea, a_up, a_m, a_lake, a_across, a_down."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1601))
    ts, tu, tm, tl, ta, td = _cue(c, s, t0, a_sea=0.3, a_up=2.4, a_m=4, a_lake=6, a_across=8, a_down=9)
    SEA, LAKE = 800, 420
    lx = [(400, SEA), (500, SEA - 127), (600, SEA - 254), (700, LAKE)]
    prof = [(80, SEA + 70), (400, SEA + 70)]
    for (x, y) in lx[1:]:
        prof += [(x - 0, prof[-1][1]), (x, y + 70)]
    for x, y in ((1220, SEA - 254), (1320, SEA - 127), (1420, SEA)):
        prof += [(x, prof[-1][1]), (x, y + 70)]
    prof += [(1840, SEA + 70)]
    sh.line(_wave(80, 400, SEA), "blue", ts, 0.45, w=5)
    sh.line(_wave(1520, 1840, SEA), "blue", ts + 0.5, 0.45, w=5)
    sh.text("sea", 110, SEA + 150, "blue", ts + 1.0, size=62, weight=700)
    sh.text("sea", 1700, SEA + 150, "blue", ts + 1.35, size=62, weight=700)
    sh.line(prof, "graphite", tu - 0.55, 1.1, w=6, amp=0.8)
    g = sh.id("ship")
    _side_ship(sh, g, 150, SEA + 12, 210, "red", ts + 1.7 if ts + 2.6 < tu - .6 else tu + 0.6, 0.7)
    up = max(tu + 1.35, tm - 0.6)
    steps = ((400, -127), (500, -254), (600, -380))
    for k, (x, y) in enumerate(steps):                    # one climb per lock, three locks
        _slide(sh, g, x - 150 + (0 if k < 2 else 120), y, up + 0.62 * k, 0.55)
    sh.lines([[(330, SEA), (330, LAKE)], [(312, SEA), (348, SEA)], [(312, LAKE), (348, LAKE)]], "red", tm, 0.6, w=5)
    sh.text("85 ft", 300, 560, "red", tm + 0.65, size=84, weight=700, anchor="end")
    sh.text("26 metres", 300, 640, "red", tm + 1.15, size=62, weight=700, anchor="end")
    w = _water(sh, 703, LAKE, 517, 70, .26, hidden=True)
    sh.line(_wave(705, 1215, LAKE), "blue", tl - 0.1, 0.55, w=5)
    sh.show(f"#{w}", tl + 0.4, 0.4)
    sh.text("Gatun Lake", 960, 270, "blue", tl + 0.6, size=96, weight=700, anchor="middle")
    _slide(sh, g, 840, -380, ta, 1.0)
    for k, (x, y) in enumerate(((1090, -254), (1190, -127), (1400, 0))):
        _slide(sh, g, x + 0, y, td + 0.5 * k, 0.45)
    sh.finish()


def p_basins(c, s, t0, t1):
    """One lock chamber and its three basins, each lower than the last. Water leaves the chamber step by step, then comes
    back from the lowest basin up. a_chamber, a_basins, a_fall (three pours), a_refill, a_low."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1602))
    tc, tb, tf, tr, tw = _cue(c, s, t0, a_chamber=0.4, a_basins=2, a_fall=4, a_refill=11, a_low=14)
    X0, X1, TOP, BOT = 170, 620, 300, 930
    sh.lines([[(X0, TOP - 40), (X0, BOT)], [(X0, BOT), (X1, BOT)], [(X1, BOT), (X1, TOP - 40)]], "graphite", tc, 0.8, w=8)
    wc = _water(sh, X0 + 4, TOP, X1 - X0 - 8, BOT - TOP, .3)
    sh.text("lock chamber", (X0 + X1) / 2, 205, "graphite", tc + 0.8, size=66, weight=700, anchor="middle")
    g = sh.id("shp")
    _side_ship(sh, g, 260, TOP + 14, 270, "red", tc + 1.55, 0.7)
    B = [(820, 400), (1130, 540), (1440, 680)]            # x, floor-top of each basin's water when full
    H, W = 120, 270
    basins = []
    for k, (x, y) in enumerate(B):
        sh.lines([[(x, y - 30), (x, y + H)], [(x, y + H), (x + W, y + H)], [(x + W, y + H), (x + W, y - 30)]], "teal", tb + 0.62 * k, 0.5, w=7)
        basins.append(_water(sh, x + 4, y + H, W - 8, 0, .42))
    lev = [TOP, TOP + 126, TOP + 252, TOP + 378]
    span = max(1.5, min(2.6, (tr - tf - 0.6) / 3))
    for k, (x, y) in enumerate(B):                        # chamber falls one step, basin k fills
        t = tf + span * k
        sh.arrow((X1 + 14, lev[k + 1] - 40), (x - 14, y + 40), "blue", t, 0.5, bend=0.0, w=6, head=24)
        _level(sh, wc, lev[k + 1], BOT, t + 0.3, span - 0.7)
        _slide(sh, g, 0, lev[k + 1] - TOP, t + 0.3, span - 0.7)
        _level(sh, basins[k], y, y + H, t + 0.3, span - 0.7)
        sh.text(str(k + 1), x + W / 2, y - 60, "blue", t + span - 0.75, size=84, weight=700, anchor="middle")
    q = max(tw, tr + 0.8)
    room = max(0.8, min(1.5, (t1 - q - 0.5) / 3))
    sh.text("back in, lowest first", 1220, 990, "green", tr, size=76, weight=700, anchor="middle")
    for n, k in enumerate((2, 1, 0)):
        x, y = B[k]
        t = q + room * n
        sh.ring(x + W / 2, y - 88, 58, 56, "green", t, 0.35, w=6)
        _level(sh, basins[k], y + H, y + H, t + 0.1, room - 0.2)
        _level(sh, wc, lev[k], BOT, t + 0.1, room - 0.2)
        _slide(sh, g, 0, lev[k] - TOP, t + 0.1, room - 0.2)
    sh.finish()


def p_width(c, s, t0, t1):
    """End-on: a hull 56 m wide against a chamber 55 m wide. a_ship, a_w, a_ch, a_cw."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1603))
    ts, tw, tc, tx = _cue(c, s, t0, a_ship=0.3, a_w=2.4, a_ch=4, a_cw=5)
    def hull(cx, top, w, h):
        a = w / 2
        return [(cx - a, top), (cx - a, top + h * .72), (cx - a * .72, top + h), (cx + a * .72, top + h), (cx + a, top + h * .72), (cx + a, top)]
    k = 11.2                                              # px per metre
    q = hull(500, 520, 56 * k, 300)
    sh.line(q + [q[0]], "blue", ts, 0.9, w=6)
    sh.hatch(q, "blue", ts + 0.9, 0.6, "right", op=0.55, solid=0.28)
    for r in range(3):
        for n in range(8):
            x = 500 - 28 * k + 10 + n * 76
            sh.hatch([(x, 512 - 62 * r), (x, 456 - 62 * r), (x + 70, 456 - 62 * r), (x + 70, 512 - 62 * r)], ("orange", "teal", "red", "ochre")[(r + n) % 4],
                     ts + 1.5 + .025 * (r * 8 + n), 0.12, "up", op=0.6, solid=0.3, spacing=8, pen=False)
    sh.text("Emma Maersk", 500, 250, "blue", ts + 1.5, size=70, weight=700, anchor="middle")
    y = 890
    sh.lines([[(500 - 28 * k, y), (500 + 28 * k, y)], [(500 - 28 * k, y - 18), (500 - 28 * k, y + 18)], [(500 + 28 * k, y - 18), (500 + 28 * k, y + 18)]],
             "blue", tw, 0.4, w=5)
    sh.text("56 m", 500, 1000, "blue", tw + 0.3, size=104, weight=700, anchor="middle")
    X, h = 1400, 55 * k / 2
    for a in (-1, 1):
        p = [(X + a * h, 400), (X + a * h, 840), (X + a * (h + 70), 840), (X + a * (h + 70), 400)]
        sh.line(p + [p[0]], "graphite", tc + (0 if a < 0 else 0.4), 0.38, w=6)
        sh.hatch(p, "graphite", tc + (0.02 if a < 0 else 0.42) + 0.3, 0.3, "up", op=0.45, solid=0.2, pen=False)
    sh.text("new chamber", X, 300, "graphite", tc + 0.8, size=70, weight=700, anchor="middle")
    sh.lines([[(X - h, y), (X + h, y)], [(X - h, y - 18), (X - h, y + 18)], [(X + h, y - 18), (X + h, y + 18)]], "red", tx, 0.35, w=5)
    sh.text("55 m", X, 1000, "red", tx + 0.3, size=104, weight=700, anchor="middle")
    sh.finish()


def p_wedge(c, s, t0, t1):
    """Salt in the locks: sea on the left, three chambers up to the lake. The heavy salt water slides in along the bottom, is
    stirred by a ship, and moves on chamber by chamber. a_sea, a_slide, a_stir, a_next, a_lake."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1604))
    ts, tb, ti, tn, tl = _cue(c, s, t0, a_sea=0.3, a_slide=3, a_stir=6, a_next=9, a_lake=11)
    X = [120, 480, 860, 1240, 1820]
    top = [600, 520, 430, 340]
    flo = [900, 820, 730, 640]
    for k in range(4):                                    # the stage: floors, walls, water
        sh.line([(X[k], flo[k]), (X[k + 1], flo[k]), (X[k + 1], flo[k + 1] if k < 3 else flo[k])], "graphite", t0 + 0.1 + .22 * k, 0.2, w=7)
        _water(sh, X[k], top[k], X[k + 1] - X[k], flo[k] - top[k], .16 if k else .1)
        sh.line([(X[k] + 6, top[k]), (X[k + 1] - 6, top[k])], "blue", t0 + 0.2 + .22 * k, 0.15, w=4, pen=False)
        if k:
            sh.line([(X[k], top[k] - 60), (X[k], flo[k - 1])], "graphite", t0 + 0.3 + .22 * k, 0.15, w=9, pen=False)
    sh.text("sea", 300, 540, "orange", max(ts, t0 + 1.05), size=72, weight=700, anchor="middle")
    sh.text("fresh water", 1050, 260, "blue", max(ts, t0 + 1.05) + 0.6, size=72, weight=700, anchor="middle")
    q = [(X[0], top[0] + 4), (X[1], top[0] + 4), (X[1], flo[0]), (X[0], flo[0])]
    sh.hatch(q, "orange", max(ts, t0 + 1.05) + 1.2, 0.6, "up", op=0.55, solid=0.3)
    def wedge(k, t, h0, h1, d=0.8):
        p = [(X[k] + 8, flo[k] - h0), (X[k + 1] - 8, flo[k] - h1), (X[k + 1] - 8, flo[k]), (X[k] + 8, flo[k])]
        sh.hatch(p, "orange", t, d, "right", op=0.6, solid=0.34)
    wedge(1, tb, 120, 26, 1.1)
    sh.arrow((X[1] + 30, flo[1] + 60), (X[2] - 60, flo[1] + 60), "red", tb + 1.15, 0.5, bend=0.0, w=6)
    sh.text("heavier: slides along the bottom", 520, 1000, "red", tb + 1.7, size=62, weight=700)
    g = sh.id("shp")
    _side_ship(sh, g, X[1] + 40, top[1] + 12, 250, "red", ti, 0.6)
    _slide(sh, g, 380, top[2] - top[1], ti + 0.9, 1.1)
    import math
    for n in range(2):
        cx = X[1] + 130 + 130 * n
        sh.line([(cx + (12 + 4.2 * a) * math.cos(a), flo[1] - 120 + (8 + 2.6 * a) * math.sin(a)) for a in [i * .35 for i in range(24)]], "orange",
                ti + 1.0 + .45 * n, 0.4, w=5, amp=0.6)
    wedge(2, tn, 80, 18, 0.9)
    wedge(3, tl - 0.7, 48, 10, 1.0)
    sh.text("the lake", 1530, 260, "blue", tl + 0.4, size=78, weight=700, anchor="middle")
    sh.finish()


def p_range(c, s, t0, t1):
    """Water per ship in 'equivalent transits': 0.8 for the old locks; 1.0 to 2.4 for the new ones. a_old, a_oldn, a_new, a_lo, a_hi."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1605))
    to, ton, tn, tl, th = _cue(c, s, t0, a_old=0.4, a_oldn=2, a_new=4, a_lo=6, a_hi=7)
    X0, k = 470, 500                                      # px per equivalent transit
    sh.line([(X0, 250), (X0, 900)], "graphite", t0 + 0.1, 0.4, w=5)
    def bar(y, h, a, b, col, t, d, op=.6, solid=.28):
        q = [(X0 + a * k, y), (X0 + b * k, y), (X0 + b * k, y + h), (X0 + a * k, y + h)]
        sh.lines([[q[0], q[1]], [q[1], q[2]], [q[2], q[3]]], col, t, d * .45, w=6)
        sh.hatch(q, col, t + d * .45, d * .55, "right", op=op, solid=solid)
    sh.text("old locks", X0 - 30, 420, "blue", to, size=76, weight=700, anchor="end")
    bar(330, 150, 0, .8, "blue", ton - 0.75, 0.9)
    sh.text("0.8", X0 + .8 * k + 30, 440, "blue", ton + 0.2, size=112, weight=700)
    sh.text("new locks", X0 - 30, 740, "red", tn, size=76, weight=700, anchor="end")
    bar(650, 150, 0, 1.0, "red", tl - 0.75, 0.9)
    sh.text("1.0", X0 + .5 * k, 760, "red", tl + 0.2, size=112, weight=700, anchor="middle")
    q = [(X0 + k, 650), (X0 + 2.4 * k, 650), (X0 + 2.4 * k, 800), (X0 + k, 800)]
    sh.hatch(q, "orange", th - 0.15, 0.5, "right", op=.55, solid=.25)
    sh.lines([[q[0], q[1]], [q[1], q[2]], [q[2], q[3]]], "red", th + 0.36, 0.4, w=6)
    sh.text("up to 2.4", X0 + 1.7 * k, 760, "red", th + 0.8, size=112, weight=700, anchor="middle")
    sh.finish()


def p_tub(c, s, t0, t1):
    """The lake as a tub: 7 in, 10 out, 3 short. a_tub, a_in, a_out, a_gap."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1606))
    tt, ti, to, tg = _cue(c, s, t0, a_tub=0.2, a_in=1.4, a_out=3, a_gap=6)
    X0, X1, T, B = 600, 1320, 440, 830
    sh.line([(X0, T - 60), (X0 + 40, B), (X1 - 40, B), (X1, T - 60)], "graphite", tt, 0.7, w=8)
    p = [(X0 + 6, T), (X1 - 6, T), (X1 - 44, B - 5), (X0 + 44, B - 5)]
    cl, r = sh.id("cl"), sh.id("lv")
    sh.raw(f'<clipPath id="{cl}"><path d="M' + " L".join(f"{x},{y}" for x, y in p) + f' Z"/></clipPath><g clip-path="url(#{cl})">'
           f'<rect id="{r}" x="{X0}" y="{T}" width="{X1 - X0}" height="{B - T}" fill="{_col("blue")}" fill-opacity=".34"/></g>')
    sh.text("Gatun Lake", (X0 + X1) / 2, B - 60, "blue", tt + 0.72, size=78, weight=700, anchor="middle")
    sh.arrow((230, 330), (X0 + 40, 400), "green", ti, 0.55, bend=-0.12, w=12, head=34)
    sh.text("7 in", 210, 290, "green", ti + 0.6, size=116, weight=700)
    sh.arrow((X1 - 20, 770), (1700, 850), "red", to, 0.55, bend=-0.12, w=17, head=42)
    sh.text("10 out", 1420, 740, "red", to + 0.6, size=116, weight=700)
    _level(sh, r, T + 190, B, to + 0.5, max(1.5, tg - to))
    sh.text("million cubic metres a day", 960, 190, "graphite", to + 1.4, size=60, weight=600, anchor="middle")
    sh.text("3 million short, every day", 960, 1000, "red", tg, size=92, weight=700, anchor="middle")
    sh.finish()


def p_indio(c, s, t0, t1):
    """Río Indio, from above, not to scale: a river to the sea, a dam across it, the new lake behind, a tunnel to Gatun Lake.
    a_dam, a_lake, a_vol, a_tunnel, a_len, a_gatun."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1607))
    td, tl, tv, tt, tn, tg = _cue(c, s, t0, a_dam=0.8, a_lake=2, a_vol=4, a_tunnel=6, a_len=8, a_gatun=11)
    sh.line(_wave(80, 1840, 150), "blue", t0 + 0.1, 0.4, w=5)
    sh.text("Caribbean Sea", 1290, 120, "blue", t0 + 0.5, size=52, weight=700)
    river = bezier((420, 160), (520, 330), (400, 470)) + bezier((400, 470), (330, 640), (440, 880))
    sh.line(river, "blue", t0 + 0.12, 0.6, w=8, pen=False)
    sh.text("Río Indio", 130, 290, "blue", t0 + 0.12 if td - t0 < 1.2 else t0 + 0.9, size=60, weight=700, pen=td - t0 >= 1.6)
    sh.line([(300, 470), (520, 480)], "red", td, 0.35, w=18)
    sh.text("dam", 550, 480, "red", td + 0.35, size=76, weight=700)
    lake = [(312, 500), (505, 505), (590, 570), (560, 660), (650, 720), (600, 830), (480, 900), (380, 860), (260, 800), (300, 700), (220, 620), (270, 540)]
    sh.line(lake + [lake[0]], "blue", tl, 0.7, w=5)
    sh.hatch(lake, "blue", tl + 0.7, 0.6, "down", op=.55, solid=.32)
    sh.text("1.25 billion m³", 110, 1010, "blue", tv, size=80, weight=700)
    gat = [(1330, 330), (1500, 270), (1720, 320), (1800, 480), (1700, 640), (1560, 600), (1480, 760), (1340, 720), (1300, 560), (1390, 470)]
    sh.line(gat + [gat[0]], "teal", min(tt - 1.2, tl + 3.0) if tt - 1.2 > tv + 1.2 else tt + 1.0, 0.7, w=6, pen=False)
    sh.hatch(gat, "teal", tg, 0.7, "right", op=.55, solid=.32)
    sh.text("Gatun Lake", 1550, 880, "teal", tg + 0.7, size=78, weight=700, anchor="middle")
    a, b = (640, 700), (1300, 590)
    n = 9
    seg = [[(a[0] + (b[0] - a[0]) * (i + .1) / n, a[1] + (b[1] - a[1]) * (i + .1) / n), (a[0] + (b[0] - a[0]) * (i + .72) / n, a[1] + (b[1] - a[1]) * (i + .72) / n)]
           for i in range(n)]
    sh.lines(seg, "orange", tt, 1.1, w=12)
    sh.text("tunnel", 960, 580, "orange", tt + 1.15, size=76, weight=700, anchor="middle")
    sh.text("8 km, 5 miles", 980, 760, "orange", tn, size=72, weight=700, anchor="middle")
    sh.finish()


def p_marks(c, s, t0, t1):
    """The depth limit as marks on a ship's side: 48, back to 50, then 49 feet. s.marks [{ft, sub, a, color}], s.note {t, a}."""
    from channels.by_design_with_joe.sketches import _at
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1608))
    sh.text(s.get("title", "Depth limit, new locks"), 140, 170, "graphite", t0 + 0.15, size=74, weight=700)
    T = _at(c, s.get("a_hull", 0.9), t0)
    k = 150                                               # px per foot
    fy = lambda ft: 480 + (50 - ft) * -k + 2 * k          # deeper = lower on the hull
    sh.line([(330, 300), (330, 890), (400, 960), (560, 960)], "blue", T, 0.6, w=8)
    sh.lines([[(330, fy(f)), (400, fy(f))] for f in (50, 49, 48)], "graphite", T + 0.62, 0.45, w=6)
    for i, m in enumerate(s["marks"]):
        t = _at(c, m["a"], t0)
        x, y = 560 + 440 * i, fy(m["ft"])
        if i:
            p = 560 + 440 * (i - 1), fy(s["marks"][i - 1]["ft"])
            sh.arrow((p[0] + 235, p[1] - 10), (x - 22, y - 10), "graphite", t - 0.42, 0.4, bend=0.0, w=5)
        else:
            sh.line([(410, y), (x - 25, y)], m["color"], t - 0.32, 0.3, w=5)
        sh.text(f'{m["ft"]} ft', x, y + 14, m["color"], t, size=104, weight=700)
        sh.text(m["sub"], x, y + 82, "graphite", t + 0.5, size=56, weight=600)
    if s.get("note"):
        n = s["note"]
        sh.text(n["t"], 1590, 900, "blue", _at(c, n["a"], t0), size=66, weight=700, anchor="middle")
    sh.finish()


def p_pull(c, s, t0, t1):
    """Two aims pulling apart: 'save water' to the left, 'keep it fresh' to the right. a_save, a_fresh, a_pull."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1609))
    ts, tf, tp = _cue(c, s, t0, a_save=0.2, a_fresh=1.4, a_pull=2.6)
    sh.text("save water", 480, 480, "blue", ts, size=130, weight=700, anchor="middle")
    sh.text("keep it fresh", 1420, 480, "orange", tf, size=130, weight=700, anchor="middle")
    sh.arrow((930, 660), (230, 660), "blue", tp, 0.5, bend=0.0, w=13, head=44)
    sh.arrow((990, 660), (1690, 660), "orange", tp + 0.65, 0.5, bend=0.0, w=13, head=44)
    sh.finish()
