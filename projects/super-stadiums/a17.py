"""Part 17: the old way, the three clubs, and the balance sheet you live inside."""
from stadia import *
from a2 import old_ground


# "Premium income can help keep ordinary tickets affordable."
def affordable(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "ordinary", t0)
    sh.add(path("M960 1000 L880 860 H1040 Z", DARKWOOD, 6))
    i = c.uid("sw")
    o = rect(-640, -18, 1280, 36, WOOD, 6, 10) + g(vseat(GRANA, 1.1), -480, -18) + g(ticket("MATCH TICKET", 330, 170, GOLD, g(p.football(30), -40, 26)), 470, -104)
    sh.add(f'<g transform="translate(960 850)"><g id="{i}" transform="rotate(9)">{o}</g></g>')
    c.tween(i, ta - .3, .9, "rotate(9)", "rotate(-9)", "sine.inOut")
    c.item(sh, price_tag("£", .9, MONEY, 210), 1470, 380, 1, ta + .7, "pop")


# "It can also encourage clubs to keep building around the customers who spend the most."
def around(c, sh, t0, t1):
    bg(sh)
    sh.add(g(grass(640, 360), 960, 560))
    r = random.Random(4)
    tb = W(c, "around the", t0)
    pos = [(960 + 470 * math.cos(a), 560 + 330 * math.sin(a)) for a in [math.pi * 2 * k / 20 for k in range(20)]]
    pos2 = [(960 + 570 * math.cos(a), 560 + 430 * math.sin(a)) for a in [math.pi * 2 * k / 24 + .1 for k in range(24)]]
    sh.add("".join(rect(round(x - 24), round(y - 24), 48, 48, BLAU, 4, 9) for x, y in pos + pos2))
    for k in range(5):
        c.item(sh, "".join(rect(round(x - 24), round(y - 24), 48, 48, GOLD, 4, 9) for x, y in pos[k * 4:k * 4 + 4]), 0, 0, 1, tb - .8 + k * .3, "fade", .2)


# "Neither outcome is inevitable. It depends on the choices clubs make."
def choices(c, sh, t0, t1):
    bg(sh, "sky", horizon=760)
    sh.add(path("M820 1080 L900 860 Q700 800 -20 800 V850 Q640 860 760 940 L700 1080 Z", "#D9CDB0", 5) + path("M820 1080 L900 860 Q1200 800 1940 800 V850 Q1240 860 1060 940 L1100 1080 Z", "#D9CDB0", 5) + path("M700 1090 L800 890 H1040 L1100 1090 Z", "#D9CDB0", 0))
    sh.add(rect(1290, 360, 24, 520, DARKWOOD, 5))
    for y, sd, svg in ((420, -1, g(fold(WHITE, .6), 0, 46)), (570, 1, g(vseat(GOLD, .42), 0, 50))):
        c.item(sh, path(f"M{-190 * sd} -60 H{150 * sd} L{220 * sd} 0 L{150 * sd} 60 H{-190 * sd} Z", INK2 if sd < 0 else GRANA, 6) + svg, 1302 + sd * 40, y, 1, None if sd < 0 else t0 + .2, "pop")
    a = char(c, sh, 880, 1040, 1.3, SPEX, 1, "rest", "flat", t0, t1, 3)
    a.look_at(t0 + .3, -1, -.1).look_at(t0 + 1.3, 1, -.3)
    a.pose(W(c, "choices", t0) - .4, "think")


# "For most of football’s history, a stadium was somewhere a club went to play football."
def history(c, sh, t0, t1):
    old_ground(sh)
    for k, x in enumerate((540, 780, 1020)):
        a = char(c, sh, x - 180, 1010, .95, dict(FAN_GR if k == 1 else SHOPA if k == 0 else FAN_LI), 1, "rest", "smile", t0, t1, 3 + k)
        a.walk(t0, t1, x + 180)


# "The supporters arrived," / "the match was played," / "everybody went home," / "and the building waited for them to come back."
def arrive(c, sh, t0, t1):
    old_ground(sh)
    for k in range(7):
        x = 230 + k * 240
        a = char(c, sh, x - 150, 1010 + (k % 2) * 24, .9, FANS[k % 6], 1, "rest", "smile", t0, t1, 10 + k)
        a.walk(t0, t1, x)


