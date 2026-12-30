"""Part 8: Saudi Arabia's new model, and what every investor is really paying for."""
from bench import *
import places as PL


# "Even Saudi Arabia, which shook the transfer market in 2023," / "began changing its model."
def saudi(c, sh, t0, t1):
    tb = W(c, "began", t0)
    g = project({"projection": "mercator", "fit": {"points": [[30, 13], [62, 36]], "pad": 20}, "countries": ["Saudi Arabia", "Yemen", "Oman", "United Arab Emirates", "Qatar", "Kuwait", "Bahrain", "Iraq", "Jordan", "Egypt", "Sudan", "Eritrea", "Ethiopia", "Israel", "Syria", "Iran", "Djibouti", "Lebanon", "Somalia", "Pakistan", "Afghanistan", "Turkmenistan", "Turkey", "Libya", "Chad", "S. Sudan", "Palestine"], "points": {"c": [44.6, 24]}})
    sh.surface = "paper"
    sh.add("".join(f'<path d="{d}" fill="{"#A9CBA0" if n == "Saudi Arabia" else LAND}" stroke="{INK if n == "Saudi Arabia" else SEA_LINE}" stroke-width="{5 if n == "Saudi Arabia" else 2.5}" stroke-linejoin="round" data-bleed="1"/>' for n, d in sorted(g["paths"].items(), key=lambda q: q[0] == "Saudi Arabia")))
    x, y = g["points"]["c"]
    c.item(sh, badge("spl", 150), x + 40, y, 1, t0 + .15, "pop")
    for k, (dx, dy, col) in enumerate(((-760, -240, RED), (-800, 80, "#24408E"), (-700, 360, WHITE))):
        i = c.item(sh, shirt(col, "", 1.05), x, y, 1, W(c, "shook", t0) - .2 + k * .2, "fade", d=.1)
        slide(c, i, W(c, "shook", t0) - .2 + k * .2, .9, dx, dy, (-330, -390, -250)[k], (-250, 10, 270)[k])


def new_model(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 520, 1000, 1.45, SAUDI, 1, "rest", "flat", t0, t1, 2)
    a.pose(t0 + .1, "present")
    i = c.item(sh, poster(560, 380, stad(420, "#2F6FB5")), 1240, 440, 1, None)
    c.hide(i, t0 + .75, .15)
    c.item(sh, poster(560, 380, T("NEW MODEL", 0, 26, 74)), 1240, 440, 1, t0 + .8, "pop")


# "That year, its Public Investment Fund took 75% stakes in four of the country’s biggest clubs."
def pif75(c, sh, t0, t1):
    bg(sh)
    t7, tf = W(c, "75%", t0), W(c, "four", t0)
    c.item(sh, badge("pif", 130), 960, 190, 1, W(c, "Public", t0) - .5, "pop")
    for k in range(4):
        x = 330 + k * 420
        c.item(sh, wedge(150, .75, MONEY, -90), x, 640, 1, t7 - .3 + k * .12, "pop")
        c.item(sh, wedge(150, .25, "#D9D2C0", 180), x, 640, 1, None)
        c.item(sh, f'<circle r="56" fill="{WHITE}" {p.S} stroke-width="5"/>' + p.football(40), x, 640, 1, None if k == 0 else t0 + .1 + k * .1, "pop")
    printed(c, sh, t7 - .05, "75% EACH", 960, 920, 62, "pill")


