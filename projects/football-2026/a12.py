"""Part 12: subscribe to FOOTBALL TELLY (the name on screen), and the Manchester City findings."""
from bench import *
import places as PL


# "By the way, if you’ve spent any part of 2026 exploring the business of football with us, thank you."
def by_the_way(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 620, 1000, 1.45, HOST, 1, "rest", "smile", t0, t1, 1)
    a.pose(t0 + .1, "wave").wave(t0 + .4, 3)
    tt = W(c, "thank you.", t0)
    c.item(sh, calendar("", "2026", 1.5), 1280, 460, 1, W(c, "2026", t0) - .2, "drop", rot=2)
    c.item(sh, heart(1.0), 1560, 640, 1, tt - .1, "pop")


# "And if you’re new here, consider subscribing to Football Telly."
def mid_cta(c, sh, t0, t1):
    """Owner, 2026-12-30: whenever the narrator names the channel, FOOTBALL TELLY is on screen."""
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.4, HOST, 1, "present", "smile", t0, t1, 840)
    ts, tf = W(c, "subscribing", t0), W(c, "Football Telly.", t0)
    si = c.item(sh, subscribe_button(), 1300, 700, 1, ts - .2, "pop")
    c.tween(si, ts + .35, .16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + .35, "click")
    printed(c, sh, tf - .15, "FOOTBALL TELLY", 1300, 400, 88, "pill")


# "If 2026 is anything to go by, there’ll be plenty more to make sense of in 2027."
def next_year(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, calendar("", "2026", 1.9), 620, 520, 1, None, rot=-3)
    c.item(sh, calendar("", "2027", 1.9, MONEY), 1300, 520, 1, W(c, "2027.", t0) - .3, "drop", rot=3)


# "Of course, once clubs get their hands on all this money, there’s another rather important question."
def hands_on(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1000, 1.45, OWNER, 0, "rest", "smile", t0, t1, 2)
    a.pose(t0 + .1, "celebrate").feel(t0 + .1, "happy")
    for k in range(3):
        c.item(sh, sack("£", 1.15), (480, 1440, 1700)[k], 1000, 1, t0 + .1 + k * .3, "drop")


# "What exactly are they allowed to do with it?"
def allowed(c, sh, t0, t1):
    bg(sh, "desk")
    ta = W(c, "allowed", t0)
    c.item(sh, book("THE RULES", 560, 720, "#22385E"), 640, 540, 1, None, rot=-3)
    c.item(sh, sack("£", 1.4), 1340, 780, 1, ta - .2, "drop")


# "On 29 September, the Premier League published the findings of the independent commission that heard its case against Manchester City."
def findings(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, calendar("SEPTEMBER", "29", 1.0), 330, 290, 1, None, rot=-3)
    k = c.item(sh, findings_book(), 1000, 560, 1, W(c, "published", t0) - .3, "up")


def against_city(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "against", t0)
    for k, x in enumerate((540, 960, 1380)):
        char(c, sh, x, 1120, 1.15, (LAWYER, REGUL, BANKER)[k], 0, "rest", "flat", t0, t1, 3 + k)
    sh.add(desk(960, 850, 1240))
    c.item(sh, pl_badge(110), 420, 270, 1, None)
    c.item(sh, badge("mancity", 170), 1500, 270, 1, W(c, "Manchester City.", t0) - .1, "pop")


