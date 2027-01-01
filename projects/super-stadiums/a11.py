"""Part 11: Tottenham's loans, and why timing was worth twenty-two million a year."""
from stadia import *


# "Tottenham handled theirs remarkably well."
def site_photo(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "th_build", "The site, January 2018", 960, 500, 1300, 650, -1.5)


# "The wider stadium development cost more than £1 billion."
def billion(c, sh, t0, t1):
    spurs_walk(sh)
    c.item(sh, spurs(.84), 960, 826, 1, None)
    pen(c, sh, W(c, "£1 billion", t0) - .15, "£1bn+", 960, 190, 180, INK, sfx="scribble")


# "In September 2019, the club refinanced £637 million of its construction-related borrowing," / "replacing shorter-term debt with long-term financing"
def refi(c, sh, t0, t1):
    bg(sh, "desk")
    t6, tr = W(c, "£637", t0), W(c, "replacing", t0)
    printed(c, sh, t0 + .2, "SEPTEMBER 2019", 330, 150, 48, "pill")
    i = c.item(sh, rect(-190, -140, 380, 280, WHITE, 6, 6) + T("SHORT TERM", 0, -50, 46) + "".join(rect(-130, y, w, 12, INK2, 0, 6, .25) for y, w in ((0, 260), (40, 200))), 960, 480, 1, None, rot=-3)
    slide(c, i, tr, .7, 0, 0, 0, -900)
    printed(c, sh, t6 - .1, "£637 MILLION", 960, 840, 66, "card")
    c.item(sh, rect(-700, -120, 1400, 240, WHITE, 6, 6) + "".join(rect(x, -140, 44, 280, "#E4DCC6", 6, 20) for x in (-720, 676)) + T("LONG TERM", 0, -20, 60) + rect(-560, 30, 1120, 12, INK2, 0, 6, .25) + rect(-560, 66, 980, 12, INK2, 0, 6, .25), 960, 480, 1, tr + .25, "left")


# "carrying a weighted average interest rate of just 2.66%."
def rate266(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 480, 1000, 1.45, BANKER, 1, "present", "smile", t0, t1, 3)
    pen(c, sh, W(c, "2.66%", t0) - .15, "2.66%", 1240, 500, 230, INK, sfx="scribble")


# "By June 2025, Tottenham’s financial borrowings stood at £851.7 million."
def borrow851(c, sh, t0, t1):
    bg(sh, "wall")
    printed(c, sh, t0 + .1, "JUNE 2025", 300, 170, 48, "pill")
    for r_ in range(4):
        for k in range(4 - r_):
            c.item(sh, rect(-120, -74, 240, 148, EURO, 6, 8) + rect(-120, -20, 240, 40, CREAM, 5) + T("£", 0, 15, 42), 600 + k * 250 + r_ * 125, 880 - r_ * 150, 1, None if r_ == 0 else t0 + .2 + r_ * .3 + k * .08, "down")
    printed(c, sh, W(c, "£851.7", t0) - .1, "£851.7 MILLION", 1480, 300, 62, "card")


# "More than 90% of its borrowing was at fixed rates, with an average interest rate of 3.07%."
def fixed(c, sh, t0, t1):
    bg(sh)
    t9, t3 = W(c, "90%", t0), W(c, "3.07%", t0)
    pie(c, sh, 640, 560, 300, (.905, .095), (MONEY, CREAM), (None if t9 < t0 + .2 else t9 - .25, t9 - .1))
    c.item(sh, padlock(1.5), 640, 560, 1, t9 + .25, "pop")
    printed(c, sh, t9 + .3, "FIXED RATE", 640, 950, 50, "tag")
    printed(c, sh, t3 - .1, "3.07%", 1390, 520, 110, "card")


# "Some of it won’t be repaid until 2051."
def y2051(c, sh, t0, t1):
    """A moment: a boy in a Tottenham scarf who will be a middle-aged man by then."""
    spurs_walk(sh)
    c.item(sh, spurs(.72), 1300, 826, 1, None)
    ty = W(c, "2051", t0)
    a = char(c, sh, 420, 1040, .85, dict(KID, **C.casual(SPN, "#4A5A6A", scarf=LILY)), 1, "rest", "smile", t0, t1, 3)
    b = char(c, sh, 420, 1040, 1.3, dict(KID, **C.casual(SPN, "#4A5A6A", scarf=LILY), beard=True), 1, "rest", "smile", t0, t1, 3)
    c.tw(f'tl.set("{b.sel("pos")}",{{opacity:0}},{t0:.3f});tl.to("{b.sel("pos")}",{{opacity:1,duration:.3}},{ty - .1:.3f});tl.to("{a.sel("pos")}",{{opacity:0,duration:.3}},{ty - .1:.3f});')
    c.mark(ty)
    printed(c, sh, ty - .1, "2051", 420, 250, 80, "pill")


