"""Part 1, the hook: a World Cup final, a stake for sale, and a record year that left its businesses short of cash."""
from bench import *
import places as PL


# "On 19 July 2026,"
def july19(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, calendar("JULY 2026", "19", 2.1), 960, 500, 1, None, rot=-2)
    b = c.item(sh, p.football(70), 1500, 930, 1, None)
    slide(c, b, t0 + .1, 1.6, -1250, 0, 0, 0, ease="power1.out")


# "in the World Cup final in New Jersey,"
def new_jersey(c, sh, t0, t1):
    bg(sh, "desk")
    pic(c, sh, t0, "metlife_final", "MetLife Stadium", 960, 500, 1000, 620, -2)
    printed(c, sh, W(c, "New Jersey,", t0) - .15, "NEW JERSEY", 960, 960, 52, "pill")


# "Ferran Torres scored the goal that made Spain champions of the world."
def ferran(c, sh, t0, t1):
    bg(sh)
    tc = W(c, "champions", t0)
    pic(c, sh, t0, "ferran", "Ferran Torres", 480, 510, 520, 680, -3)
    pic(c, sh, W(c, "Spain", t0) - .15, "spaintrophy", "Spain, 19 July 2026", 1310, 500, 900, 600, 2)


# "Eleven days later,"
def eleven(c, sh, t0, t1):
    bg(sh, "wall")
    a = c.item(sh, calendar("JULY 2026", "19", 2.1), 960, 500, 1, None, rot=-2)
    c.item(sh, calendar("JULY 2026", "30", 2.1), 960, 500, 1, t0 + .3, "down", rot=1)


