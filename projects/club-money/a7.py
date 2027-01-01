"""Part 7: Brentford plugs in; relegation pulls the plug; and it can all hang on one kick."""
from clubs import *


# "Brentford’s turnover reached a record £173.1 million that season,"
def brent173(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "brentford", "Brentford’s stadium", 640, 520, 920, 660, -2)
    c.item(sh, rect(-320, -190, 640, 380, CREAM, 6, 6) + circ(0, -166, 14, RED), 1500, 500, 1, None, rot=2)
    c.item(sh, badge("brentford", 110), 1500, 200, 1, t0 + .4, "drop")
    pen(c, sh, W(c, "£173.1", t0) - .15, "£173.1m", 1500, 545, 150, INK, surface="cream", sfx="scribble")
    printed(c, sh, t0 + .9, "RECORD TURNOVER", 1500, 760, 46, "tag")


# "and roughly four pounds in every five came from broadcasting."
def fourfive(c, sh, t0, t1):
    bg(sh)
    tf = W(c, "four pounds", t0)
    for k in range(5):
        x = 360 + k * 300
        i = c.item(sh, coin(118), x, 400, 1, None if k == 0 else t0 + .05 + k * .1, "pop", .3)
        if k < 4:
            slide(c, i, tf + .7, .7, 0, 0, (810 - x) * .28, 250)
    c.item(sh, tv(560, 300, pitch_tv(560, 300)), 810, 810, .0001, None) if False else None
    printed(c, sh, W(c, "broadcasting", t0) - .2, "BROADCASTING", 810, 860, 60, "tag")


# "It didn’t need a stadium the size of Wembley" / "or a global following like Manchester United’s."
def wembley_(c, sh, t0, t1):
    sky_scene(sh, 860)
    sh.add(g(wembley2(), 1180, 862))
    c.item(sh, g(small_stand(.42, BRE), 0, 0), 330, 862, 1, None)
    c.item(sh, badge("brentford", 84), 330, 560, 1, t0 + .15, "pop")
    printed(c, sh, W(c, "Wembley", t0) - .1, "WEMBLEY", 1180, 180, 52, "tag")


def wembley2(s=1.0):
    return g(path("M-600 -230 Q0 -900 600 -230", stroke=INK, sw=34) + path("M-600 -230 Q0 -900 600 -230", stroke=WHITE, sw=22) + path("M-700 0 L-740 -230 Q0 -400 740 -230 L700 0 Z", "#DDE3E5", 6) + path("M-740 -230 Q0 -400 740 -230 Q0 -310 -740 -230 Z", STEEL2, 5) + "".join(rect(-650 + k * 100, -120, 66, 120, GLASS, 4, 4) for k in range(14)), s=s)


def following(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, globe(330), 960, 540, 1, None)
    r = ((-190, -140), (40, -210), (210, -80), (-90, 40), (130, 90), (-210, 110), (20, 220), (230, 190))
    for k, (x, y) in enumerate(r):
        c.item(sh, disc("manutd", 84), 960 + x, 540 + y, 1, None if k == 0 else t0 + .1 + k * .17, "pop", .3)


# "Membership of the Premier League gave it access"
def member(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, rect(-440, -270, 880, 540, PURPLE, 7, 36) + rect(-400, 90, 800, 130, "#63409A" if False else "#5E3B80", 0, 14) + T("MEMBER 2024–25", 0, 176, 62, WHITE) + rect(-400, -230, 380, 210, WHITE, 5, 18) + X.logo(L("premierleague"), -210, -125, 140) + g(disc("brentford", 190), 240, -90), 960, 540, 1, None, rot=-3)


# "to a far bigger business than it could ever have built alone."
def bigger(c, sh, t0, t1):
    bg(sh, "wall")
    i = c.item(sh, rect(-330, -700, 660, 700, "#F6E7B0", 7, 6), 1200, 860, 1, None)
    for k in range(3):
        for r_ in range(4 - k):
            c.item(sh, bundle(3, 150), 1030 + r_ * 130 + k * 64, 856 - k * 78, 1, t0 + .3 + k * .16 + r_ * .04, "up", .35)
    for sd in (-1, 1):
        j = c.item(sh, rect(0 if sd > 0 else -330, -700, 330, 700, PURPLE, 7, 4) + circ(sd * 40, -350, 15, GOLD), 1200, 860, 1, None)
        slide(c, j, t0 + .1, .8, 0, 0, sd * 340, 0)
    a = char(c, sh, 420, 1010, 1.1, SMALL, 1, "rest", "smile", t0, t1, 3)
    a.feel(t0 + .7, "shocked").pose(t0 + .7, "shrug")


