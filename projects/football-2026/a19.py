"""Part 19: who gets the money: FIFA's bigger World Cup, and the programme paid from its own surplus."""
from bench import *
import places as PL

FIFA_BLUE = "#22459A"


# "While much of football spent 2026 working out how to sell more to its existing customers,"
def existing(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, shop(1.35, "FOOTBALL", MONEY), 520, 960, 1, None)
    for k, q in enumerate((FAN_AR, FAN_BL, FAN_GO)):
        a = char(c, sh, 1060 + k * 280, 1000, 1.15, q, -1, "rest", "smile", t0, t1, 3 + k)
        c.item(sh, sack("£", .55), 1060 + k * 280 + 96, 990, 1, t0 + .7 + k * .4, "drop")


# "another part of the game was discovering how many customers it hadn’t properly reached yet."
def not_reached(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, globe(300), 960, 540, 1, None)
    for k in range(10):
        an = math.radians(k * 36 - 90)
        x, y = 960 + 480 * math.cos(an) * 1.35, 560 + 400 * math.sin(an)
        c.item(sh, person_bg(0, 40, .95, GCOLS[k % 8], SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3]), x, y, 1, t0 + .4 + k * .3, "pop")


# "But whether the money comes from a billion-dollar tournament, a premium stadium seat or an entirely new market,"
def three_sources(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (svg, w, y) in enumerate(((wcup(1.4), "tournament,", 700), (seat(RED, 1.5), "premium", 630), (globe(170), "new market,", 530))):
        c.item(sh, svg, 420 + k * 540, y, 1, None if k == 0 else W(c, w, t0) - .2, "pop")


# "there’s one question that matters more than all the others. Who actually gets it?"
def who_gets_it(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, sack("$", 1.8), 960, 960, 1, None)
    pen(c, sh, W(c, "Who actually", t0) - .1, "Who gets it?", 960, 390, 220, CREAM, sfx="scribble")


# "Which brings us back to where this story started. FIFA had argued that it needed outside investors" / "to accelerate football’s development around the world."
def back_start(c, sh, t0, t1):
    bg(sh, "wall")
    tf, to = W(c, "FIFA", t0), W(c, "outside", t0)
    a = char(c, sh, 560, 1000, 1.4, FIFAM, 1, "rest", "smile", t0, t1, 3)
    c.item(sh, badge("fifa", 130), 560, 290, 1, tf - .15, "pop")
    b = char(c, sh, 1400, 1000, 1.4, INV, -1, "rest", "smile", t0, t1, 5)
    a.pose(tf + .3, "present")
    b.pose(to, "present")
    c.item(sh, bundle(10, 240, "$"), 1120, 1000, 1, to - .1, "up")


def develop(c, sh, t0, t1):
    g = world_map(c, sh, {"Brazil": "#A8CBA0", "Nigeria": "#A8CBA0"}, box=((-120, 58), (150, -38)))
    for k, n in enumerate(("lagos", "sao", "tokyo", "mumbai", "la", "cape")):
        x, y = g["points"][n]
        c.item(sh, p.football(34), x, y, 1, None if k == 0 else t0 + .1 + k * .2, "drop")


# "So what happened after the plan collapsed?"
def after_plan(c, sh, t0, t1):
    bg(sh, "desk")
    s_ = sheet(560, 740, "STAKE SALE", 9)
    k = c.item(sh, s_, 960, 540, 1, None, rot=-2)
    c.item(sh, stamp("COLLAPSED", RED, 84), 960, 560, 1, W(c, "collapsed?", t0) - .15, "stamp", rot=-10)


# "The expanded World Cup wasn’t only a commercial decision."
def not_only(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, wcup(1.9), 960, 800, 1, None)
    printed(c, sh, t0 + .3, "48 TEAMS", 960, 900, 62, "pill")
    c.item(sh, bundle(8, 240, "$"), 420, 800, 1, W(c, "commercial", t0) - .2, "pop")
    c.item(sh, globe(130), 1500, 660, 1, W(c, "decision.", t0) - .1, "pop")


# "Cabo Verde, Curaçao, Jordan and Uzbekistan all played at their first men’s World Cup," / "with Curaçao the smallest nation ever to qualify."
def debutants(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=91)
    for k, (f, n, w) in enumerate((("cv", "CABO VERDE", "Cabo"), ("cw", "CURAÇAO", "Curaçao,"), ("jo", "JORDAN", "Jordan"), ("uz", "UZBEKISTAN", "Uzbekistan"))):
        x, t = 330 + k * 420, W(c, w, t0)
        c.item(sh, rect(-175, -150, 350, 340, CREAM, 6, 14) + f'<g transform="translate(0 -30)">{flag(f, 290, 190)}</g>' + T(n, 0, 150, 40), x, 520, 1, None if k == 0 else t - .1, "pop")


def smallest(c, sh, t0, t1):
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#A9CBD3", 0) + f'<path d="M560 330 Q700 300 860 420 Q1040 540 1220 620 Q1400 700 1330 780 Q1240 830 1080 730 Q900 640 760 560 Q560 460 560 330 Z" fill="#E4D8B8" {p.S}/>')
    c.item(sh, flag("cw", 210, 140), 960, 560, 1, None)
    printed(c, sh, t0 + .05, "CURAÇAO", 960, 230, 66, "card")
    printed(c, sh, W(c, "smallest", t0) - .1, "SMALLEST EVER", 960, 900, 56, "pill")


# "And FIFA increased its financial distribution to the 48 teams to a record $871 million," / "with at least $12.5 million allocated to each team in qualification and preparation funding."
def dist871(c, sh, t0, t1):
    bg(sh)
    t8 = W(c, "$871", t0)
    c.item(sh, badge("fifa", 90), 960, 130, 1, None)
    pen(c, sh, t8 - .15, "$871 million", 960, 380, 210, INK, sfx="scribble")
    for k in range(48):
        c.item(sh, gshield(GCOLS[(k * 5) % 8], 62), 368 + (k % 16) * 79, 590 + k // 16 * 130, 1, t0 + .3 + k * .035, "pop", sfx=None)


def min125(c, sh, t0, t1):
    bg(sh, "wall")
    t1_ = W(c, "$12.5", t0)
    for k in range(5):
        x = 360 + k * 300
        c.item(sh, gshield(GCOLS[k], 170), x, 330, 1, None)
        c.item(sh, bundle(5, 190, "$"), x, 760, 1, t1_ - .3 + k * .12, "up")
    printed(c, sh, t1_, "AT LEAST $12.5 MILLION EACH", 960, 890, 58, "card")


# "Then, in October, under pressure from the confederations that had fought the stake sale," / "FIFA’s Council approved a Surplus Solidarity Programme worth around $3.7 billion,"
def pressure(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "confederations", t0)
    a = char(c, sh, 960, 1130, 1.4, FIFAM, 0, "rest", "flat", t0, t1, 3)
    sh.add(desk(960, 860, 760))
    c.item(sh, badge("fifa", 90), 960, 965, 1, None)
    for k, (x, q) in enumerate(((330, UEFAM), (1590, BRAZ))):
        b = char(c, sh, x, 1000, 1.3, q, 1 if k == 0 else -1, "rest", "frown", t0, t1, 5 + k)
        b.pose(tc - .4 + k * .3, "point")


def approved37(c, sh, t0, t1):
    bg(sh, "desk")
    t3 = W(c, "$3.7", t0)
    c.item(sh, book("SOLIDARITY PROGRAMME", 540, 700, FIFA_BLUE, f'<g transform="translate(16 -110)">{rect(-150, -70, 300, 140, WHITE, 0, 10)}{logo("fifa", 0, 0, 90)}</g>'), 520, 540, 1, None, rot=-3)
    c.item(sh, stamp("APPROVED", "#7FBF6A", 60), 520, 610, 1, W(c, "approved", t0) - .1, "stamp", rot=-8)
    pen(c, sh, t3 - .15, "$3.7 billion", 1350, 560, 190, CREAM, sfx="scribble")


# "paid for out of FIFA’s own surplus."
def own_surplus(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, safe_box(1.3), 620, 660, 1, None)
    c.item(sh, badge("fifa", 100), 620, 130, 1, None)
    coins_fly(c, sh, t0 + .4, 820, 560, 1330, 700, 9, .16, .7, 30, -160, "$")
    c.item(sh, bundle(12, 330, "$"), 1400, 960, 1, W(c, "surplus.", t0) - .5, "up")


# "On 16 December, the Council ratified the details."
def ratified(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, calendar("DECEMBER", "16", 1.35), 480, 500, 1, None, rot=-3)
    c.item(sh, sheet(460, 640, "", 8), 1200, 540, 1, t0 + .3, "pop", rot=3)
    c.item(sh, badge("fifa", 80), 1200, 310, 1, t0 + .4, "pop")
    c.item(sh, p.tick(150), 1200, 640, 1, W(c, "ratified", t0), "pop")


# "Together with its regular development programme, each of FIFA’s 211 member associations" / "can now receive up to $25 million from 2027 to 2030,"
def each_member(c, sh, t0, t1):
    g = world_map(c, sh, {"Brazil": "#D9A79C"}, box=((-120, 58), (150, -38)))
    t2 = W(c, "211", t0)
    import random
    r = random.Random(4)
    pts = [g["points"][n] for n in ("lagos", "sao", "tokyo", "mumbai", "la", "cape", "london", "madrid", "new_york", "dubai", "shanghai", "jakarta", "sydney", "rome", "florida", "lisbon", "copenhagen", "vienna")]
    for k, (x, y) in enumerate(pts):
        c.item(sh, coin(26, "$"), x, y, 1, None if k == 0 else t0 + .2 + k * .14, "pop", sfx=None)
    printed(c, sh, t2 - .1, "211 MEMBERS", 960, 940, 62, "card")


def up_to25(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "$25", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 720, 900, 320, 600, MONEY, t0 + .1)
    printed(c, sh, ta - .1, "UP TO $25 MILLION", 720, 230, 58, "card")
    printed(c, sh, W(c, "2027", t0) - .1, "2027–2030", 720, 975, 50, "plain")



# "against a maximum of around $8 million in the current cycle."
def from8(c, sh, t0, t1):
    bg(sh)
    tm = W(c, "$8", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 720, 900, 320, 600, MONEY, None)
    printed(c, sh, t0 - 1, "UP TO $25 MILLION", 720, 230, 58, "card")
    printed(c, sh, t0 - 1, "2027–2030", 720, 975, 50, "plain")
    solid(c, sh, 1220, 900, 320, 192, "#8FB3D9", t0 + .1)
    printed(c, sh, tm - .1, "AROUND $8 MILLION", 1240, 640, 52, "card")
    printed(c, sh, W(c, "current", t0) - .1, "NOW", 1220, 975, 50, "plain")


# "A separate $250 million was approved for clubs that missed the 2025 Club World Cup."
def clubs250(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "clubs", t0)
    c.item(sh, bundle(9, 330, "$"), 480, 800, 1, None)
    printed(c, sh, W(c, "$250", t0) - .1, "$250 MILLION", 480, 890, 60, "card")
    c.item(sh, cup(1.1), 1300, 420, 1, W(c, "missed", t0) - .1, "pop")
    for k in range(6):
        c.item(sh, gshield(GCOLS[k], 130), 1050 + (k % 3) * 250, 570 + k // 3 * 230, 1, tc - .1 + k * .1, "pop")


# "Now think about what that means. In July, FIFA said it wanted to raise $4.2 billion" / "by selling a fifth of its commercial future."
def july42(c, sh, t0, t1):
    split_floor(sh)
    tj, t4 = t0, W(c, "$4.2", t0)
    printed(c, sh, t0, "JULY", 480, 150, 60, "pill")
    c.item(sh, badge("fifa", 90), 960, 540, 1, t0, "pop")
    c.item(sh, f'<circle r="210" fill="#D9D2C0" {p.S}/>', 480, 500, 1, tj, "pop")
    c.item(sh, wedge(210, .2, RED, -90, 34), 480, 500, 1, W(c, "fifth", t0) - .2, "pop")
    printed(c, sh, t4 - .1, "$4.2 BILLION", 480, 860, 60, "card")
    printed(c, sh, W(c, "selling", t0) - .1, "FOR A FIFTH", 480, 970, 46, "plain")


# "By December, it had approved a $3.7 billion programme from money it already had."
def december37(c, sh, t0, t1):
    split_floor(sh)
    printed(c, sh, t0 - 1, "JULY", 480, 150, 60, "pill")
    c.item(sh, badge("fifa", 90), 960, 540, 1, None)
    c.item(sh, f'<circle r="210" fill="#D9D2C0" {p.S}/>', 480, 500, 1, None)
    c.item(sh, wedge(210, .2, RED, -90, 34), 480, 500, 1, None)
    printed(c, sh, t0 - 1, "$4.2 BILLION", 480, 860, 60, "card")
    printed(c, sh, t0 - 1, "FOR A FIFTH", 480, 970, 46, "plain")
    printed(c, sh, t0 + .1, "DECEMBER", 1440, 150, 60, "pill")
    c.item(sh, safe_box(.95), 1440, 560, 1, t0 + .5, "pop")
    printed(c, sh, W(c, "$3.7", t0) - .1, "$3.7 BILLION", 1440, 860, 60, "card")
    printed(c, sh, W(c, "already", t0) - .1, "OWN MONEY", 1440, 970, 46, "plain")


# "Now think about what that means."
def think_about(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1000, 1.4, HOST, 0, "rest", "flat", t0, t1, 3)
    a.pose(t0 + .3, "think")


# "so it isn’t a like-for-like replacement."
def not_like(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, bundle(7, 300, "$"), 480, 760, 1, None)
    c.item(sh, bundle(13, 300, "$"), 1440, 760, 1, t0 + .15, "up")
    c.item(sh, nequal(1.6), 960, 600, 1, W(c, "isn’t", t0), "pop")
    printed(c, sh, t0 + .1, "NOW", 480, 850, 54, "pill")
    printed(c, sh, t0 + .4, "JULY", 1440, 850, 54, "pill")


# "Each association can receive up to $25 million rather than the $40 million on offer in July, so it isn’t a like-for-like replacement."
def like_for_like(c, sh, t0, t1):
    bg(sh)
    t4 = W(c, "$40", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 720, 900, 320, 375, MONEY, t0 + .1)
    printed(c, sh, W(c, "$25", t0) - .1, "$25 MILLION", 720, 455, 56, "card")
    solid(c, sh, 1220, 900, 320, 600, "#C9CFC6", t4 - .4)
    printed(c, sh, t4 - .1, "$40 MILLION", 1220, 230, 56, "card")
    printed(c, sh, W(c, "July,", t0) - .1, "JULY OFFER", 1220, 975, 48, "plain")
    


# "But FIFA didn’t have to sell anything at all."
def sold_nothing(c, sh, t0, t1):
    bg(sh, "wall")
    tn = W(c, "anything", t0)
    c.item(sh, f'<circle r="290" fill="{FIFA_BLUE}" {p.S}/>' + f'<g transform="translate(0 0)">{rect(-190, -90, 380, 180, WHITE, 0, 14)}{logo("fifa", 0, 0, 110)}</g>', 820, 500, 1, None)
    c.item(sh, sign("FOR SALE", 400, 120, RED, WHITE, 66), 1390, 430, 1, t0 + .1, "pop")
    stroke(c, sh, tn - .1, "M1180 500 L1600 360", .4, INK, 18, 600)


# "That doesn’t prove outside investment is never needed, and these are conditional entitlements over four years," / "not money already handed out."
def conditional(c, sh, t0, t1):
    bg(sh, "desk")
    tc, t4 = W(c, "conditional", t0), W(c, "four years,", t0)
    c.item(sh, sheet(500, 700, "ENTITLEMENT", 8), 560, 540, 1, None, rot=-3)
    printed(c, sh, tc - .1, "CONDITIONAL", 560, 800, 56, "card")
    for k in range(4):
        c.item(sh, calendar("", str(2027 + k), .9, "#5C9A57"), 1130 + (k % 2) * 360, 340 + k // 2 * 380, 1, min(t4 - .5, t1 - 1.6) + k * .2, "drop")


def not_handed(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, bundle(6, 420, "$"), 960, 660, 1, None)
    c.item(sh, padlock(1.7), 960, 560, 1, t0 + .15, "drop")


# "But it reveals the real choice football’s institutions faced." / "The question was never only how much money the game could raise."
def real_choice(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "choice", t0)
    for k, (x, col, tx) in enumerate(((640, BRICK, "SELL"), (1280, "#4F7F86", "KEEP"))):
        sh.add(PL.door(x, 860, 270, 520, col))
        printed(c, sh, t0 + .1 if k == 0 else tr, tx, x, 260, 60, "card")
    a = char(c, sh, 960, 1010, 1.2, FIFAM, 0, "rest", "flat", t0, t1, 3)
    a.pose(tr + .2, "think")


def how_much(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, bundle(8, 420, "$"), 960, 900, 1, None)
    pen(c, sh, W(c, "how much", t0), "how much?", 960, 400, 170, INK, sfx="scribble")


# "It was who would end up owning a share of it."
def who_owns(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "share", t0)
    c.item(sh, f'<circle r="250" fill="{MONEY}" {p.S}/>', 960, 420, 1, None)
    c.item(sh, wedge(250, .2, RED, -90, 40), 960, 420, 1, tw - .3, "pop")
    sh.add(rect(945, 420, 1, 1, MONEY, 0))
    a = char(c, sh, 420, 1000, 1.35, FIFAM, 1, "rest", "flat", t0, t1, 3)
    b = char(c, sh, 1500, 1000, 1.35, INV, -1, "rest", "smile", t0, t1, 5)
    b.pose(tw, "present")
