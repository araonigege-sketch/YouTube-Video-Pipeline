"""By Design With Joe: coloured-pencil pages for the container-port episode (ep5).

Same rules as sketches.py: each page is drawn on the narration's cues (`a_*` = phrase or seconds after the page
starts) and plays through to its end state. Boxes that move (restow, rehandles) are SVG groups slid with GSAP, their
handwritten labels slid with them.
"""
from __future__ import annotations

from channels.by_design_with_joe.pencil import Sheet
from channels.by_design_with_joe.sketches import _at, _box


def _gbox(sh, x, y, w, h, color, t, dur=1.2, label=None, lcol="graphite", size=40):
    """A container drawn inside its own group so it can be moved later; returns the ids to move (box + label)."""
    gid = sh.id("g")
    sh.raw(f'<g id="{gid}">')
    _box(sh, x, y, w, h, color, t, dur)
    sh.raw("</g>")
    ids = [gid]
    if label:
        tid, _ = sh.text(label, x + w / 2, y + h / 2 + size * 0.34, lcol, t + dur * 0.8, size=size, weight=700, anchor="middle")
        ids.append(tid)
    return ids


def _move(sh, ids, x, y, t, dur=1.0):
    """Slide a moved box to offset (x, y) from where it was drawn (offsets are absolute, not cumulative)."""
    for i in ids:
        sh.c.tw(f'tl.to("#{i}",{{x:{x},y:{y},duration:{dur:.3f},ease:"power2.inOut"}},{t:.3f});')


def _zone_label(sh, text, sub, y0, y1, color, t):
    """A bracket down the right edge of a zone with its name and a short note."""
    x = 1540
    sh.lines([[(x, y0), (x + 24, y0)], [(x + 24, y0), (x + 24, y1)], [(x + 24, y1), (x, y1)]], color, t, 0.5, w=4.4)
    ym = (y0 + y1) / 2
    sh.text(text, x + 50, ym + 6, color, t + 0.4, size=60, weight=700)
    if sub:
        sh.text(sub, x + 58, ym + 56, "graphite", t + 0.9, size=36, weight=600)


