"""By Design With Joe: coloured-pencil pages for the Singapore / Tuas episode (ep14).

One mark at a time, each on its own narration cue (`a_*` = phrase, or seconds after the page starts).
"""
from __future__ import annotations

from channels.by_design_with_joe.hub import _cue, _wave
from channels.by_design_with_joe.pencil import Sheet
from channels.by_design_with_joe.ports import _move
from channels.by_design_with_joe.sketches import _at, _box


def _ship_top(sh, x, y, w, h, color, t, dur=0.35, pen=True):
    """A small ship from above, bow up."""
    q = [(x, y + h), (x, y + 0.28 * h), (x + w / 2, y), (x + w, y + 0.28 * h), (x + w, y + h)]
    sh.line(q + [q[0]], color, t, dur * 0.6, w=3.6, amp=0.7, pen=pen)
    sh.hatch(q, color, t + dur * 0.5, dur * 0.5, "up", op=0.7, solid=0.35, spacing=7, pen=False)


def p_comb(c, s, t0, t1):
    """A straight shoreline with a few ships, then finger piers of the same width with ships down both sides.
    a_flat, a_ships, a_comb, a_ships2, a_end."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1511))
    tf, ts, tc, t2, te = _cue(c, s, t0, a_flat=0.3, a_ships=1.6, a_comb=3, a_ships2=5, a_end=8)
    W, L0, R0, Y = 720, 130, 1070, 800
    # the ruler: straight quay
    sh.line([(L0, Y), (L0 + W, Y)], "graphite", tf, 0.6, w=6)
    sh.hatch([(L0, Y), (L0 + W, Y), (L0 + W, Y + 130), (L0, Y + 130)], "ochre", tf + 0.65, 0.45, "right", op=0.5, solid=0.25)
    sh.text("straight quay", L0 + W / 2, 260, "graphite", ts - 0.1, size=66, weight=700, anchor="middle")
    for k in range(3):                                   # moored alongside: long side on the quay
        x = L0 + 25 + 235 * k
        q = [(x, Y - 12), (x, Y - 62), (x + 150, Y - 62), (x + 200, Y - 37), (x + 150, Y - 12)]
        sh.line(q + [q[0]], "blue", ts + 0.75 + 0.36 * k, 0.2, w=3.8, amp=0.7)
        sh.hatch(q, "blue", ts + 0.95 + 0.36 * k, 0.14, "right", op=0.7, solid=0.35, spacing=7)
    # the comb: four fingers of the same total width
    pts = [(R0, Y)]
    n, fw = 4, 76
    gap = (W - n * fw) / (n - 1)
    for k in range(n):
        x = R0 + k * (fw + gap)
        pts += [(x, Y), (x, Y - 420), (x + fw, Y - 420), (x + fw, Y)]
    pts += [(R0 + W, Y)]
    sh.line(pts, "graphite", tc, 1.9, w=6, amp=0.8)
    sh.hatch(pts + [(R0 + W, Y + 130), (R0, Y + 130)], "ochre", tc + 1.95, 0.6, "up", op=0.5, solid=0.25)
    sh.text("finger piers", R0 + W / 2, 260, "graphite", tc + 2.6, size=66, weight=700, anchor="middle")
    i = 0
    for k in range(n):
        x = R0 + k * (fw + gap)
        for side in (-1, 1):
            if (k == 0 and side < 0) or (k == n - 1 and side > 0):
                pass
            xs = x - 46 if side < 0 else x + fw + 8
            for r in range(2):
                _ship_top(sh, xs, Y - 400 + 200 * r, 38, 176, "blue", t2 + 0.2 * i, 0.19)
                i += 1
    sh.text("same width, far more quay", 960, 1010, "red", te, size=76, weight=700, anchor="middle")
    sh.finish()


def p_trolley(c, s, t0, t1):
    """The double-trolley crane, side view: sea and ship on the right, quay on the left, a platform inside the crane.
    a_main: main trolley ship -> platform; a_plat: platform; a_second: second trolley down to the vehicle; a_veh: vehicle;
    a_one, a_two: 'one job' / 'two jobs'."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1512))
    tm, tp, t2, tv, tj = _cue(c, s, t0, a_main=1.6, a_plat=3.4, a_second=5.6, a_veh=8, a_two=11)
    Q = 900                                              # quay level
    PX, PY = 610, 560                                    # platform
    sh.line([(80, Q), (1180, Q), (1180, 1040)], "graphite", t0 + 0.1, 0.35, w=6)
    sh.line(_wave(1190, 1850, Q + 34), "blue", t0 + 0.1, 0.3, w=4.4, pen=False)
    # crane: legs and boom (drawn fast, it is the stage)
    sh.lines([[(560, Q), (560, 250)], [(1090, Q), (1090, 250)], [(330, 250), (1760, 250)], [(560, 250), (820, 110), (1090, 250)],
              [(820, 110), (1700, 250)]], "teal", t0 + 0.35, 1.0, w=8, amp=0.8)
    # ship
    hull = [(1290, 740), (1770, 740), (1735, Q + 30), (1325, Q + 30)]
    sh.line(hull + [hull[0]], "blue", t0 + 0.4, 0.5, w=5, pen=False)
    sh.hatch(hull, "blue", t0 + 0.8, 0.4, "right", op=0.5, solid=0.28, pen=False)
    for k, col in enumerate(("ochre", "green", "violet")):
        sh.hatch([(1330 + 135 * k, 738), (1330 + 135 * k, 676), (1455 + 135 * k, 676), (1455 + 135 * k, 738)], col, t0 + 1.1 + .06 * k, 0.15,
                 "right", op=0.7, solid=0.4, spacing=7, pen=False)
    # main trolley with a box: out over the ship, then back to the platform
    g1 = f"{sh.gid}main"
    sh.raw(f'<g id="{g1}">')
    sh.rect(1455, 256, 130, 34, "red", tm, 0.3, w=6)
    sh.lines([[(1485, 292), (1485, PY - 66)], [(1555, 292), (1555, PY - 66)]], "red", tm + 0.32, 0.25, w=3.2, amp=0.5)
    _box(sh, 1445, PY - 66, 150, 62, "orange", tm + 0.6, 0.45, ribs=False)
    sh.raw("</g>")
    sh.text("main trolley", 1625, 345, "red", tm + 0.25, size=54, weight=700, pen=False)
    # platform inside the crane
    sh.line([(PX - 50, PY), (1090, PY)], "graphite", tp, 0.5, w=9)
    sh.text("platform", 1115, PY + 14, "graphite", tp + 0.5, size=54, weight=700)
    _move(sh, [g1], -(1520 - 940), 0, tp + 0.2, 1.1)
    # its box is put down on the platform (rope part stays short: lower by the difference)
    g2, g3 = f"{sh.gid}second", f"{sh.gid}load"
    down = Q - 62 - PY + 4
    # the trolley rolls out along the beam, then only the load goes down: the ropes grow with it
    sh.lines([[(388, PY - 70), (388, PY - 66 + down)], [(442, PY - 70), (442, PY - 66 + down)]], "violet", tv + 1.05, 0.7, w=3.2, amp=0.5, pen=False)
    sh.raw(f'<g id="{g2}">')
    sh.rect(640, 256, 110, 34, "violet", t2, 0.3, w=6)
    sh.lines([[(668, 292), (668, PY - 66)], [(722, 292), (722, PY - 66)]], "violet", t2 + 0.32, 0.25, w=3.2, amp=0.5)
    sh.raw("</g>")
    sh.raw(f'<g id="{g3}">')
    _box(sh, 620, PY - 66, 150, 62, "ochre", t2 + 0.6, 0.45, ribs=False)
    sh.raw("</g>")
    sh.text("second trolley", 160, 205, "violet", t2 + 1.05, size=54, weight=700)
    # vehicle under the landside overhang
    vx = 330
    sh.rect(vx - 10, Q - 62, 190, 34, "green", tv, 0.35, w=5)
    for k in range(3):
        sh.ring(vx + 25 + 60 * k, Q - 14, 13, 13, "green", tv + 0.36 + 0.12 * k, 0.11, w=5)
    sh.text("vehicle", 100, Q - 40, "green", tv + 0.72, size=54, weight=700)
    _move(sh, [g2, g3], -(695 - 415), 0, tv + 0.35, 0.7)
    _move(sh, [g3], -(695 - 415), down, tv + 1.1, 0.8)
    sh.text("one job becomes two", 700, 1010, "red", tj, size=78, weight=700, anchor="middle")
    sh.finish()