# "It found that the club had committed 114 of the 115 alleged breaches, covering nine seasons."
def breaches(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "114", t0)
    n = 115
    for k in range(n):
        x, y = 210 + (k % 23) * 68, 420 + (k // 23) * 96
        sh.add(rect(x - 24, y - 34, 48, 68, WHITE, 3.5, 4))
    for r_ in range(5):
        s_ = "".join(f'<path d="M{q * 68 - 13} {-13} l26 26 M{q * 68 + 13} {-13} l-26 26" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>' for q in range(23) if r_ * 23 + q < 114)
        c.item(sh, s_, 210, 420 + r_ * 96, 1, tn - .3 + r_ * .16, "fade")
    c.item(sh, badge("mancity", 130), 560, 190, 1, None)
    printed(c, sh, tn - .05, "114 OF 115", 1100, 190, 70, "red")


def nine_seasons(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(9):
        c.item(sh, folder("", (MUSTARD, "#8FB3D9", "#D9A79C")[k % 3], 270, 200), 430 + (k % 3) * 530, 260 + k // 3 * 260, 1, None if k == 0 else t0 + .05 + k * .11, "pop")


# "It concluded that City had inflated revenues and disguised costs by more than £900 million" / "through arrangements it described as shams,"
def inflated(c, sh, t0, t1):
    bg(sh)
    tr, tc = W(c, "inflated", t0), W(c, "disguised", t0)
    sh.add(rect(340, 760, 1240, 14, INK, 0, 7))
    solid(c, sh, 620, 760, 260, 300, MONEY, None)
    c.item(sh, f'<rect x="-130" y="-200" width="260" height="200" fill="{MONEY}" opacity=".45"/><rect x="-130" y="-200" width="260" height="200" fill="none" {p.S} stroke-dasharray="20 14"/>', 620, 460, 1, tr, "up")
    solid(c, sh, 1300, 760, 260, 260, RED, None)
    c.item(sh, f'<rect x="-130" y="-240" width="260" height="240" fill="{CREAM}"/><rect x="-130" y="-240" width="260" height="240" fill="none" {p.S} stroke-dasharray="20 14"/>', 1300, 500, 1, tc, "up")
    printed(c, sh, tr, "REVENUES", 620, 840, 50)
    printed(c, sh, tc, "COSTS", 1300, 840, 50)


def over900(c, sh, t0, t1):
    bg(sh, "desk")
    pen(c, sh, W(c, "£900", t0) - .3, "over £900 million", 960, 560, 200, CREAM, sfx="scribble")


def shams(c, sh, t0, t1):
    bg(sh, "desk")
    s_, _ = big_sheet(600, 780, 8, "SPONSORSHIP")
    c.item(sh, s_, 960, 540, 1, None, rot=-2)
    c.item(sh, rect(-215, -78, 430, 156, WHITE, 0, 12, .9) + stamp("SHAM", RED, 104), 960, 640, 1, W(c, "shams,", t0) - .1, "stamp", rot=-8)


# "including sponsorship income that it found had effectively been funded by the club’s owners."
def funded_by(c, sh, t0, t1):
    bg(sh, "wall")
    tf = W(c, "funded", t0)
    a = char(c, sh, 360, 1000, 1.35, dict(OWNER, hair="slick", hair_color="#22282C", tie="#7FB2DC"), 1, "present", "flat", t0, t1, 5)
    c.item(sh, tower_block(T("SPONSOR", 0, 20, 46), .78), 960, 960, 1, None)
    c.item(sh, badge("mancity", 200), 1580, 560, 1, None)
    printed(c, sh, t0 + .2, "OWNER", 360, 330, 46)
    coins_fly(c, sh, tf - .3, 520, 700, 880, 640, 6, .16, .6, 26, -110, "£")
    coins_fly(c, sh, tf + .6, 1080, 640, 1470, 560, 6, .16, .6, 26, -110, "£")


# "City denies any wrongdoing."
def denies(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1130, 1.5, LAWYER, 0, "rest", "flat", t0, t1, 6)
    sh.add(desk(960, 850, 1000))
    c.item(sh, badge("mancity", 110), 960, 970, 1, None)
    a.shake_head(t0 + .3, 3)


# "It argues that part of the sponsorship money came not from its owner but from the Government of Abu Dhabi,"
def argues(c, sh, t0, t1):
    bg(sh, "wall")
    to, tg = W(c, "not from", t0), W(c, "Government", t0)
    c.item(sh, badge("mancity", 180), 960, 300, 1, None)
    a = char(c, sh, 420, 1000, 1.2, dict(OWNER, hair="slick", hair_color="#22282C", tie="#7FB2DC"), 1, "rest", "flat", t0, t1, 5)
    printed(c, sh, to, "OWNER", 420, 400, 46)
    c.item(sh, cross(76), 590, 400, 1, to + .3, "pop")
    c.item(sh, gov_building(flag_uae(150, 100)), 1450, 1000, 1, tg - .3, "up")
    coins_fly(c, sh, tg + .2, 1380, 660, 1070, 380, 4, .13, .55, 26, -60, "£")


# "as part of a strategy to promote tourism and investment, and that this was permitted under the rules."
def tourism(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, f'<g transform="scale(1.15)">{skyline_ad()}</g>', 960, 890, 1, None)
    k = c.item(sh, plane(), 260, 260, 1, None)
    slide(c, k, t0 + .05, t1 - t0 - .1, 0, 0, 1150, -60, 1, 1, "none")


def permitted(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("THE RULES", 560, 720, "#22385E"), 700, 540, 1, None, rot=-3)
    c.item(sh, badge("mancity", 150), 1330, 300, 1, None)
    c.item(sh, p.tick(130), 1330, 640, 1, W(c, "permitted", t0), "pop")


# "The club appealed on 1 October, the appeal was heard in mid-December, and a decision is expected in January 2027."
def appeal(c, sh, t0, t1):
    bg(sh, "wall")
    ts = (W(c, "1 October,", t0), W(c, "mid-December,", t0))
    sh.add(rect(330, 690, 1260, 14, INK, 0, 7))
    for k, (top, big, tx) in enumerate((("OCTOBER", "1", "APPEAL"), ("DECEMBER", "", "HEARING"))):
        x = 600 + k * 720
        c.item(sh, calendar(top, big, 1.2, (RED, RED, "#8E999C")[k]), x, 430, 1, None if k == 0 else ts[k] - .4, "drop")
        c.item(sh, f'<circle r="24" fill="{(RED, RED, CREAM)[k]}" {p.S}/>', x, 697, 1, None if k == 0 else ts[k] - .2, "pop")
        printed(c, sh, ts[k] - .1, tx, x, 830, 50)


# "Sanctions only come into play if the findings stand."
def sanctions(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, folder("", "#C65B4E", 780, 560, T("SANCTIONS", 0, -60, 84, WHITE)), 960, 540, 1, None, rot=-2)
    c.item(sh, padlock(1.5), 960, 690, 1, W(c, "only", t0) - .1, "drop")


over900b = over900
