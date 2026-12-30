"""Part 4: record revenue is not profit, and why people ask to buy a piece."""
from bench import *
import places as PL


# "And all of this sat on top of an economy that was already growing."
def on_top(c, sh, t0, t1):
    bg(sh)
    tg = W(c, "growing.", t0)
    sh.add(rect(300, 900, 1320, 14, INK, 0, 7))
    for k in range(5):
        h = 130 + k * 110
        solid(c, sh, 500 + k * 230, 900, 180, h, MONEY, None if k == 0 else t0 + .15 + k * .55)
    b = c.item(sh, p.football(56), 1420, 270, 1, None)
    q = [(-920, 440), (-690, 330), (-460, 220), (-230, 110), (0, 0)]
    for k in range(4):
        slide(c, b, t0 + .15 + (k + 1) * .55, .4, *q[k], *q[k + 1])


# "In July, Deloitte reported"
def deloitte_book(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("", 560, 740, "#2E5E3A", f'<g transform="translate(16 -60)">' + rect(-210, -62, 420, 124, WHITE, 0, 10) + logo("deloitte", 0, 0, 66, 360) + "</g>"), 960, 540, 1, t0, "up", rot=-3)


# "that the European football market had passed €40 billion"
def deloitte40(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "passed", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 960, 900, 420, 610, MONEY, t0 + .05)
    sh.add(f'<line x1="560" y1="350" x2="1360" y2="350" stroke="{RED}" stroke-width="9" stroke-dasharray="26 18"/>')
    printed(c, sh, W(c, "€40", t0) - .1, "€40 BILLION", 1530, 350, 58, "card")


# "in revenue for the first time," / "reaching €40.2 billion in the twenty twenty-four to twenty-five season."
def reaching(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, stad(1000, "#4F86C6"), 960, 960, 1, None)
    pen(c, sh, W(c, "€40.2", t0) - .1, "€40.2 billion", 960, 380, 190, INK, sfx="scribble")
    printed(c, sh, W(c, "twenty twenty-four", t0) - .05, "2024–25", 960, 130, 52, "pill")


# "Premier League clubs alone earned a record £6.8 billion."
def pl68(c, sh, t0, t1):
    bg(sh)
    grid(c, sh, PL2425, 230, 610, 10, 162, 230, t0 + .02, .06, lambda n: disc(n, 92))
    c.item(sh, pl_badge(150, False), 560, 270, 1, None)
    printed(c, sh, W(c, "£6.8", t0) - .1, "£6.8 BILLION", 1180, 270, 70, "card")


# "But revenue isn’t profit."
def not_profit(c, sh, t0, t1):
    bg(sh, "desk")
    printed(c, sh, t0, "REVENUE", 520, 540, 70, "card")
    c.item(sh, nequal(1.25, CREAM), 960, 540, 1, W(c, "isn’t", t0) - .05, "pop")
    printed(c, sh, W(c, "profit.", t0) - .1, "PROFIT", 1390, 540, 70, "card")


# "Those same Premier League clubs lost £948 million before tax that season," / "up from £135 million the year before."
def lost948(c, sh, t0, t1):
    bg(sh)
    tl, tu = W(c, "£948", t0 - 7), W(c, "£135", t0 - 7)
    c.item(sh, pl_badge(130, False), 960, 140, 1, None)
    sh.add(rect(420, 280, 1080, 14, INK, 0, 7))
    i = c.item(sh, rect(-160, 0, 320, 480, RED, 6, 4), 1240, 294, 1, t0 + .15, "down")
    pen(c, sh, tl - .1, "£948 million", 1240, 930, 150, RED, sfx="scribble")
    if sh.t0 > tl:
        c.item(sh, rect(-160, 0, 320, 68, RED, 6, 4), 680, 294, 1, tu - .4, "down")
        printed(c, sh, tu - .05, "£135 MILLION", 680, 430, 50, "card")


# "Football wasn’t just getting bigger."
def bigger(c, sh, t0, t1):
    bg(sh, "wall")
    i = c.item(sh, p.football(300), 960, 540, 1, None)
    c.tween(i, t0 + .02, t1 - t0 - .3, "translate(0 0) scale(.55)", "translate(0 0) scale(1.15)", "power1.inOut")


# "It was discovering new ways to make money from the things people already loved about it."
def loved(c, sh, t0, t1):
    bg(sh, "cork")
    tl = W(c, "things", t0)
    its = (shirt(RED, "", 1.5), f'<g transform="scale(1.5)">{seat("#4F86C6")}</g>', p.football(110), ticket("", 330, 170))
    for k, s_ in enumerate(its):
        x = 330 + k * 420
        c.item(sh, s_, x, 430 + (60 if k == 1 else 0), 1, None if k == 0 else t0 + .1 + k * .3, "pop")
        c.item(sh, Y.price_tag("£"), x + 10, 760, 1.7, tl - .9 + k * .5, "drop", rot=(-8, 6, -5, 7)[k])


# "And when a business becomes that valuable,"
def valuable(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, glass_case(520, 560, f'<g transform="translate(0 -330)">{p.football(170)}</g>'), 960, 1000, 1, None)
    for k in range(4):
        c.item(sh, p.sparkle_star(44), (560, 1370, 620, 1330)[k], (420, 380, 720, 700)[k], 1, t0 + .3 + k * .35, "pop")


# "something rather predictable happens."
def knock(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(PL.door(960, 850, 380, 640, DARKWOOD))
    a = char(c, sh, 1420, 1000, 1.4, INV, -1, "rest", "smile", t0, t1, 2)
    a.walk(t0 + .02, t0 + 1.1, 1370)
    a.pose(t0 + 1.2, "holdup")
    for k in range(3):
        c.item(sh, f'<path d="M0 -26 L-34 -50 M0 0 H-46 M0 26 L-34 50" fill="none" {p.S} stroke-width="8"/>', 1110, 640, 1, t0 + 1.25 + k * .3, "pop", d=.15)


# "People start asking whether they can buy a piece of it."
def piece_of_it(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "piece", t0)
    c.item(sh, food_pie(210, .82), 960, 500, 1, None)
    k = c.item(sh, wedge(210, .18, "#D9A25A", -155), 960, 500, 1, None)
    slide(c, k, tp - .1, .6, 0, 0, -40, -110)
    c.item(sh, f'<circle r="84" fill="{WHITE}" {p.S} stroke-width="5"/>' + p.football(62), 960, 500, 1, None)
    for q, (x, lk) in enumerate(((300, INV), (640, INV2), (1290, INV3), (1630, SMALL))):
        a = char(c, sh, x, 1040, 1.15, lk, 1 if x < 960 else -1, "rest", "smile", t0, t1, 3 + q)
        a.pose(t0 + .15 + q * .3, "present" if q % 2 else "holdup")


lost948b = lost948