# "Why would investors lend to a football club for 30 years?"
def lend(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (x, lk) in enumerate(((620, INV), (1000, INV2), (1380, INV3))):
        a = char(c, sh, x, 1000, 1.4, lk, (1, 0, -1)[k], "rest", "flat", t0, t1, 3 + k)
        a.pose(t0 + .4 + k * .4, ("think", "shrug", "cross")[k])


# "Because season tickets, hospitality contracts and stadium events" / "make a modern stadium look less like a football club and more like infrastructure."
def steady(c, sh, t0, t1):
    bg(sh, "wall")
    th, te = W(c, "hospitality", t0), W(c, "stadium events", t0)
    c.item(sh, rect(-140, -210, 280, 420, SPN, 6, 26) + logo("spurs", 0, -70, 0) + rect(-100, -160, 200, 150, WHITE, 0, 10) + logo("spurs", 0, -85, 130) + T("SEASON", 0, 70, 46, WHITE) + T("TICKET", 0, 130, 46, WHITE), 420, 540, 1, None, rot=-4)
    c.item(sh, sheet(300, 390, "CONTRACT", 6, seal=RED), 960, 540, 1, th - .1, "drop")
    c.item(sh, ticket("LIVE TONIGHT", 440, 220, "#E9A99A", g(guitar(.42), -50, 50, 1, 50)), 1500, 540, 1, te - .1, "drop", rot=5)


def infra(c, sh, t0, t1):
    bg(sh, "sky", horizon=840)
    tm = W(c, "more like", t0)
    c.item(sh, spurs(.6), 960, 850, 1, None)
    c.item(sh, pylon(1.15), 300, 850, 1, tm - .1, "up")
    c.item(sh, pylon(.8), 130, 845, 1, tm, "up")
    c.item(sh, bridge(.62), 1640, 800, 1, tm + .15, "up")


# "But Tottenham also had something money can’t buy. Timing."
def watch_(c, sh, t0, t1):
    bg(sh, "wall")
    tt = W(c, "Timing.", t0)
    a = char(c, sh, 520, 1000, 1.45, SPEX, 1, "present", "smile", t0, t1, 3)
    c.item(sh, stopwatch(1.25), 1260, 560, 1, None)
    i = c.uid("hd")
    sh.add(f'<g transform="translate(1260 560)"><g id="{i}" transform="rotate(0)">{line(0, 30, 0, -160, RED, 10)}<circle r="16" fill="{INK}"/></g></g>')
    c.tween(i, t0 + .1, max(.6, tt - t0), "rotate(-160)", "rotate(0)", "power2.out")


# "It borrowed when long-term interest rates were close to record lows." / "And that matters enormously."
def lows(c, sh, t0, t1):
    bg(sh)
    tr = W(c, "record", t0)
    sh.add(line(300, 180, 300, 900, INK, 8) + line(300, 900, 1660, 900, INK, 8))
    printed(c, sh, t0 + .1, "INTEREST RATES", 560, 130, 46, "tag")
    stroke(c, sh, t0 + .1, "M330 300 Q520 260 660 440 T980 640 T1280 790", 1.6, BRICK, 14, 1500)
    c.item(sh, badge("spurs", 120), 1280, 700, 1, tr - .2, "drop")
    stroke(c, sh, tr + .9, "M1290 790 Q1400 800 1480 620 T1640 330", .9, "#C9A29A", 10, 700)


# "Imagine a club borrows £1 billion and repays it over 30 years. At an interest rate of 3%, the annual repayments would be around £51 million." / "At 6%, they’d be around £73 million."
def compare(c, sh, t0, t1, done=False):
    bg(sh)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    if done:
        t3 = t5 = t6 = t7 = None
    else:
        t3, t5, t6, t7 = W(c, "3%,", t0), W(c, "£51", t0), W(c, "6%,", t0), W(c, "£73", t0)
        printed(c, sh, W(c, "£1 billion", t0) - .1, "£1 BILLION", 560, 160, 54, "pill")
        printed(c, sh, W(c, "30 years", t0) - .1, "30 YEARS", 1040, 160, 54, "pill")
        c.item(sh, gshield(INK2, 110), 220, 170, 1, None)
    for x, r, v, a, b, col in ((680, "AT 3%", 51, t3, t5, MONEY), (1240, "AT 6%", 73, t6, t7, BRICK)):
        printed(c, sh, t0 if done else a - .1, r, x, 975, 50, "tag")
        solid(c, sh, x, 900, 300, v * 8, col, None if done else b - .3)
        printed(c, sh, t0 if done else b - .1, f"£{v}m", x, 900 - v * 4, 60, "card")


# "Same stadium. Same seats. Same concerts."
def same(c, sh, t0, t1):
    bg(sh, "wall")
    ts, tc = W(c, "Same seats", t0), W(c, "Same concerts", t0)
    for k, (x, svg, t) in enumerate(((380, g(spurs(.29), 0, 80), None), (960, g(fold(SPN, 1.5), -95, 120) + g(fold(SPN, 1.5), 95, 120), ts - .1), (1540, g(guitar(.62, BRICK), 0, 90), tc - .1))):
        c.item(sh, rect(-250, -250, 500, 500, CREAM, 6, 12) + svg, x, 480, 1, t, "pop")


# "But the club would need roughly £22 million more every single year just to pay for the building."
def more22(c, sh, t0, t1):
    compare(c, sh, t0, t1, True)
    t2 = W(c, "£22", t0)
    c.item(sh, f'<path d="M530 492 H1390" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>', 0, 0, 1, t0 + .3, "fade")
    c.item(sh, rect(-150, -176, 300, 176, "#E0685A", 6, 4), 1240, 492, 1, t2 - .4, "fade")
    pen(c, sh, t2 - .1, "+£22m", 1640, 420, 170, BRICK, sfx="scribble")
