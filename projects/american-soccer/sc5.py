"""Part 5 — the Apple experiment: one place for every match, a door too many, the renegotiation, the audience."""
import math

from common import (BANKER, COMMISH, HOST, INVESTOR, MLS_EXEC, MLS_EXEC2, NAVY, OWNER_A, US_FAN, EURO_FAN, C, Char, K, L, PH, W, X, Y,
                    bg, cal, char, cheque_usd, crest, door, label, logo, money_pile, p, player, shield, tv_screen, us_map,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from common import project
from sc3 import SHOPPER, SHOPPER2, SHOPPER3, mls_badge, price_tag, shop
from sc4 import messi, PINK

APPLE_EXEC = dict(hair="short", hair_color="#8A8A8A", glasses=True, **C.casual("#22282C", "#3B4650"))
VIEWER = dict(hair="curly", hair_color="#3A2A1E", **C.casual("#7FA6A0", "#4A5A6A"))
VIEWER2 = dict(hair="long", hair_color="#5A4632", **C.casual(MUSTARD, "#3B4650"))


def apple_badge(h=110):
    lg = logo("apple", 0, -6, h * 0.7)
    return (f'<rect x="{-h * 0.75}" y="{-h * 0.6}" width="{h * 1.5}" height="{h * 1.2}" rx="16" fill="{WHITE}" {p.S} stroke-width="5"/>'
            + (lg + p._t("tv", h * 0.38, h * 0.2, h * 0.32, INK) if lg else p._t("APPLE", 0, h * 0.12, h * 0.3, INK)))


def phone(w=260, h=460, inner=""):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="36" fill="#22282C" {p.S}/>'
            f'<rect x="{-w / 2 + 18}" y="{-h / 2 + 40}" width="{w - 36}" height="{h - 80}" rx="12" fill="{CREAM}"/>{inner}')


def couch(w=620):
    return (f'<rect x="{-w / 2}" y="-230" width="{w}" height="150" rx="40" fill="{BRICK}" {p.S}/>'
            f'<rect x="{-w / 2 - 40}" y="-140" width="{w + 80}" height="110" rx="30" fill="{BRICK}" {p.S}/>'
            f'<rect x="{-w / 2 - 20}" y="-30" width="30" height="40" fill="{INK}"/><rect x="{w / 2 - 10}" y="-30" width="30" height="40" fill="{INK}"/>')


def living(c, sh, looks, t0, t1, seed, poses=None, tv_inner=""):
    """Two viewers seated on a couch (couch drawn over their legs), TV on a cabinet to the right."""
    c.item(sh, f'<rect x="-200" y="-150" width="400" height="150" rx="10" fill="{WOOD}" {p.S}/>', 1500, 1000, 1, None)
    c.item(sh, tv_screen(420, 250, tv_inner), 1500, 660, 1, None)
    out = []
    for k, look in enumerate(looks):
        out.append(char(c, sh, 520 + k * 260, 990, 0.95, look, face=1, t0=t0, t1=t1, seed=seed + k))
    c.item(sh, couch(640), 650, 1010, 1, None)
    return out


def timeline(c, sh, t, y, years, x0=260, x1=1660, hl=()):
    n = len(years)
    c.item(sh, f'<line x1="{x0}" y1="0" x2="{x1}" y2="0" {p.S} stroke-width="8"/>', 0, y, 1, t, "fade")
    xs = {}
    for k, yr in enumerate(years):
        x = x0 + (x1 - x0) * k / (n - 1)
        xs[yr] = x
        tk = None if t is None else t + 0.05 + k * 0.03
        c.item(sh, f'<circle r="16" fill="{BRICK if yr in hl else WHITE}" {p.S} stroke-width="5"/>', x, y, 1, tk, "pop")
        label(c, sh, sh.t0 if tk is None else tk, str(yr), x, y + 60, "plain", 34)
    return xs


# 466.3 "Of course, a superstar matters most"
def superstar_tv(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv_screen(760, 430, ""), 960, 470, 1, None)
    m = messi(c, sh, 960, 640, 0.75, t0=t0, t1=t1, seed=1)
    m.enter(t0 + 0.1, "up", 0.5, dist=300)
    c.item(sh, p.sparkle_star(40), 1100, 330, 1, W(c, "superstar", t0), "pop")
    label(c, sh, W(c, "matters", t0), "A SUPERSTAR", 960, 900, "pill", 48)


