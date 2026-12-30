"""Part 9: France: its own streaming service, the pirates, and beIN's guaranteed number."""
from bench import *
import places as PL


def ligue_logo(h=100):
    return logo("ligue1", 0, 0, h)


def l1plus(w=420, h=250):
    """The league's own channel on a screen: its mark with the plus beside it."""
    k = h / 250
    return telly(w, h, None) + f'<g transform="scale({k:.3f})">' + rect(-116, -84, 232, 168, WHITE, 0, 14) + f'<g transform="translate(-34 0)">{logo("ligue1", 0, 0, 138)}</g>' + T("+", 58, 34, 120) + "</g>"


def pirate(s=1.0):
    """A pirate stream: a screen with a skull-less flag, crossed bones only."""
    return (f'<g transform="scale({s})">' + tv(300, 180, "", BLACK) + f'<g stroke="{WHITE}" stroke-width="13" stroke-linecap="round"><path d="M-52 34 L52 -20 M52 34 L-52 -20"/></g>'
            f'<ellipse cy="-26" rx="38" ry="34" fill="{WHITE}"/><rect x="-20" y="0" width="40" height="18" rx="5" fill="{WHITE}"/><circle cx="-14" cy="-24" r="9" fill="{BLACK}"/><circle cx="14" cy="-24" r="9" fill="{BLACK}"/></g>')


# "Start in France."
def start_france(c, sh, t0, t1):
    g = eu_map(c, sh, {"France": "#8FB3D9"}, box=((-7, 41), (11, 52)))
    x, y = g["points"]["paris"]
    c.item(sh, badge("ligue1", 150), 960, 600, 1, t0 + .15, "pop")


# "After its deal with DAZN collapsed," / "French football ran one of the boldest experiments in the sport:"
def dazn_falls(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "collapsed,", t0)
    c.item(sh, badge("ligue1", 170), 500, 470, 1, None)
    k = c.item(sh, badge("dazn", 200), 1420, 470, 1, None)
    ln = c.item(sh, rect(-250, -9, 500, 18, INK, 0, 9), 960, 470, 1, None)
    c.hide(ln, tc - .1, .1)
    c.tween(k, tc, .7, "translate(0 0) rotate(0)", "translate(40 380) rotate(24)", "bounce.out")


def experiment(c, sh, t0, t1):
    bg(sh, "desk")
    a = f'<path d="M-46 -230 H46 M-34 -230 V-70 L-150 130 Q-164 170 -120 170 H120 Q164 170 150 130 L34 -70 V-230" fill="{WHITE}" {p.S}/><path d="M-84 24 H84 L142 128 Q150 160 116 160 H-116 Q-150 160 -142 128 Z" fill="#4F86C6"/>'
    c.item(sh, a, 960, 640, 1.5, None)
    for k in range(6):
        i = c.item(sh, f'<circle r="{16 + k % 3 * 7}" fill="{WHITE}" opacity=".85"/>', 900 + (k * 47) % 140, 700, 1, t0 + .2 + k * .5, "pop")
        slide(c, i, t0 + .2 + k * .5, 1.2, 0, 0, 0, -90)
    c.item(sh, badge("ligue1", 110), 960, 790, 1, t0 + .8, "pop")


# "its own streaming service, Ligue 1 Plus."
def own_service(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, l1plus(980, 580), 960, 450, 1, t0, "pop")


# "It attracted around 1.1 million subscribers, a genuine achievement,"
def subs11(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "1.1", t0)
    for k in range(11):
        c.item(sh, person_bg(0, 0, 1.25, GCOLS[k % 5], SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3]), 260 + k * 140, 700, 1, t0 + .05 + k * .1, "up")
    pen(c, sh, tn - .1, "1.1 million", 960, 340, 190, INK, sfx="scribble")


# "but about half the 2.2 million it hoped to reach within five years."
def half22(c, sh, t0, t1):
    bg(sh)
    th = W(c, "2.2", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 700, 900, 300, 310, "#4F86C6", None)
    c.item(sh, f'<rect x="-150" y="-620" width="300" height="620" fill="none" {p.S} stroke-dasharray="22 16"/>', 1220, 900, 1, t0 + .3, "fade")
    printed(c, sh, t0 - 1, "1.1 MILLION", 700, 530, 54, "card")
    printed(c, sh, th - .1, "2.2 MILLION", 1220, 215, 54, "card")
    printed(c, sh, W(c, "hoped", t0) - .1, "THE TARGET", 1220, 600, 48)