def p_neck(c, s, t0, t1):
    """The bottleneck: a wide pipe (the cranes) into a pipe as wide as the yard can manage; the flow is the narrower one.
    s.quay, s.yard (moves an hour), s.cranes, s.known (bool: pipes already on the page), a_ship, a_cranes, a_quay, a_yard,
    a_flow, a_time, s.flow, s.time, s.note/a_note."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1513))
    k = 3.1                                              # px per move/hour
    Y = 500
    q, y = s["quay"] * k, s["yard"] * k
    qa, ya = _at(c, s["a_quay"], t0), _at(c, s["a_yard"], t0)
    if s.get("ship"):
        sh.text(s["ship"], 960, 170, "graphite", _at(c, s["a_ship"], t0), size=80, weight=700, anchor="middle")
    x0, xm, x1 = 170, 900, 1500
    # cranes pipe
    top = [(x0, Y - q / 2), (xm, Y - q / 2)]
    bot = [(x0, Y + q / 2), (xm, Y + q / 2)]
    ca = _at(c, s["a_cranes"], t0)
    sh.lines([top, bot], "blue", ca, 0.6, w=7)
    sh.text(s["cranes"], x0 + 20, Y - q / 2 - 28, "blue", ca + 0.65, size=62, weight=700)
    sh.hatch([top[0], top[1], bot[1], bot[0]], "blue", qa - 0.1, 0.55, "right", op=0.42, solid=0.2, pen=False)
    sh.text(f'{s["quay"]} an hour', (x0 + xm) / 2, Y + 28, "blue", qa, size=88, weight=700, anchor="middle")
    # yard pipe
    if y < q:
        jt, jb = [(xm, Y - q / 2), (xm, Y - y / 2)], [(xm, Y + q / 2), (xm, Y + y / 2)]
        sh.lines([jt, jb], "red", ya, 0.25, w=7)
    sh.lines([[(xm, Y - y / 2), (x1, Y - y / 2)], [(xm, Y + y / 2), (x1, Y + y / 2)]], s.get("ycolor", "red"), ya + 0.28, 0.5, w=7)
    sh.text("vehicles and yard", xm + 34, Y - q / 2 - 28, s.get("ycolor", "red"), ya + 0.8, size=62, weight=700)
    yn = _at(c, s.get("a_yardn", s["a_yard"]), t0)
    sh.hatch([(xm, Y - y / 2), (x1, Y - y / 2), (x1, Y + y / 2), (xm, Y + y / 2)], s.get("ycolor", "red"), yn - 0.1 if yn > ya + 1.2 else ya + 1.5,
             0.5, "right", op=0.42, solid=0.2, pen=False)
    sh.text(f'{s["yard"]} an hour', (xm + x1) / 2, Y + 28, s.get("ycolor", "red"), max(yn, ya + 1.55), size=88, weight=700, anchor="middle")
    if not s.get("time"):
        sh.finish()
        return
    ta = _at(c, s["a_time"], t0)
    sh.arrow((x1 + 20, Y), (x1 + 150, Y), "graphite", ta - 0.45, 0.4, bend=0.0, w=6)
    sh.text(s["time"], 960, 850, s.get("tcolor", "red"), ta, size=112, weight=700, anchor="middle")
    if s.get("note"):
        sh.text(s["note"], 960, 975, "graphite", _at(c, s["a_note"], t0), size=70, weight=600, anchor="middle")
    sh.finish()


def p_restack(c, s, t0, t1):
    """Three boxes in a stack, the bottom one is needed; the two above are moved out of the way one by one.
    a_stack, a_need, a_one, a_two, a_end."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1514))
    ts, tn, t1m, t2m, te = _cue(c, s, t0, a_stack=0.6, a_need=2.6, a_one=5, a_two=6, a_end=8)
    X, G, W, H = 420, 880, 420, 180
    sh.line([(160, G), (1760, G)], "graphite", t0 + 0.1, 0.5, w=6)
    _box(sh, X, G - H, W, H, "orange", ts, 0.45)
    g = []
    for k, col in enumerate(("blue", "teal")):
        i = f"{sh.gid}bx{k}"
        g.append(i)
        sh.raw(f'<g id="{i}">')
        _box(sh, X, G - H * (k + 2) - 6 * (k + 1), W, H, col, ts + 0.45 * (k + 1), 0.45)
        sh.raw("</g>")
    sh.arrow((190, G - H / 2), (X - 20, G - H / 2), "red", tn, 0.45, bend=0.0, w=7, head=28)
    sh.text("needed next", 110, G - H / 2 - 40, "red", tn + 0.45, size=62, weight=700)
    _move(sh, [g[1]], 520, 2 * H + 12, t1m, 0.7)
    sh.text("1", 1130, G - H - 40, "teal", t1m + 0.75, size=100, weight=700)
    _move(sh, [g[0]], 980, H + 6, t2m, 0.7)
    sh.text("2", 1590, G - H - 40, "blue", t2m + 0.75, size=100, weight=700)
    sh.text("two extra moves", 1240, 420, "red", te, size=88, weight=700, anchor="middle")
    sh.finish()


