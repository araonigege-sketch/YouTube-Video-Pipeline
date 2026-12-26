"""Part 9: the betting investigations, from referees to players to boardrooms."""
from bench import *
import places as PL


# "Then came the discovery that changed everything."
def discovery(c, sh, t0, t1):
    bg(sh, "desk")
    td = W(c, "discovery", t0)
    c.item(sh, folder("", MUSTARD, 760, 540, f'<g transform="translate(0 40)"><circle r="150" fill="{WHITE}"/>{logo("tff", 0, 0, 230)}</g>'), 960, 540, 1, t0 + .02, "drop")
    c.item(sh, phone(s=.95), 1290, 420, 1, td - .1, "pop", rot=14)


# "On 27 October 2025, the federation published the findings of its investigation into professional referees."
def findings(c, sh, t0, t1):
    bg(sh, "wall")
    tp, tr = W(c, "published", t0), W(c, "professional", t0)
    printed(c, sh, t0 + .1, "27 OCTOBER 2025", 960, 120, 48, "pill")
    ch = char(c, sh, 620, 980, 1.5, TFFM, 1, "rest", "flat", t0, t1, 1)
    sh.add(rect(420, 760, 400, 320, DARKWOOD, 6, 10) + f'<circle cx="620" cy="910" r="96" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("tff", 620, 910, 140))
    ch.pose(tp - .2, "present")
    s_ = rect(-200, -270, 400, 540, WHITE, 6, 6) + f'<g transform="translate(-20 -120) scale(.95)">{whistle()}</g>' + "".join(rect(-145, 10 + q * 46, (290, 290, 180, 290, 230)[q], 14, INK2, 0, 7, .35) for q in range(5))
    c.item(sh, s_, 1300, 520, 1, tp, "up", rot=2)
    ring(c, sh, tr, 1290, 400, 190, 100, RED, 11)


N, COLS = 571, 39


def _dot(k):
    return 246 + (k // 15) * 37.5, 300 + (k % 15) * 38


def _dots(c, sh, a, b, col, t=None):
    s_ = "".join(f'<circle cx="{_dot(k)[0]:.0f}" cy="{_dot(k)[1]}" r="13" fill="{col}"/>' for k in range(a, b))
    n = 6
    if t is None or t <= sh.t0 + .02:
        sh.add(s_)
        return
    step = (b - a) / n
    for q in range(n):
        g = "".join(f'<circle cx="{_dot(k)[0]:.0f}" cy="{_dot(k)[1]}" r="13" fill="{col}"/>' for k in range(int(a + q * step), int(a + (q + 1) * step)))
        c.item(sh, g, 0, 0, 1, t + q * .12, "fade", .2)


# "Of 571 active referees and assistants," / "371 had betting accounts." / "152 had actually placed bets."
def dots571(c, sh, t0, t1):
    bg(sh)
    _dots(c, sh, 0, N, "#9DB4B1", t0 + .05)
    printed(c, sh, t0 + .3, "571 REFEREES AND ASSISTANTS", 960, 170, 50, "tag")


def dots371(c, sh, t0, t1):
    bg(sh)
    _dots(c, sh, 0, N, "#9DB4B1")
    _dots(c, sh, 0, 371, MUSTARD, t0 + .05)
    printed(c, sh, t0 + .1, "371 WITH BETTING ACCOUNTS", 960, 170, 50, "pill")


def dots152(c, sh, t0, t1):
    bg(sh)
    _dots(c, sh, 0, N, "#9DB4B1")
    _dots(c, sh, 0, 371, MUSTARD)
    _dots(c, sh, 0, 152, RED, t0 + .05)
    printed(c, sh, W(c, "placed", t0) - .1, "PLACED BETS", 1160, 170, 50, "red")
    pen(c, sh, t0 + .1, "152", 780, 190, 160, RED, sfx="scribble")


# "The federation went on to ban 149 of them for between eight and twelve months,"
def ban149(c, sh, t0, t1):
    bg(sh, "wall")
    tb, te = W(c, "ban", t0), W(c, "eight", t0)
    r = refs(c, sh, [300 + k * 220 for k in range(7)], 1000, 1.05, t0, t1, 2)
    for k, x in enumerate(r):
        x.feel(tb + k * .08, "sad").look_at(tb + k * .08, 0, 1)
    printed(c, sh, tb + .1, "149 BANNED", 960, 170, 60, "red")
    printed(c, sh, te, "8 TO 12 MONTHS", 960, 290, 48, "plain")


# "ending their refereeing careers."
def careers(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(460, 330, 1000, 34, DARKWOOD, 6, 8))
    for k in range(5):
        x = 560 + k * 200
        sh.add(f'<path d="M{x} 364 V410" {p.S} stroke-width="8"/>')
        c.item(sh, f'<path d="M0 0 V120" {p.S} stroke-width="6"/><g transform="translate(-24 170) scale(.8)">{whistle(1).replace("Q-110 -60 -150 -10", "Q-60 -30 -52 -14")}</g>', x, 400, 1, t0 + .02 + k * .2, "drop")


def _three(c, sh, on, t=(None, None, None), dim=()):
    bg(sh)
    fix = f'<g transform="translate(-52 0)">{p.football(66)}</g><g transform="translate(64 30)">{coin(52, "₺")}</g>'
    for k, (s_, tx) in enumerate(((phone(s=1.15), "ACCOUNT"), (slip(1.15), "BET"), (fix, "FIXED MATCH"))):
        if t[k]:
            sh.add(f'<g transform="translate({440 + k * 520} 500)" opacity=".22">{s_}</g>')
        c.item(sh, f'<g opacity="{.3 if k in dim else 1}">{s_}</g>', 440 + k * 520, 500, 1, t[k], "pop")
        printed(c, sh, t[k] if t[k] else sh.t0 - 1, tx, 440 + k * 520, 740, 46, ("pill", "tag", "red")[k])


# "There’s an important distinction here. Holding a betting account, breaking the rules on betting," / "and fixing a match are three very different things."
def distinction(c, sh, t0, t1):
    _three(c, sh, 3, (W(c, "Holding", t0) - .1, W(c, "breaking", t0) - .1, W(c, "fixing", t0) - .1))


# "These figures were about the first two."
def first_two(c, sh, t0, t1):
    _three(c, sh, 3, dim=(2,))
    stroke(c, sh, W(c, "first", t0) - .1, "M300 290 H1100 Q1180 290 1180 370 V760 Q1180 840 1100 840 H300 Q220 840 220 760 V370 Q220 290 300 290", .8, INK, 11, 3000)


# "Two weeks later, the investigation reached the players."
def to_players(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "reached", t0)
    player(c, sh, "ref", 480, 1000, 1.35, 1, "rest", "frown", None, 0, t0, t1, 1)
    q = player(c, sh, "bjk", 1240, 1000, 1.35, -1, "rest", "smile", "8", 1, t0, t1, 2)
    q2 = player(c, sh, "ts", 1560, 1000, 1.35, -1, "rest", "smile", "5", 2, t0, t1, 3)
    m = c.item(sh, p.magnifier(100), 480, 720, 1, None)
    move(c, m, tr - .7, 1.0, 0, 0, 760, 0)
    q.feel(tr + .3, "worried"); q2.feel(tr + .5, "worried")


# "On 10 November 2025, the federation referred 1,024 footballers for disciplinary proceedings,"
def ref1024(c, sh, t0, t1):
    bg(sh)
    t1k = W(c, "1,024", t0)
    r = random.Random(8)
    cols = (SKY, BRICK, "#9DB07C", WHITE, "#E3C77F", "#B9CDD0")
    for k in range(4):
        g = "".join(f'<g transform="translate({150 + j * 96} {590 + (k * 118)}) scale(.42)">{shirt(cols[r.randrange(6)])}</g>' for j in range(18))
        c.item(sh, g, 0, 0, 1, t0 + .15 + k * .35, "up")
    pen(c, sh, t1k - .05, "1,024", 960, 310, 260, RED, sfx="scribble")
    printed(c, sh, W(c, "disciplinary", t0) - .1, "FOOTBALLERS REFERRED", 960, 450, 48, "tag")


# "27 of them from the top division."
def top27(c, sh, t0, t1):
    bg(sh)
    c.item(sh, badge("superlig", 150), 960, 200, 1, t0 + .02, "pop")
    for k in range(3):
        g = "".join(f'<g transform="translate({352 + j * 152} {430 + k * 170}) scale(.66)">{shirt(BRICK)}</g>' for j in range(9))
        c.item(sh, g, 0, 0, 1, t0 + .1 + k * .2, "fade")
    printed(c, sh, t0 + .7, "27 PLAYERS", 960, 950, 54, "red")


# "So many players were suspended at once"
def pegs(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "suspended", t0)
    sh.add(rect(190, 250, 1540, 34, DARKWOOD, 6, 8))
    for k in range(7):
        x = 300 + k * 220
        sh.add(f'<path d="M{x} 284 V330" {p.S} stroke-width="8"/>')
        i = c.item(sh, shirt(SKY, T(str(k + 2), 0, 34, 76, WHITE), 1.05), x, 440, 1, None)
        if k in (1, 3, 4, 6):
            c.tween(i, ts - .1 + k * .12, .55, "translate(0 0) rotate(0)", f"translate(0 440) rotate({(-14, 10)[k % 2]})", "power2.in")


# "that the federation asked FIFA for an extra 15-day transfer window,"
def ask_fifa(c, sh, t0, t1):
    bg(sh)
    ta, t15 = W(c, "asked", t0), W(c, "15-day", t0)
    c.item(sh, crest("tff", 300), 400, 480, 1, None)
    c.item(sh, badge("fifa", 180), 1500, 480, 1, ta, "pop")
    i = c.item(sh, envelope(300, 190), 640, 480, 1, ta - .1, "pop")
    move(c, i, ta + .3, 1.0, 0, 0, 380, 0)
    printed(c, sh, t15 - .1, "EXTRA 15-DAY WINDOW", 960, 760, 52, "pill")


# "so clubs could fill the gaps in their squads."
def gaps(c, sh, t0, t1):
    bg(sh, "grass", horizon=720)
    tg = W(c, "gaps", t0)
    for k in range(7):
        x = 270 + k * 230
        if k in (1, 3, 4, 6):
            sh.add(f'<g transform="translate({x} 1000) scale(1.15)" fill="none" stroke="{WHITE}" stroke-width="6" stroke-dasharray="16 12"><circle cx="0" cy="-366" r="60"/><rect x="-48" y="-304" width="96" height="152" rx="30"/><path d="M-30 -150 V0 M30 -150 V0"/></g>')
            c.item(sh, T("?", 0, 0, 110, WHITE), x, 780, 1, tg - .2 + k * .06, "pop")
        else:
            player(c, sh, "plain", x, 1000, 1.15, 0, "rest", "frown", str(k + 2), k, t0, t1, k)


# "FIFA refused."
def refused(c, sh, t0, t1):
    bg(sh)
    c.item(sh, badge("fifa", 250), 960, 420, 1, None)
    c.item(sh, stamp("REFUSED", RED, 110), 960, 780, 1, t0 + .3, "stamp", rot=-4, sfx="thud")


def _table(c, sh, t0, t1, seated=(GSP, BJP, TSP, FBP)):
    """A plain boardroom: a long table, a portrait of nobody."""
    bg(sh, "wall")
    sh.add(rect(620, 90, 680, 330, "#C99A3C", 6, 6) + rect(650, 120, 620, 270, "#CFE0DC", 5) + f'<g transform="translate(960 380)">{p.stadium(420, roof=RED)}</g>')
    out = [char(c, sh, 390 + k * 380, 1010, 1.3, lk, 0, "rest", "flat", t0, t1, k) for k, lk in enumerate(seated)]
    sh.add(rect(150, 800, 1620, 60, DARKWOOD, 6, 12) + rect(210, 860, 1500, 230, "#8E6A48", 6, 4))
    return out


SUITS = (dict(hair="side", hair_color="#5A4632", **C.executive("grey", tie=NAVY)), dict(hair="bald", hair_color="#8E8A82", glasses=True, **C.executive("charcoal", tie=INK2)),
         dict(hair="short", hair_color="#22282C", mustache=True, **C.executive("navy", tie=BRICK)), dict(hair="bun", hair_color="#5A4632", **C.executive("black", tie=None)))


# "Then it reached the boardrooms."
def boardrooms(c, sh, t0, t1):
    s = _table(c, sh, t0, t1, SUITS)
    m = c.item(sh, p.magnifier(80), 390, 725, 1, t0 + .1, "left")
    move(c, m, t0 + .7, 1.1, 0, 0, 760, 0)
    for k, q in enumerate(s):
        q.feel(t0 + .7 + k * .25, "worried")


def _suits(c, sh, a, b, cols, t=None):
    """448 officials as small heads-and-shoulders, 32 × 14."""
    n = 4
    ic = lambda k, col: f'<g transform="translate({246 + (k // 14) * 46} {300 + (k % 14) * 44})"><circle cy="-9" r="8" fill="{col}"/><path d="M-14 16 Q-14 1 0 1 Q14 1 14 16 Z" fill="{col}"/></g>'
    if t is None or t <= sh.t0 + .02:
        sh.add("".join(ic(k, cols) for k in range(a, b)))
        return
    st = (b - a) / n
    for q in range(n):
        c.item(sh, "".join(ic(k, cols) for k in range(int(a + q * st), int(a + (q + 1) * st))), 0, 0, 1, t + q * .16, "fade", .2)


# "At the end of September 2026, the federation provisionally suspended 448 ... club officials" / "it said had placed bets while in office."
def off448(c, sh, t0, t1):
    bg(sh)
    tp, t4, tc = W(c, "provisionally", t0), W(c, "448", t0), W(c, "current", t0)
    printed(c, sh, t0 + .2, "SEPTEMBER 2026", 330, 100, 42, "pill")
    _suits(c, sh, 0, 448, "#7F9A9A", t0 + .5)
    pen(c, sh, t4 - .05, "448", 700, 190, 170, RED, sfx="scribble")
    printed(c, sh, tc, "OFFICIALS SUSPENDED", 1230, 170, 50, "red")
    printed(c, sh, W(c, "placed bets", t0), "SAID TO HAVE PLACED BETS IN OFFICE", 960, 985, 42, "plain")


# "In October, 147 of them received 45-day bans." / "The disciplinary committee found no grounds to penalise the rest."
def off147(c, sh, t0, t1):
    bg(sh)
    t147, tn = W(c, "147", t0), W(c, "no grounds", t0)
    _suits(c, sh, 0, 448, "#7F9A9A")
    _suits(c, sh, 0, 147, RED, t147 - .05)
    printed(c, sh, t147, "147 BANNED FOR 45 DAYS", 590, 170, 48, "red")
    _suits(c, sh, 147, 448, MONEY, tn)
    printed(c, sh, tn, "NO PENALTY", 1330, 170, 48, "tag")


# "Meanwhile, in early October, in a separate investigation into how refereeing was being run,"
def separate_inv(c, sh, t0, t1):
    bg(sh, "desk")
    ts, tr = W(c, "separate", t0), W(c, "refereeing", t0)
    c.item(sh, folder("", BRICK, 460, 330, f'<g transform="translate(0 30) scale(.9)">{phone(s=.8)}</g>'), 540, 540, 1, None, rot=-3)
    c.item(sh, folder("", MUSTARD, 560, 400, f'<g transform="translate(10 30) scale(1.2)">{whistle(1, WHITE)}</g>'), 1330, 540, 1, ts - .1, "drop", rot=3)
    printed(c, sh, ts + .3, "SEPARATE INVESTIGATION", 1330, 850, 44, "card")


# "the head of Turkish refereeing himself, Ferhat Gündoğdu, was arrested and resigned."
def gundogdu(c, sh, t0, t1):
    bg(sh, "cork")
    tf, ta, tr = W(c, "Ferhat", t0), W(c, "arrested", t0), W(c, "resigned.", t0)
    pic(c, sh, tf - .3, "gundogdu", "Ferhat Gündoğdu", 620, 530, 560, 640, -3)
    printed(c, sh, t0 + .2, "HEAD OF TURKISH REFEREEING", 1380, 380, 44, "card")
    printed(c, sh, ta, "ARRESTED", 1380, 550, 58, "red")
    printed(c, sh, tr, "RESIGNED", 1380, 690, 58, "red")


# "And in December 2026, a member of the federation’s own board, the man responsible for the national team,"
def board_member(c, sh, t0, t1):
    bg(sh, "wall")
    tm, tn = W(c, "member", t0), W(c, "national", t0)
    c.item(sh, crest("tff", 230), 960, 230, 1, None)
    for k, x in enumerate((420, 1500)):
        c.item(sh, armchair(INK2, 1.25), x, 1000, 1, None)
    c.item(sh, armchair(RED, 1.45), 960, 1010, 1, tm - .1, "pop")
    printed(c, sh, t0 + .1, "DECEMBER 2026", 380, 130, 44, "pill")
    printed(c, sh, tn, "NATIONAL TEAM", 960, 450, 46, "red")


# "was detained and subsequently remanded in custody as part of an investigation into alleged illegal betting and money laundering."
def custody(c, sh, t0, t1):
    bg(sh, "desk")
    tr, ta, tm = W(c, "remanded", t0), W(c, "alleged", t0), W(c, "money", t0)
    c.item(sh, folder("", MUSTARD, 780, 560, f'<g transform="translate(0 30)"><circle r="130" fill="{WHITE}"/>{logo("tff", 0, 0, 200)}</g>'), 560, 540, 1, None, rot=-2)
    printed(c, sh, tr - .1, "REMANDED IN CUSTODY", 1410, 340, 50, "red")
    printed(c, sh, ta, "ALLEGED ILLEGAL BETTING", 1410, 520, 44, "card")
    printed(c, sh, tm, "ALLEGED MONEY LAUNDERING", 1410, 640, 44, "card")


# "These are separate cases. As of December 2026, the criminal investigations had not resulted in convictions in these cases,"
def separate_cases(c, sh, t0, t1):
    bg(sh, "cork")
    ta = W(c, "convictions", t0)
    ics = (f'<g transform="scale(.62)">{whistle(1, WHITE)}</g>', f'<g transform="scale(.6)">{shirt(SKY)}</g>', f'<g transform="translate(0 60) scale(.34)">{armchair(INK2)}</g>', logo("tff", 0, 0, 100))
    for k, q in enumerate(ics):
        c.item(sh, folder("", (MUSTARD, "#9DB07C", BRICK, SOFT_BLUE)[k], 330, 250, f'<g transform="translate(0 24)">{q}</g>'), 330 + k * 420, 470, 1, t0 + .02 + k * .22, "drop", rot=(-3, 2, -2, 3)[k])
    printed(c, sh, ta - .1, "AS OF DECEMBER 2026", 960, 940, 44, "card")
    pen(c, sh, ta - .15, "No convictions", 960, 790, 165, RED, sfx="scribble")


# "and together they don’t prove a single conspiracy." / "But they show how far the doubts had travelled."
def travelled(c, sh, t0, t1):
    bg(sh)
    td = W(c, "how far", t0)
    pts = (330, 750, 1170, 1590)
    ics = (f'<g transform="translate(-8 6) scale(.72)">{whistle(1)}</g>', f'<g transform="scale(.8)">{shirt(SKY)}</g>', f'<g transform="translate(0 78) scale(.44)">{armchair(INK2)}</g>', logo("tff", 0, 0, 140))
    for k, q in enumerate(ics):
        c.item(sh, f'<circle r="130" fill="{WHITE}" {p.S}/>' + q, pts[k], 520, 1, W(c, "and together", t0) + .1 + k * .45, "pop")
        if k:
            arrow(c, sh, td - .5 + (k - 1) * .4, pts[k - 1] + 146, 520, pts[k] - 150, 520, RED, 0, 13, .3)