# "On 1 September 2026, it sold a 70% stake in Al Hilal to Kingdom Holding,"
def sold70(c, sh, t0, t1):
    bg(sh)
    ts, tk = W(c, "70%", t0), W(c, "Kingdom", t0)
    c.item(sh, calendar("SEPTEMBER", "1", .95), 230, 220, 1, None)
    c.item(sh, wedge(300, .30, MONEY, 162), 860, 560, 1, None)
    w = c.item(sh, wedge(300, .70, "#4F86C6", -90), 860, 560, 1, None)
    slide(c, w, ts, .8, 0, 0, 90, 40)
    c.item(sh, f'<circle r="92" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("alhilal", 0, 0, 130), 860, 560, 1, W(c, "Al Hilal", t0) - .15, "pop")
    printed(c, sh, ts + .1, "70%", 1330, 330, 66, "card")
    c.item(sh, badge("khc", 150), 1590, 620, 1, tk - .1, "pop")


# "the listed company controlled by Prince Alwaleed bin Talal,"
def alwaleed(c, sh, t0, t1):
    bg(sh, "wall")
    if PH("alwaleed"):
        pic(c, sh, t0, "alwaleed", "Prince Alwaleed", 640, 500, 560, 640, -3)
        c.item(sh, badge("khc", 210), 1380, 500, 1, None)
    else:
        c.item(sh, tower_block(logo("khc", 0, 0, 110, 250)), 960, 960, 1, None)
        printed(c, sh, W(c, "Prince", t0) - .05, "PRINCE ALWALEED", 1540, 420, 52, "card")


# "for about $224 million, retaining 30% itself."
def cheque224(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "PIF", "224 million", 960, 520, 1.5, "70% OF AL HILAL", "KINGDOM HOLDING", W(c, "$224", t0) - .3, "up", cur="$", words="two hundred and twenty-four million dollars")


# "And the Saudi Pro League introduced a first-team spending threshold of 75% of revenue," / "falling to 70% the season after."
def threshold(c, sh, t0, t1):
    bg(sh)
    t7, tf = W(c, "75%", t0 - 6), W(c, "falling", t0 - 6)
    c.item(sh, badge("spl", 110), 380, 240, 1, None)
    sh.add(rect(660, 930, 600, 14, INK, 0, 7) + outline(960, 930, 300, 640))
    level(c, sh, 960, 927, 294, 0, 480, t7 - .6, .9, MONEY, False)
    y = 930 - 480
    if sh.t0 < tf - .5:
        i = c.item(sh, rect(-230, -5, 460, 10, RED, 0, 5), 960, y, 1, t7 + .2, "pop")
        printed(c, sh, t7 - .05, "75%", 1330, y, 66, "card")
        printed(c, sh, W(c, "of revenue", t0) - .1, "OF REVENUE", 1330, y + 100, 46)
    else:
        i = c.item(sh, rect(-230, -5, 460, 10, RED, 0, 5), 960, y, 1, None)
        slide(c, i, tf + .2, .7, 0, 0, 0, 32)
        printed(c, sh, t0 - 1, "75%", 1330, y - 60, 66, "card")
        printed(c, sh, W(c, "70%", t0) - .1, "70%", 1330, y + 70, 66, "card")


# "The spending hasn’t stopped." / "Al Hilal still spent around $239 million that summer."
def still_spent(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "Al Hilal", t0)
    a = char(c, sh, 480, 1000, 1.45, SAUDI, 1, "rest", "smile", t0, t1, 3)
    a.pose(t0 + .2, "present")
    c.item(sh, badge("alhilal", 210), 960, 330, 1, None)
    for k in range(5):
        c.item(sh, shirt("#2456A8", "", .95), 860 + k * 200, 780, 1, t0 + .3 + k * .75, "pop")
    printed(c, sh, W(c, "$239", t0) - .1, "$239 MILLION", 1400, 330, 62, "card")


# "This doesn’t mean state investment disappeared."
def not_gone(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, tower_block(logo("pif", 0, 0, 84), 1.0), 520, 890, 1, None)
    c.item(sh, stad(720, "#2F6FB5"), 1310, 890, 1, t0 + .3, "up")


# "But the direction is towards broader commercial ownership and greater spending discipline."
def direction(c, sh, t0, t1):
    bg(sh, "sky")
    tb, tg = W(c, "broader", t0), W(c, "greater", t0)
    sh.add(rect(948, 200, 24, 780, DARKWOOD, 6))
    s_ = lambda tx, w: f'<path d="M-{w / 2} -62 H{w / 2 - 60} L{w / 2} 0 L{w / 2 - 60} 62 H-{w / 2} Z" fill="{CREAM}" {p.S}/>' + T(tx, -20, 18, 50)
    c.item(sh, s_("BROADER OWNERSHIP", 740), 1090, 330, 1, tb - .4 if tb - .4 > t0 + .1 else t0 + .1, "pop")
    c.item(sh, s_("SPENDING DISCIPLINE", 780), 1110, 530, 1, tg - .1, "pop")
    a = char(c, sh, 240, 1000, 1.4, SAUDI, 1, "rest", "smile", t0, t1, 4)
    a.walk(t0 + .1, t0 + 1.6, 480)


# "So what are all these investors actually paying for?"
def paying_for(c, sh, t0, t1):
    bg(sh, "wall")
    for k, lk in enumerate((INV, INV2, INV3)):
        a = char(c, sh, 480 + k * 480, 1000, 1.35, lk, (1, 0, -1)[k], "rest", "flat", t0, t1, 5 + k)
        a.pose(t0 + .1 + k * .2, "hold")
        c.item(sh, bundle(4, 120, "$"), 480 + k * 480, 800, 1, t0 + .15 + k * .2, "pop")


# "Not this season’s profit."
def not_season(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, receipt(1.7, 8, "", 220), 960, 150, 1, None)
    c.item(sh, stamp("THIS SEASON", RED, 72), 960, 660, 1, t0 + .25, "stamp", rot=-8)


# "They’re buying future media rights, global audiences," / "commercial partnerships, the land around stadiums,"
def media_rights(c, sh, t0, t1):
    bg(sh, "wall")
    tg = W(c, "global", t0)
    c.item(sh, telly(620, 370), 560, 430, 1, None)
    c.item(sh, globe(170), 1370, 470, 1, tg - .1, "pop")
    for k in range(4):
        c.item(sh, person_bg(0, 0, 1.0, GCOLS[k], SKINS[k], ("#22282C", "#5A4632", "#8A6A3A", "#22282C")[k]), 1160 + k * 140, 870, 1, tg + .2 + k * .14, "up")


def land(c, sh, t0, t1):
    bg(sh, "sky")
    tl = W(c, "the land", t0)
    c.item(sh, stad(680, "#4F86C6"), 960, 890, 1, None)
    c.item(sh, shake_hands(1.0), 960, 330, 1, t0 + .05, "pop")
    for k, x in enumerate((300, 500, 1420, 1620)):
        c.item(sh, house(.85, ("#D8C3AC", "#C9B7A6", "#C9B7A6", "#D8C3AC")[k]) if k % 2 else hotel(.62, "#D9B98C", "HOTEL"), x, 890, 1, tl - .1 + k * .16, "up")


# "and above all, the expectation that someone will pay even more for the club later."
def pay_more(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "even more", t0)
    c.item(sh, gshield(GCOLS[1], 230), 960, 440, 1, None)
    a = char(c, sh, 440, 1000, 1.4, INV, 1, "present", "smile", t0, t1, 3)
    b = char(c, sh, 1720, 1000, 1.4, INV2, -1, "rest", "smile", t0, t1, 4)
    b.walk(t0 + .5, t0 + 1.8, 1480)
    b.pose(te - .3, "present")
    c.item(sh, bundle(4, 170, "£"), 760, 1000, 1, None)
    c.item(sh, bundle(12, 170, "£"), 1230, 1000, 1, te - .1, "up")


# "One of the strangest things about football is that owning a club can be an extraordinarily successful investment,"
def strange_one(c, sh, t0, t1):
    split_floor(sh)
    to = W(c, "owning", t0)
    c.item(sh, gshield(GCOLS[0], 220), 480, 760, 1, None)
    stroke(c, sh, to, "M220 560 L380 480 L520 500 L760 240", 1.0, MONEY, 18, 900)
    c.item(sh, f'<path d="M0 0 L-52 14 M0 0 L-6 54" stroke="{MONEY}" stroke-width="18" stroke-linecap="round" fill="none"/>', 760, 240, 1, to + 1.0, "pop")
    printed(c, sh, to + .1, "OWNING A CLUB", 480, 980, 48, "pill")


# "even when running one is a rather unsuccessful business."
def running_one(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, gshield(GCOLS[0], 220), 480, 760, 1, None)
    sh.add(f'<path d="M220 560 L380 480 L520 500 L760 240 M760 240 L708 254 M760 240 L754 294" fill="none" stroke="{MONEY}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>')
    printed(c, sh, t0 - 1, "OWNING A CLUB", 480, 980, 48, "pill")
    c.item(sh, gshield(GCOLS[0], 220), 1440, 760, 1, t0, "pop")
    stroke(c, sh, W(c, "running", t0), "M1180 240 L1340 330 L1480 310 L1720 560", 1.0, RED, 18, 900)
    c.item(sh, f'<path d="M0 0 L-54 -8 M0 0 L-8 -54" stroke="{RED}" stroke-width="18" stroke-linecap="round" fill="none"/>', 1720, 560, 1, W(c, "running", t0) + 1.0, "pop")
    printed(c, sh, W(c, "running", t0) + .1, "RUNNING A CLUB", 1440, 980, 48, "pill")


# "And nowhere was the gap between owning something valuable and making money from it more obvious in 2026"
def gap(c, sh, t0, t1):
    bg(sh, "sky")
    tm = W(c, "making money", t0)
    sh.add(rect(-20, 620, 720, 500, "#BDB08E", 6) + rect(1220, 620, 740, 500, "#BDB08E", 6))
    a = char(c, sh, 420, 620, 1.05, OWNER, 1, "rest", "smile", t0, t1, 4)
    c.item(sh, Y.trophy("big"), 610, 620, .8, None)
    c.item(sh, sack("£", 1.35), 1480, 620, 1, tm - .15, "drop")
    a.feel(tm + .4, "worried")
    stroke(c, sh, W(c, "gap", t0), "M716 700 H1204", .5, RED, 10, 600)


# "than in the business of putting football on television."
def on_tv(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, telly(980, 580), 960, 440, 1, None)
    b = c.item(sh, p.football(52), 960, 440, 1, None)
    slide(c, b, t0 + .1, t1 - t0 - .3, -300, 80, 280, -60)


threshold2 = threshold
