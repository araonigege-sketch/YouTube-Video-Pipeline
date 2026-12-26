"""Part 10: an Englishman in charge, and what football is really selling."""
from bench import *
import places as PL


# "So who replaced the man in charge of Turkish refereeing?"
def empty_chair(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, crest("tff", 210), 960, 230, 1, None)
    c.item(sh, armchair(INK2, 1.6), 960, 1010, 1, None)
    c.item(sh, f'<g transform="translate(-20 0)">{whistle(.95)}</g>', 960, 730, 1, W(c, "refereeing?", t0) - .4, "drop")


# "In August 2026, the federation had hired Anthony Taylor,"
def taylor_map(c, sh, t0, t1):
    g = eu_map(c, sh, {"Turkey": TR_FILL, "United Kingdom": "#9DB07C"}, [("manchester", "istanbul")], ((-12, 34), (45, 58)))
    route(c, sh, g, "manchester-istanbul", W(c, "hired", t0) - .5, 1.3)
    fly(c, sh, g, "manchester-istanbul", W(c, "hired", t0) - .3, 1.6, whistle(1), .6)
    pic(c, sh, W(c, "Anthony", t0) - .25, "taylor", "Anthony Taylor", 1640, 300, 400, 400, 3)
    printed(c, sh, t0 + .1, "AUGUST 2026", 300, 960, 46, "pill")


# "one of the best-known referees in Premier League history, as its director of elite refereeing."
def taylor_pl(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "taylor", "Anthony Taylor", 600, 540, 620, 600, -3)
    c.item(sh, badge("premierleague", 180), 1380, 420, 1, W(c, "Premier", t0) - .2, "pop")
    td = W(c, "director", t0)
    printed(c, sh, td - .1, "DIRECTOR OF ELITE REFEREEING", 1380, 690, 44, "card")


# "On 20 October, it made him chairman of the entire Central Referees’ Committee."
def chairman(c, sh, t0, t1):
    bg(sh, "wall")
    tc, tr = W(c, "chairman", t0), W(c, "Central", t0)
    c.item(sh, crest("tff", 210), 960, 210, 1, None)
    c.item(sh, armchair(INK2, 1.6), 960, 1010, 1, None)
    i = c.item(sh, rect(-330, -120, 660, 240, WHITE, 6, 12) + T("ANTHONY TAYLOR", 0, -26, 58) + T("CHAIRMAN", 0, 62, 58, RED), 960, 760, 1, tc - .1, "drop", sfx="thud")
    printed(c, sh, tr, "CENTRAL REFEREES’ COMMITTEE", 960, 390, 46, "tag")
    printed(c, sh, t0 + .1, "20 OCTOBER", 330, 130, 44, "pill")


# "Turkish football had gone from borrowing a foreign referee for one derby" / "to putting an Englishman in charge of its refereeing."
def from_to(c, sh, t0, t1):
    bg(sh, "cork")
    tb, tp = W(c, "borrowing", t0), W(c, "putting", t0)
    pic(c, sh, tb - .5, "vincic", "Slavko Vinčić", 480, 460, 480, 460, -3)
    printed(c, sh, W(c, "one derby", t0) - .1, "ONE DERBY", 480, 860, 52, "card")
    arrow(c, sh, tp - .4, 830, 460, 1080, 460, CREAM, 0, 16, .4)
    pic(c, sh, tp + .05, "taylor", "Anthony Taylor", 1440, 460, 480, 460, 3)
    pen(c, sh, W(c, "in charge", t0) - .1, "in charge", 1440, 870, 150, RED, sfx="scribble")


# "That matters for the business, too."
def business(c, sh, t0, t1):
    bg(sh)
    c.item(sh, whistle(2.3), 600, 560, 1, None)
    arrow(c, sh, t0 + .4, 930, 560, 1130, 560, INK, 0, 16, .35)
    c.item(sh, sack("€", 2.1), 1400, 750, 1, W(c, "business,", t0) - .1, "pop")