# "And it was competing with free."
def with_free(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, l1plus(480, 285), 480, 480, 1, None)
    printed(c, sh, t0 + .1, "PAID", 480, 780, 58, "pill")
    c.item(sh, pirate(1.6), 1440, 480, 1, t0 + .5, "pop")
    printed(c, sh, W(c, "free.", t0) - .1, "FREE", 1440, 780, 58, "red")


# "A study commissioned by the league suggested around two million people were watching Ligue 1 through pirate services,"
def two_million(c, sh, t0, t1):
    bg(sh)
    tt, tp = W(c, "two million", t0), W(c, "pirate", t0)
    c.item(sh, pirate(1.15), 960, 260, 1, t0 + .1, "pop")
    for k in range(20):
        c.item(sh, person_bg(0, 0, .86, ("#4A4F55", "#5A5F66", "#3B4148")[k % 3], SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3]), 330 + (k % 10) * 140, 680 + k // 10 * 190, 1, tt - .6 + k * .05, "up")
    printed(c, sh, tt - .05, "2 MILLION", 1520, 260, 62, "card")


# "compared with around 1.1 million paid Ligue 1 Plus subscriptions."
def compared(c, sh, t0, t1):
    bg(sh)
    split_floor(sh)
    c.item(sh, pirate(.9), 480, 200, 1, None)
    c.item(sh, l1plus(270, 162), 1440, 200, 1, t0 + .1, "pop")
    for k in range(20):
        c.item(sh, person_bg(0, 0, .72, ("#4A4F55", "#5A5F66", "#3B4148")[k % 3], SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3]), 230 + (k % 5) * 125, 470 + k // 5 * 160, 1, None)
    for k in range(11):
        c.item(sh, person_bg(0, 0, .72, GCOLS[k % 5], SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3]), 1190 + (k % 5) * 125, 470 + k // 5 * 160, 1, W(c, "1.1", t0) - .4 + k * .05, "up")


# "Those aren’t directly comparable figures, since a subscription can serve several viewers."
def several(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, l1plus(460, 272), 1330, 470, 1, None)
    sh.add(rect(1080, 640, 500, 30, DARKWOOD, 6, 6) + rect(1110, 670, 26, 330, DARKWOOD, 5) + rect(1524, 670, 26, 330, DARKWOOD, 5))
    ts = W(c, "several", t0)
    sb, sf = PL.sofa(520, 1040, 760)
    sh.add(sb)
    for k, lk in enumerate((FAN_BL, FAN_LI, KID)):
        c.item(sh, person_bg(0, 0, 1.6, ("#2F5D9E", "#B8333B", MUSTARD)[k], (SKINS[3], None, None)[k], ("#22282C", "#5A4632", "#5A4632")[k]), 330 + k * 190, 900, 1, None if k == 0 else ts - .6 + k * .4, "up")
    sh.add(sf)


# "France’s media regulator estimated that sports piracy"
def media_regulator(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 700, 1130, 1.5, dict(REGUL, skin=None, hair="side"), 1, "rest", "flat", t0, t1, 7)
    sh.add(desk(700, 850, 820))
    c.item(sh, flag("fr", 150, 100), 700, 965, 1, None)
    a.pose(t0 + .5, "present")
    c.item(sh, pirate(1.35), 1430, 430, 1, W(c, "piracy", t0) - .4, "pop")


# "caused around €290 million in direct losses in 2024,"
def losses290(c, sh, t0, t1):
    bg(sh, "wall")
    tn = W(c, "€290", t0)
    c.item(sh, telly(560, 334), 480, 420, 1, None)
    for k in range(16):
        t = t0 + .3 + k * .36
        if t > t1 - .7:
            break
        i = c.item(sh, coin(34, "€"), 380 + (k * 71) % 220, 640, 1, t, "fade", d=.08)
        fall(c, i, t + .05, .6, 500)
    pen(c, sh, tn - .15, "€290 million", 1330, 480, 170, RED, sfx="scribble")


# "and in July 2026, Paris courts ordered new blocks on illegal streams."
def blocks(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "blocks", t0)
    c.item(sh, court(.95, "PARIS"), 460, 900, 1, None)
    for k in range(3):
        x = 1000 + k * 330
        c.item(sh, pirate(.92), x, 470, 1, None if k == 0 else t0 + .2 + k * .3, "pop")
        c.item(sh, padlock(1.1), x, 700, 1, tb - .1 + k * .3, "drop")


