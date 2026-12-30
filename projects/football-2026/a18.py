"""Part 18: women's football: money arriving fast, and not evenly."""
from bench import *
import places as PL

WCOL = "#4B8FD0"


def woman(c, sh, x, y, s, n, k, t0, t1, pose="rest", mouth="smile", col=WCOL, face=0, seed=1):
    return player(c, sh, "plain", x, y, s, face, pose, mouth, n, k, t0, t1, seed, shirt=col, legwear_color=WHITE, socks=col, hair=("bun", "long", "curly", "bun")[k % 4])


# "And then there’s the part of football that is still finding its customers."
def finding(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, .25, seed=71)
    a = woman(c, sh, 960, 1000, 1.45, 9, 1, t0, t1)
    b = c.item(sh, p.football(46), 1110, 960, 1, None)
    a.pose(t0 + 1.2, "wave")


# "Deloitte reported that Women’s Super League clubs earned £90 million in the ... season," / "up 39% in a single year."
def wsl90(c, sh, t0, t1):
    bg(sh)
    t9 = W(c, "£90", t0)
    c.item(sh, badge("deloitte", 90), 330, 200, 1, None)
    printed(c, sh, W(c, "Women’s", t0) - .1, "WOMEN’S SUPER LEAGUE", 1060, 200, 54)
    c.item(sh, bundle(12, 440, "£"), 960, 900, 1, t9 - .6, "up")
    printed(c, sh, t9 - .1, "£90 MILLION", 960, 400, 66, "card")


def up39(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 700, 900, 300, 403, "#8FB3D9", None)
    solid(c, sh, 1220, 900, 300, 560, MONEY, t0 + .1)
    pen(c, sh, W(c, "39%", t0) - .2, "+39%", 1220, 270, 170, MONEY, sfx="scribble")