def p_zones(c, s, t0, t1):
    """A container terminal from above, built zone by zone: the quay (ship + cranes), the yard (stack blocks) and the
    landside (gate, road, rail). Anchors: a_quay, a_yard, a_land, optional a_path (our box's route, drawn as an arrow)."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 501))
    tq, ty, tl_ = (_at(c, s.get(k, d), t0) for k, d in (("a_quay", 1.0), ("a_yard", 4.0), ("a_land", 7.0)))
    # water and the ship alongside
    sh.hatch([(120, 150), (1500, 150), (1500, 330), (120, 330)], "blue", t0 + 0.2, 0.9, "right", op=0.35, solid=0.12)
    hull = [(300, 210), (1330, 210), (1420, 250), (1330, 290), (300, 290), (300, 210)]
    sh.line(hull, "graphite", tq, 0.9, w=4.6)
    for k in range(14):
        x = 330 + k * 66
        colr = ("orange", "teal", "brown", "blue", "red")[k % 5]
        sh.hatch([(x, 282), (x, 218), (x + 58, 218), (x + 58, 282)], colr, tq + 0.6 + k * 0.05, 0.3, "up", op=0.5, solid=0.3, pen=False)
    sh.line([(120, 345), (1500, 345)], "graphite", tq + 0.4, 0.6, w=6)        # the quay wall
    for x in (430, 690, 950, 1210):                                                # ship-to-shore cranes, from above
        sh.rect(x - 16, 176, 32, 236, "red", tq + 1.2 + (x - 430) / 2600, 0.5, w=4)
    _zone_label(sh, "QUAY", "ships tie up", 150, 410, "red", tq + 0.2)
    # the yard: blocks of stacks
    for r, y in enumerate((470, 610)):
        for k in range(6):
            x = 150 + k * 225
            colr = ("orange", "teal", "brown", "blue", "ochre", "violet")[(k + r * 2) % 6]
            sh.rect(x, y, 200, 110, "graphite", ty + 0.1 + (k + r * 6) * 0.07, 0.35, w=3.2, pen=k % 2 == 0)
            sh.hatch([(x, y + 110), (x, y), (x + 200, y), (x + 200, y + 110)], colr, ty + 0.35 + (k + r * 6) * 0.07, 0.3, "up",
                     op=0.45, solid=0.25, pen=False)
    _zone_label(sh, "YARD", "containers wait", 460, 730, "orange", ty + 0.3)
    # the landside: gate, road and rail
    sh.line([(120, 860), (1500, 860)], "graphite", tl_, 0.6, w=4)
    sh.line([(120, 930), (1500, 930)], "graphite", tl_ + 0.3, 0.6, w=4)
    for k in range(5):                                                             # gate lanes
        x = 240 + k * 70
        sh.rect(x, 820, 18, 150, "teal", tl_ + 0.6 + k * 0.08, 0.3, w=3.4, pen=False)
    sh.text("gate", 330, 805, "teal", tl_ + 0.9, size=40, weight=700, anchor="middle")
    for x in (720, 980):                                                           # trucks on the road
        sh.rect(x, 872, 160, 46, "orange", tl_ + 1.0, 0.3, w=3.4, pen=False)
    sh.lines([[(620, 990), (1500, 990)], [(620, 1012), (1500, 1012)]], "brown", tl_ + 0.8, 0.6, w=3)   # rail
    for k in range(6):
        x = 800 + k * 112
        sh.rect(x, 978, 100, 26, "blue", tl_ + 1.2 + k * 0.05, 0.2, w=3, pen=False)
    sh.text("rail", 700, 1050, "brown", tl_ + 1.2, size=40, weight=700, anchor="middle")
    _zone_label(sh, "LANDSIDE", "trucks + trains", 790, 1030, "teal", tl_ + 0.3)
    if s.get("a_path"):
        tp = _at(c, s["a_path"], t0)
        sh.arrow((760, 250), (520, 530), "red", tp, 0.8, bend=0.12, w=5)
        sh.arrow((520, 600), (360, 840), "red", tp + 1.0, 0.8, bend=0.12, w=5)
    sh.finish()


def p_bay(c, s, t0, t1):
    """A container's address. Top: the ship from the side, cut into bays; one bay lit. Below: that bay's cross-section,
    rows across and tiers high, on deck and in the hold; one row, one tier, then our box where they cross.
    Anchors: a_bay, a_row, a_tier, a_ours; s.address (the label for our box)."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 517))
    # the ship from the side
    hull = [(160, 250), (1700, 250), (1760, 300), (1690, 370), (230, 370), (160, 250)]
    sh.line(hull, "graphite", t0 + 0.2, 1.0, w=4.6)
    sh.rect(1440, 140, 90, 110, "graphite", t0 + 0.9, 0.4, w=4)                  # the bridge
    nb = 20
    bx0, bw = 220, 60
    sh.lines([[(bx0 + k * bw, 170), (bx0 + k * bw, 250)] for k in range(nb + 1) if bx0 + k * bw < 1430], "grey", t0 + 1.2, 0.8, w=2.6)
    sh.line([(bx0, 170), (1420, 170)], "grey", t0 + 1.9, 0.3, w=2.6)
    tb = _at(c, s.get("a_bay", 2.0), t0)
    kb = 9
    sh.hatch([(bx0 + kb * bw, 250), (bx0 + kb * bw, 170), (bx0 + (kb + 1) * bw, 170), (bx0 + (kb + 1) * bw, 250)], "orange", tb, 0.5,
             "up", op=0.6, solid=0.4)
    sh.text("BAY", 160, 120, "orange", tb + 0.3, size=60, weight=700)
    sh.text("how far along, front to back", 300, 118, "graphite", tb + 0.6, size=40, weight=600)
    sh.arrow((bx0 + kb * bw + 30, 380), (bx0 + kb * bw + 30, 440), "orange", tb + 0.6, 0.4, bend=0, w=4, head=16)
    # that bay in cross-section: 9 rows on deck x 4 tiers, 7 rows in the hold x 4 tiers
    cw, chh = 74, 56
    X0 = 960 - 4.5 * cw
    deck = 760
    hull2 = [(X0 - 40, deck - 4), (X0 - 40, deck + 70), (X0 + cw, deck + 4 * chh + 40), (X0 + 8 * cw, deck + 4 * chh + 40),
             (X0 + 9 * cw + 40, deck + 70), (X0 + 9 * cw + 40, deck - 4)]
    sh.line(hull2, "graphite", tb + 1.0, 0.9, w=4.6)
    sh.line([(X0 - 40, deck), (X0 + 9 * cw + 40, deck)], "brown", tb + 1.7, 0.4, w=7)     # hatch covers
    grid = []
    for k in range(10):
        grid.append([(X0 + k * cw, deck - 4 * chh - 8), (X0 + k * cw, deck - 8)])
    for j in range(5):
        grid.append([(X0, deck - 8 - j * chh), (X0 + 9 * cw, deck - 8 - j * chh)])
    for k in range(1, 9):
        grid.append([(X0 + k * cw, deck + 8), (X0 + k * cw, deck + 8 + 4 * chh)])
    for j in range(5):
        grid.append([(X0 + cw, deck + 8 + j * chh), (X0 + 8 * cw, deck + 8 + j * chh)])
    sh.lines(grid, "grey", tb + 1.9, 1.2, w=2.4)
    sh.text("on deck", X0 - 70, deck - 2 * chh, "grey", tb + 2.6, size=36, weight=600, anchor="end")
    sh.text("in the hold", X0 - 70, deck + 2 * chh + 30, "grey", tb + 2.8, size=36, weight=600, anchor="end")
    tr = _at(c, s.get("a_row", tb + 5.0), t0)
    kr = 6
    sh.hatch([(X0 + kr * cw, deck - 8), (X0 + kr * cw, deck - 8 - 4 * chh), (X0 + (kr + 1) * cw, deck - 8 - 4 * chh), (X0 + (kr + 1) * cw, deck - 8)],
             "teal", tr, 0.5, "up", op=0.55, solid=0.3)
    sh.text("ROW", X0 + 9 * cw + 90, deck - 3 * chh, "teal", tr + 0.3, size=60, weight=700)
    sh.text("how far across", X0 + 9 * cw + 90, deck - 3 * chh + 48, "graphite", tr + 0.6, size=38, weight=600)
    tt = _at(c, s.get("a_tier", tr + 3.0), t0)
    kt = 2
    yt = deck - 8 - (kt + 1) * chh
    sh.hatch([(X0, yt + chh), (X0, yt), (X0 + 9 * cw, yt), (X0 + 9 * cw, yt + chh)], "violet", tt, 0.6, "right", op=0.45, solid=0.25)
    sh.text("TIER", X0 + 9 * cw + 90, deck - chh + 10, "violet", tt + 0.3, size=60, weight=700)
    sh.text("how high", X0 + 9 * cw + 90, deck - chh + 58, "graphite", tt + 0.6, size=38, weight=600)
    to = _at(c, s.get("a_ours", tt + 3.0), t0)
    ox, oy = X0 + kr * cw, yt
    sh.hatch([(ox, oy + chh), (ox, oy), (ox + cw, oy), (ox + cw, oy + chh)], "orange", to, 0.4, "up", op=0.8, solid=0.6)
    sh.ring(ox + cw / 2, oy + chh / 2, cw * 0.9, chh * 0.95, "red", to + 0.3, 0.6, w=5)
    sh.text(s.get("address", "our sofas"), 300, 560, "red", to + 0.7, size=52, weight=700, rot=-2)
    sh.arrow((520, 575), (ox - 10, oy + chh / 2), "red", to + 1.3, 0.6, bend=-0.15, w=4)
    sh.finish()


