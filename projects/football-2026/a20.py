"""Parts 20–21: what the money is for, what the year was, and why any of it is worth anything."""
from bench import *
import places as PL
from a16 import thun_player, TH

NG = "#1E8A4E"


def girl(c, sh, x, y, s, n, k, t0, t1, pose="rest", mouth="smile", face=0, seed=1, col=NG):
    return player(c, sh, "plain", x, y, s, face, pose, mouth, n, k, t0, t1, seed, shirt=col, legwear_color=WHITE, socks=col, hair=("bun", "curly", "bun", "long")[k % 4], skin=("#8A5A3A", "#6E452C")[k % 2], hair_color="#22282C")


# "For countries without billion-dollar broadcast deals, that money pays for pitches, youth leagues, coaching and girls’ football."
def pays_for(c, sh, t0, t1):
    bg(sh, "sky")
    tp, tl, tc, tg = W(c, "pitches,", t0), W(c, "youth", t0), W(c, "coaching", t0), W(c, "girls’", t0)
    c.item(sh, coin(70, "$"), 960, 190, 1, None)
    c.item(sh, f'<path d="M-900 180 L-560 -130 H560 L900 180 Z" fill="#6BA35E" {p.S}/><path d="M-390 25 H390 M0 -130 V180" stroke="{WHITE}" stroke-width="6" opacity=".8"/><ellipse rx="150" ry="52" cy="20" fill="none" stroke="{WHITE}" stroke-width="6" opacity=".8"/>', 960, 860, 1, tp - .3, "up")
    for k, x in enumerate((420, 640)):
        i = player(c, sh, "plain", x, 950, .95, 1, "rest", "smile", 7 + k, k, t0, t1, 3 + k, shirt=MUSTARD, legwear_color=WHITE, socks=MUSTARD)
        i.enter(tl - .2 + k * .15, "left", .5)
    q = char(c, sh, 960, 950, 1.1, COACH, 1, "rest", "smile", t0, t1, 9)
    q.enter(tc - .2, "left", .5)
    for k, x in enumerate((1290, 1510)):
        i = girl(c, sh, x, 950, .95, 9 + k, k, t0, t1, seed=5 + k, face=-1)
        i.enter(tg - .2 + k * .15, "right", .5)


# "In November, Nigeria beat Japan 2–1 in Rabat to win the FIFA U-17 Women’s World Cup," / "becoming the first African nation to win a women’s FIFA tournament."
def nigeria21(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=101)
    result(c, sh, "<g>" + flag("ng", 300, 200) + "</g>", "<g>" + flag("jp", 300, 200) + "</g>", 2, 1, None, W(c, "2–1", t0) - .1, 560)
    printed(c, sh, W(c, "Rabat", t0) - .1, "RABAT", 960, 720, 50, "pill")
    printed(c, sh, W(c, "U-17", t0) - .1, "U-17 WOMEN’S WORLD CUP", 960, 210, 58, "card")


def first_african(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=101)
    tf = W(c, "first African", t0)
    for k in range(3):
        a = girl(c, sh, 520 + k * 440, 1000, 1.25, (10, 9, 7)[k], k, t0, t1, seed=5 + k)
        a.pose(t0 + .1 + k * .15, "celebrate").feel(t0 + .1 + k * .15, "happy")
    c.item(sh, cup(.75), 740, 980, 1, None)
    printed(c, sh, tf, "FIRST AFRICAN WINNERS", 960, 170, 60, "card")


# "December’s money didn’t pay for that triumph."
def didnt_pay(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, bundle(9, 330, "$"), 520, 800, 1, None)
    c.item(sh, nequal(1.4), 960, 620, 1, W(c, "didn’t", t0) - .1, "pop")
    c.item(sh, cup(1.7), 1400, 800, 1, t0 + .3, "pop")


# "But it’s a glimpse of the talent that exists far from football’s richest markets."
def talent(c, sh, t0, t1):
    g = world_map(c, sh, {"Nigeria": "#8CC79B"}, box=((-120, 58), (150, -38)))
    tt = W(c, "talent", t0)
    for k, n in enumerate(("lagos", "sao", "mumbai", "cape", "jakarta", "rabat", "riyadh")):
        x, y = g["points"][n]
        c.item(sh, f'<g transform="translate(0 0)">{star5(0, 0, 44, GOLD)}</g><path d="" />', x, y, 1, None if k == 0 else tt - .2 + (k - 1) * .3, "pop")


