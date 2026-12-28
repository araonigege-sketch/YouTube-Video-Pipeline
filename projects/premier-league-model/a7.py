"""Part 7: the league needs a buyer, the price stopped rising, so it starts making its own television."""
from bench import *
import places as PL


# "But there’s one problem with building a business this powerful around television rights."
def one_leg(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "television", t0)
    sh.add(rect(420, 960, 1080, 14, INK, 0, 7))
    c.item(sh, telly(300, 180), 960, 814, 1, None)
    for k in range(13):
        c.item(sh, bundle(1, 620 if k % 2 else 600), 960 + (k % 3 - 1) * 8, 706 - k * 25, 1, None if k < 3 else t0 + .15 + (k - 3) * .14, "drop")
    c.item(sh, pl_badge(140), 960, 280, 1, t0 + 2.0, "drop")


# "Much of your income still depends on somebody else being willing to buy them."
def needs_buyer(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "willing", t0)
    a = char(c, sh, 520, 1000, 1.4, PLM, 1, "present", "smile", t0, t1, 1)
    hx, hy = hand_xy(520, 1000, 1.4, "present")
    c.item(sh, folder("TV RIGHTS", PURPLE, 260, 180).replace(f'fill="{INK}"', f'fill="{WHITE}"'), hx + 90, hy + 10, 1, None)
    b = char(c, sh, 1360, 1000, 1.4, TVEXEC, -1, "rest", "flat", t0, t1, 2)
    b.pose(t0 + 1.1, "think").look_at(t0 + 1.2, .3, -.8)
    a.feel(tb, "worried")


# "And look closely at that domestic deal."
def look_deal(c, sh, t0, t1):
    bg(sh, "desk")
    s_, _ = big_sheet(980, 860, 6, "DOMESTIC DEAL")
    c.item(sh, s_, 960, 560, 1, None)
    m = c.item(sh, p.magnifier(150), 1010, 560, 1, None)
    slide(c, m, t0 + .05, 1.2, 620, 260, 0, 0)


