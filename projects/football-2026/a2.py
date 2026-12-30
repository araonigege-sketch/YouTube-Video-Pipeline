"""Part 2: the biggest World Cup, and FIFA's fee on tickets it had already sold."""
from bench import *
import places as PL


# "It starts with the biggest tournament football has ever staged."
def biggest(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1.0, seed=2)
    c.item(sh, wcup(1.2), 960, 990, 1, None)
    i = c.item(sh, wcup(2.7), 960, 1000, 1, W(c, "biggest", t0) - .1, "grow")


# "The 2026 World Cup was the first with 48 teams,"
def teams48(c, sh, t0, t1):
    bg(sh)
    tf = W(c, "48", t0)
    for k in range(48):
        col, tr = (("#C0202E", GOLD), ("#24408E", WHITE), (WHITE, INK), ("#2F9A5A", WHITE), (GOLD, "#2F9A5A"), ("#8CBFE0", WHITE), ("#E0702A", WHITE), (CLARET, WHITE))[(k * 5 + k // 12) % 8]
        c.item(sh, shirt(col, "", .52, tr), 190 + (k % 12) * 140, 300 + (k // 12) * 165 + 20, 1, None if k < 32 else tf - .8 + (k - 32) * .05, "pop")
    pen(c, sh, tf - .15, "48 teams", 960, 175, 150, INK, sfx="scribble")


# "playing 104 matches instead of 64" / "across the United States, Canada and Mexico."
def matches104(c, sh, t0, t1):
    bg(sh)
    ti = W(c, "instead", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 720, 900, 300, 350, "#8FB3D9", None, inner=f'<g transform="translate(0 -170)">{p.football(70)}</g>')
    solid(c, sh, 1200, 900, 300, 570, MONEY, t0 + .1, inner=f'<g transform="translate(0 -285)">{p.football(70)}</g>')
    printed(c, sh, t0 + .35, "104", 1200, 260, 70, "plain")
    printed(c, sh, ti + .5, "64", 720, 480, 70, "plain")


def hosts(c, sh, t0, t1):
    sh.surface = "paper"
    g = project({"projection": "mercator", "fit": {"points": [[-128, 14], [-62, 58]], "pad": 40}, "countries": ["United States of America", "Canada", "Mexico", "Greenland", "Guatemala", "Honduras", "Nicaragua", "El Salvador", "Belize", "Cuba", "Costa Rica", "Panama", "Dominican Rep.", "Haiti", "Jamaica"], "points": {"us": [-98, 39.5], "ca": [-104, 54], "mx": [-102.5, 23.6]}})
    col = {"United States of America": "#8FB3D9", "Canada": "#D9A79C", "Mexico": "#A9CBA0"}
    sh.add("".join(f'<path d="{d}" fill="{col.get(n, LAND)}" stroke="{INK if n in col else SEA_LINE}" stroke-width="{4 if n in col else 2.5}" stroke-linejoin="round" data-bleed="1"/>' for n, d in sorted(g["paths"].items(), key=lambda q: q[0] in col)))
    for k, (code, w) in enumerate((("us", "United States,"), ("ca", "Canada"), ("mx", "Mexico."))):
        x, y = g["points"][code]
        c.item(sh, flag(code, 180, 118), x, y, 1, W(c, w, t0) - .15 if k else None, "pop")


# "Media tallies put total attendance at around 6.8 million,"
def attendance(c, sh, t0, t1):
    bg(sh, "desk")
    pic(c, sh, t0, "wcfull", "World Cup 2026", 700, 500, 900, 640, -2)
    printed(c, sh, W(c, "attendance", t0) - .1, "ATTENDANCE", 1500, 400, 46)
    printed(c, sh, W(c, "6.8", t0) - .1, "6.8 MILLION", 1500, 540, 66, "card")


# "and FIFA said its stadiums were 99.7% full."
def full(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "99.7%", t0)
    seats = [(x, y) for y in range(5) for x in range(12)]
    for k, (x, y) in enumerate(seats):
        X_, Y_ = 190 + x * 140, 330 + y * 150
        sh.add(f'<g transform="translate({X_} {Y_ + 40}) scale(.78)">{seat("#8FB3D9")}</g>')
        if k == 52:
            continue
        c.item(sh, person_bg(0, 0, .72, ("#C0202E", "#24408E", GOLD, "#2F9A5A", WHITE, "#E0702A")[(k * 7 + y) % 6], SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3]), X_, Y_ + 40, 1, None if y > 1 else t0 + .1 + k * .045, "up")
    printed(c, sh, tn - .05, "99.7% FULL", 960, 130, 64, "pill")


# "More matches meant more broadcast hours, tickets and sponsorship to sell."
def more_to_sell(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (s_, w) in enumerate(((telly(330, 196), "broadcast"), (ticket("", 340, 170), "tickets"), (rect(-180, -56, 360, 112, "#8FB3D9", 6, 8) + T("SPONSOR", 0, 20, 58, WHITE), "sponsorship"))):
        x = 420 + k * 540
        t = W(c, w, t0) - .15
        sh.add(rect(x - 200, 780, 400, 30, DARKWOOD, 5, 6) + rect(x - 180, 810, 28, 270, DARKWOOD, 5) + rect(x + 152, 810, 28, 270, DARKWOOD, 5))
        for q in range(3):
            c.item(sh, s_, x + (q - 1) * 16, 640 - q * 130, .92, t0 if q == 0 and k == 0 else t + q * .16, "drop")


# "But the more interesting story is how FIFA made more money" / "from the same inventory."
def same_inventory(c, sh, t0, t1):
    bg(sh, "desk")
    ts = W(c, "same", t0)
    c.item(sh, ticket("WORLD CUP", 760, 350, "#8FB3D9", f'<g transform="translate(-80 40)">{p.football(66)}</g>'), 960, 480, 1, None, rot=-3)
    for k in range(5):
        c.item(sh, coin(52, "$"), 520 + k * 220, 880, 1, W(c, "more money", t0) - .2 + k * .16, "drop")


# "Take its official resale marketplace."
def marketplace(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, shop(1.9, "RESALE", "#4F86C6"), 960, 1000, 1, None)
    c.item(sh, badge("fifa", 74), 960, 175, 1, W(c, "official", t0) - .1, "pop")


# "List a ticket for $1,000," / "and the buyer pays a 15% fee on top, so $1,150," / "while the seller receives $850."
def resale(c, sh, t0, t1):
    bg(sh, "wall")
    tl, tb, ts = W(c, "List a", t0), W(c, "and the buyer", t0), W(c, "while the", t0)
    c.item(sh, desk(960, 720, 420), 0, 0, 1, None)
    c.item(sh, badge("fifa", 60), 960, 860, 1, None)
    a = char(c, sh, 1560, 1000, 1.35, FAN_BL, -1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 360, 1000, 1.35, FAN_ES, 1, "rest", "smile", t0, t1, 2)
    k = c.item(sh, ticket("", 250, 124, "#8FB3D9", f'<g transform="translate(-36 0)">{p.football(32)}</g>'), 960, 640, 1, None)
    if sh.t0 < tl + .3:
        slide(c, k, tl + .3, .7, 480, 40, 0, 0)
        printed(c, sh, W(c, "$1,000,", t0) - .1, "$1,000", 960, 400, 70, "card")
    elif sh.t0 < tb + .3:
        printed(c, sh, t0 - 1, "$1,000", 960, 400, 70, "card")
        printed(c, sh, W(c, "15%", t0) - .1, "+15%", 1236, 400, 46, "red")
        coins_fly(c, sh, tb + .4, 450, 700, 870, 690, 7, .16, .5, 24, -120, "$")
        printed(c, sh, W(c, "$1,150,", t0) - .1, "PAYS $1,150", 390, 260, 52, "tag")
        b.pose(tb + .3, "present")
    else:
        printed(c, sh, t0 - 1, "$1,000", 960, 400, 70, "card")
        printed(c, sh, t0 - 1, "PAYS $1,150", 390, 260, 52, "tag")
        coins_fly(c, sh, ts + .3, 1050, 690, 1470, 700, 5, .16, .5, 24, -120, "$")
        printed(c, sh, W(c, "$850.", t0) - .1, "GETS $850", 1530, 260, 52, "tag")
        a.pose(ts + .4, "shrug").feel(W(c, "$850.", t0), "worried")


# "Same seat. Same match."
def same_seat(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, .9, seed=2)
    c.item(sh, seat("#4F86C6", 2.6), 620, 960, 1, None)
    c.item(sh, p.football(120), 1290, 860, 1, W(c, "Same match.", t0) - .1, "pop")


# "But FIFA collects $300 from a ticket it had already sold once."
def takes300(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, ticket("", 560, 270, "#8FB3D9", f'<g transform="translate(-70 0)">{p.football(66)}</g>'), 520, 560, 1, None, rot=-4)
    c.item(sh, rect(-124, -52, 248, 104, WHITE, 0, 10) + stamp("SOLD", RED, 60), 500, 655, 1, W(c, "already", t0) - .1, "stamp", rot=-10)
    c.item(sh, badge("fifa", 100), 1370, 280, 1, None)
    pen(c, sh, W(c, "$300", t0) - .15, "$300", 1370, 660, 220, CREAM, sfx="scribble")


# "And it added up."
def added_up(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(300, 900, 1320, 14, INK, 0, 7))
    for k in range(5):
        c.item(sh, bundle(1 + k * 4, 200, "$"), 460 + k * 250, 900, 1, None if k == 0 else t0 + .05 + k * .2, "up")


# "In October, The Times reported that ticketing and hospitality brought in around $5 billion" / "for the 2026 tournament, against $929 million in Qatar four years earlier."
def five_bn(c, sh, t0, t1):
    bg(sh)
    t5, ta = W(c, "$5", t0 - 8), W(c, "against", t0 - 8)
    if sh.t0 < t5 - 1:
        c.item(sh, badge("thetimes", 120), 960, 230, 1, None)
        c.item(sh, ticket("", 420, 210, "#8FB3D9", f'<g transform="translate(-60 0)">{p.football(52)}</g>'), 560, 600, 1, W(c, "ticketing", t0) - .1, "pop")
        c.item(sh, rect(-150, 20, 300, 20, DARKWOOD, 5, 8) + f'<path d="M-60 -120 H60 Q56 -30 0 -20 Q-56 -30 -60 -120 Z" fill="{SOFT_BLUE}" {p.S}/><path d="M-54 -92 H54 Q48 -36 0 -28 Q-48 -36 -54 -92 Z" fill="{MUSTARD}"/><line x1="0" y1="-20" x2="0" y2="20" {p.S}/>', 1360, 640, 1.6, W(c, "hospitality", t0) - .1, "pop")
        printed(c, sh, W(c, "ticketing", t0), "TICKETS", 560, 800, 46)
        printed(c, sh, W(c, "hospitality", t0), "HOSPITALITY", 1360, 800, 46)
        return
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 720, 900, 300, 600, MONEY, t5 - .1, inner=f'<g transform="translate(0 -300)">{flag("us", 130, 86)}</g>')
    printed(c, sh, t5 + .15, "$5 BILLION", 720, 235, 58, "card")
    solid(c, sh, 1200, 900, 300, 112, "#8A1538", ta, inner=f'<g transform="translate(0 -56)">{flag("qa", 110, 72)}</g>')
    printed(c, sh, W(c, "$929", t0) - .1, "$929 MILLION", 1200, 725, 50, "card")
    printed(c, sh, W(c, "2026", t0) - .05, "2026", 720, 965, 44, "plain")
    printed(c, sh, W(c, "Qatar", t0) - .05, "QATAR 2022", 1200, 965, 44, "plain")


# "FIFA hasn’t published audited accounts for the tournament yet," / "so that figure is reported, not confirmed."
def not_audited(c, sh, t0, t1):
    bg(sh, "desk")
    tr = W(c, "reported,", t0)
    c.item(sh, folder("", MUSTARD, 760, 540, T("ACCOUNTS", 0, -70, 70)), 960, 520, 1, None, rot=-2)
    c.item(sh, padlock(1.35), 960, 680, 1, W(c, "yet,", t0) - .3, "drop")
    printed(c, sh, tr - .05, "REPORTED", 700, 930, 50, "card")
    printed(c, sh, W(c, "not confirmed.", t0) - .05, "NOT CONFIRMED", 1210, 930, 50, "red")


# "Supporters were furious," / "and fan groups complained to the European Commission."
def furious(c, sh, t0, t1):
    bg(sh, "sky")
    tc = W(c, "and fan", t0 - 2)
    if sh.t0 < tc - .5:
        for k, lk in enumerate((FAN_AR, FAN_BL, FAN_GO, FAN_LI)):
            a = char(c, sh, 390 + k * 380, 1000, 1.35, lk, 0, "angry", "open", t0, t1, 3 + k)
            a.feel(t0 + .1, "angry").pose(t0 + .4 + k * .15, "fistup")
        return
    c.item(sh, tower_block(flag_eu(170, 112), 1.0, "#E9DFC4"), 1380, 890, 1, None)
    a = char(c, sh, 330, 1000, 1.25, FAN_AR, 1, "hold", "flat", t0, t1, 3)
    b = char(c, sh, 640, 1000, 1.25, FAN_BL, 1, "hold", "flat", t0, t1, 4)
    k = c.item(sh, envelope(230, 150), 720, 730, 1, None)
    slide(c, k, W(c, "complained", t0) - .1, .9, 0, 0, 600, 70, 1, .6)
    printed(c, sh, W(c, "European Commission.", t0) - .1, "EUROPEAN COMMISSION", 1380, 975, 44)


# "FIFA called its marketplace a safe, regulated alternative to touts,"
def touts(c, sh, t0, t1):
    bg(sh, "sky")
    tt = W(c, "touts,", t0)
    c.item(sh, shop(1.5, "RESALE", "#4F86C6"), 560, 1000, 1, None)
    c.item(sh, padlock(1.15), 560, 300, 1, W(c, "safe,", t0) - .1, "pop")
    a = char(c, sh, 1380, 1000, 1.4, AGENT, -1, "rest", "smile", t0, t1, 5)
    a.pose(t0 + .5, "holdup")
    hx, hy = hand_xy(1380, 1000, 1.4, "holdup~", "L")
    k = c.item(sh, ticket("", 150, 76, MUSTARD), hx, hy - 10, 1, t0 + .7, "pop")
    a.pose(tt + .2, "shrug").feel(tt + .2, "sad")
    c.hide(k, tt + .15, .15)


# "and introduced a limited number of $60 tickets" / "for national team supporters."
def sixty_dollars(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, ticket("WORLD CUP", 620, 290, "#8FB3D9", T("$60", -75, 80, 130, WHITE)), 960, 330, 1, None, rot=-3)
    for k, lk in enumerate((FAN_ES, FAN_BL, FAN_GR)):
        a = char(c, sh, 560 + k * 400, 1020, 1.15, lk, 0, "rest", "flat", t0, t1, 6 + k)
        a.pose(W(c, "national", t0) - .2 + k * .2, "celebrate").feel(W(c, "national", t0) - .2 + k * .2, "happy")


matches104b, five_bn2, furious2, resale2, resale3 = matches104, five_bn, furious, resale, resale
