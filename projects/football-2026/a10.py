"""Part 10: DAZN's growth and its loss; England tests its own service in Singapore."""
from bench import *
import places as PL


# "And the companies writing these cheques had problems of their own."
def own_problems(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1130, 1.5, TVEXEC, 0, "rest", "flat", t0, t1, 1)
    sh.add(desk(960, 850, 1100))
    a.feel(t0 + .5, "worried")
    for k, x in enumerate((560, 1360)):
        c.item(sh, notes_paper(5 + 2 * k), x, 850, 1, W(c, "problems", t0) - .6 + k * .35, "drop")


# "DAZN, which once held Ligue 1’s rights,"
def dazn_once(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, telly(760, 450, "dazn", 230), 960, 420, 1, None)
    k = c.item(sh, badge("ligue1", 120), 960, 850, 1, W(c, "Ligue 1", t0) - .3, "pop")


# "revealed in October that its main operating business had grown revenue by 22% to $3.8 billion in 2025."
def grown(c, sh, t0, t1):
    bg(sh)
    tg = W(c, "grown", t0)
    c.item(sh, badge("dazn", 120), 380, 230, 1, None)
    sh.add(rect(520, 900, 1000, 14, INK, 0, 7))
    solid(c, sh, 800, 900, 280, 410, "#8FB3D9", t0 + .1)
    solid(c, sh, 1240, 900, 280, 500, MONEY, tg)
    printed(c, sh, W(c, "22%", t0) - .1, "+22%", 1020, 330, 62, "plain", MONEY)


# "to $3.8 billion in 2025."
def grown38(c, sh, t0, t1):
    bg(sh)
    c.item(sh, badge("dazn", 170), 480, 540, 1, None)
    printed(c, sh, W(c, "$3.8", t0) - .15, "$3.8 BILLION", 1240, 430, 70, "card")
    c.item(sh, bundle(9, 320, "$"), 1240, 900, 1, t0 + .1, "up")
    printed(c, sh, W(c, "2025.", t0) - .1, "2025", 1240, 975, 46)


# "It also lost $979.7 million."
def lost979(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, badge("dazn", 120), 960, 230, 1, None)
    pen(c, sh, W(c, "$979.7", t0) - .2, "–$979.7 million", 960, 620, 200, CREAM, sfx="scribble")


# "On 23 December, Reuters reported that DAZN was exploring options including a sale, a merger or a stock market listing."
def options(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("reuters", 90), 960, 230, 1, t0 + .05, "pop")
    c.item(sh, calendar("DECEMBER", "23", 1.3), 960, 640, 1, None)