# "The league also grew from 12 clubs to 14 for the ... season."
def grew14(c, sh, t0, t1):
    bg(sh, "wall")
    t14 = W(c, "14", t0)
    for k in range(14):
        x, y = 330 + (k % 7) * 210, 350 + (k // 7) * 260
        c.item(sh, gshield(GCOLS[k % 8], 130), x, y, 1, (None if k == 0 else t0 + .1 + k * .06) if k < 12 else t14 - .15 + (k - 12) * .2, "pop")
        if k >= 12:
            ring(c, sh, t14 + .3 + (k - 12) * .2, x, y + 10, 96, 104, MONEY, 9)
    printed(c, sh, t14, "14 CLUBS", 960, 860, 60, "pill")


# "International transfer spending in women’s football more than doubled" / "to a record $28.6 million during the summer window."
def doubled(c, sh, t0, t1):
    bg(sh)
    td = W(c, "doubled", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    c.item(sh, shirt(WCOL, "", 1.2), 620, 330, 1, None)
    solid(c, sh, 700, 900, 300, 240, "#8FB3D9", t0 + .2)
    solid(c, sh, 1220, 900, 300, 560, MONEY, td - .4)
    printed(c, sh, td, "MORE THAN DOUBLE", 1220, 260, 54, "card")


def usd286(c, sh, t0, t1):
    bg(sh, "desk")
    pen(c, sh, W(c, "$28.6", t0) - .15, "$28.6 million", 960, 480, 220, CREAM, sfx="scribble")
    printed(c, sh, W(c, "record", t0) - .1, "RECORD", 960, 660, 58, "pill")
    for k in range(5):
        c.item(sh, shirt((WCOL, "#C8202F", MUSTARD, "#5C9A57", PURPLE)[k], "", .95), 520 + k * 220, 860, 1, t0 + 1.0 + k * .2, "pop")


# "And the Women’s Super League’s new American broadcasting agreement with CBS" / "reportedly quadrupled the value of its media rights in the United States."
def cbs(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "CBS", t0)
    c.item(sh, telly(760, 450, "cbssports" if L("cbssports") else None, 130), 960, 500, 1, None)
    c.item(sh, flag("us", 190, 126), 380, 330, 1, W(c, "American", t0) - .1, "pop")
    if not L("cbssports"):
        c.item(sh, rect(-190, -90, 380, 180, WHITE, 0, 14) + T("CBS", 0, 48, 130), 960, 470, 1, tb - .15, "pop")


def quadrupled(c, sh, t0, t1):
    bg(sh)
    tq = W(c, "quadrupled", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 700, 900, 300, 160, "#8FB3D9", None)
    for k in range(4):
        solid(c, sh, 1220, 900 - k * 160, 300, 160, MONEY, tq - .3 + k * .22)
    printed(c, sh, tq + .5, "4×", 960, 420, 90, "card")
    c.item(sh, flag("us", 170, 112), 700, 560, 1, W(c, "United", t0) - .1, "pop")


# "And in 2026, investors started paying serious money for women’s football."
def serious_money(c, sh, t0, t1):
    bg(sh, "wall")
    w = woman(c, sh, 960, 1000, 1.35, 10, 0, t0, t1, seed=5)
    for k, (q, x, f) in enumerate(((INV, 420, 1), (INV2, 1500, -1))):
        a = char(c, sh, x, 1000, 1.35, q, f, "rest", "smile", t0, t1, 7 + k)
        a.pose(t0 + .6 + k * .5, "present")
        c.item(sh, bundle(9, 190, "$"), x + f * 265, 1000, 1, t0 + .8 + k * .5, "up")


# "In November, Gotham FC, the reigning champions of America’s National Women’s Soccer League,"
def gotham(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("gotham", 330), 640, 500, 1, None)
    c.item(sh, cup(1.9), 1300, 860, 1, W(c, "champions", t0) - .15, "pop")
    printed(c, sh, t0 + .3, "GOTHAM FC", 640, 780, 60)


# "raised $100 million at a reported valuation of $350 million, a record for a women’s football club."
def raised100(c, sh, t0, t1):
    bg(sh)
    t1_, tv = W(c, "$100", t0), W(c, "$350", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    c.item(sh, badge("gotham", 130), 640, 330, 1, None)
    solid(c, sh, 700, 900, 300, 170, MONEY, t0 + .1)
    printed(c, sh, t1_ - .1, "$100 MILLION RAISED", 700, 660, 48, "card")
    solid(c, sh, 1220, 900, 300, 595, "#8FB3D9", tv - .5)
    printed(c, sh, tv - .1, "VALUED AT $350 MILLION", 1290, 250, 48, "card")


def gotham_record(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("gotham", 330), 960, 470, 1, None)
    c.item(sh, stamp("RECORD", RED, 96), 960, 820, 1, W(c, "record", t0) - .1, "stamp", rot=-6)


# "Just seven months earlier, Forbes had estimated its value at $190 million." / "That was an estimate rather than a transaction, but the new investment shows just how high expectations had risen."
def forbes190(c, sh, t0, t1):
    bg(sh, "desk")
    t9 = W(c, "$190", t0)
    c.item(sh, rect(-280, -370, 560, 740, WHITE, 6, 8) + f'<g transform="translate(0 -240)">{logo("forbes", 0, 0, 92)}</g><g transform="translate(0 40)">{logo("gotham", 0, 0, 260)}</g>', 640, 540, 1, None, rot=-3)
    printed(c, sh, t9 - .1, "$190 MILLION", 1330, 520, 68, "card")


def estimate(c, sh, t0, t1):
    bg(sh, "desk")
    tr = W(c, "transaction,", t0)
    c.item(sh, calculator(1.2), 560, 500, 1, None)
    printed(c, sh, W(c, "estimate", t0) - .1, "ESTIMATE", 560, 880, 56, "pill")
    c.item(sh, nequal(1.4, CREAM), 960, 500, 1, tr - .5, "pop")
    c.item(sh, sheet(380, 480, "DEAL", 6, seal=RED), 1360, 500, 1, tr - .3, "pop", rot=3)
    printed(c, sh, tr, "TRANSACTION", 1360, 880, 56, "pill")


def hopes_risen(c, sh, t0, t1):
    bg(sh)
    tr = W(c, "risen.", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 700, 900, 300, 323, "#C9CFC6", None)
    printed(c, sh, t0, "$190M", 700, 500, 56, "plain")
    solid(c, sh, 1220, 900, 300, 595, MONEY, t0 + .4)
    printed(c, sh, t0 + .9, "$350M", 1220, 240, 56, "plain")
    c.item(sh, up(MONEY, 1.6), 960, 420, 1, tr - .2, "up")


# "Small next to the men’s game. But growing much faster."
def small_faster(c, sh, t0, t1):
    bg(sh, "sky")
    tg = W(c, "growing", t0)
    c.item(sh, tree(1.7), 560, 900, 1, None)
    a = c.item(sh, sapling(.7), 1360, 900, 1, None)
    c.hide(a, tg, .15)
    c.item(sh, sapling(1.9), 1360, 900, 1, tg, "grow")
    printed(c, sh, t0 + .1, "MEN’S GAME", 560, 985, 48)
    printed(c, sh, t0 + .3, "WOMEN’S GAME", 1360, 985, 48)


# "The money isn’t evenly shared, though."
def not_even(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(300, 880, 1320, 14, INK, 0, 7))
    for k, n in enumerate((13, 9, 3, 2, 1)):
        x = 440 + k * 260
        c.item(sh, bundle(n, 170, "£"), x, 875, 1, None if k == 0 else t0 + .15 + k * .22, "up")


# "In England, the top four clubs generated 71% of all WSL revenue."
def top_four(c, sh, t0, t1):
    bg(sh)
    t7 = W(c, "71%", t0)
    c.item(sh, wedge(330, .71, MONEY, -90), 700, 560, 1, None, "pop")
    c.item(sh, wedge(330, .29, "#D9D2C0", -90 + 255.6), 700, 560, 1, None)
    for k in range(4):
        c.item(sh, gshield(GCOLS[k], 140), 1250 + (k % 2) * 240, 420 + k // 2 * 260, 1, W(c, "top four", t0) - .1 + k * .14, "pop")
    pen(c, sh, t7 - .15, "71%", 790, 690, 190, CREAM, sfx="scribble")


# "More than a quarter of WSL clubs’ income was group income," / "including contributions from their wider clubs and allocations from shared commercial agreements."
def group_income(c, sh, t0, t1):
    bg(sh)
    tq = W(c, "quarter", t0)
    c.item(sh, f'<circle r="330" fill="#D9D2C0" {p.S}/>', 960, 520, 1, None)
    c.item(sh, wedge(330, .27, PURPLE, -90), 960, 520, 1, tq - .3, "pop")
    printed(c, sh, W(c, "group", t0) - .1, "GROUP INCOME", 1480, 330, 56, "card")


def wider_club(c, sh, t0, t1):
    bg(sh, "sky")
    tw, ts = W(c, "wider", t0), W(c, "shared", t0)
    c.item(sh, stad(700, "#2F5D9E"), 480, 900, 1, None)
    woman(c, sh, 1450, 1000, 1.3, 9, 1, t0, t1, col="#2F5D9E")
    coins_fly(c, sh, tw - .3, 620, 560, 1330, 720, 7, .16, .8, 26, -140, "£")
    c.item(sh, sheet(230, 300, "", 4, seal=RED), 1000, 320, 1, ts - .1, "pop", rot=-4)
    coins_fly(c, sh, ts + .3, 1080, 380, 1370, 680, 5, .16, .6, 26, -40, "£")


# "At Arsenal, Aston Villa and Everton it was more than half."
def more_half(c, sh, t0, t1):
    bg(sh, "wall")
    th = W(c, "more than half.", t0)
    for k, (n, w) in enumerate((("arsenal", None), ("astonvilla", "Villa"), ("everton", "Everton"))):
        x = 480 + k * 480
        t = None if w is None else W(c, w, t0) - .3
        c.item(sh, badge(n, 200), x, 300, 1, t, "pop")
        c.item(sh, f'<circle r="140" fill="#D9D2C0" {p.S}/>', x, 660, 1, t, "pop")
        c.item(sh, wedge(140, .55, PURPLE, -90), x, 660, 1, th - .1 + k * .12, "pop")
    printed(c, sh, th, "MORE THAN HALF", 960, 900, 56, "card")


# "A rising valuation isn’t the same thing as a profit."
def worth_profit(c, sh, t0, t1):
    bg(sh, "wall")
    tn, tp = W(c, "isn’t", t0), W(c, "profit.", t0)
    c.item(sh, rect(-260, -200, 520, 400, WHITE, 6, 10) + f'<path d="M-200 120 L-90 40 L10 70 L190 -120" fill="none" stroke="{MONEY}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>', 500, 480, 1, None)
    printed(c, sh, t0 + .3, "VALUATION", 500, 780, 56, "pill")
    c.item(sh, nequal(1.5), 960, 480, 1, tn, "pop")
    c.item(sh, sack("£", 2.0), 1420, 680, 1, tp - .2, "pop")
    printed(c, sh, tp, "PROFIT", 1420, 780, 56, "pill")