def played(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1.0, seed=5)
    for k, (x, col) in enumerate(((620, RED), (1180, "#2F5D9E"))):
        a = player(c, sh, "plain", x, 980, 1.25, (1, -1)[k], "rest", "smile", (9, 5)[k], k, t0, t1, 3 + k, shirt=col, legwear_color=WHITE, socks=col)
        a.walk(t0, t1, x + (150, -90)[k])
    b = c.item(sh, p.football(30), 800, 950, 1, None)
    slide(c, b, t0, max(.5, t1 - t0), 0, 0, 170, 0, ease="none")


def home(c, sh, t0, t1):
    old_ground(sh, True)
    for k in range(4):
        x = 1100 + k * 190
        a = char(c, sh, x - 90, 1010 + (k % 2) * 24, .9, FANS[(k + 2) % 6], 1, "rest", "flat", t0, t1, 10 + k)
        a.walk(t0, t1, x + 110)


def waited(c, sh, t0, t1):
    """A moment: nobody, and snow."""
    old_ground(sh, True, snow_=True)
    snow(c, sh, t0, t1, 46, 5, (0, 0, 1920, 1060), 5)


# "Tottenham found ways to make money from people who had no interest in Tottenham."
# "Barcelona began selling access to its stadium decades into the future."
# "And Real Madrid discovered how much more an old football ground could earn when the business around it changed."
def _one(c, sh, t0, key_, cap, name, x, bx, r_):
    bg(sh, "cork")
    pic(c, sh, t0, key_, cap, x, 510, 960, 690, r_)
    c.item(sh, badge(name, 260), bx, 520, 1, t0 + .4, "pop")


def rec_s(c, sh, t0, t1):
    _one(c, sh, t0, "th_nfl2", "Tottenham, NFL day", "spurs", 720, 1520, -2)
    c.item(sh, helmet(.8), 1420, 860, 1, W(c, "no interest", t0) - .6, "pop")
    c.item(sh, guitar(.6), 1640, 930, 1, W(c, "no interest", t0) - .2, "pop")


def rec_b(c, sh, t0, t1):
    _one(c, sh, t0, "cn_works2", "Camp Nou, 2025", "barcelona", 1200, 380, 2)
    c.item(sh, vseat(GRANA, 1.0), 380, 1000, 1, W(c, "decades", t0) - .2, "pop")


def rec_r(c, sh, t0, t1):
    bg(sh, "sky", horizon=780)
    tw = W(c, "much more", t0)
    c.item(sh, bernabeu(.78), 960, 790, 1, None)
    L_ = (g(p.football(56), 0, -50), g(sign("TOURS", 230, 100, INK2, WHITE, 50), 0, -60), g(helmet(.58), 0, -56), g(dinner(0, 0, 1.0), -30, 0), g(shirt(WHITE, logo("realmadrid", 0, 10, 80), 1.0, "#6C5A93"), 0, -100))
    for k, svg in enumerate(L_):
        c.item(sh, svg, 300 + k * 330, 1000, 1, None if k == 0 else tw - .2 + k * .75, "pop")


# "When those decisions work, they can give a football club an advantage that lasts for generations."
def generations(c, sh, t0, t1):
    """A moment: three generations of one family on the way to the ground."""
    spurs_walk(sh)
    c.item(sh, spurs(.9), 1240, 826, 1, None)
    L_ = ((280, 1.1, dict(FANS_, hair="side", hair_color="#DAD6CC", glasses=True)), (520, 1.15, FANS_), (720, .76, dict(KID, **C.casual(SPN, "#4A5A6A", scarf=LILY))))
    for k, (x, s, lk) in enumerate(L_):
        a = char(c, sh, x - 90, 1040, s, lk, 1, "rest", "smile", t0, t1, 3 + k)
        a.walk(t0, t1, x + 150)