# "Which is also why relegation can be so devastating."
def releg(c, sh, t0, t1):
    bg(sh, "desk")
    sh.add(rect(430, 60, 1060, 960, CREAM, 7, 8))
    for k in range(25):
        x, y = 560 + (k % 5) * 200, 180 + (k // 5) * 180
        sh.add(rect(x - 100, y - 90, 200, 180, ("#F0E2C0", "#DDE6DC")[(k + k // 5) % 2], 3))
    sh.add(path("M1240 190 C1420 330 1020 380 1130 560 C1210 700 800 650 720 880", stroke=INK, sw=62) + path("M1240 190 C1420 330 1020 380 1130 560 C1210 700 800 650 720 880", stroke="#7FA66A", sw=50)
           + f'<ellipse cx="1226" cy="176" rx="52" ry="40" fill="#7FA66A" {p.S}/>' + circ(1210, 166, 8, INK, 0) + circ(1246, 166, 8, INK, 0) + path("M1226 140 v-34 m0 0 l-12 -14 m12 14 l12 -14", stroke=RED, sw=6))
    i = c.item(sh, g(gshield(BRE, 110)), 0, 0, 1, None)
    pts = [(1240, 200), (1270, 330), (1110, 430), (1130, 560), (1010, 660), (800, 740), (720, 870)]
    t = t0 + .9
    c.tw(f'tl.set("#{i}",{{attr:{{transform:"translate({pts[0][0]} {pts[0][1]}) scale(1)"}}}},{sh.t0:.3f});')
    for a, b in zip(pts, pts[1:]):
        slide(c, i, t, .24, *a, *b, ease="none")
        t += .24


# "The club might keep the same stadium, the same supporters and most of the same staff."
def samestaff(c, sh, t0, t1):
    sky_scene(sh, 850, "#8DB183")
    sh.add(g(small_stand(1.15, BRE), 960, 852))
    for k, (x, lk, w_) in enumerate(((330, FAN_CL, None), (640, GRAN, "supporters"), (1000, CLEANER, "staff."), (1300, COACH, "staff."), (1620, SHOPK, "staff."))):
        a = char(c, sh, x, 1040, 1.05, lk, 0, "rest", "smile", t0, t1, k)
        if w_:
            a.enter(W(c, w_, t0) - .5 + k * .12, "pop")


# "But it loses access to one of its most valuable sources of income."
def unplugged(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, socket(1.25), 1400, 440, 1, None)
    c.item(sh, pl_badge(110), 1400, 800, 1, None)
    i = c.item(sh, g(plug(1.3)) + path("M-240 0 Q-420 20 -470 230", stroke=INK, sw=16) + path("M-240 0 Q-420 20 -470 230", stroke=INK2, sw=9), 1130, 440, 1, None)
    tl = W(c, "loses", t0)
    slide(c, i, tl - .1, .45, 0, 0, -380, 90, ease="power2.in")
    a = char(c, sh, 330, 1010, 1.15, SMALL, 1, "rest", "smile", t0, t1, 3)
    a.feel(tl + .2, "sad")
    a.pose(tl + 1.5, "shrug")


# "And that reveals something unusual about football."
def hush(c, sh, t0, t1):
    PL.pitch(sh, True, "", INK2)
    sh.add(PL.goal(960, 800, 1.15))
    c.item(sh, circ(0, 0, 9, WHITE, 0), 960, 1000, 1, None)
    c.item(sh, p.football(34), 960, 968, 1, None)
    a = player(c, sh, "bre", 560, 1040, 1.05, 1, "rest", "flat", 9, 1, t0, t1, 2)
    a.look_at(t0 + .3, 1, .6)
    a.look_at(t0 + 1.6, 1, -.3)


# "The money a business earns can depend on whether somebody kicks a ball into a net."
def kick(c, sh, t0, t1):
    PL.pitch(sh, True, "", INK2)
    sh.add(PL.goal(960, 860, 2.0))
    k_ = player(c, sh, "keeper", 1000, 890, .95, 0, "rest", "flat", 1, 0, t0, t1, 4)
    tk = W(c, "kicks", t0)
    k_.move(tk + .25, .4, x=1230)
    k_.pose(tk + .2, "celebrate").feel(tk + .6, "shocked")
    i = c.item(sh, p.football(44), 960, 1000, 1, None)
    slide(c, i, tk, .5, 0, 0, -330, -480, 1.0, .72, ease="power2.out")
    for q in range(5):
        j = c.item(sh, coin(44), 630 + (q - 2) * 24, 520, 1, tk + .5, "fade", .05)
        slide(c, j, tk + .52, .8, 0, 0, -260 + q * 130, 430 - abs(q - 2) * 26, ease="power1.in")