# "Football spent much of 2026 trying to work out how much more valuable it could become."
def more_valuable(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, p.football(210), 700, 500, 1, None)
    tv = W(c, "valuable", t0)
    for k in range(3):
        c.item(sh, tagprice_("£" * (k + 1)), 1200 + k * 40, 330 + k * 190, 1, t0 + 1.0 + k * max(.5, (tv - t0 - 1.0) / 2.2), "drop", rot=4)


def tagprice_(txt):
    from a16 import tagprice
    return tagprice(txt, 1.25)


# "Investors wanted a piece of its future." / "Broadcasters wanted more subscribers." / "Clubs wanted bigger stadiums, richer commercial deals and more room to spend on players."
def wanted_inv(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 560, 1000, 1.4, INV, 1, "rest", "smile", t0, t1, 3)
    c.item(sh, food_pie(210, .8), 1300, 560, 1, None)
    a.pose(t0 + .3, "present")
    k = c.item(sh, wedge(210, .2, MUSTARD, -90 + 288), 1300, 560, 1, t0 + .7, "pop")
    slide(c, k, W(c, "piece", t0), .9, 0, 0, -400, -40)


def wanted_tv(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, telly(620, 370), 960, 380, 1, None)
    for k in range(9):
        c.item(sh, person_bg(0, 40, 1.05, GCOLS[k % 8], SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3]), 400 + k * 140, 850, 1, t0 + .1 + k * .16, "pop")


def wanted_clubs(c, sh, t0, t1):
    bg(sh, "sky")
    tr, tp = W(c, "richer", t0), W(c, "more room", t0)
    c.item(sh, stad(820, "#2F5D9E"), 960, 810, 1, None)
    c.item(sh, PL.crane(1560, 890, 640, -1), 0, 0, 1, t0 + .4, "up")
    c.item(sh, sheet(200, 260, "", 4, seal=RED), 330, 360, 1, tr - .1, "pop", rot=-4)
    for k in range(4):
        c.item(sh, shirt("#2F5D9E", "", .8), 400 + k * 280, 960, 1, tp + k * .16, "pop")


# "And supporters, rather inconveniently for some of those business plans," / "mostly just wanted to watch football."
def supporters(c, sh, t0, t1):
    bg(sh, "wall")
    ti = W(c, "inconveniently", t0)
    for k, q in enumerate((FAN_AR, FAN_BL, FAN_GO)):
        a = char(c, sh, 380 + k * 270, 1000, 1.25, q, 1, "rest", "smile", t0, t1, 3 + k)
        if k == 1:
            a.pose(ti, "shrug")
    c.item(sh, folder("BUSINESS PLAN", MUSTARD, 460, 330), 1440, 560, 1, W(c, "business", t0) - .3, "pop", rot=3)


def just_watch(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, telly(640, 380), 960, 300, 1, None)
    back, front = PL.sofa(960, 1090, 1100)
    sh.add(back)
    for k, q in enumerate((FAN_AR, FAN_BL, FAN_GO)):
        a = char(c, sh, 660 + k * 300, 1080, 1.1, q, 0, "rest", "smile", t0, t1, 3 + k)
        a.pose(W(c, "watch", t0) + k * .1, "celebrate").feel(W(c, "watch", t0) + k * .1, "happy")
    sh.add(front)


# "2027 should bring a verdict on Manchester City, a new calendar for MLS and the first year of FIFA’s new development cycle."
def next27(c, sh, t0, t1):
    bg(sh, "wall")
    tm, tl = W(c, "verdict", t0), W(c, "a new calendar", t0)
    printed(c, sh, t0, "2027", 960, 150, 84, "pill")
    for k, (n, svg, t) in enumerate((("mancity", gavel(.7), tm), ("mls", calendar("JULY", "2027", .62), tl))):
        x = 640 + k * 640
        c.item(sh, badge(n, 190 if k < 2 else 120), x, 440, 1, t - .1, "pop")
        c.item(sh, svg, x, 740, 1, t + .3, "pop")