def p_forms(c, s, t0, t1):
    """Sixteen forms, then one. a_from, a_to, a_name."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1515))
    tf, tt, tn = _cue(c, s, t0, a_from=0.8, a_to=2.8, a_name=4)

    def form(x, y, w, h, col, t, d, pen=True, n=3):
        sh.rect(x, y, w, h, col, t, d * 0.6, w=4, pen=pen)
        sh.lines([[(x + w * .18, y + h * (0.28 + 0.2 * r)), (x + w * .82, y + h * (0.28 + 0.2 * r))] for r in range(n)], col, t + d * 0.6, d * 0.4,
                 w=3, pen=False, amp=0.6)
    for k in range(16):
        form(140 + 185 * (k % 4), 200 + 190 * (k // 4), 120, 152, "blue", tf + 0.115 * k, 0.11, pen=(k % 2 == 0))
    sh.text("16 forms", 480, 1040, "blue", tf + 1.95, size=80, weight=700, anchor="middle")
    sh.arrow((930, 560), (1190, 560), "graphite", tt - 0.35, 0.35, bend=0.0, w=7, head=30)
    form(1280, 330, 340, 430, "red", tt, 0.7, n=4)
    sh.text(s.get("one", "1 application"), 1450, 880, "red", tt + 0.75, size=84, weight=700, anchor="middle")
    if s.get("name1"):
        sh.text(s["name1"], 1450, 290, "graphite", tn, size=66, weight=700, anchor="middle")
    sh.finish()


def p_jit(c, s, t0, t1):
    """Race and wait, or arrive on time: two voyages to the same berth slot. a_race, a_wait, a_time, a_berth, a_fuel."""
    sh = Sheet(c, t0, t1, seed=s.get("seed", 1516))
    tr, tw, tt, tb, tf = _cue(c, s, t0, a_race=0.6, a_wait=2.2, a_time=4, a_berth=6, a_fuel=8)
    X0, XA, XB = 170, 960, 1560
    Y1, Y2 = 380, 740
    sh.text("race, then wait", X0, Y1 - 90, "red", tr, size=70, weight=700)
    sh.line([(X0, Y1), (XA, Y1)], "red", tr + 0.7, 0.55, w=9)
    zig = [(XA + 40 + 60 * k, Y1 + (24 if k % 2 else -24)) for k in range(9)]
    sh.line([(XA, Y1)] + zig + [(XB, Y1)], "ochre", tw, 0.7, w=6, amp=0.8)
    sh.text("at anchor", (XA + XB) / 2, Y1 - 60, "ochre", tw + 0.72, size=60, weight=700, anchor="middle")
    sh.text("time the arrival", X0, Y2 - 90, "green", tt, size=70, weight=700)
    sh.line([(X0, Y2), ((X0 + XB) / 2, Y2 - 6), (XB, Y2)], "green", tt + 0.95, 1.0, w=9)
    sh.rect(XB, 300, 90, 520, "blue", tb - 0.1, 0.6, w=6)
    sh.text("berth", XB + 118, 500, "blue", tb + 0.5, size=66, weight=700)
    sh.text("ready", XB + 118, 575, "blue", tb + 0.85, size=66, weight=700)
    sh.text("less fuel burned", (X0 + XB) / 2, Y2 + 130, "green", tf, size=76, weight=700, anchor="middle")
    sh.finish()
