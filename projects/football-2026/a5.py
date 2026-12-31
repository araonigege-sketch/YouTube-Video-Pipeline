"""Part 5: FIFA's July plan to sell a fifth of its commercial future, and UEFA's answer."""
from bench import *
import places as PL


# "Which takes us back to FIFA’s summer."
def fifa_summer(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, f'<circle r="100" fill="{MUSTARD}" {p.S}/>', 1560, 230, 1, t0 + .5, "up")
    c.item(sh, tower_block(logo("fifa", 0, 0, 90), 1.05), 960, 890, 1, None)


# "On 28 July, FIFA announced plans for a new subsidiary, FIFA Forward Enterprise,"
def subsidiary(c, sh, t0, t1):
    bg(sh, "sky")
    tn, tf = W(c, "new subsidiary,", t0), W(c, "FIFA Forward", t0)
    c.item(sh, calendar("JULY", "28", .95), 230, 210, 1, None)
    c.item(sh, tower_block(logo("fifa", 0, 0, 90)), 680, 890, 1, None)
    c.item(sh, tower_block(f'<circle r="54" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p.football(38), .72, "#F3E3B8"), 1360, 890, 1, tn - .2, "up")
    printed(c, sh, tf - .05, "FIFA FORWARD ENTERPRISE", 1360, 280, 46, "card")


# "to run the commercial side of the World Cup and its other tournaments."
def run_side(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, tower_block(f'<circle r="54" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p.football(38), 1, "#F3E3B8"), 560, 890, 1, None)
    c.item(sh, wcup(1.75), 1160, 890, 1, W(c, "World Cup", t0) - .2, "drop")
    to = W(c, "other", t0)
    c.item(sh, Y.trophy("big"), 1430, 890, .72, to - .1, "drop")
    c.item(sh, Y.trophy("big"), 1660, 890, .58, to + .15, "drop")


# "FIFA would keep the majority," / "while outside investors bought minority, non-controlling stakes of roughly 20%,"
def majority(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "while outside", t0 - 3)
    c.item(sh, wedge(330, .80, "#8FB3D9", -18), 820, 540, 1, None)
    c.item(sh, logo("fifa", 0, 0, 120), 760, 620, 1, None)
    w = c.item(sh, wedge(330, .20, MUSTARD, -90), 820, 540, 1, None)
    slide(c, w, tw + .3, .8, 0, 0, 190, -90)
    a = char(c, sh, 1560, 1000, 1.35, INV, -1, "rest", "smile", t0, t1, 1)
    a.pose(tw + .7, "present")
    printed(c, sh, W(c, "20%,", t0 - 3) - .1, "20%", 1230, 250, 66, "card")


# "at an initial valuation of $20 billion."
def valuation(c, sh, t0, t1):
    bg(sh)
    c.item(sh, tower_block(f'<circle r="54" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p.football(38), .95, "#F3E3B8"), 430, 960, 1, None)
    pen(c, sh, W(c, "$20", t0) - .1, "$20 billion", 1240, 560, 200, INK, sfx="scribble")


# "Normally, FIFA earns its money one tournament at a time."
def one_at_a_time(c, sh, t0, t1):
    bg(sh, "sky")
    sh.add(rect(-10, 880, 1940, 210, "#BDB08E", 5) + "".join(rect(60 + k * 190, 960, 100, 14, CREAM, 0, 7, .8) for k in range(10)))
    te = W(c, "one tournament", t0)
    for k in range(3):
        x = 330 + k * 630
        c.item(sh, wcup(1.35), x, 885, 1, None if k == 0 else t0 + .1, "up")
        c.item(sh, sack("$", .85), x + 170, 890, 1, te - .5 + k * .55, "drop")


# "Selling a slice of the business would bring part of that future value forward," / "in one cheque."
def forward(c, sh, t0, t1):
    bg(sh, "sky")
    tb = W(c, "bring", t0)
    sh.add(rect(-10, 880, 1940, 210, "#BDB08E", 5) + "".join(rect(60 + k * 190, 960, 100, 14, CREAM, 0, 7, .8) for k in range(10)))
    for k in range(3):
        x = 330 + k * 630
        c.item(sh, wcup(1.35), x, 885, 1, None)
        i = c.item(sh, sack("$", .85), x + 170, 890, 1, None)
        if k:
            slide(c, i, tb + (k - 1) * .3, 1.1, 0, 0, -630 * k + 125 * k - 40, 0)


def one_cheque(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "FIFA", "4.2 billion", 960, 520, 1.5, "20% OF THE NEW COMPANY", "OUTSIDE INVESTORS", t0 + .1, "up", cur="$", words="Four billion, two hundred million dollars")


# "FIFA said the money would go to its 211 member associations."
def members211(c, sh, t0, t1):
    g = world_map(c, sh, {"Fiji": LAND})
    t2 = W(c, "211", t0)
    for k, n in enumerate(("lagos", "sao", "mexico", "tokyo", "cairo", "mumbai", "oslo", "nairobi", "buenos", "jakarta", "accra", "seoul", "toronto", "madrid")):
        x, y = g["points"][n]
        c.item(sh, p.pin((BRICK, MUSTARD, MONEY, SKY)[k % 4]), x, y, .5, None if k < 2 else t0 + .1 + k * .13, "drop")
    printed(c, sh, t2 - .1, "211 ASSOCIATIONS", 960, 960, 60, "pill")


# "It offered each of them up to $40 million over four years:"
def forty(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 480, 1000, 1.4, FIFAM, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1440, 1000, 1.4, COACH, -1, "rest", "smile", t0, t1, 2)
    k = c.item(sh, sack("$", 1.35), 1180, 1000, 1, None)
    slide(c, k, W(c, "each", t0) - .2, 1.0, -480, 0, 0, 0)
    a.pose(t0 + .4, "present")
    b.pose(W(c, "$40", t0), "celebrate").feel(W(c, "$40", t0), "happy")
    printed(c, sh, W(c, "$40", t0) - .1, "UP TO $40 MILLION", 960, 230, 62, "card")


# "$20 million in development funding," / "plus a further $20 million from a new accelerated programme that the stake sale would pay for."
def twice20(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "plus a", t0 - 3)
    sh.add(rect(330, 800, 1260, 14, INK, 0, 7))
    c.item(sh, bundle(10, 300, "$"), 620, 800, 1, None)
    printed(c, sh, t0, "$20 MILLION", 620, 470, 54, "card")
    printed(c, sh, W(c, "development", t0 - 3) - .1, "DEVELOPMENT", 620, 890, 46)
    if sh.t0 > tp - .5:
        c.item(sh, bundle(10, 300, "$"), 1300, 800, 1, sh.t0 + .1, "up")
        c.item(sh, plus(96, INK), 960, 660, 1, None, "pop")
        printed(c, sh, W(c, "$20", tp), "$20 MILLION", 1300, 470, 54, "card")
        printed(c, sh, W(c, "stake sale", t0) - .1, "FROM THE STAKE SALE", 1300, 890, 46, "red")


# "And $20 million for each of 211 associations comes to almost exactly $4.2 billion."
def sum42(c, sh, t0, t1):
    bg(sh)
    tc = W(c, "comes", t0)
    printed(c, sh, t0, "$20 MILLION", 560, 330, 64, "card")
    c.item(sh, cross(76, INK), 960, 330, 1, W(c, "each", t0) - .1, "pop")
    printed(c, sh, W(c, "211", t0) - .1, "211", 1225, 330, 64, "card")
    stroke(c, sh, tc, "M380 470 H1540", .5, INK, 9, 1200)
    pen(c, sh, W(c, "$4.2", t0) - .15, "$4.2 billion", 960, 760, 210, INK, sfx="scribble")


# "UEFA declared that the World Cup “is not for sale.”"
def not_for_sale(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("uefa", 110), 350, 200, 1, None)
    c.item(sh, wcup(2.7), 1060, 1000, 1, None)
    c.item(sh, sign("NOT FOR SALE", 760, 150, RED, WHITE, 82), 1060, 700, 1, W(c, "not for", t0) - .15, "drop", rot=-4)


# "Its argument was about governance."
def governance(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1130, 1.5, UEFAM, 0, "rest", "flat", t0, t1, 3)
    sh.add(desk(960, 850, 1100))
    c.item(sh, badge("uefa", 80), 960, 970, 1, None)
    a.pose(t0 + .4, "present").nod(t0 + 1.0, 2)


# "UEFA feared that investors with a stake in FIFA’s competitions" / "could influence decisions about calendars, formats and venues."
def influence(c, sh, t0, t1):
    bg(sh, "wall")
    ti = W(c, "could", t0 - 4)
    if sh.t0 < ti - .5:
        c.item(sh, wheel(1.9), 960, 560, 1, None)
        c.item(sh, logo("fifa", 0, 0, 34), 960, 560, 1, None)
        a = char(c, sh, 1500, 1040, 1.45, INV, -1, "rest", "smile", t0, t1, 4)
        a.walk(t0 + .3, t0 + 1.8, 1420)
        a.pose(t0 + 2.0, "shake").feel(t0 + 2.0, "pleased")
        return
    for k, (s_, w) in enumerate(((calendar("", "", 1.35), "calendars,"), (mini_bracket(), "formats"), (stad(380, "#4F86C6"), "venues."))):
        x = (330, 960, 1590)[k]
        t = W(c, w, t0)
        c.item(sh, s_, x, 420 if k < 2 else 520, 1, t - .25 if k else None, "pop")
        i = c.item(sh, open_hand(sleeve=205), x, 780, 1, t + .05, "up")


# "On 30 July, UEFA and all 55 of its national associations announced" / "that no European national team would take part"
def all55(c, sh, t0, t1):
    g = eu_map(c, sh, {n: "#C9D6E6" for n in ("United Kingdom", "Ireland", "France", "Spain", "Portugal", "Italy", "Germany", "Netherlands", "Belgium", "Switzerland", "Austria", "Poland", "Czechia", "Denmark", "Norway", "Sweden", "Croatia", "Serbia", "Hungary", "Romania", "Greece", "Turkey", "Ukraine", "Finland", "Slovakia", "Slovenia", "Bulgaria", "Bosnia and Herz.", "Montenegro", "Albania", "Macedonia", "Kosovo", "Moldova", "Belarus", "Lithuania", "Latvia", "Estonia", "Iceland", "Luxembourg", "Cyprus", "Russia", "Georgia", "Armenia", "Azerbaijan", "Kazakhstan", "Israel") if n in EUROPE}, box=((-14, 35), (36, 62)))
    c.item(sh, calendar("JULY", "30", .95), 230, 220, 1, None)
    c.item(sh, badge("uefa", 100), 1640, 190, 1, W(c, "UEFA", t0) - .1, "pop")
    printed(c, sh, W(c, "55", t0) - .1, "ALL 55 ASSOCIATIONS", 960, 960, 58, "pill")


def empty_tunnel(c, sh, t0, t1):
    peg_room(sh)
    c.item(sh, padlock(2.0), 960, 760, 1, W(c, "take part", t0) - .2, "drop")


# "in FIFA competitions while the proposal remained alive."
def while_alive(c, sh, t0, t1):
    bg(sh, "desk")
    tw = W(c, "while the", t0)
    c.item(sh, mini_bracket(1.9), 960, 520, 1, None)
    for k, (x, y) in enumerate(((447, 159), (447, 653), (1473, 387), (1473, 881))):
        c.item(sh, cross(100), x, y, 1, t0 + .3 + k * .35, "pop")


# "By the end of that week, it was over."
def over(c, sh, t0, t1):
    bg(sh, "wall")
    to = W(c, "over.", t0)
    i = c.item(sh, sign("FIFA FORWARD ENTERPRISE", 1100, 170, "#4F86C6", WHITE, 66), 960, 440, 1, None)
    c.item(sh, f'<line x1="-420" y1="-360" x2="-420" y2="0" {p.S}/>', 960, 360, 1, None, bleed=True)
    k = c.item(sh, f'<line x1="420" y1="-360" x2="420" y2="0" {p.S}/>', 960, 360, 1, None, bleed=True)
    c.tween(i, to - .15, .7, "translate(0 0) rotate(0)", "translate(-30 330) rotate(12)", "bounce.out")


# "Gianni Infantino withdrew the plan," / "saying it had created divisions that were no longer in football’s interest,"
def infantino(c, sh, t0, t1):
    bg(sh, "wall")
    pic(c, sh, t0, "infantino", "Gianni Infantino", 640, 510, 620, 660, -3)
    s_, _ = big_sheet(330, 430, 6)
    i = c.item(sh, s_ + f'<g transform="translate(0 -150)">{logo("fifa", 0, 0, 46)}</g>', 1400, 480, 1, None, rot=3)
    slide(c, i, W(c, "withdrew", t0) - .1, .9, 0, 0, 700, 0, ease="power2.in")


def divisions(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "divisions", t0)
    a = char(c, sh, 460, 1000, 1.45, FIFAM, 1, "rest", "flat", t0, t1, 5)
    b = char(c, sh, 1460, 1000, 1.45, UEFAM, -1, "rest", "flat", t0, t1, 6)
    c.item(sh, badge("fifa", 70), 460, 210, 1, None)
    c.item(sh, badge("uefa", 80), 1460, 210, 1, None)
    a.pose(td, "cross").feel(td, "angry")
    b.pose(td + .15, "cross").feel(td + .15, "angry")
    stroke(c, sh, td - .2, "M960 140 L1010 300 L930 440 L1000 600 L940 760 L990 900 L960 1080", .8, INK, 12, 1200)


# "and in August, UEFA said it had written assurances that it was gone for good."
def assurances(c, sh, t0, t1):
    bg(sh, "desk")
    s_, _ = big_sheet(620, 800, 8, " ")
    c.item(sh, s_ + f'<g transform="translate(-170 -320)">{logo("fifa", 0, 0, 66)}</g>', 700, 540, 1, None, rot=-3)
    c.item(sh, f'<circle r="66" fill="{RED}" {p.S}/><circle r="48" fill="none" stroke="{WHITE}" stroke-width="5"/>', 860, 830, 1, W(c, "written", t0) - .1, "stamp")
    c.item(sh, badge("uefa", 100), 1420, 330, 1, None)
    pen(c, sh, W(c, "gone", t0) - .15, "gone for good", 1445, 680, 124, CREAM, sfx="scribble")


# "No stake was sold."
def no_stake(c, sh, t0, t1):
    bg(sh)
    c.item(sh, wedge(330, .80, "#8FB3D9", -18), 960, 540, 1, None)
    w = c.item(sh, wedge(330, .20, "#8FB3D9", -90), 960, 540, 1, None)
    slide(c, w, t0 + .1, .7, 190, -90, 0, 0)
    c.item(sh, logo("fifa", 0, 0, 130), 920, 680, 1, None)


# "And FIFA was never selling the World Cup itself, or control of international football,"
def never_cup(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, glass_case(440, 600, f'<g transform="translate(0 -90)">{wcup(1.9)}</g>'), 620, 1000, 1, None)
    c.item(sh, wheel(1.5), 1330, 600, 1, W(c, "control", t0) - .15, "pop")
    c.item(sh, logo("fifa", 0, 0, 27), 1330, 600, 1, W(c, "control", t0) - .1, "pop")
    c.item(sh, padlock(1.0), 620, 960, 1, W(c, "never", t0), "pop")


# "only minority stakes in the company that would run its commercial side."
def only_minority(c, sh, t0, t1):
    bg(sh, "sky")
    tm = W(c, "company", t0)
    c.item(sh, tower_block(f'<circle r="54" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p.football(38), 1.0, "#F3E3B8"), 960, 890, 1, None)
    c.item(sh, cert("MINORITY STAKE", 430, 280), 380, 520, 1, None if t0 > tm else t0 + .1, "pop", rot=-4)
    for k, (s_, y) in enumerate(((telly(230, 140), 330), (ticket("", 230, 116), 600))):
        c.item(sh, s_, 1540, y, 1, W(c, "commercial", t0) - .1 + k * .3, "pop")


influence2, all55b, twice20b, majority2 = influence, all55, twice20, majority