# 469.0 "when you're trying to win over people who've never watched your league."
def newcomers(c, sh, t0, t1):
    bg(sh, "wall")
    a, b = living(c, sh, (VIEWER, VIEWER2), t0, t1, 2)
    tn = W(c, "never", t0)
    a.pose(tn, "shrug").mouth(tn, "o")
    b.mouth(tn + 0.1, "o")
    c.item(sh, p.question(140), 1500, 660, 1, tn + 0.2, "pop")
    label(c, sh, W(c, "win over", t0), "NEW FANS", 650, 300, "tag", 48)


# 472.5 "Which brings us to the biggest broadcasting experiment in American soccer history."
def experiment(c, sh, t0, t1):
    bg(sh, "wall")
    flask = (f'<path d="M-70 -420 L70 -420 L70 -260 L260 0 Q280 40 240 40 L-240 40 Q-280 40 -260 0 L-70 -260 Z" fill="#E4EEF0" {p.S}/>'
             f'<path d="M-190 -60 L190 -60 L250 10 Q260 30 230 30 L-230 30 Q-260 30 -250 10 Z" fill="{MONEY}" opacity=".8"/>')
    c.item(sh, flask, 960, 900, 1, t0 + 0.05, "up")
    c.item(sh, tv_screen(200, 120, ""), 960, 690, 0.8, t0 + 0.3, "pop")
    for k in range(4):
        c.item(sh, f'<circle r="{14 + k * 4}" fill="{WHITE}" {p.S} stroke-width="4"/>', 900 + k * 40, 420 - k * 70, 1, W(c, "experiment", t0) + k * 0.1, "pop")
    label(c, sh, W(c, "broadcasting", t0), "THE BROADCASTING EXPERIMENT", 960, 140, "tag", 46)


# 477.4 "In June 2022, MLS announced a 10-year deal with Apple,"
def apple_deal(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "JUNE", "2022", 960, 210, 0.8)
    a = char(c, sh, 620, 1010, 1.25, COMMISH, face=1, t0=t0, t1=t1, seed=4)
    b = char(c, sh, 1300, 1010, 1.25, APPLE_EXEC, face=-1, t0=t0, t1=t1, seed=5)
    c.item(sh, mls_badge(80), 380, 300, 1, t0 + 0.2, "pop")
    ta = W(c, "Apple,", t0)
    c.item(sh, apple_badge(90), 1560, 300, 1, ta - 0.3, "pop")
    th = W(c, "10-year", t0)
    a.pose(th - 0.1, "shake").move(th - 0.1, 0.4, x=780)
    b.pose(th - 0.1, "shakeL").move(th - 0.1, 0.4, x=1130)
    c.item(sh, p.handshake_burst(), 955, 610, 1, th + 0.3, "pop")
    label(c, sh, th, "10-YEAR DEAL", 960, 420, "pill", 48)


