"""Part 18: like & subscribe."""
from clubs import *


def ctalove(c, sh, t0, t1):
    den(sh, True)
    b, f = sofa(560, 1110, 640)
    sh.add(b)
    a = char(c, sh, 470, 1110, 1.25, VIEW0, 1, "rest", "smile", t0, t1, 3)
    sh.add(f)
    sh.add(rect(1010, 800, 760, 130, DARKWOOD, 5, 8))
    c.item(sh, tv(700, 410, pitch_tv(700, 410) + g(coin(90), 0, 0)), 1390, 530, 1, None)
    a.feel(t0 + .8, "happy")
    i = c.item(sh, circ(0, 0, 70, MUSTARD, 6) + g(thumb_(), 0, 6), 850, 420, 1, t0 + 1.0, "pop")


def thumb_(s=1.0):
    return g(rect(-40, -6, 22, 46, INK2, 4, 4) + path("M-14 36 V-4 L6 -42 Q24 -44 20 -18 L16 -6 H40 Q48 0 42 10 Q46 18 38 22 Q40 30 30 32 L24 38 Z", CREAM, 5), s=s)


def cta(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 520, 1010, 1.4, HOST, 1, "present", "smile", t0, t1, 840)
    ts, tf = W(c, "subscribe", t0), W(c, "Football Telly.", t0)
    printed(c, sh, tf - .15, "FOOTBALL TELLY", 1280, 400, 88, "pill")
    si = c.item(sh, subscribe_button(), 1280, 700, 1, ts - .2, "pop")
    c.tween(si, ts + .35, .16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + .35, "click")