# "But the managers, the players and even the owners can all move on" / "long before the financing comes to an end."
def move_on(c, sh, t0, t1):
    spurs_walk(sh)
    c.item(sh, spurs(.84), 960, 826, 1, None)
    L_ = ((1300, "the managers", dict(hair="bald", hair_color="#5A4632", beard=True, **C.casual(SPN, "#22282C", collar=WHITE))), (960, "the players", dict(hair="curly", hair_color="#22282C", skin="#8A5A3A", **C.casual("#D9617E", "#3B4650"))), (620, "the owners", OWNER))
    ts = [W(c, w, t0) for _, w, _ in L_]
    for k, (x, w, lk) in enumerate(L_):
        a = char(c, sh, x, 1040, 1.15, lk, 1, "rest", "flat", t0, t1, 3 + k)
        ta = ts[k] + .25
        if ta < t1 - .2:
            a.walk(ta, max(ta + 1.0, ta + (2150 - x) / 620), 2150)


def still_owing(c, sh, t0, t1):
    spurs_walk(sh, True)
    c.item(sh, spurs(.84, True), 960, 826, 1, None)
    c.item(sh, rect(-250, -66, 500, 132, WHITE, 6, 8) + T("STILL TO PAY", 0, 18, 54), 960, 960, 1, t0 + .3, "up")


# "Because in modern football, you’re no longer just building a home for your supporters."
def home_for(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    th = W(c, "home", t0)
    c.item(sh, spurs(.95), 960, 870, 1, None)
    for k in range(6):
        a = char(c, sh, (170, 400, 630, 1290, 1520, 1750)[k], 1040, .9, (FANS_, FANB, FAN_LI, FANE, FAN_GR, FAN_BL)[k], (1, 1, 1, -1, -1, -1)[k], "rest", "smile", t0, t1, 3 + k)
        a.pose(th + k * .08, "celebrate")


# "You’re building a balance sheet you have to live inside."
def inside(c, sh, t0, t1):
    """The closing picture: a stadium made of ledger paper, one lit window, and the director at it."""
    bg(sh, "night")
    tb, tl = W(c, "balance sheet", t0), W(c, "live inside", t0)
    sh.add(rect(0, 900, 1920, 180, "#2B3A48", 0) + line(0, 900, 1920, 900, INK, 5))
    q = "M-640 -10 L-690 -250 Q-660 -370 -430 -410 Q0 -460 430 -410 Q660 -370 690 -250 L640 -10 Z"
    k = c.uid("lc")
    sh.defs.append(f'<clipPath id="{k}"><path d="{q}"/></clipPath>')
    led = "".join(line(-700, y, 700, y, "#9DB8B4", 4) for y in range(-420, 0, 46)) + "".join(line(x, -470, x, 0, "#D99A8C", 4) for x in (-470, -60, 60, 470))
    r = random.Random(8)
    led += "".join(rect(x0 + 24, y + 14, r.randint(60, 190 if x0 not in (-60,) else 60), 14, INK2, 0, 6, .5) for y in range(-328, -40, 46) for x0 in (-690, -460, 70, 480))
    c.item(sh, path(q, CREAM, 8) + f'<g clip-path="url(#{k})">{led}</g>' + path(q, "none", 8), 960, 905, 1, None)
    printed(c, sh, tb - .1, "BALANCE SHEET", 960, 380, 64, "card")
    sh.add(rect(856, 640, 208, 210, "#33465A", 7, 6))
    w = c.item(sh, rect(-104, -105, 208, 210, "#F6DE9A", 7, 6), 960, 745, 1, tl - .2, "fade")
    k2 = c.uid("wc")
    sh.defs.append(f'<clipPath id="{k2}"><rect x="860" y="644" width="200" height="202"/></clipPath>')
    sh.add(f'<g clip-path="url(#{k2})">')
    a = char(c, sh, 960, 1010, .78, SPEX, 0, "rest", "flat", t0, t1, 3)
    sh.add("</g>" + rect(856, 640, 208, 210, "none", 7, 6) + line(960, 640, 960, 700, INK, 0) if False else "</g>" + rect(856, 640, 208, 210, "none", 7, 6))
    a.pose(tl + .4, "wave") if False else None