def p_restow(c, s, t0, t1):
    """A restow, side view of one stack in a hold: the hatch cover comes off, the two boxes for the next port are lifted
    out of the way, ours comes out, theirs go back. Anchors: a_hatch, a_trap, a_move, a_ours, a_back, a_name."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 523))
    L, R, top, bot = 760, 1160, 540, 1010
    sh.lines([[(L, top), (L, bot)], [(L, bot), (R, bot)], [(R, bot), (R, top)]], "graphite", t0 + 0.2, 0.9, w=5)
    sh.lines([[(120, top), (L, top)], [(R, top), (1800, top)]], "graphite", t0 + 0.9, 0.6, w=5)
    sh.text("the hold", R + 30, bot - 20, "grey", t0 + 1.1, size=40, weight=600)
    w, h = 300, 140
    x = L + (R - L - w) / 2
    ours = _gbox(sh, x, bot - 10 - h, w, h, "orange", t0 + 1.0, 1.1, "THIS PORT", size=38)
    mid = _gbox(sh, x, bot - 20 - 2 * h, w, h, "blue", t0 + 1.6, 1.1, "NEXT PORT", lcol="graphite", size=38)
    upp = _gbox(sh, x, bot - 30 - 3 * h, w, h, "teal", t0 + 2.2, 1.1, "NEXT PORT", lcol="graphite", size=38)
    hid = sh.id("g")
    sh.raw(f'<g id="{hid}">')
    sh.rect(L - 30, top - 38, R - L + 60, 34, "brown", t0 + 0.8, 0.5, w=4.4)
    sh.hatch([(L - 30, top - 4), (L - 30, top - 38), (R + 30, top - 38), (R + 30, top - 4)], "brown", t0 + 1.3, 0.4, "right", op=0.6, solid=0.4)
    sh.raw("</g>")
    tid, _ = sh.text("hatch cover", 960, top - 60, "brown", t0 + 1.5, size=40, weight=700, anchor="middle")
    hc = [hid, tid]
    th = _at(c, s.get("a_hatch", 3.0), t0)
    _move(sh, hc, 620, -260, th, 1.2)
    tt = _at(c, s.get("a_trap", th + 3.0), t0)
    trap = sh.ring(960, bot - 10 - h / 2, w / 2 + 40, h / 2 + 30, "red", tt, 0.6, w=5)
    tm = _at(c, s.get("a_move", tt + 3.0), t0)
    _move(sh, upp, -620, -220, tm, 1.1)
    _move(sh, mid, -620, -40, tm + 1.0, 1.1)
    to = _at(c, s.get("a_ours", tm + 2.4), t0)
    _move(sh, ours, 620, -280, to, 1.1)
    sh.dim(f"#{trap}", to, 0, 0.3)
    tb = _at(c, s.get("a_back", to + 1.4), t0)
    _move(sh, mid, 0, 0, tb, 1.0)
    _move(sh, upp, 0, 2 * h + 20, tb + 0.9, 1.0)   # the top box ends up at the bottom
    tn = _at(c, s.get("a_name", tb + 2.0), t0)
    sh.text("RESTOW", 180, 220, "red", tn, size=110, weight=700, rot=-2)
    sh.text("extra moves = time + money", 186, 300, "graphite", tn + 0.7, size=48, weight=600, rot=-1)
    sh.finish()


def p_stack(c, s, t0, t1):
    """Rehandles: our box at the bottom of a stack of four under a yard crane; the truck comes; the three on top are
    moved aside one by one (counted); 'pure waste'. Anchors: a_bottom, a_truck, a_move, a_waste, a_name."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 531))
    G = 960
    sh.line([(100, G), (1820, G)], "graphite", t0 + 0.1, 0.6, w=5)
    w, h = 380, 130
    x = 780
    tb = _at(c, s.get("a_bottom", 1.0), t0)
    ours = _gbox(sh, x, G - h, w, h, "orange", tb, 1.0, "OUR SOFAS", size=40)
    others = []
    for k, colr in enumerate(("teal", "brown", "blue")):
        others.append(_gbox(sh, x, G - (k + 2) * h - (k + 1) * 6, w, h, colr, tb + 0.9 + k * 0.6, 0.9))
    # the yard crane straddling the stack
    sh.lines([[(700, G), (700, 300)], [(1240, G), (1240, 300)], [(660, 300), (1280, 300)]], "red", tb + 2.6, 0.9, w=6)
    sh.text("yard crane", 1270, 280, "red", tb + 3.3, size=40, weight=700)
    tt = _at(c, s.get("a_truck", tb + 5.0), t0)
    tk = sh.id("g")
    sh.raw(f'<g id="{tk}">')
    sh.lines([[(1400, G - 30), (1760, G - 30)]], "graphite", tt, 0.4, w=5)
    cab = [(1770, G - 6), (1770, G - 120), (1830, G - 120), (1860, G - 60), (1860, G - 6)]
    sh.line(cab, "red", tt + 0.3, 0.5, w=4.4)
    sh.raw("</g>")
    sh.text("truck waiting", 1580, G + 60, "graphite", tt + 0.6, size=40, weight=600, anchor="middle")
    tm = _at(c, s.get("a_move", tt + 2.5), t0)
    # top three go, one at a time, to the stack on the left: their landing order rebuilds a stack there
    for k, ids in enumerate(reversed(others)):
        ti = tm + k * 1.3
        land_y = G - (k + 1) * h - k * 6          # landing slot k on the left
        orig_y = G - (4 - k) * h - (3 - k) * 6
        _move(sh, ids, -600, land_y - orig_y, ti, 1.0)
        sh.text(str(k + 1), 120, land_y + h / 2 + 24, "red", ti + 1.0, size=72, weight=700, anchor="middle")
    tw = _at(c, s.get("a_waste", tm + 4.5), t0)
    sh.text("3 extra moves", 1290, 520, "red", tw, size=58, weight=700, rot=-2)
    sh.text("pure waste", 1300, 590, "red", tw + 0.6, size=58, weight=700, rot=-2)
    tn = _at(c, s.get("a_name", tw + 2.0), t0)
    sh.text("REHANDLES", 140, 200, "graphite", tn, size=96, weight=700)
    sh.text("(or reshuffles)", 160, 262, "grey", tn + 0.8, size=48, weight=600)
    sh.finish()


