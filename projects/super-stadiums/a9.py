"""Part 9: one customer, thirty years, and the channel's own invitation."""
from stadia import *


# "For Barcelona, the attraction is obvious."
def attraction(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 520, 1000, 1.45, BEX, 1, "rest", "smile", t0, t1, 3)
    a.pose(t0 + .8, "celebrate")
    c.item(sh, g(lic_card(), 0, 0, 1.0), 1260, 520, 1, None, rot=3)


def lic_card():
    from a8 import lic_card as q
    return q()


# "Instead of persuading customers to renew their entire relationship with the stadium every year,"
def renew(c, sh, t0, t1):
    bg(sh, "wall")
    tr, ty = W(c, "renew", t0), W(c, "every year", t0)
    a = char(c, sh, 430, 1000, 1.4, BEX, 1, "present", "smile", t0, t1, 3)
    b = char(c, sh, 1500, 1000, 1.4, FANB, -1, "rest", "flat", t0, t1, 4)
    for k in range(3):
        i = c.item(sh, sheet(190, 250, "RENEW?", 4), 660, 560, 1, t0 + .4 + k * 1.15, "pop")
        slide(c, i, t0 + .8 + k * 1.15, .7, 0, 0, 400 + k * 24, 40 - k * 30)
    b.pose(ty - .3, "shrug")


# "it can establish commercial relationships lasting decades," / "supported by upfront payments."
def decades(c, sh, t0, t1):
    bg(sh, "sky", horizon=760)
    tu = W(c, "upfront", t0)
    sh.add(path("M-10 1000 Q960 900 1930 1000", stroke="#8A7A66", sw=70))
    for k in range(5):
        c.item(sh, rect(-9, -150, 18, 150, WHITE, 5) + rect(-44, -200, 88, 62, MUSTARD, 5, 8), 360 + k * 300, 940 - 24 * (1 - abs(k - 2) / 2), 1, None if k == 0 else t0 + .15 + k * .2, "up")
    a = char(c, sh, 330, 1010, 1.05, VIP, 1, "rest", "smile", t0, t1, 3)
    a.walk(t0 + .1, t1, 1400)
    for k in range(5):
        c.item(sh, coin(46, "€"), 130 + (k % 3) * 82, 1000 - (k // 3) * 82, 1, tu - .15 + k * .07, "pop")


# "Barcelona isn’t simply selling somebody a football ticket."
def not_ticket(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, ticket("MATCH TICKET", 760, 360, GOLD, logo("barcelona", -130, 40, 190)), 960, 540, 1, None, rot=-4)
    stroke(c, sh, W(c, "football ticket", t0) - .1, "M640 730 L1290 350", .5, BRICK, 14, 800)


# "It’s selling them the right to keep buying a particular football experience for the next 30 years."
def thirty(c, sh, t0, t1):
    """A moment: the same supporter in the same seat, as his hair turns grey and a child grows up beside him."""
    lounge(sh, night=False)
    n = 3
    d = (t1 - t0) / n
    looks = (dict(VIP), dict(VIP, hair_color="#8E8A82"), dict(VIP, hair="side", hair_color="#DAD6CC", glasses=True))
    kids = ((KID, .62), (dict(KID, hair="short"), .95), (dict(KID, hair="short", beard=True), 1.12))
    for x in (760, 1160):
        sh.add(g(vseat(GRANA, 1.5), x, 960))
    for k in range(n):
        a = char(c, sh, 760, 1010, 1.2, looks[k], 1, "rest", "smile", t0, t1, 3)
        b = char(c, sh, 1160, 1010, 1.2 * kids[k][1] / 1.0, kids[k][0], -1, "rest", "smile", t0, t1, 7)
        for q in (a, b):
            sel = q.sel("pos")
            s0, s1 = t0 + k * d, t0 + (k + 1) * d
            if k:
                c.tw(f'tl.set("{sel}",{{opacity:0}},{t0:.3f});tl.to("{sel}",{{opacity:1,duration:.3}},{s0:.3f});')
            if k < n - 1:
                c.tw(f'tl.to("{sel}",{{opacity:0,duration:.3}},{s1:.3f});')
        c.mark(t0 + k * d)


# "By the way, if you enjoy discovering the rather unusual businesses hidden inside football,"
def hidden(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 520, 1010, 1.4, HOST, 1, "present", "smile", t0, t1, 840)
    th = W(c, "hidden", t0)
    c.item(sh, halfball(0), 1260, 620, 1, None)
    i = c.item(sh, halfball(1), 1260, 620, 1, None)
    for k, (x, svg) in enumerate(((-150, g(guitar(.5), 0, 50)), (0, g(cockerel(1.0), 0, 60)), (150, g(key(.9), 0, 0, 1, -60)))):
        c.item(sh, svg, 1260 + x, 560, 1, th - .1 + k * .2, "pop")
    slide(c, i, th - .5, .6, 0, 0, 0, -330)
    a.nod(t0 + 1.3)


def halfball(up):
    """A football that opens like a box."""
    d = "M-240 0 A240 240 0 0 1 240 0 Z" if up else "M-240 0 A240 240 0 0 0 240 0 Z"
    y = -1 if up else 1
    return path(d, WHITE, 7) + path(f"M-60 0 L-96 {y * 90} L0 {y * 160} L96 {y * 90} L60 0 Z", INK, 5) + path(f"M-96 {y * 90} L-186 {y * 150} M96 {y * 90} L186 {y * 150} M0 {y * 160} V{y * 240}", sw=7)


# "consider subscribing to Football Telly."
def cta(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 520, 1010, 1.4, HOST, 1, "present", "smile", t0, t1, 840)
    ts, tf = W(c, "subscribing", t0), W(c, "Football Telly.", t0)
    si = c.item(sh, subscribe_button(), 1280, 700, 1, ts - .2, "pop")
    c.tween(si, ts + .35, .16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + .35, "click")
    printed(c, sh, tf - .15, "FOOTBALL TELLY", 1280, 400, 88, "pill")