# "There’ll be more courtrooms, more stadium cranes," / "and more investors trying to work out what a football club might be worth in twenty years."
def more_courts(c, sh, t0, t1):
    bg(sh, "sky")
    tc = W(c, "cranes,", t0)
    c.item(sh, court(1.0), 480, 890, 1, None)
    c.item(sh, stad(560, RED), 1230, 890, 1, t0 + .7, "up")
    c.item(sh, PL.crane(1690, 890, 660, -1), 0, 0, 1, tc - .5, "up")


def worth20(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 520, 1000, 1.4, INV3, 1, "rest", "flat", t0, t1, 3)
    a.pose(t0 + .6, "think")
    c.item(sh, gshield(RED, 260), 1260, 380, 1, None)
    pen(c, sh, W(c, "twenty", t0) - .3, "in 20 years?", 1260, 730, 150, INK, sfx="scribble")


# "But whether it’s 80,000 people watching a World Cup final in New Jersey"
def final80(c, sh, t0, t1):
    bg(sh, "wall")
    pic(c, sh, t0, "metlife_final", "MetLife Stadium", 960, 460, 900, 580, -2)
    printed(c, sh, W(c, "80,000", t0) - .1, "80,000", 960, 960, 66, "pill")


# "or a lakeside Swiss town celebrating a title it never thought it would win,"
def swiss_town(c, sh, t0, t1):
    lake(sh)
    sh.add(f'<path d="M-40 1000 Q420 900 900 930 Q1160 950 1240 1090 H-40 Z" fill="#8FB57F" {p.S} stroke-width="4"/>')
    tc = W(c, "celebrating", t0)
    for k, x in enumerate((360, 640, 920)):
        a = thun_player(c, sh, x, 1030, 1.05, "rest", "smile", (9, 10, 4)[k], k, t0, t1, 3 + k)
        a.pose(tc + k * .12, "celebrate").feel(tc + k * .12, "happy")
    c.item(sh, cup(.48), 500, 1005, 1, tc - .1, "pop")
    c.item(sh, badge("thun", 130), 300, 210, 1, t0 + .2, "pop")


# "the thing that makes all these business plans possible hasn’t changed."
def unchanged(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=121)
    a = char(c, sh, 760, 1000, 1.3, FAN_BL, 1, "rest", "smile", t0, t1, 3)
    b = char(c, sh, 1140, 1000, .92, KID, -1, "rest", "smile", t0, t1, 5)
    c.item(sh, p.football(52), 1330, 950, 1, W(c, "hasn’t", t0) - .3, "drop")


# "Football spent 2026 discovering new ways to sell that feeling."
def sell_feeling(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, heart(3.4), 900, 500, 1, None)
    from a16 import tagprice
    c.item(sh, tagprice("£", 1.4), 1290, 760, 1, W(c, "sell", t0) - .1, "drop", rot=8)


# "Perhaps its biggest challenge in 2027 will be remembering why that feeling is worth so much in the first place."
def remember(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=131)
    tr = W(c, "remembering", t0)
    for k, (q, x, s) in enumerate(((FAN_AR, 380, 1.15), (FAN_BL, 700, 1.15), (KID, 960, .85), (FAN_GO, 1220, 1.15), (FAN_GR, 1540, 1.15))):
        a = char(c, sh, x, 1000, s, q, 0, "rest", "smile", t0, t1, 3 + k)
        a.pose(tr + k * .12, "celebrate").feel(tr + k * .12, "happy")
    for k, x in enumerate((540, 960, 1380)):
        c.item(sh, heart(.8), x, 300 - (k == 1) * 60, 1, W(c, "feeling", t0) + k * .15, "pop")


# "Thanks for spending the time with us. Happy New Year!"
def new_year(c, sh, t0, t1):
    bg(sh, "wall")
    th = W(c, "Happy", t0)
    a = char(c, sh, 560, 1000, 1.4, HOST, 1, "rest", "smile", t0, t1, 840)
    a.pose(t0 + .2, "wave")
    printed(c, sh, t0, "FOOTBALL TELLY", 1290, 330, 76, "pill")
    pen(c, sh, th - .1, "Happy New Year!", 1270, 620, 150, INK, sfx="scribble")