# "Fans, sponsors and broadcasters aren’t just paying to watch talented athletes."
def payers(c, sh, t0, t1):
    bg(sh, "wall")
    lks = (("Fans,", FAN_GS, ticket("", 190, 96, MUSTARD, f'<g transform="translate(-20 0) scale(.5)">{p.football(60)}</g>')),
           ("sponsors", BOSS, shirt(SKY, rect(-38, -34, 76, 46, WHITE, 4, 6), .95)), ("broadcasters", TVEXEC, tv(180, 108, pitch_tv(180, 108), stand=False)))
    for k, (w, lk, it) in enumerate(lks):
        x, t = 480 + k * 480, (t0 + .05 if k == 0 else W(c, w, t0) - .2)
        ch = char(c, sh, x, 1000, 1.4, lk, 0, "rest", "smile", t0, t1, k)
        ch.pose(t, "holdup")
        hx, hy = hand_xy(x, 1000, 1.4, "holdup")
        c.item(sh, it, hx + (0, 0, 60)[k], hy - (92 if k == 1 else 60), 1, t + .15, "pop")
        c.item(sh, coin(46, "€"), x - 130, 600, 1, W(c, "paying", t0) - .2 + k * .3, "drop")
    

# "A film can still be enjoyable when you know the ending."
def film(c, sh, t0, t1):
    sh.surface = "night"
    sh.add(rect(0, 0, 1920, 1080, "#34434B", 0) + rect(350, 110, 1220, 560, CREAM, 8, 8))
    c.item(sh, T("THE END", 0, 40, 130), 960, 390, 1, W(c, "ending.", t0) - .5, "fade")
    for row, (y, n, off) in enumerate(((880, 9, 0), (1040, 10, -90))):
        sh.add("".join(f'<g transform="translate({200 + off + k * 190} {y})"><circle cy="-60" r="50" fill="{("#22282C", "#5A4632", "#3A2A1E", "#7A5B3C")[(k + row) % 4]}"/>' + rect(-80, -26, 160, 200, BRICK, 5, 22) + "</g>" for k in range(n)))


# "Football is selling something different."
def ticket_sale(c, sh, t0, t1):
    bg(sh)
    c.item(sh, ticket("", 860, 420, MUSTARD, f'<g transform="translate(-100 0)">{p.football(130)}</g>'), 960, 540, 1, t0 + .02, "pop", rot=-3)


# "It’s selling the belief that nobody has decided the ending before the game begins."
def undecided(c, sh, t0, t1):
    PL.pitch(sh, True, "SÜPER LİG", RED, cols=(GSR, GSY, FBN, FBY, WHITE), hoard_at=(330, 1590))
    tn = W(c, "nobody", t0)
    sh.add(rect(560, 70, 800, 320, "#1E2A31", 8, 18))
    for n, x in (("galatasaray", 700), ("fenerbahce", 1220)):
        sh.add(f'<circle cx="{x}" cy="230" r="92" fill="{WHITE}"/>' + logo(n, x, 230, 140))
    c.item(sh, T("? : ?", 0, 44, 130, MUSTARD), 960, 230, 1, tn, "pop")
    r = player(c, sh, "ref", 960, 1010, 1.25, 0, "rest", "flat", None, 0, t0, t1, 1)
    r.pose(W(c, "begins.", t0) - .5, "holdup")
    hx, hy = hand_xy(960, 1010, 1.25, "holdup")
    c.item(sh, whistle(.5), hx - 20, hy - 24, 1, W(c, "begins.", t0) - .35, "pop")


# "By the way, if you enjoy exploring the systems behind football and not just the results, consider subscribing to Football Telly."
def cta(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "consider subscribing", t0)
    h = char(c, sh, 640, 1000, 1.5, HOST, 1, "rest", "smile", t0, t1, 20)
    h.pose(t0 + .4, "present")
    s1 = c.item(sh, rect(-300, -200, 600, 400, "#1E2A31", 7, 16) + T("2 : 1", 0, 46, 130, MUSTARD), 1360, 500, 1, W(c, "results,", t0) - .3, "pop") if W(c, "results,", t0) < t1 - .5 else None
    if s1:
        c.hide(s1, ts - .1, .15)
    c.item(sh, rect(-290, -74, 580, 148, RED, 7, 74) + T("SUBSCRIBE", 0, 25, 74, WHITE), 1360, 520, 1, ts + .1, "pop", sfx="ding")
    h.pose(ts, "point").mouth(ts, "grin").pose(ts + 1.1, "wave")


# "There’s a business story behind almost every scoreline."
def scoreline(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "business", t0)
    c.item(sh, bundle(6, 300), 600, 850, 1, tb - .1, "up")
    c.item(sh, bundle(9, 300), 960, 850, 1, tb, "up")
    c.item(sh, bundle(6, 300), 1320, 850, 1, tb + .1, "up")
    sh.add(rect(560, 330, 800, 360, "#1E2A31", 8, 18) + T("3 : 2", 960, 566, 170, MUSTARD))