def p_fees(c, s, t0, t1):
    """Demurrage vs detention as two meters on one timeline: free time (green), then the daily charge (red) for a box
    left in the terminal, and for one taken out but not returned empty. Anchors: a_free, a_meter, a_dem, a_det, a_day."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 541))
    X0, X1, XF = 420, 1760, 900
    tf = _at(c, s.get("a_free", 1.0), t0)
    ys = (430, 760)
    for y in ys:
        sh.line([(X0, y), (X1, y)], "graphite", tf - 0.6, 0.6, w=4)
    sh.hatch([(X0, ys[0] + 30), (X0, ys[0] - 30), (XF, ys[0] - 30), (XF, ys[0] + 30)], "green", tf, 0.8, "right", op=0.5, solid=0.25)
    sh.hatch([(X0, ys[1] + 30), (X0, ys[1] - 30), (XF + 160, ys[1] - 30), (XF + 160, ys[1] + 30)], "green", tf + 0.3, 0.8, "right", op=0.5, solid=0.25)
    sh.text("free time", (X0 + XF) / 2, ys[0] - 52, "green", tf + 0.6, size=48, weight=700, anchor="middle")
    sh.text("box in the", 120, ys[0] - 10, "graphite", tf - 0.3, size=44, weight=700)
    sh.text("terminal", 120, ys[0] + 40, "graphite", tf - 0.1, size=44, weight=700)
    sh.text("box out, not", 120, ys[1] - 10, "graphite", tf - 0.1, size=44, weight=700)
    sh.text("back empty", 120, ys[1] + 40, "graphite", tf + 0.1, size=44, weight=700)
    tm = _at(c, s.get("a_meter", tf + 2.5), t0)
    sh.line([(XF, ys[0] - 80), (XF, ys[1] + 80)], "red", tm, 0.5, w=3)
    sh.text("the meter starts", XF, ys[1] + 130, "red", tm + 0.4, size=40, weight=600, anchor="middle")
    td = _at(c, s.get("a_dem", tm + 2.0), t0)
    sh.hatch([(XF, ys[0] + 30), (XF, ys[0] - 30), (X1, ys[0] - 30), (X1, ys[0] + 30)], "red", td, 1.4, "right", op=0.55, solid=0.3)
    sh.text("DEMURRAGE", (XF + X1) / 2, ys[0] - 52, "red", td + 0.5, size=64, weight=700, anchor="middle")
    te = _at(c, s.get("a_det", td + 3.0), t0)
    sh.hatch([(XF + 160, ys[1] + 30), (XF + 160, ys[1] - 30), (X1, ys[1] - 30), (X1, ys[1] + 30)], "red", te, 1.4, "right", op=0.55, solid=0.3)
    sh.text("DETENTION", (XF + 160 + X1) / 2, ys[1] - 52, "red", te + 0.5, size=64, weight=700, anchor="middle")
    ty = _at(c, s.get("a_day", te + 3.0), t0)
    for k in range(9):
        x = XF + 60 + k * 90
        sh.line([(x, ys[0] + 42), (x, ys[0] + 62)], "red", ty + k * 0.06, 0.1, w=3, pen=False)
    sh.text("per container, per day", 1100, 960, "graphite", ty + 0.3, size=56, weight=700, anchor="middle", rot=-1.5)
    sh.finish()


def p_lives(c, s, t0, t1):
    """Ep6: a ship's two lifespans on one age axis (0-30 years). Physical life: a long blue bar that fades out between
    20 and 30 years. Economic life: a green bar that can stop earlier, ended by a red 'scrapped' mark.
    Anchors: a_phys, a_econ, a_gap; s.econ_end (years, default 16)."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 601))
    X0, X1, Y = 360, 1720, 860
    yr = (X1 - X0) / 30
    sh.text("A ship’s two lifespans", 160, 170, "graphite", t0 + 0.2, size=76, weight=700)
    sh.line([(X0, Y), (X1, Y)], "graphite", t0 + 0.8, 0.7, w=4)
    for k in range(0, 31, 5):
        x = X0 + k * yr
        sh.line([(x, Y - 12), (x, Y + 12)], "graphite", t0 + 1.0 + k * 0.02, 0.1, w=3, pen=False)
        sh.text(str(k), x, Y + 66, "grey", t0 + 1.1 + k * 0.02, size=44, weight=600, anchor="middle", pen=False)
    sh.text("years", X1 + 20, Y + 66, "grey", t0 + 1.8, size=40, weight=600)
    tp = _at(c, s.get("a_phys", 1.5), t0)
    yp = 420
    sh.text("Physical life", 160, yp - 70, "blue", tp, size=58, weight=700)
    sh.hatch([(X0, yp + 50), (X0, yp - 50), (X0 + 20 * yr, yp - 50), (X0 + 20 * yr, yp + 50)], "blue", tp + 0.3, 1.6, "right", op=0.55, solid=0.3)
    sh.hatch([(X0 + 20 * yr, yp + 50), (X0 + 20 * yr, yp - 50), (X0 + 30 * yr, yp - 50), (X0 + 30 * yr, yp + 50)], "blue", tp + 1.9, 1.0, "right",
             op=0.25, solid=0.1, spacing=16)
    sh.text("floating, sailing, carrying cargo", X0 + 10, yp + 110, "graphite", tp + 1.2, size=40, weight=600)
    sh.text("~20–30 yrs", X0 + 25 * yr, yp - 70, "blue", tp + 2.6, size=46, weight=700, anchor="middle")
    te = _at(c, s.get("a_econ", tp + 5), t0)
    ye = 650
    end = s.get("econ_end", 16)
    sh.text("Economic life", 160, ye - 70, "green", te, size=58, weight=700)
    sh.hatch([(X0, ye + 50), (X0, ye - 50), (X0 + end * yr, ye - 50), (X0 + end * yr, ye + 50)], "green", te + 0.3, 1.3, "right", op=0.55, solid=0.3)
    sh.text("making money", X0 + 10, ye + 110, "graphite", te + 1.0, size=40, weight=600)
    tg = _at(c, s.get("a_gap", te + 4), t0)
    xe = X0 + end * yr
    sh.line([(xe, ye - 90), (xe, ye + 90)], "red", tg, 0.4, w=6)
    sh.text("?", xe + 30, ye + 20, "red", tg + 0.4, size=90, weight=700)
    sh.arrow((xe + 20, ye - 120), (X0 + 26 * yr, yp + 70), "red", tg + 0.8, 0.7, bend=-0.15, w=4)
    sh.text("they don’t always end together", 980, 1010, "red", tg + 1.4, size=52, weight=700, anchor="middle", rot=-1.5)
    sh.finish()
