"""Part 2: a ticket is the simplest sale in football, and it runs out."""
from clubs import *


# "Let’s start with the most obvious transaction in the game."
def counter(c, sh, t0, t1):
    sky_scene(sh, 850, "#BDB6A2")
    sh.add(ticketbooth(1330))
    s_ = char(c, sh, 1330, 890, 1.0, SHOPA, -1, "rest", "smile", t0, t1, 2)
    sh.add(rect(1080, 680, 500, 34, DARKWOOD, 5, 6) + rect(1030, 714, 600, 120, INK2, 6))
    a = char(c, sh, 420, 1010, 1.35, FAN_GR, 1, "rest", "smile", t0, t1, 3)
    a.walk(t0 + .05, t0 + 2.0, 880)
    a.pose(t0 + 2.2, "present")
    c.item(sh, note(150, 80) if False else g(rect(-64, -36, 128, 72, "#9CC4A8", 5, 6) + circ(0, 0, 22, CREAM, 4) + T("£", 0, 11, 32)), 1078, 700, 1, t0 + 2.35, "pop")
    s_.feel(t0 + 2.7, "happy")


# "Buying a ticket."
def one_ticket(c, sh, t0, t1):
    bg(sh, "desk")
    i = c.item(sh, ticket("MATCH TICKET", 980, 470, MUSTARD, g(p.football(84), -290, 50) + T("ROW 12", 50, 50, 62) + T("SEAT 7", 50, 140, 62)), 960, 540, 1, None, rot=-4)
    slide(c, i, t0, .5, -900, 120, 0, 0, ease="power3.out")


# "Imagine you own a club with a 40,000-seat stadium."
def own(c, sh, t0, t1):
    sky_scene(sh, 850)
    c.item(sh, p.stadium(980, roof=INK2), 1290, 850, 1, None)
    a = char(c, sh, 430, 1010, 1.45, YOU, 1, "rest", "smile", t0, t1, 2)
    a.pose(t0 + .6, "present")
    printed(c, sh, W(c, "40,000-seat", t0) - .1, "40,000 SEATS", 1290, 300, 58, "card")