# "European football threatened to pull every one of its national teams" / "out of FIFA competitions."
def pull_out(c, sh, t0, t1):
    bg(sh)
    tp, to = W(c, "pull every", t0 - 3), W(c, "out of FIFA", t0 - 3) if t0 < 15 else W(c, "out of FIFA", t0)
    c.item(sh, badge("uefa", 130), 420, 190, 1, None)
    c.item(sh, badge("fifa", 110), 1500, 190, 1, None)
    for k, (col, tr) in enumerate((("#C0202E", GOLD), ("#24408E", WHITE), (WHITE, INK), ("#2F6FB5", WHITE), ("#E0702A", WHITE), ("#A5202C", "#2F9A5A"))):
        i = c.item(sh, shirt(col, "", 1.35, tr), 1260 + (k % 3) * 230, 500 + (k // 3) * 300, 1, None)
        slide(c, i, to - .3 + k * .1, .9, 0, 0, -1010, 0)
    c.item(sh, f'<path d="M960 340 V960" fill="none" stroke="{INK2}" stroke-width="7" stroke-dasharray="4 22" stroke-linecap="round"/>', 0, 0, 1, None)


# "The dispute had nothing to do with a referee, a red card" / "or anything that happened in the final."
def not_the_ref(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 0.9, seed=5)
    r_ = player(c, sh, "ref", 960, 1000, 1.45, 0, "rest", "flat", None, 0, t0, t1, 3)
    tr = W(c, "red card", t0 - 3)
    hx, hy = hand_xy(960, 1000, 1.45, "holdup")
    r_.pose(tr - .25, "holdup")
    k = c.item(sh, rect(-34, -48, 68, 96, RED, 5, 8), hx + 4, hy - 34, 1, tr - .05, "pop")
    ta = W(c, "anything", t0 - 3)
    r_.pose(ta, "rest").shake_head(ta + .3, 3)
    c.hide(k, ta - .05, .15)


# "It was about money."
def about_money(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, bundle(1, 330, "$"), 960, 830, 1, None)
    for k in range(9):
        c.item(sh, bundle(1, 330), 960 + (k % 3 - 1) * 7, 805 - k * 25, 1, t0 + .1 + k * .11, "drop")


# "FIFA had proposed raising up to $4.2 billion"
def cheque42(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "FIFA", "4.2 billion", 960, 520, 1.5, "", "PRIVATE INVESTORS", W(c, "$4.2", t0) - .35, "up", cur="$", words="Four billion, two hundred million dollars")


# "by selling investors a minority stake in a new company"
def new_stake(c, sh, t0, t1):
    bg(sh)
    tm = W(c, "minority", t0)
    c.item(sh, wedge(300, .80, "#8FB3D9", -90 + 72), 760, 540, 1, None)
    w = c.item(sh, wedge(300, .20, MUSTARD, -90), 760, 540, 1, None)
    slide(c, w, tm - .1, .8, 0, 0, 330, -80)
    c.item(sh, logo("fifa", 0, 0, 90), 690, 600, 1, None)
    ch = char(c, sh, 1450, 1000, 1.35, INV, -1, "rest", "smile", t0, t1, 4)
    ch.pose(tm + .4, "present").feel(tm + .6, "happy")


# "that would run the commercial side of its tournaments," / "including the World Cup."
def commercial(c, sh, t0, t1):
    bg(sh, "sky")
    ti = W(c, "including", t0 - 4)
    c.item(sh, tower_block(logo("fifa", 0, 0, 84)), 620, 890, 1, None)
    for k, (s_, w) in enumerate(((telly(230, 140), "commercial"), (ticket("", 220, 112), "side"), (shirt(SKY, "", .72), "tournaments,"))):
        c.item(sh, s_, 1120 + k * 285, 330, 1, W(c, w, t0 - 4) - .1, "pop")
    c.item(sh, wcup(1.5), 1405, 890, 1, ti + .1, "drop")


# "The proposal didn’t survive the week."
def not_survive(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "didn’t", t0)
    s_, _ = big_sheet(360, 460, 6)
    c.item(sh, bin_(1.5), 960, 1010, 1, None)
    i = c.item(sh, s_ + f'<g transform="translate(0 -160)">{logo("fifa", 0, 0, 50)}</g>', 960, 330, 1, None, rot=-3)
    c.tween(i, td + .1, .8, "translate(0 0) scale(1)", "translate(0 560) scale(.35)", "power2.in")
    c.hide(i, td + .88, .06)


# "But it was far from the strangest thing football’s business produced in 2026."
def strangest(c, sh, t0, t1):
    bg(sh, "cork")
    h = None
    for k, n in enumerate(("liverpool", "botafogo", "thun")):
        x = 460 + k * 500
        c.item(sh, rect(-170, -215, 340, 430, WHITE, 5, 6) + f'<circle cy="-196" r="15" fill="{RED}" {p.S} stroke-width="4"/>' + logo(n, 0, 10, 250, 260), x, 500, 1, None if k == 0 else t0 + .35 + k * .75, "drop", rot=(-3, 2, -2)[k])
    printed(c, sh, W(c, "2026.", t0) - .1, "2026", 960, 900, 64, "card")


# "In England," / "a consortium backed by Jeff Bezos"
def bezos(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, crest("liverpool", 400), 1400, 480, 1, None)
    pic(c, sh, W(c, "consortium", t0) - .1, "bezos", "Jeff Bezos", 640, 500, 620, 600, -3)


# "agreed to pay around £2 billion for a minority stake in Liverpool."
def two_bn(c, sh, t0, t1):
    bg(sh)
    tm = W(c, "minority", t0)
    c.item(sh, crest("liverpool", 330), 400, 450, 1, None)
    a = char(c, sh, 1620, 1000, 1.4, INV, -1, "rest", "smile", t0, t1, 6)
    pen(c, sh, W(c, "£2", t0) - .1, "£2 billion", 960, 400, 150, INK, sfx="scribble")
    k = c.item(sh, cert("SHARES", 300, 200), 1450, 740, 1, None)
    slide(c, k, tm - .1, .8, -850, 0, 0, 0)
    a.pose(tm + .5, "hold").feel(tm + .5, "happy")


# "In Brazil, a club that had been champions of South America two years earlier" / "was relegated."
def botafogo_falls(c, sh, t0, t1):
    bg(sh, "sky")
    tw, ch_ = W(c, "was relegated.", t0 - 5), W(c, "champions", t0 - 5)
    sh.add(rect(660, 640, 600, 250, CREAM, 6))
    c.item(sh, flag("br", 210, 140), 260, 220, 1, None)
    i = c.item(sh, crest("botafogo", 260), 830, 490, 1, None)
    k = c.item(sh, Y.trophy("big"), 1080, 640, 1.05, ch_ - .2, "drop")
    c.tween(i, tw - .1, .7, "translate(0 0) rotate(0)", "translate(-330 330) rotate(-24)", "power2.in")
    c.hide(k, tw - .15, .25)


# "And in Switzerland, a newly promoted club" / "won the first league title in its 128-year history,"
def thun_title(c, sh, t0, t1):
    lake(sh)
    sh.add(f'<path d="M-40 1000 Q300 930 700 940 Q1060 950 1240 1090 H-40 Z" fill="#8FB57F" {p.S} stroke-width="4"/>')
    tw = W(c, "won the first", t0 - 3)
    c.item(sh, crest("thun", 250), 480, 330, 1, None)
    a = player(c, sh, "thn", 760, 1040, 1.3, 0, "rest", "smile", 9, 1, t0, t1, 5)
    a.pose(tw, "holdup", ).feel(tw, "happy")
    hx, hy = hand_xy(760, 1040, 1.3, "holdup")
    c.item(sh, Y.trophy("big"), hx + 14, hy + 40, .62, tw + .1, "drop")
    printed(c, sh, W(c, "128-year", t0 - 3) - .1, "128 YEARS", 1330, 170, 56, "pill")


# "only to discover just how expensive winning can be."
def winning_bill(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "expensive", t0)
    c.item(sh, Y.trophy("big"), 960, 640, 1.7, None)
    c.item(sh, receipt(1.25, 9), 960 + 400, 210, 1, te - .4, "down")
    c.item(sh, crest("thun", 150), 960, 860, 1, None)


# "Football was breaking commercial records almost everywhere."
def records(c, sh, t0, t1):
    g = world_map(c, sh, {"United Kingdom": UK_FILL, "Spain": MUSTARD, "France": "#8FB3D9", "Brazil": "#A9CBA0", "United States of America": "#D9A79C", "Saudi Arabia": "#A9CBA0", "Switzerland": "#D98A7C"})
    for k, n in enumerate(("new_york", "london", "madrid", "riyadh", "sao", "singapore")):
        x, y = g["points"][n]
        c.item(sh, bundle(3, 96), x, y + 12, 1, None if k == 0 else t0 + .15 + k * .36, "pop")


# "So why were so many of the businesses at the heart of it" / "still struggling to turn all that value into financial security?"
def leaking(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "still struggling", t0 - 4)
    sh.add(rect(560, 800, 800, 40, DARKWOOD, 6, 8) + rect(620, 840, 40, 240, DARKWOOD, 5) + rect(1260, 840, 40, 240, DARKWOOD, 5))
    level(c, sh, 960, 792, 330, 330, 110, ts, 3.0, MUSTARD)
    sh.add(rect(-0 + 790, 380, 340, 420, WHITE, 6, 26, .22) + f'<path d="M790 420 Q790 380 830 380 H1090 Q1130 380 1130 420" fill="none" {p.S}/>' + rect(770, 356, 380, 34, INK2, 5, 10))
    c.item(sh, f'<circle r="86" fill="{WHITE}" {p.S} stroke-width="5"/>' + p.football(58), 960, 590, 1, None)
    coins_fly(c, sh, t0 + .1, 960, 60, 960, 340, 10, .3, .5, 30, -20)
    coins_fly(c, sh, ts, 1136, 740, 1500, 1040, 12, .26, .6, 26, 40)
    c.item(sh, f'<path d="M-16 -22 L14 -8 L-4 6 L18 22" fill="none" {p.S} stroke-width="7"/>', 1130, 734, 1, None)


# "Let’s follow the money through 2026."
def follow(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 420, 1000, 1.45, HOST, 1, "rest", "smile", t0, t1, 7)
    h.walk(t0 + .05, t0 + 2.2, 900)
    i = c.item(sh, coin(80, "£"), 1500, 920, 1, None)
    c.tween(i, t0 + .05, 2.4, "translate(-620 0) rotate(-360)", "translate(0 0) rotate(0)", "none")
    pen(c, sh, W(c, "2026.", t0) - .5, "2026", 1400, 400, 210, INK, sfx="scribble")


# "We’ll see how football found new ways to charge people for watching the same game,"
def new_ways(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "watching", t0)
    c.item(sh, rect(-230, -150, 460, 300, "#6FA36A", 6, 12) + pitch_tv(440, 280), 960, 400, 1, None)
    for k, (s_, w) in enumerate(((ticket("", 280, 140), "found"), (telly(270, 160), "ways"), (phone("", .95), "charge"))):
        x = 480 + k * 480
        c.item(sh, s_, x, 830, 1, W(c, w, t0) - .15, "pop")
        stroke(c, sh, W(c, w, t0) + .1, f"M{x} 720 Q{x} 640 {960 + (x - 960) * .4:.0f} 575", .4, INK2, 6, 500)


# "who was buying into it,"
def buying_in(c, sh, t0, t1):
    bg(sh, "wall")
    for k, lk in enumerate((INV, INV2, INV3)):
        x = 500 + k * 460
        a = char(c, sh, x, 1000, 1.35, lk, (1, 0, -1)[k], "rest", "smile", t0, t1, 8 + k)
        hx, hy = hand_xy(x, 1000, 1.35, "holdup" if k < 2 else "holdup~", "R" if k < 2 else "L")
        a.pose(t0 + .1 + k * .22, "holdup")
        c.item(sh, paddle("", (MUSTARD, "#6FA7A0", BRICK)[k], 150), hx, hy, 1, t0 + .3 + k * .22, "up")


# "and why selling it on television proved so hard," / "from Paris to Rio."
def paris_rio(c, sh, t0, t1):
    CITY["rio"] = (-43.2, -22.9)
    g = world_map(c, sh, {"France": "#8FB3D9", "Brazil": "#A9CBA0"}, [("paris", "rio")], ((-92, 74), (52, -44)))
    tp = W(c, "Paris", t0 - 4)
    x, y = g["points"]["paris"]
    c.item(sh, telly(210, 124), x + 10, y - 110, 1, None)
    route(c, sh, g, "paris-rio", tp - .1, 1.1)
    q = g["points"]["rio"]
    c.item(sh, telly(210, 124), q[0] + 190, q[1] - 40, 1, W(c, "Rio.", t0 - 4) - .1, "pop")
    printed(c, sh, tp - .1, "PARIS", x + 230, y - 20, 44)
    printed(c, sh, W(c, "Rio.", t0 - 4), "RIO", q[0] + 190, q[1] + 128, 44)


# "We’ll look at the rules racing to keep up,"
def rules_race(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, .7, seed=8)
    i = c.item(sh, sack("£", 1.15), 1500, 1000, 1, None)
    slide(c, i, t0, t1 - t0, -620, 0, 60, 0, ease="none")
    r_ = player(c, sh, "ref", 330, 1010, 1.35, 1, "rest", "open", None, 0, t0, t1, 4)
    r_.walk(t0 + .02, t1 - .05, 1080)


# "and meet two champions on opposite sides of the world"
def two_champions(c, sh, t0, t1):
    CITY["rio"] = (-43.2, -22.9); CITY["thun"] = (7.63, 46.75)
    g = world_map(c, sh, {"Switzerland": "#D98A7C", "Brazil": "#A9CBA0"}, [("rio", "thun")], ((-92, 66), (52, -44)))
    a, b = g["points"]["rio"], g["points"]["thun"]
    c.item(sh, crest("botafogo", 190), a[0] + 170, a[1] - 40, 1, None)
    route(c, sh, g, "rio-thun", t0 + .6, 1.2)
    c.item(sh, crest("thun", 190), b[0] + 170, b[1] - 60, 1, W(c, "opposite", t0) + .2, "pop")


# "who discovered that winning can be surprisingly expensive."
def tagged(c, sh, t0, t1):
    bg(sh)
    te = W(c, "expensive.", t0)
    for k, n in enumerate(("botafogo", "thun")):
        x = 540 + k * 740
        c.item(sh, Y.trophy("big"), x, 720, 1.35, None)
        c.item(sh, crest(n, 150), x, 850, 1, None)
        c.item(sh, receipt(1.0, 11), x + 320, 170, 1, te - .5 + k * .25, "down")


# "And we’ll come back to that abandoned FIFA deal,"
def back_to_bin(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "abandoned", t0)
    h = char(c, sh, 560, 1000, 1.4, HOST, 1, "rest", "smile", t0, t1, 9)
    s_, _ = big_sheet(260, 330, 5)
    i = c.item(sh, s_ + f'<g transform="translate(0 -110)">{logo("fifa", 0, 0, 40)}</g>', 1240, 500, 1, None, rot=4)
    slide(c, i, tb - .3, .9, 0, 360, 0, 0, ease="power2.out")
    c.item(sh, bin_(1.35), 1240, 1000, 1, None)
    h.pose(tb - .3, "point")


# "because what happened next answers the question underneath all of this."
def underneath(c, sh, t0, t1):
    bg(sh, "desk")
    tq = W(c, "question", t0)
    c.item(sh, p.question(300), 960, 560, 1, None)
    s_, _ = big_sheet(560, 700, 9)
    i = c.item(sh, s_, 960, 540, 1, None, rot=-2)
    slide(c, i, tq - .35, .9, 0, 0, -560, 60)


# "Who actually gets the money?"
def who_gets(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, sack("$", 2.0), 960, 1010, 1, None)
    for k, (x, lk) in enumerate(((330, FIFAM), (610, INV), (1310, COACH), (1590, OWNER))):
        a = char(c, sh, x, 1000, 1.25, lk, 1 if x < 960 else -1, "rest", "flat", t0, t1, 11 + k)
        a.look_at(t0 + .3 + k * .12, .7 if x < 960 else -.7, .3)
    c.item(sh, p.question(170), 960, 380, 1, t0 + .5, "pop")


pull_out2, not_the_ref2, commercial2, botafogo_falls2, thun_title2, leaking2, paris_rio2 = pull_out, not_the_ref, commercial, botafogo_falls, thun_title, leaking, paris_rio