def three_doors(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (tx, w) in enumerate((("SALE", "a sale,"), ("MERGER", "a merger"), ("LISTING", "a stock market"))):
        x = 420 + k * 540
        sh.add(PL.door(x, 850, 300, 540, (DARKWOOD, "#4F7F86", "#7A2A45")[k]))
        printed(c, sh, W(c, w, t0) - .1, tx, x, 220, 58, "card")
    a = char(c, sh, 150, 1020, 1.2, TVEXEC, 1, "rest", "flat", t0, t1, 2)
    a.walk(t0 + .1, t1 - .2, 640)


# "DAZN said its review shouldn’t be read as a sign that a specific sale was under way."
def not_a_sign(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, tower_block(logo("dazn", 0, 0, 100), 1.0), 960, 890, 1, None)
    k = c.item(sh, rect(-10, -150, 20, 330, DARKWOOD, 5) + sign("FOR SALE", 380, 130, RED, WHITE, 72), 1500, 710, 1, t0 + .1, "up")
    c.item(sh, cross(100), 1660, 640, 1, W(c, "shouldn’t", t0) + .2, "pop")


# "And according to The Wall Street Journal, it forecast around $6.3 billion in group revenue for 2026,"
def forecast(c, sh, t0, t1):
    bg(sh)
    c.item(sh, mast("wsj", 520), 960, 180, 1, None)
    tn = W(c, "$6.3", t0)
    c.item(sh, bundle(11, 420, "$"), 960, 900, 1, tn - .7, "up")
    pen(c, sh, tn - .15, "$6.3 billion", 960, 440, 180, INK, sfx="scribble")
    printed(c, sh, W(c, "2026,", t0) - .1, "FORECAST, 2026", 960, 975, 46)


# "and around $300 million in underlying EBITDA," / "a measure that leaves out many of the costs that make up a net loss."
def ebitda(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "a measure", t0 - 5)
    first = sh.t0 < ta - .5
    c.item(sh, bundle(2, 420, "$"), 960 if first else 560, 760, 1, t0 + .05 if first else None, "up")
    printed(c, sh, W(c, "$300", t0) - .1 if first else t0 - 1, "$300 MILLION", 960 if first else 560, 560, 62, "card")
    printed(c, sh, W(c, "underlying", t0) - .1 if first else t0 - 1, "UNDERLYING EBITDA", 960 if first else 560, 870, 48)
    if not first:
        c.item(sh, receipt(1.75, 10, "", 240), 1340, 120, 1, ta + .15, "down")
        c.item(sh, scissors(1.0), 1110, 420, 1, W(c, "leaves out", t0) - .1, "left")


# "The lesson isn’t that DAZN is doomed." / "It’s that the audience for live sport is there."
def not_doomed(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, telly(760, 450, "dazn", 230), 960, 470, 1, None)
    c.item(sh, p.tick(110), 1450, 330, 1, W(c, "isn’t", t0), "pop")


def audience(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, telly(560, 330), 960, 300, 1, None)
    for k in range(18):
        c.item(sh, person_bg(0, 0, 1.0, GCOLS[k % 5], SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3]), 300 + (k % 9) * 165, 800 + k // 9 * 190, 1, t0 + .05 + k * .07, "up")


# "Making money from it is the hard part."
def hard_part(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 520, 1000, 1.4, TVEXEC, 1, "rest", "flat", t0, t1, 3)
    a.pose(t0 + .2, "present")
    c.item(sh, safe_box(1.5), 1240, 960, 1, None)
    a.feel(W(c, "hard", t0), "worried")


# "England went the other way."
def england(c, sh, t0, t1):
    g = eu_map(c, sh, {"France": "#8FB3D9"}, box=((-10, 42), (12, 57.5)))
    x, y = g["points"]["london"]
    x2, y2 = g["points"]["paris"]
    c.item(sh, badge("ligue1", 80), x2 + 40, y2 + 130, 1, None)
    c.item(sh, pl_badge(110), x - 40, y - 60, 1, t0 + .25, "pop")


# "In August, the Premier League launched Premier League Plus in Singapore with its broadcast partner StarHub,"
def to_singapore(c, sh, t0, t1):
    g = world_map(c, sh, {"United Kingdom": UK_FILL}, [("london", "singapore")], ((-30, 66), (150, -30)), rotate=-60)
    route(c, sh, g, "london-singapore", t0 + .1, 2.0)
    fly(c, sh, g, "london-singapore", t0 + .1, 2.1, f'<circle r="70" fill="{WHITE}" {p.S}/>' + p.football(52), .8)
    x, y = g["points"]["singapore"]
    c.item(sh, flag("sg", 180, 120), x + 10, y - 170, 1, W(c, "Singapore", t0) - .15, "pop")
    printed(c, sh, W(c, "Singapore", t0), "SINGAPORE", x + 10, y + 100, 48)


def starhub(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, pl_badge(170), 440, 450, 1, None)
    c.item(sh, shake_hands(1.0), 1000, 450, 1, t0 + .05, "pop")
    c.item(sh, badge("starhub", 190), 1480, 450, 1, W(c, "StarHub,", t0) - .2, "pop")
    printed(c, sh, W(c, "StarHub,", t0), "STARHUB", 1480, 660, 50)


# "streaming all 380 matches directly to fans."
def all380(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "380", t0)
    c.item(sh, telly(620, 370, "m_plion" if L("m_plion") else None, 180), 560, 480, 1, None)
    for k, lk in enumerate((FAN_BL, FAN_GO)):
        a = char(c, sh, 1280 + k * 330, 1000, 1.3, lk, -1, "rest", "smile", t0, t1, 4 + k)
        a.pose(W(c, "directly", t0) + k * .2, "celebrate").feel(W(c, "directly", t0) + k * .2, "happy")
    printed(c, sh, tn - .1, "ALL 380 MATCHES", 560, 830, 58, "pill")


# "So while France was handing more of the risk back to a broadcaster," / "England was testing how much of that risk it could carry itself."
def risk_back(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 520, 1000, 1.45, LIGUE, 1, "present", "smile", t0, t1, 5)
    b = char(c, sh, 1420, 1000, 1.45, TVEXEC2, -1, "rest", "flat", t0, t1, 6)
    k = c.item(sh, weight("RISK", 1.15), 760, 1000, 1, None)
    slide(c, k, W(c, "handing", t0) - .1, 1.3, 0, 0, 440, 0)
    c.item(sh, badge("ligue1", 90), 520, 215, 1, None)
    b.feel(t0 + 2.2, "worried")


def carry_itself(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1000, 1.5, PLM, 0, "rest", "smile", t0, t1, 6)
    a.pose(t0 + .4, "celebrate")
    k = c.item(sh, weight("RISK", 1.2), 960, 330, 1, None)
    c.tween(k, t0 + .1, .6, "translate(500 670)", "translate(0 0)", "power2.out")
    c.item(sh, pl_badge(110), 420, 260, 1, None)


# "The difference isn’t that one league is clever and the other isn’t."
def clever(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, badge("ligue1", 230), 480, 480, 1, None)
    c.item(sh, pl_badge(200), 1440, 480, 1, t0 + .15, "pop")
    c.item(sh, bulb(1.0), 480, 180, 1, W(c, "clever", t0) - .1, "pop")
    c.item(sh, bulb(1.0), 1440, 180, 1, W(c, "clever", t0) + .2, "pop")


# "One could afford an experiment that might fail." / "The other couldn’t."
def afford(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, badge("ligue1", 140), 480, 230, 1, None)
    c.item(sh, pl_badge(140), 1440, 230, 1, None)
    to = W(c, "The other", t0)
    c.item(sh, bundle(17, 380, "£"), 1440, 960, 1, t0 + .1, "up")
    c.item(sh, bundle(3, 380, "€"), 480, 960, 1, to - .1, "up")


ebitda2 = ebitda