# "You sell every seat for £40,"
def every40(c, sh, t0, t1):
    bg(sh, "wall")
    for r_ in range(2):
        sh.add(rect(100, 500 + r_ * 340, 1720, 26, "#AEB9BC", 5))
    for k in range(12):
        x, y = 240 + (k % 6) * 288, 500 + (k // 6) * 340
        sh.add(g(fold(INK2, 1.7), x, y))
        c.item(sh, price_tag("£40", .5), x, y - 190, 1, t0 + .1 + k * .1, "pop", rot=-5)


# "and you’ve made £1.6 million."
def m16(c, sh, t0, t1):
    bg(sh)
    c.item(sh, p.stadium(620, roof=INK2), 520, 760, 1, None)
    c.item(sh, T("40,000 × £40", 0, 0, 76), 520, 880, 1, t0 + .1, "fade")
    c.item(sh, bundle(4, 230), 1380, 880, 1, t0 + .2, "up")
    pen(c, sh, W(c, "£1.6", t0) - .1, "£1.6m", 1380, 520, 210, INK, sfx="scribble")


# "Do that for 25 home matches and you’ve taken £40 million."
def m25(c, sh, t0, t1):
    bg(sh, "cork")
    sh.add(rect(140, 90, 800, 900, CREAM, 6, 8) + T("HOME MATCHES", 540, 190, 56) + rect(200, 216, 680, 7, INK, 0))
    t2 = W(c, "£40", t0)
    for k, (x, y) in enumerate(fixtures(25, 5, 110, 20)):
        c.item(sh, rect(-55, -55, 110, 110, WHITE, 4, 8) + g(p.football(36)), 540 + x, 300 + y, 1, t0 + .05 + k * .085, "pop", .25)
    c.item(sh, note(620, 280), 1420, 680, 1, t2 - .7, "up", rot=-4)
    c.item(sh, rect(-330, -150, 660, 300, CREAM, 6, 8), 1420, 340, 1, t2 - .5, "pop", rot=1)
    pen(c, sh, t2 - .1, "£40m", 1420, 385, 200, INK, surface="cream", sfx="scribble")


# "Lovely."
def lovely(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(g(armchair(INK2, 2.0), 960, 1030))
    a = seated(c, sh, YOU, 960, 770, 1.35, t0, t1, 1020, 4, 0, "holdup", "smile", INK2)
    x, y = hand_xy(960, 770 + 178 * 1.35, 1.35, "holdup")
    c.item(sh, g(path("M-40 -50 H40 L30 10 H-30 Z", WHITE) + path("M40 -40 Q70 -34 62 -12 Q56 4 34 0", sw=7) + path("M-10 -66 q-12 -18 0 -34 M14 -66 q-12 -18 0 -34", stroke=STEEL2, sw=6)), x, y - 6, 1, None)


# "Except you’ve now run out of seats."
def noseats(c, sh, t0, t1):
    bg(sh, "wall")
    for r_ in range(3):
        y = 510 + r_ * 235
        sh.add(rect(60, y, 1800, 24, "#AEB9BC", 5))
        sh.add(busts(190, y, 9, 192, 1.12, (INK2, MUSTARD, "#B8333B", WHITE, "#7FA6A0"), seed=r_ + 2))
    c.item(sh, g(sign("SOLD OUT", 760, 190, RED, WHITE, 120)), 960, 160, 1, t0 + .7, "drop", rot=-2)


# "And unless you can persuade the authorities to let you play a lot more home games,"
def authorities(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 1360, 960, 1.35, REGUL, -1, "rest", "flat", t0, t1, 3)
    sh.add(desk(1360, 760, 820))
    a = char(c, sh, 470, 1010, 1.4, YOU, 1, "present", "smile", t0, t1, 2)
    i = c.item(sh, sheet(250, 330, "FIXTURES", 6), 760, 560, 1, None)
    slide(c, i, W(c, "persuade", t0) - .3, .7, 0, 0, 210, 60)
    c.item(sh, sheet(250, 330, "MORE", 6, CREAM), 940, 590, 1, W(c, "a lot", t0) - .2, "left", rot=6)
    b.shake_head(W(c, "a lot", t0) + .3)


# "you’ve also run out of matches to sell them for."
def nomatches(c, sh, t0, t1):
    sky_scene(sh, 850, "#BDB6A2")
    sh.add(ticketbooth(1180, "TICKETS", INK2, True))
    c.item(sh, sign("NO MATCH TODAY", 420, 96, CREAM, INK, 40), 1180, 530, 1, t0 + .15, "down")
    a = char(c, sh, 520, 1010, 1.35, CLEANER, 1, "rest", "flat", t0, t1, 5)
    sh.add(g(broom(1.25), 690, 1010))
    a.look_at(t0 + .5, 1, -.1)


# "You could raise prices,"
def raise_(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(880, 250, 660, 400, CREAM, 7, 14) + rect(1180, 650, 30, 220, DARKWOOD, 5) + T("TICKET", 1210, 350, 64) + T("£40", 1160, 560, 170))
    a = char(c, sh, 560, 1010, 1.45, YOU, 1, "rest", "smile", t0, t1, 2)
    a.pose(t0 + .25, "present")
    c.item(sh, up(MONEY, 1.5), 1430, 510, 1, t0 + .5, "up")


# "but supporters have a very understandable objection" / "to paying more"
def objection(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (x, lk) in enumerate(((330, FAN_CL), (740, FAN_AR), (1180, FAN_BL), (1590, GRAN))):
        a = char(c, sh, x, 1010, 1.3, lk, 0, "rest", "flat", t0, t1, k + 2)
        a.pose(t0 + .2 + k * .3, "cross").feel(t0 + .3 + k * .3, "angry" if k != 3 else "calm")
    a.shake_head(t0 + 1.9)


# "for something they’ve bought for decades."
def decades(c, sh, t0, t1):
    bg(sh)
    look = dict(hair="short", hair_color="#5A4632")
    kid_ = {**look, **C.casual("#6E9C74", "#4A4A52", scarf=WXR)}
    man = {**look, **C.casual("#5F7F8E", "#3B4650", scarf=WXR)}
    for k, (x, s_, lk) in enumerate(((400, .8, kid_), (940, 1.25, man), (1500, 1.2, GRAN))):
        a = char(c, sh, x, 980, s_, lk, 0, "holdup", "smile", t0, t1, k)
        if k:
            a.enter(t0 + .1 + k * .55, "pop")
        hx, hy = hand_xy(x, 980, s_, "holdup")
        c.item(sh, ticket("", 150, 84, ("#E5C98A", "#CFE0DC", MUSTARD)[k], ""), hx + (44 if k == 0 else 62), hy - 26, .8 if k == 0 else 1, None if k == 0 else t0 + .4 + k * .55, "pop", rot=-8)
    sh.add(line(160, 985, 1760, 985, INK, 6))