# "From 2025, the number of live matches available to British broadcasters" / "increased from around 215 a season to 270."
def matches270(c, sh, t0, t1):
    bg(sh)
    t2, t7 = W(c, "215", t0), W(c, "270.", t0)
    printed(c, sh, t0 + .05, "LIVE MATCHES A SEASON", 960, 140, 48, "tag")
    ball = f'<g transform="scale(.72)">{p.football(46)}</g>'
    for k in range(27):
        x, y = 390 + (k % 9) * 142, 330 + (k // 9) * 150
        if k < 21:
            c.item(sh, tv(76, 48, pitch_tv(76, 48), stand=False), x, y, 1, None if k == 0 else t0 + .1 + k * .15, "pop", d=.3)
        else:
            c.item(sh, tv(76, 48, pitch_tv(76, 48).replace("#7FB07A", MUSTARD), stand=False), x, y, 1, t7 - .7 + (k - 21) * .12, "pop", d=.3)
    a = printed(c, sh, t2 - .1, "215", 780, 850, 110, "plain")
    arrow(c, sh, t7 - .5, 910, 850, 1020, 850, INK, 0, 14, .3)
    printed(c, sh, t7 - .1, "270", 1160, 850, 110, "plain")


# "Yet the annual value barely moved," / "rising from roughly £1.63 billion to £1.67 billion."
def barely(c, sh, t0, t1):
    bg(sh)
    tb, t3, t7 = W(c, "barely", t0), W(c, "£1.63", t0), W(c, "£1.67", t0)
    sh.add(rect(380, 860, 1160, 14, INK, 0, 7))
    solid(c, sh, 660, 860, 300, 408, EURO, None)
    solid(c, sh, 1260, 860, 300, 418, EURO, t0 + .4, "up")
    pen(c, sh, tb - .1, "barely moved", 960, 270, 140, RED, sfx="scribble")
    printed(c, sh, t3 - .05, "£1.63 BILLION", 660, 940, 48, "tag")
    printed(c, sh, t7 - .05, "£1.67 BILLION", 1260, 940, 48, "tag")


# "In fact, the live television rights agreement the Premier League signed back in 2015"
def deal2015(c, sh, t0, t1):
    bg(sh, "desk")
    s_, ys = big_sheet(700, 880, 8, "LIVE TV RIGHTS")
    c.item(sh, s_, 720, 540, 1, None, rot=-2)
    stroke(c, sh, W(c, "signed", t0) - .1, "M560 900 q60 -70 110 -10 t90 -10 t80 0 t70 -20", .7, INK, 9, 700)
    c.item(sh, calendar("", "2015", 1.35, PURPLE), 1430, 520, 1, W(c, "2015", t0) - .35, "drop")


# "was already worth more than £1.7 billion a year."
def already17(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(380, 860, 1160, 14, INK, 0, 7))
    solid(c, sh, 660, 860, 300, 440, MUSTARD, None)
    solid(c, sh, 1260, 860, 300, 418, EURO, t0 + .8, "up")
    printed(c, sh, t0, "2015 DEAL", 660, 940, 48, "tag")
    printed(c, sh, t0 + 1.1, "TODAY’S DEAL", 1260, 940, 48, "tag")
    printed(c, sh, W(c, "£1.7", t0) - .1, "OVER £1.7 BILLION A YEAR", 960, 250, 56, "card")


# "A decade later, the league is making considerably more football available" / "without generating much more money from its domestic television agreements."
def more_for_same(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "without", t0)
    sh.add(rect(250, 900, 1420, 14, INK, 0, 7))
    n = 0
    for r_ in range(5):
        for k in range(6 - r_):
            c.item(sh, p.football(50), 340 + r_ * 52 + k * 104, 850 - r_ * 90, 1, None if n < 6 else t0 + .15 + (n - 6) * .13, "drop")
            n += 1
    c.item(sh, bundle(8, 260), 1330, 900, 1, tw - .3, "up")
    i = c.item(sh, bundle(1, 260), 1330, 700, 1, W(c, "much more", t0) + .2, "drop")


# "So it has started building something else."
def building(c, sh, t0, t1):
    PL.building_site(sh)
    sh.add(PL.crane(420, 900, 640))
    c.item(sh, f'<g transform="translate(0 -236)">{telly(620, 360, stand=False)}</g>' + rect(-260, -40, 60, 40, GREY, 5) + rect(200, -40, 60, 40, GREY, 5), 1180, 900, 1, None)
    i = c.item(sh, pl_badge(120), 1180, 664, 1, W(c, "building", t0) - .1, "drop")


# "For around 20 years, the league’s international coverage was produced in partnership with the agency IMG."
def img20(c, sh, t0, t1):
    bg(sh, "wall")
    tp, ti = W(c, "partnership", t0), W(c, "IMG.", t0)
    c.item(sh, pl_badge(140), 480, 250, 1, None)
    if L("img"):
        c.item(sh, badge("img", 130), 1360, 250, 1, ti - .15, "pop")
    else:
        c.item(sh, rect(-150, -92, 300, 184, WHITE, 5, 18) + T("IMG", 0, 34, 96, BLACK), 1400, 250, 1, ti - .15, "pop")
    a = char(c, sh, 660, 1000, 1.35, PLM, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1260, 1000, 1.35, TVEXEC, -1, "rest", "smile", t0, t1, 2)
    a.walk(tp - 1.2, tp - .2, 858)
    b.walk(tp - 1.2, tp - .2, 1062)
    a.pose(tp - .1, "shake")
    b.pose(tp - .1, "shakeL")
    printed(c, sh, W(c, "20 years,", t0) - .05, "20 YEARS", 960, 250, 54, "pill")


# "In November 2024, the clubs voted unanimously"
def voted(c, sh, t0, t1):
    bg(sh)
    tu = W(c, "voted", t0)
    printed(c, sh, t0 + .02, "NOVEMBER 2024", 960, 140, 48, "pill")
    for k in range(20):                          # not the 2025/26 badges: three of those clubs were not in the league in 2024
        x, y = 195 + (k % 10) * 170, 420 + (k // 10) * 300
        c.item(sh, gshield(GCOLS[k % 8], 110), x, y, 1, None)
        c.item(sh, p.tick(60), x, y + 118, 1, tu - .1 + k * .05, "pop", d=.25)


# "to bring international media production in-house from the twenty twenty-six to twenty-seven season."
def in_house(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    ti = W(c, "in-house", t0)
    win = "".join(rect(-330 + k * 120, -500, 80, 90, SOFT_BLUE, 4, 4) for k in range(6))
    sh.add(f'<g transform="translate(1290 900)">' + rect(-400, -560, 800, 560, WHITE, 7, 6) + rect(-330, -330, 660, 330, "#4E5D62", 6, 6) + win + "</g>")
    i = c.item(sh, f'<g transform="scale(1.02)">{X.satellite_truck()}</g>', 1290, 900, 1, None)
    slide(c, i, t0 + .05, ti - t0 + .4, -1000, 0, 0, 0, ease="power1.inOut")
    c.item(sh, pl_badge(110), 1290, 300, 1, None)
    printed(c, sh, W(c, "twenty twenty-six", t0) - .05, "FROM 2026–27", 470, 200, 48, "pill")


# "The result is Premier League Studios, based at Olympia in London."
def studios(c, sh, t0, t1):
    g = eu_map(c, sh, {"United Kingdom": UK_FILL}, [], ((-6.0, 50.0), (3.4, 55.0)), dx=-330)
    x, y = g["points"]["london"]
    c.item(sh, p.pin(RED), x, y, 1.0, W(c, "Olympia", t0) - .5, "drop")
    sign_ = rect(-370, -150, 740, 300, PURPLE, 7, 16) + T("PREMIER LEAGUE", 0, -22, 60, WHITE) + T("STUDIOS", 0, 80, 84, WHITE)
    c.item(sh, sign_, 1400, 420, 1, W(c, "Premier", t0) - .3 if W(c, "Premier", t0) > t0 + .5 else None, "pop")
    printed(c, sh, W(c, "Olympia", t0) - .05, "OLYMPIA, LONDON", 1400, 690, 50, "tag")


# "The league already owned its rights."
def owned(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, cert("TV RIGHTS", 820, 560, CREAM, PURPLE), 960, 580, 1, None, rot=-2)
    c.item(sh, pl_badge(110), 960, 262, 1, W(c, "owned", t0) - .15, "pop")


# "Now it has greater control over the product it delivers to broadcasters as well."
def control(c, sh, t0, t1):
    bg(sh)
    td = W(c, "delivers", t0)
    cam = rect(-120, -80, 190, 130, BLACK, 6, 14) + f'<path d="M70 -40 L140 -76 V46 L70 14 Z" fill="{INK2}" {p.S}/><circle cx="-70" cy="-116" r="40" fill="{INK2}" {p.S}/><circle cx="24" cy="-116" r="40" fill="{INK2}" {p.S}/><path d="M-26 50 L-90 230 M-26 50 L-26 230 M-26 50 L40 230" {p.S} stroke-width="14"/>'
    c.item(sh, cam, 330, 520, 1.15, None)
    c.item(sh, pl_badge(150), 900, 520, 1, t0 + .5, "pop")
    arrow(c, sh, t0 + .35, 520, 520, 640, 520, INK, 0, 14, .3)
    for k in range(3):
        y = 230 + k * 290
        arrow(c, sh, td - .3 + k * .2, 1160, 520, 1330, y + (520 - y) * .12, INK, 0, 12, .3)
        c.item(sh, telly(280, 164), 1540, y, 1, td + k * .2, "pop")