# "Not every pirate viewer would pay if piracy disappeared."
def not_every(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "would pay", t0)
    P_ = [char(c, sh, 420 + k * 360, 1000, 1.3, lk, 0, "rest", "flat", t0, t1, 3 + k) for k, lk in enumerate((FAN_AR, FAN_GR, FAN_GO, FAN_CL))]
    P_[1].pose(tw, "holdup").feel(tw, "happy")
    hx, hy = hand_xy(780, 1000, 1.3, "holdup")
    c.item(sh, coin(40, "€"), hx, hy - 34, 1, tw + .1, "pop")
    for k in (0, 2, 3):
        P_[k].pose(tw + .5 + k * .12, "shrug")


# "But when something exclusive is easy to get for nothing," / "its price is much harder to defend."
def for_nothing(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "for nothing,", t0)
    c.item(sh, telly(620, 370), 960, 420, 1, None)
    c.item(sh, Y.price_tag("€€"), 1330, 300, 1.9, None, rot=8)
    c.item(sh, sign("FREE", 420, 150, RED, WHITE, 100), 960, 800, 1, tn - .15, "drop", rot=-4)


def price_falls(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "harder", t0)
    c.item(sh, telly(620, 370), 960, 380, 1, None)
    i = c.item(sh, Y.price_tag("€€"), 1330, 300, 1.9, None, rot=8)
    c.tween(i, t0 + .2, .5, "translate(0 0) rotate(0)", "translate(0 0) rotate(70)", "power2.inOut")
    c.tween(i, td - .1, .6, "translate(0 0) rotate(70)", "translate(20 620) rotate(96)", "power2.in")


# "On 8 December, the league changed course."
def changed_course(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, calendar("DECEMBER", "8", 1.2), 420, 420, 1, None, rot=-3)
    w = c.item(sh, wheel(2.0), 1180, 540, 1, None)
    c.item(sh, f'<circle r="86" fill="{WHITE}" {p.S} stroke-width="6"/>' + ligue_logo(110), 1180, 540, 1, None)
    c.tween(w, W(c, "changed", t0) - .2, 1.1, "translate(0 0) rotate(0)", "translate(0 0) rotate(130)", "power2.inOut")


# "beIN Sports won all of Ligue 1’s domestic rights for five seasons from 2027,"
def bein_wins(c, sh, t0, t1):
    bg(sh, "wall")
    tf, t27 = W(c, "five seasons", t0), W(c, "2027,", t0)
    c.item(sh, telly(720, 426, "bein", 190), 960, 380, 1, None)
    for k in range(5):
        c.item(sh, shirt("#5C3A8C", "", .72), 640 + k * 160, 860, 1, tf - .1 + k * .13, "pop")
    printed(c, sh, t27 - .1, "FROM 2027", 960, 990, 52, "pill")


# "at an average of €300 million a season."
def cheque300(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "LIGUE 1", "300 million", 960, 520, 1.5, "EACH SEASON, ON AVERAGE", "beIN SPORTS", W(c, "€300", t0) - .3, "up", cur="€", words="three hundred million euros")


# "Think of it as the difference between running a shop and renting it out."
def shop_or_rent(c, sh, t0, t1):
    split_floor(sh)
    tr, tt = W(c, "running", t0), W(c, "renting", t0)
    sh.add(rect(-10, 930, 980, 160, "#C9B994", 5) + rect(960, 930, 970, 160, "#B9C4C0", 5) + f'<line x1="960" y1="0" x2="960" y2="1080" {p.S}/>')
    c.item(sh, shop(1.35, "LIGUE 1", "#4F86C6"), 480, 960, 1, None)
    a = char(c, sh, 800, 1010, 1.0, LIGUE, 0, "rest", "smile", t0, t1, 4)
    a.pose(tr, "wave")
    c.item(sh, shop(1.35, "LIGUE 1", "#5C3A8C"), 1440, 960, 1, t0 + .2, "up")
    c.item(sh, sign("LET", 230, 110, RED, WHITE, 78), 1440, 770, 1, tt - .1, "drop", rot=-4)


# "Running its own platform gave the league control of prices, customer data and its relationship with fans,"
def control3(c, sh, t0, t1):
    bg(sh)
    tp, td, tr = W(c, "prices,", t0), W(c, "customer", t0), W(c, "relationship", t0)
    c.item(sh, l1plus(520, 308), 960, 290, 1, None)
    c.item(sh, Y.price_tag("€"), 440, 730, 2.0, tp - .2, "pop")
    c.item(sh, sheet(210, 250, "", 4) + person_bg(0, 6, .8, "#4F86C6", None), 960, 740, 1, td - .1, "pop")
    c.item(sh, heart(1.4), 1480, 730, 1, tr - .1, "pop")
    for t, x, tx in ((tp, 440, "PRICES"), (td, 960, "DATA"), (tr, 1480, "FANS")):
        printed(c, sh, t, tx, x, 940, 46)


