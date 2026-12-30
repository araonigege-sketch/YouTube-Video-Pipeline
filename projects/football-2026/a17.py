"""Part 17: money that does not depend on winning: Barcelona's seats, Germany's shirt, Europe's ball."""
from bench import *
import places as PL
from a16 import tagprice

BARCA = "#A5274B"


# "Which is why some of the smartest commercial ideas of 2026" / "were about making money that didn’t depend entirely on winning football matches."
def smart_ideas(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 620, 1000, 1.4, INV2, 1, "rest", "smile", t0, t1, 3)
    c.item(sh, bulb(2.4), 1260, 520, 1, t0 + .1, "pop")
    a.pose(t0 + .8, "think")


def not_depend(c, sh, t0, t1):
    split_floor(sh)
    tw = W(c, "winning", t0)
    c.item(sh, sack("€", 2.0), 480, 860, 1, None)
    c.item(sh, cup(1.7), 1440, 860, 1, t0 + .3, "pop")
    ln = c.item(sh, chain(690, 760, 1230, 760), 0, 0, 1, None)
    c.hide(ln, tw - .3, .3)
    c.item(sh, scissors(1.3), 960, 760, 1, tw - .7, "pop")


# "Barcelona, for instance, began selling time."
def selling_time(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("barcelona", 280), 560, 520, 1, None)
    c.item(sh, clock(1.35), 1300, 500, 1, W(c, "selling", t0) - .3, "pop")
    c.item(sh, tagprice("€", 1.0), 1520, 770, 1, W(c, "time.", t0), "drop", rot=8)