# 482.0 "starting in 2023"
def ten_years(c, sh, t0, t1):
    bg(sh, "paper")
    yrs = list(range(2023, 2033))
    xs = timeline(c, sh, t0 + 0.05, 600, yrs, hl=(2023,))
    bar = c.uid("tb")
    sh.add(f'<g transform="translate({xs[2023]} 520)"><g id="{bar}" transform="translate(0 0) scale(0.001 1)">'
           f'<rect x="0" y="-30" width="{xs[2032] - xs[2023]}" height="60" rx="30" fill="{SKY}" {p.S} stroke-width="5"/></g></g>')
    c.tween(bar, t0 + 0.3, 1.2, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power2.inOut")
    c.item(sh, mls_badge(60), 560, 380, 1, t0 + 0.2, "pop")
    c.item(sh, apple_badge(60), 760, 380, 1, t0 + 0.3, "pop")


# 483.6 "and reportedly worth around $2.5 billion."
def worth_25bn(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, money_pile(10), 760, 860, 1.3, t0 + 0.05, "up")
    c.item(sh, apple_badge(80), 760, 360, 1, t0 + 0.1, "pop")
    tw = W(c, "$2.5", t0)
    c.handwrite(sh, tw - 0.1, "~$2.5 billion", 1080, 560, 110, INK, d=0.8)
    label(c, sh, t0, "REPORTEDLY", 1400, 300, "card", 40)


# 488.2 "Every match would be streamed in one place,"
def one_place(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv_screen(560, 330, ""), 1300, 470, 1, None)
    c.item(sh, apple_badge(70), 1300, 470, 1, None)
    te = W(c, "Every match", t0)
    for k in range(9):
        x, y = 260 + (k % 3) * 170, 260 + (k // 3) * 170
        i = c.item(sh, f'<rect x="-70" y="-46" width="140" height="92" rx="10" fill="#6FA36A" {p.S} stroke-width="5"/>'
                   f'<circle r="10" fill="{WHITE}"/>', x, y, 1, te - 0.2 + k * 0.03, "pop")
        tm = W(c, "one place,", t0) - 0.5
        c.tween(i, tm + k * 0.05, 0.6, "translate(0 0) scale(1)", f"translate({1300 - x} {470 - y}) scale(0.2)", "power2.in")
    label(c, sh, W(c, "one place,", t0), "ONE PLACE", 1300, 860, "pill", 48)


# 490.9 "all over the world."
def world_screens(c, sh, t0, t1):
    bg(sh, "paper")
    g = project({"projection": "orthographic", "rotate": [60, -20], "scale": 380, "translate": [960, 560], "land": True, "sphere": True})
    sh.add(f'<path d="{g["paths"]["__sphere"]}" fill="#CFE0DC" {p.S}/><path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2"/>')
    sh.surface = "busy"
    for k in range(8):
        a = k / 8 * 2 * math.pi
        x, y = 960 + 560 * math.cos(a), 560 + 400 * math.sin(a)
        c.item(sh, phone(90, 150, "") if k % 2 else tv_screen(130, 80, ""), x, y, 1, t0 + 0.05 + k * 0.06, "pop")


# 492.4 "For a league with no big television business to protect,"
def no_tv_business(c, sh, t0, t1):
    bg(sh, "wall")
    vault = Y.vault("")
    c.item(sh, vault, 700, 820, 0.7, t0 + 0.05, "up")
    tn = W(c, "no big", t0)
    c.item(sh, Y.signboard("EMPTY", 260, WHITE, INK, 44), 760, 300, 1, tn, "pop")
    c.item(sh, tv_screen(260, 160, p._t("TV", 0, 14, 44, INK)), 1440, 600, 1, W(c, "television", t0) - 0.2, "pop")
    label(c, sh, W(c, "protect,", t0) - 0.2, "NOTHING TO PROTECT", 1400, 260, "tag", 40)


# 495.0 "it was a bold bet."
def bold_bet(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    for k in range(5):
        chips = "".join(f'<ellipse cx="0" cy="{-j * 14}" rx="60" ry="20" fill="{[BRICK, MUSTARD, NAVY, MONEY, WHITE][k]}" {p.S} stroke-width="4"/>' for j in range(6))
        i = c.item(sh, chips, 300 + k * 150, 860, 1.5, t0 + 0.05, "pop")
        c.tween(i, t0 + 0.4 + k * 0.05, 0.6, "translate(0 0) scale(1.5)", f"translate({520 - k * 90 + (k % 2) * 60} {-260 - (k // 2) * 40}) scale(1.5)", "power2.out")
    c.item(sh, apple_badge(80), 1500, 300, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "bold bet.", t0) - 0.2, "A BOLD BET", 1380, 760, "pill", 60)


# 497.1 "The problem wasn't whether existing fans could watch."
def existing_fans(c, sh, t0, t1):
    bg(sh, "wall")
    a, b = living(c, sh, (dict(hair="short", **C.fan("galaxy")), dict(hair="long", **C.fan("intermiami"))), t0, t1, 6)
    for ch in (a, b):
        ch.pose(t0 + 0.2, "celebrate").mouth(t0 + 0.2, "grin")
    c.item(sh, p.tick(120), 1500, 300, 1, W(c, "could watch.", t0) - 0.2, "stamp")
    label(c, sh, W(c, "existing", t0), "EXISTING FANS", 650, 300, "tag", 44)


# 500.2 "It was whether new ones would ever find it."
def find_it(c, sh, t0, t1):
    bg(sh, "wall")
    v = char(c, sh, 520, 1010, 1.3, VIEWER, face=1, pose="hold", mouth="o", t0=t0, t1=t1, seed=8)
    apps = "".join(f'<rect x="{-260 + (k % 5) * 110}" y="{-200 + (k // 5) * 110}" width="90" height="90" rx="20" fill="{[BRICK, MUSTARD, NAVY, MONEY, SKY, "#5B3A8C"][k % 6]}" {p.S} stroke-width="4"/>' for k in range(20))
    c.item(sh, apps, 1320, 520, 1, t0 + 0.05, "pop")
    mg = c.item(sh, p.magnifier(90), 1100, 400, 1, W(c, "find", t0) - 0.2, "pop")
    c.tween(mg, W(c, "find", t0), 1.0, "translate(0 0) scale(1)", "translate(360 220) scale(1)", "sine.inOut")
    label(c, sh, W(c, "new ones", t0), "NEW FANS?", 520, 220, "pill", 48)


# 502.9 "Most matches sat inside MLS Season Pass,"
def season_pass(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv_screen(900, 520, ""), 960, 480, 1, None)
    box = (f'<rect x="-280" y="-170" width="560" height="340" rx="20" fill="{NAVY}" {p.S}/>'
           + p._t("MLS SEASON PASS", 0, -100, 40, WHITE)
           + "".join(f'<rect x="{-220 + (k % 3) * 150}" y="{-40 + (k // 3) * 100}" width="130" height="80" rx="8" fill="#6FA36A" {p.S} stroke-width="4"/>' for k in range(6)))
    c.item(sh, box, 960, 480, 1, W(c, "Season Pass,", t0) - 0.4, "grow")


# 505.6 "a separate subscription within the Apple TV app."
def nested(c, sh, t0, t1):
    bg(sh, "wall")
    outer = (f'<rect x="-560" y="-330" width="1120" height="660" rx="26" fill="{WHITE}" {p.S}/>' + p._t("APPLE TV APP", -360, -260, 40, INK))
    c.item(sh, outer, 960, 560, 1, None)
    c.item(sh, apple_badge(70), 1360, 300, 1, None)
    inner = (f'<rect x="-300" y="-180" width="600" height="360" rx="20" fill="{NAVY}" {p.S}/>' + p._t("MLS SEASON PASS", 0, -100, 40, WHITE)
             + f'<rect x="-100" y="30" width="200" height="130" rx="16" fill="#3B4650" {p.S}/>'
             + f'<path d="M-45 30 L-45 -10 A45 45 0 0 1 45 -10 L45 30" fill="none" stroke="{MUSTARD}" stroke-width="16"/>')
    c.item(sh, inner, 960, 620, 1, None)
    ts = W(c, "separate subscription", t0)
    c.item(sh, price_tag("+$", 200), 1360, 760, 1, ts, "pop", rot=-8)
    label(c, sh, ts + 0.1, "A SEPARATE SUBSCRIPTION", 960, 120, "tag", 44)


# 509.8 "It's a bit like opening a new restaurant on a quiet side street,"
def side_street(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, f'<rect x="-960" y="0" width="1920" height="120" fill="#9AA3A8"/>', 960, 900, 1, None)
    c.item(sh, Y.restaurant("NEW RESTAURANT", BRICK, own=False), 760, 900, 0.9, t0 + 0.1, "up")
    c.item(sh, Y.signboard("QUIET SIDE STREET", 460, WHITE, INK, 36), 1480, 360, 1, W(c, "quiet", t0), "pop")
    ch = char(c, sh, 1380, 1010, 1.0, C.chef(), face=-1, t0=t0, t1=t1, seed=9)


# 514.2 "then putting an extra door between yourself and everyone walking past."
def extra_door(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, f'<rect x="-960" y="0" width="1920" height="120" fill="#9AA3A8"/>', 960, 900, 1, None)
    c.item(sh, Y.restaurant("NEW RESTAURANT", BRICK, own=False), 560, 900, 0.9, None)
    td = W(c, "extra door", t0)
    c.item(sh, door(260, 520, NAVY, "PASS"), 1040, 900, 1, td - 0.3, "up")
    tw = W(c, "walking past.", t0) - 1.2
    for k, look in enumerate((SHOPPER, SHOPPER2, SHOPPER3)):
        ch = char(c, sh, 2100 + k * 220, 1010, 0.95, look, face=-1, t0=t0, t1=t1, seed=10 + k)
        ch.walk(tw + k * 0.1, tw + 3.0, 1250 - k * 40 - 900, step=0.22)
    label(c, sh, td + 0.2, "AN EXTRA DOOR", 1040, 230, "red", 46)


# 518.8 "For a business with millions of loyal customers, that might work."
def loyal_queue(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, shop(520, 460, "FAMOUS", MONEY), 420, 960, 1, None)
    tm = W(c, "millions", t0)
    for k in range(6):
        ch = char(c, sh, 820 + k * 190, 1010, 0.85, [SHOPPER, SHOPPER2, SHOPPER3][k % 3], face=-1, t0=t0, t1=t1, seed=13 + k)
        ch.enter(tm - 0.3 + k * 0.08, "right", 0.5, dist=900)
    c.item(sh, p.tick(110), 420, 300, 1, W(c, "might work.", t0) - 0.2, "stamp")
    label(c, sh, tm, "LOYAL CUSTOMERS", 1300, 200, "pill", 44)


# 522.6 "For one that's still looking for them, it's a much bigger problem."
def empty_restaurant(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, Y.restaurant("NEW RESTAURANT", BRICK, own=False), 760, 900, 0.9, None)
    c.item(sh, door(260, 520, NAVY, "PASS"), 1240, 900, 1, None)
    ch = char(c, sh, 1620, 1010, 1.0, C.chef(), face=-1, pose="hips", mouth="frown", t0=t0, t1=t1, seed=19)
    tb = W(c, "bigger problem.", t0)
    ch.pose(tb - 0.5, "facepalm")
    label(c, sh, tb - 0.2, "A BIGGER PROBLEM", 960, 160, "red", 50)


# 526.3 "In July 2025, Garber said Season Pass matches were averaging around 120,000 unique viewers each,"
def garber_viewers(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "JULY", "2025", 1640, 230, 0.8)
    g = char(c, sh, 520, 1010, 1.3, COMMISH, face=1, t0=t0, t1=t1, seed=20)
    c.item(sh, X.podium(L("mls")), 520, 1010, 1, None)
    g.pose(W(c, "said", t0), "present")
    label(c, sh, W(c, "Garber", t0), "DON GARBER", 520, 300, "tag", 44)
    ta = W(c, "120,000", t0)
    c.item(sh, tv_screen(560, 320, ""), 1240, 560, 1, W(c, "Season Pass", t0) - 0.2, "pop")
    c.handwrite(sh, ta - 0.1, "~120,000", 1040, 590, 96, INK, d=0.7, box=(980, 420, 1500, 700), surface="cream")
    label(c, sh, W(c, "unique viewers", t0), "UNIQUE VIEWERS PER MATCH", 1240, 860, "pill", 36)


# 532.6 "although that figure is difficult to compare with traditional television ratings."
def hard_compare(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, phone(220, 380, p._t("120,000", 0, 10, 34, INK)), 520, 520, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.1, "STREAMING", 520, 800, "tag", 40)
    tt = W(c, "television ratings.", t0)
    c.item(sh, tv_screen(360, 220, p._t("RATINGS", 0, 12, 40, INK)), 1400, 500, 1, tt - 0.4, "pop")
    label(c, sh, tt - 0.3, "TV RATINGS", 1400, 800, "tag", 40)
    c.item(sh, p._t("≠", 0, 50, 220, BRICK), 960, 520, 1, W(c, "difficult", t0), "stamp")


# 538.9 "In November 2025, the deal changed."
def deal_changed(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    cal(c, sh, t0 + 0.05, "NOVEMBER", "2025", 1560, 300, 0.85)
    doc = (f'<rect x="-340" y="-420" width="680" height="840" rx="10" fill="{WHITE}" {p.S}/>' + p._t("MLS × APPLE", 0, -330, 42, INK)
           + "".join(f'<line x1="-260" y1="{-220 + k * 70}" x2="260" y2="{-220 + k * 70}" stroke="{INK2}" stroke-width="5" opacity=".45"/>' for k in range(7)))
    c.item(sh, doc, 760, 560, 1, t0 + 0.05, "up")
    tc = W(c, "changed.", t0)
    c.strike(sh, tc - 0.3, 760, 430, 420)
    c.handwrite(sh, tc, "revised", 560, 560, 90, BRICK, d=0.5, surface="cream")


# 542.2 "Season Pass was scrapped,"
def pass_scrapped(c, sh, t0, t1):
    bg(sh, "wall")
    binsvg = (f'<path d="M-160 -260 L160 -260 L130 0 L-130 0 Z" fill="#7D8A90" {p.S}/>'
              f'<rect x="-180" y="-290" width="360" height="40" rx="10" fill="#9AA3A8" {p.S}/>')
    c.item(sh, binsvg, 1400, 1000, 1, None)
    box = (f'<rect x="-200" y="-120" width="400" height="240" rx="16" fill="{NAVY}" {p.S}/>' + p._t("SEASON PASS", 0, 14, 40, WHITE))
    i = c.item(sh, box, 620, 500, 1, t0 + 0.05, "pop")
    ts = W(c, "scrapped,", t0)
    c.tw(f'tl.to("#{i}",{{attr:{{transform:"translate(780 380) rotate(160) scale(0.5)"}},duration:0.7,ease:"power2.in"}},{ts - 0.4:.3f});'
         f'tl.to("#{i}",{{opacity:0,duration:0.15}},{ts + 0.3:.3f});')
    c.mark(ts - 0.4)
    c.sfx_at(ts + 0.3, "thud")
    label(c, sh, ts + 0.2, "SCRAPPED", 1400, 520, "red", 50)


# 544.0 "and from 2026, every match moved into the ordinary Apple TV subscription."
def moved_in(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv_screen(820, 480, ""), 1180, 480, 1, None)
    c.item(sh, apple_badge(80), 1180, 330, 1, None)
    label(c, sh, t0 + 0.05, "ORDINARY SUBSCRIPTION", 1180, 860, "tag", 40)
    cal(c, sh, t0 + 0.1, "FROM", "2026", 300, 250, 0.75)
    tm = W(c, "every match", t0)
    for k in range(6):
        x, y = 200 + (k % 2) * 180, 520 + (k // 2) * 140
        i = c.item(sh, f'<rect x="-70" y="-46" width="140" height="92" rx="10" fill="#6FA36A" {p.S} stroke-width="5"/><circle r="10" fill="{WHITE}"/>',
                   x, y, 1, tm - 0.2 + k * 0.04, "pop")
        tx, ty = 1180 - 240 + (k % 3) * 240, 470 + (k // 3) * 130
        c.tween(i, W(c, "moved", t0) + k * 0.07, 0.7, "translate(0 0) scale(1)", f"translate({tx - x} {ty - y}) scale(1)", "power2.inOut")


# 549.7 "The partnership will now end after the twenty twenty-eight to twenty-nine season"
def ends_2029(c, sh, t0, t1):
    bg(sh, "paper")
    yrs = list(range(2023, 2033))
    xs = timeline(c, sh, None, 600, yrs)
    bar = c.uid("tb")
    full = xs[2032] - xs[2023]
    short = xs[2029] - xs[2023]
    sh.add(f'<g transform="translate({xs[2023]} 520)"><g id="{bar}" transform="translate(0 0) scale(1 1)">'
           f'<rect x="0" y="-30" width="{full}" height="60" rx="30" fill="{SKY}" {p.S} stroke-width="5"/></g></g>')
    te = W(c, "end after", t0)
    c.tween(bar, te, 0.8, "translate(0 0) scale(1 1)", f"translate(0 0) scale({short / full:.3f} 1)", "power2.inOut")
    label(c, sh, te + 0.6, "ENDS AFTER 2028–29", xs[2029], 400, "red", 40)
    c.item(sh, mls_badge(60), 560, 260, 1, None)
    c.item(sh, apple_badge(60), 760, 260, 1, None)


# 554.9 "instead of in 2032,"
def not_2032(c, sh, t0, t1):
    bg(sh, "paper")
    yrs = list(range(2023, 2033))
    xs = timeline(c, sh, None, 600, yrs)
    short = xs[2029] - xs[2023]
    sh.add(f'<rect x="{xs[2023]}" y="490" width="{short}" height="60" rx="30" fill="{SKY}" {p.S} stroke-width="5"/>')
    label(c, sh, t0, "ENDS AFTER 2028–29", xs[2029], 400, "red", 40)
    c.item(sh, f'<circle r="70" fill="none" stroke="{BRICK}" stroke-width="8"/>', xs[2032], 640, 1, t0 + 0.05, "grow")
    c.strike(sh, t0 + 0.4, xs[2032], 660, 150)
    label(c, sh, t0 + 0.5, "NOT 2032", xs[2032] - 60, 800, "tag", 40)


# 556.4 "and according to reports, MLS will collect about $50 million more through 2029 than under the original schedule."
def plus_50m(c, sh, t0, t1):
    bg(sh, "paper")
    K.news(c, sh, t0 + 0.05, "REPORTS", "MLS to collect more through 2029", 960, 170, 900)
    c.item(sh, money_pile(5), 620, 860, 1.1, None)
    label(c, sh, t0 + 0.1, "ORIGINAL SCHEDULE", 620, 960, "plain", 36)
    tm = W(c, "$50 million", t0)
    c.item(sh, money_pile(5), 1300, 860, 1.1, None)
    c.item(sh, money_pile(4), 1300, 700, 1.1, tm - 0.3, "drop")
    label(c, sh, t0 + 0.1, "REVISED DEAL", 1300, 960, "plain", 36)
    c.handwrite(sh, tm, "+ ~$50 million", 1080, 470, 84, MONEY, d=0.8)
    label(c, sh, W(c, "through 2029", t0), "THROUGH 2029", 620, 460, "tag", 40)


# 564.6 "So this wasn't simply a defeat."
def not_defeat(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 960, 1010, 1.4, COMMISH, face=0, t0=t0, t1=t1, seed=21)
    flag = f'<line x1="0" y1="0" x2="0" y2="-300" {p.S} stroke-width="8"/><path d="M0 -300 L180 -270 L0 -220 Z" fill="{WHITE}" {p.S} stroke-width="5"/>'
    c.item(sh, flag, 1340, 900, 1, t0 + 0.05, "up")
    td = W(c, "defeat.", t0)
    c.item(sh, f'<path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="{BRICK}" stroke-width="12" stroke-linecap="round"/>', 1420, 680, 1, td - 0.2, "pop")
    ex.shake_head(td - 0.3, 3)
    label(c, sh, td, "NOT A DEFEAT", 520, 300, "pill", 50)


# 567.1 "MLS swapped a longer commitment for higher payments through 2029, wider distribution and an earlier return to the market."
def swapped(c, sh, t0, t1):
    bg(sh, "paper")
    left = f'<rect x="-260" y="-80" width="520" height="160" rx="20" fill="{SKY}" {p.S}/>' + p._t("LONGER DEAL", 0, 14, 44, INK)
    i = c.item(sh, left, 480, 300, 1, t0 + 0.05, "pop")
    ts = W(c, "swapped", t0)
    c.item(sh, f'<path d="M-90 -20 L60 -20 L60 -50 L110 0 L60 50 L60 20 L-90 20 Z" fill="{MUSTARD}" {p.S} stroke-width="5"/>', 960, 300, 1, ts, "pop")
    gets = [("higher payments", "HIGHER PAYMENTS", MONEY), ("wider distribution", "WIDER DISTRIBUTION", "#2F5D9E"), ("earlier return", "BACK ON THE MARKET SOONER", BRICK)]
    for k, (w, txt, col) in enumerate(gets):
        tw = W(c, w, t0)
        card = f'<rect x="-330" y="-60" width="660" height="120" rx="16" fill="{col}" {p.S}/>' + p._t(txt, 0, 14, 36 if k < 2 else 30, WHITE)
        c.item(sh, card, 1440, 300 + k * 200, 1, tw - 0.1, "pop")
    c.strike(sh, ts + 0.3, 480, 300, 480)


# 575.8 "And the early results were striking."
def early_results(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 520, 1010, 1.35, HOST, face=1, t0=t0, t1=t1, seed=22)
    host.pose(t0 + 0.1, "present")
    pts = [(900, 820), (1080, 760), (1260, 640), (1440, 470), (1620, 280)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    i = c.uid("ln")
    sh.add(f'<path id="{i}" d="{d}" fill="none" stroke="{MONEY}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>')
    c.draw_on(f"#{i}", t0 + 0.3, 1.2, 1400)
    c.item(sh, p.sparkle_star(36), 1620, 280, 1, W(c, "striking.", t0), "pop")


# 578.3 "In May 2026, before the World Cup had even started,"
def before_wc(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "MAY", "2026", 520, 480, 1.1)
    tw = W(c, "World Cup", t0)
    c.item(sh, Y.trophy("slim"), 1340, 820, 1.2, tw - 0.2, "up")
    c.item(sh, Y.signboard("NOT YET STARTED", 420, WHITE, INK, 36), 1340, 300, 1, W(c, "started,", t0) - 0.2, "pop", rot=-3)


# 582.0 "MLS said its weekly audience was up 62%."
def up_62(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mls_badge(80), 300, 160, 1, t0 + 0.05, "pop")
    base = 880
    for k, (h, col, txt, tt) in enumerate(((300, "#CFC3A4", "BEFORE", t0 + 0.1), (486, MONEY, "MAY 2026", W(c, "62%", t0) - 0.4))):
        i = c.uid("b")
        x = 700 + k * 520
        sh.add(f'<g transform="translate({x} {base})"><g id="{i}" transform="translate(0 0) scale(1 0.001)"><rect x="-150" y="{-h}" width="300" height="{h}" fill="{col}" {p.S}/></g></g>')
        c.tween(i, tt, 0.6, "translate(0 0) scale(1 0.001)", "translate(0 0) scale(1 1)", "power2.out")
        label(c, sh, tt, txt, x, base + 60, "plain", 36)
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    c.handwrite(sh, W(c, "62%", t0) + 0.1, "+62%", 1340, 340, 120, INK, d=0.5)
    label(c, sh, W(c, "weekly audience", t0), "WEEKLY AUDIENCE", 960, 180, "tag", 44)


# 587.0 "Across the entire regular season, it reported an estimated 7.2 million gross live match viewers per week"
def viewers_72(c, sh, t0, t1):
    bg(sh, "paper")
    tv_ = W(c, "7.2", t0) - 0.6
    for k in range(24):
        x, y = 300 + (k % 8) * 120, 380 + (k // 8) * 170
        c.item(sh, f'<circle cx="0" cy="-40" r="26" fill="{[MUSTARD, SKY, BRICK, MONEY][k % 4]}" {p.S} stroke-width="4"/>'
                   f'<path d="M-40 30 Q-40 -10 0 -10 Q40 -10 40 30 Z" fill="{[MUSTARD, SKY, BRICK, MONEY][k % 4]}" {p.S} stroke-width="4"/>',
               x, y, 1, tv_ + k * 0.025, "pop")
    c.handwrite(sh, tv_ + 0.8, "7.2 million", 1260, 520, 100, INK, d=0.7)
    label(c, sh, W(c, "per week", t0) - 0.2, "GROSS LIVE VIEWERS / WEEK", 1500, 680, "tag", 32)
    label(c, sh, W(c, "estimated", t0), "ESTIMATED · REGULAR SEASON", 760, 180, "card", 36)


# 594.5 "across streaming and television,"
def stream_tv(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, phone(240, 420, ""), 640, 520, 1, W(c, "streaming", t0) - 0.2, "pop")
    c.item(sh, apple_badge(60), 640, 520, 1, W(c, "streaming", t0), "pop")
    c.item(sh, p._t("+", 0, 40, 150, INK), 960, 520, 1, W(c, "and", t0), "pop")
    c.item(sh, tv_screen(380, 230, ""), 1340, 480, 1, W(c, "television,", t0) - 0.2, "pop")


# 596.5 "up 93% on 2025."
def up_93(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    for k, (h, col, txt, tt) in enumerate(((260, "#CFC3A4", "2025", t0 + 0.05), (502, MONEY, "2026", t0 + 0.4))):
        i = c.uid("b")
        x = 700 + k * 520
        sh.add(f'<g transform="translate({x} {base})"><g id="{i}" transform="translate(0 0) scale(1 0.001)"><rect x="-150" y="{-h}" width="300" height="{h}" fill="{col}" {p.S}/></g></g>')
        c.tween(i, tt, 0.6, "translate(0 0) scale(1 0.001)", "translate(0 0) scale(1 1)", "power2.out")
        label(c, sh, tt, txt, x, base + 60, "plain", 40)
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    c.handwrite(sh, t0 + 0.8, "+93%", 1340, 320, 120, INK, d=0.5)


# 600.6 "So MLS has made its football easier to watch."
def easier_watch(c, sh, t0, t1):
    bg(sh, "wall")
    a, b = living(c, sh, (VIEWER, VIEWER2), t0, t1, 23, tv_inner="")
    c.item(sh, apple_badge(60), 1500, 660, 1, t0 + 0.2, "pop")
    te = W(c, "easier", t0)
    a.pose(te, "celebrate").mouth(te, "grin")
    b.mouth(te + 0.1, "grin")
    label(c, sh, te, "EASIER TO WATCH", 650, 300, "pill", 44)


# 604.3 "But it has also brought forward the day it has to convince broadcasters"
def brought_forward(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, None, "DEAL ENDS", "2032", 520, 330, 0.9, tab=INK2)
    tb = W(c, "brought forward", t0)
    i = cal(c, sh, tb - 0.1, "DEAL ENDS", "2029", 520, 330, 0.9, tab=BRICK, how="drop")
    ex = char(c, sh, 1000, 1010, 1.2, COMMISH, face=1, t0=t0, t1=t1, seed=25)
    tc = W(c, "convince", t0)
    ex.pose(tc, "present").mouth(tc, "open")
    for k in range(3):
        ch = char(c, sh, 1420 + k * 170, 1010, 0.9, [MLS_EXEC2, OWNER_A, BANKER][k], face=-1, t0=t0, t1=t1, seed=26 + k)
        ch.enter(W(c, "broadcasters", t0) - 0.3 + k * 0.1, "right", 0.5, dist=800)
    label(c, sh, W(c, "broadcasters", t0), "BROADCASTERS", 1590, 300, "tag", 40)


# 608.3 "its football is worth another huge cheque."
def huge_cheque(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, X.cheque("MAJOR LEAGUE SOCCER", 1300, 520, "Next media rights deal", "BROADCASTER", cur="$"), 960, 520, 1, t0 + 0.05, "up")
    c.item(sh, p.question(220), 1330, 330, 1, W(c, "huge cheque.", t0) - 0.2, "pop")


# 611.4 "And by then, the league will look very different."
def look_different(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mls_badge(160), 960, 460, 1, None)
    tl_ = W(c, "very different.", t0)
    for k, (svg, x, y) in enumerate(((p.calendar("NEW", "", 200, 190, BRICK), 520, 300), (shield(MUSTARD, 140), 1400, 300),
                                     (tv_screen(200, 120, ""), 520, 760), (Y.trophy("slim"), 1400, 860))):
        c.item(sh, svg, x, y, 1, tl_ - 1.0 + k * 0.15, "pop")
    label(c, sh, tl_ - 0.2, "A DIFFERENT LEAGUE", 960, 760, "pill", 48)