# "but also every risk, from the technology" / "to the cost of stopping subscribers from cancelling."
def every_risk(c, sh, t0, t1):
    bg(sh, "wall")
    tr, tc = W(c, "from the technology", t0), W(c, "cancelling.", t0)
    a = char(c, sh, 480, 1000, 1.45, LIGUE, 1, "rest", "flat", t0, t1, 5)
    a.feel(t0 + .2, "worried")
    k = c.item(sh, l1plus(560, 330), 1240, 400, 1, None)
    c.item(sh, rect(-280, -165, 560, 330, BLACK, 6, 8) + f'<circle r="56" fill="none" stroke="{WHITE}" stroke-width="13" stroke-dasharray="250 110"/>', 1240, 400, 1, tr, "fade")
    for q in range(4):
        i = c.item(sh, person_bg(0, 0, 1.05, GCOLS[q], SKINS[q], ("#22282C", "#5A4632", "#8A6A3A", "#22282C")[q]), 990 + q * 170, 900, 1, None)
        slide(c, i, tc - 1.3 + q * .22, 1.0, 0, 0, 1180, 0)


# "Selling to a broadcaster swaps some of that control for something French football badly needed."
def swaps(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "swaps", t0)
    a = char(c, sh, 440, 1000, 1.45, LIGUE, 1, "present", "smile", t0, t1, 5)
    b = char(c, sh, 1480, 1000, 1.45, TVEXEC, -1, "present", "smile", t0, t1, 6)
    c.item(sh, badge("bein", 100), 1480, 200, 1, None)
    k = c.item(sh, keys(1.0), 700, 640, 1, None)
    m = c.item(sh, bundle(7, 180, "€"), 1220, 760, 1, None)
    slide(c, k, ts, 1.0, 0, 0, 500, -10)
    slide(c, m, ts + .1, 1.0, 0, 0, -520, 30)
    a.feel(ts + 1.2, "happy")


# "A guaranteed number."
def guaranteed(c, sh, t0, t1):
    bg(sh, "desk")
    pen(c, sh, t0 + .1, "guaranteed", 960, 560, 230, CREAM, sfx="scribble")


# "Even so, it’s a modest number."
def modest(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(560, 760, 800, 40, DARKWOOD, 6, 8) + rect(620, 800, 40, 280, DARKWOOD, 5) + rect(1260, 800, 40, 280, DARKWOOD, 5))
    c.item(sh, bundle(3, 200, "€"), 960, 760, 1, None)
    c.item(sh, badge("ligue1", 110), 960, 430, 1, t0 + .1, "pop")


# "Sky, TNT Sports and the BBC together pay the Premier League around £1.675 billion a year for its domestic rights,"
def uk_three(c, sh, t0, t1):
    bg(sh, "wall")
    ts = [t0, W(c, "TNT", t0) - .1, W(c, "BBC", t0) - .1]
    for k, n in enumerate(("sky", "tnt", "bbc")):
        c.item(sh, telly(440, 260, n, 110), 410 + k * 550, 330, 1, ts[k] if k else None, "pop")
    c.item(sh, pl_badge(150), 960, 830, 1, W(c, "together", t0) - .1, "pop")
    for k, x in enumerate((410, 960, 1510)):
        coins_fly(c, sh, W(c, "together", t0) + .1 + k * .1, x, 530, 960, 760, 4, .2, .7, 24, 20, "£")


def pl1675(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "roughly", t0 - 8)
    sh.add(rect(420, 930, 1080, 14, INK, 0, 7))
    solid(c, sh, 700, 930, 300, 660, "#6B4C9A", t0 if sh.t0 < ts - .5 else None, inner=f'<g transform="translate(0 -330)">{pl_badge(76)}</g>')
    printed(c, sh, W(c, "£1.675", t0 - 8) if sh.t0 < ts - .5 else t0 - 1, "£1.675 BILLION", 700, 205, 56, "card")
    printed(c, sh, t0 + .1 if sh.t0 < ts - .5 else t0 - 1, "PREMIER LEAGUE", 700, 1000, 44)
    if sh.t0 > ts - .5:
        solid(c, sh, 1220, 930, 300, 110, "#4F86C6", ts + .1)
        printed(c, sh, W(c, "Ligue 1", t0) - .4, "LIGUE 1", 1220, 1000, 44)
        printed(c, sh, W(c, "six times", t0) - .1, "6×", 1220, 700, 72, "plain")


pl1675b = pl1675