# "The club launched 2,000 premium seat licences at the rebuilt Spotify Camp Nou," / "lasting either 15 or 30 years, with hospitality included,"
def seats2000(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "rebuilt", t0)
    for k in range(4):
        c.item(sh, seat(BARCA if k % 2 else "#22459A", 1.35), 260 + (k % 2) * 260, 520 + k // 2 * 380, 1, None if k == 0 else t0 + .15 + k * .16, "pop")
    printed(c, sh, W(c, "2,000", t0) - .1, "2,000 SEATS", 390, 130, 60, "card")
    pic(c, sh, tc - .2, "campnou", "Spotify Camp Nou", 1250, 500, 900, 600, 2)


def years30(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, seat(BARCA, 2.1), 400, 780, 1, None)
    for k, (n, w) in enumerate((("15", "15"), ("30", "30"))):
        c.item(sh, cert(f"{n} YEARS", 520, 340, CREAM, BARCA), 1230 + k * 60, 320 + k * 400, 1, t0 + .05 if k == 0 else W(c, w, t0) - .1, "pop", rot=(-2, 2)[k])
    c.item(sh, cloche(.85), 720, 930, 1, W(c, "hospitality", t0) - .1, "pop")


# "and projected around €700 million in revenue from them over their lifetime."
def eur700(c, sh, t0, t1):
    bg(sh, "desk")
    pen(c, sh, W(c, "€700", t0) - .15, "€700 million", 960, 540, 230, CREAM, sfx="scribble")
    c.item(sh, badge("barcelona", 130), 960, 210, 1, t0, "pop")


# "That isn’t €700 million in the bank, and it isn’t €700 million a year."
def not_bank(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, bank_front(.95, "BANK"), 480, 860, 1, None)
    c.item(sh, cross(120), 690, 440, 1, W(c, "bank,", t0) - .1, "pop")
    t2 = W(c, "and it", t0)
    c.item(sh, calendar("", "1 YEAR", 1.7), 1440, 620, 1, t2 - .1, "drop")
    c.item(sh, cross(120), 1690, 360, 1, W(c, "a year.", t0), "pop")


# "What Barcelona is really selling is predictability: premium income for decades," / "whether the team wins or not."
def predictable(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "predictability:", t0)
    sh.add(rect(220, 860, 1480, 14, INK, 0, 7))
    c.item(sh, badge("barcelona", 130), 960, 200, 1, None)
    for k in range(8):
        c.item(sh, bundle(5, 130, "€"), 320 + k * 183, 855, 1, None if k == 0 else tp - .3 + k * .32, "up")


def win_or_not(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "or not.", t0)
    sh.add(rect(220, 860, 1480, 14, INK, 0, 7))
    for k in range(8):
        c.item(sh, bundle(5, 130, "€"), 320 + k * 183, 855, 1, None)
        w = k % 3 != 1
        c.item(sh, f'<circle r="54" fill="{MONEY if w else RED}" {p.S}/>' + T("W" if w else "L", 0, 20, 58, WHITE), 320 + k * 183, 520, 1, t0 + .05 + k * .16, "pop")


# "Some traditions turned out to have a price, too."
def traditions(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, PL.framed(0, 0, 560, 620, shirt(WHITE, "", 2.1, BLACK)), 900, 460, 1, None)
    c.item(sh, tagprice("€", 1.3), 1330, 760, 1, W(c, "price,", t0) - .2, "drop", rot=8)


# "Germany has played in Adidas since the 1954 World Cup," / "and 2026 was the last year of that partnership."
def germany54(c, sh, t0, t1):
    bg(sh, "wall")
    ta, t5 = W(c, "Adidas", t0), W(c, "1954", t0)
    c.item(sh, shirt(WHITE, "", 3.0, BLACK), 620, 560, 1, None)
    c.item(sh, flag("de", 150, 96), 620, 560, 1, t0 + .1, "pop")
    c.item(sh, badge("adidas", 200), 1330, 380, 1, ta - .2, "pop")
    printed(c, sh, t5 - .1, "SINCE 1954", 1330, 660, 64, "card")


def last26(c, sh, t0, t1):
    bg(sh, "wall")
    tl = W(c, "last", t0)
    c.item(sh, shirt(WHITE, "", 3.0, BLACK), 620, 560, 1, None)
    c.item(sh, flag("de", 150, 96), 620, 560, 1, None)
    k = c.item(sh, badge("adidas", 200), 1330, 380, 1, None)
    printed(c, sh, tl - .1, "1954–2026", 1330, 660, 64, "card")
    fall(c, k, t1 - .9, .7, 900)


# "From 1 January 2027, Nike takes over," / "in a deal agreed in 2024 and reported to be worth around €100 million a year, roughly double what Adidas paid."
def nike_in(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, shirt(WHITE, "", 3.0, BLACK), 620, 560, 1, None)
    c.item(sh, flag("de", 150, 96), 620, 560, 1, None)
    c.item(sh, calendar("JANUARY 2027", "1", 1.15), 1330, 740, 1, t0, "drop")
    c.item(sh, badge("nike", 200), 1330, 350, 1, W(c, "Nike", t0) - .15, "pop")


def nike100(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    t1_, td = W(c, "€100", t0), W(c, "double", t0)
    c.item(sh, badge("nike", 100), 720, 980, 1, None)
    solid(c, sh, 720, 900, 300, 560, MONEY, t0 + .5)
    printed(c, sh, t1_ - .1, "€100 MILLION A YEAR", 720, 270, 56, "card")
    solid(c, sh, 1220, 900, 300, 280, "#8FB3D9", td - .1)
    c.item(sh, badge("adidas", 100), 1220, 980, 1, W(c, "Adidas", t0) - .3, "pop")


# "In November, Nike also won the match ball for UEFA’s men’s club competitions from 2027," / "ending Adidas’s Champions League run that began in 2001."
def match_ball(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "match", t0)
    c.item(sh, badge("nike", 130), 480, 500, 1, None)
    c.item(sh, p.football(230), 960, 540, 1, tb - .3, "pop")
    c.item(sh, badge("uefa", 130), 1450, 500, 1, W(c, "UEFA’s", t0) - .1, "pop")
    printed(c, sh, W(c, "from 2027,", t0) - .1, "FROM 2027", 960, 900, 58, "pill")


def ucl_run(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("adidas", 170), 560, 340, 1, None)
    c.item(sh, badge("ucl", 170), 1360, 340, 1, W(c, "Champions", t0) - .2, "pop")
    sh.add(rect(330, 700, 1260, 14, INK, 0, 7))
    printed(c, sh, W(c, "2001.", t0) - .1, "2001", 560, 800, 60)
    printed(c, sh, t0 + .2, "2027", 1360, 800, 60)
    for x, t in ((560, W(c, "2001.", t0) - .1), (1360, t0 + .15)):
        c.item(sh, f'<circle r="24" fill="{RED}" {p.S}/>', x, 707, 1, t, "pop")


# "Even football’s most familiar symbols are contracts that come up for renewal."
def renewal(c, sh, t0, t1):
    bg(sh, "desk")
    tc = W(c, "contracts", t0)
    c.item(sh, shirt(WHITE, "", 1.9, BLACK), 460, 420, 1, None)
    c.item(sh, p.football(140), 460, 820, 1, t0 + .4, "pop")
    c.item(sh, sheet(520, 720, "CONTRACT", 8), 1230, 540, 1, tc - .15, "pop", rot=3)
    c.item(sh, stamp("RENEWAL", MONEY, 70), 1230, 800, 1, W(c, "renewal.", t0) - .1, "stamp", rot=-7)
