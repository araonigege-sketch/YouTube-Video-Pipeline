"""Part 7 — the USL: a new top division, promotion and relegation, the hurdles, and its own safeguards."""
import math

from common import (BANKER, COMMISH, EURO_FAN, HOST, INVESTOR, MLS_EXEC, MLS_EXEC2, NAVY, OWNER_A, OWNER_B, SCHOLES, US_FAN, USL_EXEC,
                    C, Char, K, L, PH, W, X, Y, bg, cal, char, crest, door, label, logo, money_pile, p, player, shield, tv_screen,
                    us_map, INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from sc3 import mls_badge, price_tag
from sc6 import GROUP_COLS

USL_GREEN = "#2E7D5B"


def usl_badge(key="usl", h=90, text="USL"):
    lg = logo(key, 0, 0, h)
    w = h * 1.6
    bgc = NAVY if (lg and key == "uslc") else WHITE      # the Championship logo is the light (white) version
    return (f'<rect x="{-w / 2}" y="{-h / 2 - 14}" width="{w}" height="{h + 28}" rx="14" fill="{bgc}" {p.S} stroke-width="5"/>'
            + (lg or p._t(text, 0, h * 0.16, min(h * 0.4, w * 0.9 / (0.66 * max(1, len(text)))), USL_GREEN)))


def levels(c, sh, t, names, x=960, y0=300, gap=230, w0=620, cols=(MUSTARD, SKY, "#E6DBBE"), how="pop", dt=0.12):
    """A three-step pyramid drawn as stacked bars; returns the centre y of each level."""
    ys = []
    for k, nm in enumerate(names):
        w = w0 + k * 300
        y = y0 + k * gap
        ys.append(y)
        bar = f'<path d="M{-w / 2} 70 L{w / 2} 70 L{w / 2 - 70} -70 L{-w / 2 + 70} -70 Z" fill="{cols[k]}" {p.S}/>' + p._t(nm, 0, 16, 44, INK)
        c.item(sh, bar, x, y, 1, None if t is None else t + k * dt, how)
    return ys


def arrows_updown(x, y, h=80):
    return (f'<path d="M-30 {h / 2} L-30 {-h / 2} M-52 {-h / 2 + 22} L-30 {-h / 2} L-8 {-h / 2 + 22}" fill="none" stroke="{MONEY}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M30 {-h / 2} L30 {h / 2} M8 {h / 2 - 22} L30 {h / 2} L52 {h / 2 - 22}" fill="none" stroke="{BRICK}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')


# 740.1 "Of course, there's one European tradition that MLS still has no intention of adopting."
def euro_tradition(c, sh, t0, t1):
    bg(sh, "wall")
    ys = levels(c, sh, None, ("TOP", "SECOND", "THIRD"), x=1300, y0=380, gap=200, w0=420)
    for y in ys[:2]:
        c.item(sh, arrows_updown(0, 0), 1300 + 480, y + 100, 1, None)
    label(c, sh, W(c, "European tradition", t0), "PROMOTION & RELEGATION", 1300, 160, "card", 40)
    ex = char(c, sh, 460, 1010, 1.3, COMMISH, face=1, t0=t0, t1=t1, seed=1)
    c.item(sh, mls_badge(70), 460, 300, 1, t0 + 0.1, "pop")
    tn = W(c, "no intention", t0)
    ex.pose(tn - 0.2, "cross").shake_head(tn, 3)


# 746.1 "But another American league has decided that's exactly where its opportunity lies."
def usl_opportunity(c, sh, t0, t1):
    bg(sh, "wall")
    ys = levels(c, sh, None, ("TOP", "SECOND", "THIRD"), x=1300, y0=380, gap=200, w0=420)
    ex = char(c, sh, 460, 1010, 1.3, USL_EXEC, face=1, t0=t0, t1=t1, seed=2)
    ex.enter(t0 + 0.1, "left", 0.6, dist=700)
    tl_ = W(c, "another American league", t0)
    c.item(sh, usl_badge(), 460, 300, 1, tl_, "pop")
    td = W(c, "decided", t0)
    ex.pose(td, "think")
    c.item(sh, p.magnifier(80), 1000, 520, 1, td + 0.1, "pop")
    to = W(c, "opportunity", t0)
    ex.pose(to - 0.1, "point").mouth(to, "grin")
    c.item(sh, p.bulb(), 640, 380, 0.55, to + 0.1, "pop", sfx="ding")


# 752.0 "The United Soccer League runs competitions in the second and third tiers of American men's football."
def usl_tiers(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels(c, sh, t0 + 0.05, ("", "", ""), x=860, y0=300, gap=250, w0=600)
    c.item(sh, mls_badge(80), 860, ys[0], 1, t0 + 0.2, "pop")
    ts = W(c, "second", t0)
    c.item(sh, usl_badge("uslc", 80, "CHAMPIONSHIP"), 860, ys[1], 1, ts - 0.1, "pop")
    tt = W(c, "third tiers", t0)
    c.item(sh, usl_badge("usl1", 80, "LEAGUE ONE"), 860, ys[2], 1, tt - 0.1, "pop")
    label(c, sh, ts, "2ND TIER", 1560, ys[1], "tag", 40)
    label(c, sh, tt, "3RD TIER", 1560, ys[2], "tag", 40)
    c.item(sh, usl_badge(), 260, 160, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "men's football.", t0) - 0.2, "MEN'S GAME", 1560, ys[0], "plain", 40)


# 758.5 "In February 2025, it announced plans for a new top division."
def new_top(c, sh, t0, t1):
    bg(sh, "sky")
    cal(c, sh, t0 + 0.05, "FEBRUARY", "2025", 320, 260, 0.85)
    c.item(sh, p.blueprint(860, 480), 1100, 560, 1, t0 + 0.2, "pop")
    c.item(sh, usl_badge(h=60), 1420, 400, 1, t0 + 0.4, "pop")
    c.handwrite(sh, W(c, "new top", t0) - 0.1, "NEW TOP DIVISION", 760, 600, 84, CREAM, d=0.9, box=(680, 330, 1520, 790), surface="#2E5E8A")


# 763.6 "A month later, its owners voted to connect all three levels"
def connect_levels(c, sh, t0, t1):
    bg(sh, "paper")
    label(c, sh, t0 + 0.05, "A MONTH LATER", 280, 140, "tag", 40)
    ys = levels(c, sh, None, ("NEW TOP DIVISION", "CHAMPIONSHIP", "LEAGUE ONE"), x=1060, y0=300, gap=250, w0=640)
    tc = W(c, "connect", t0)
    for k in range(2):
        i = c.uid("lk")
        L_ = 300
        sh.add(f'<path id="{i}" d="M{1060 - 240} {ys[k] + 70} L{1060 - 240} {ys[k + 1] - 70}" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>'
               f'<path id="{i}b" d="M{1060 + 240} {ys[k] + 70} L{1060 + 240} {ys[k + 1] - 70}" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>')
        c.draw_on(f"#{i}", tc + k * 0.15, 0.4, L_)
        c.draw_on(f"#{i}b", tc + k * 0.15, 0.4, L_)
    tv = W(c, "voted", t0)
    for k in range(3):
        ch = char(c, sh, 150 + k * 140, 1010, 0.7, [OWNER_A, OWNER_B, USL_EXEC][k], face=1, t0=t0, t1=t1, seed=3 + k)
        ch.pose(tv + k * 0.08, "fistup")


# 767.3 "through promotion and relegation,"
def promrel_arrows(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels(c, sh, None, ("NEW TOP DIVISION", "CHAMPIONSHIP", "LEAGUE ONE"), x=960, y0=300, gap=250, w0=640)
    tp = W(c, "promotion", t0)
    for k in range(2):
        c.item(sh, arrows_updown(0, 0, 130), 1500, (ys[k] + ys[k + 1]) / 2, 1, tp - 0.1 + k * 0.15, "pop")
    a = c.item(sh, shield(MONEY, 64), 960 - 160, ys[1] - 105, 1, None)
    b = c.item(sh, shield(BRICK, 64), 960 + 160, ys[0] - 105, 1, None)
    c.tween(a, tp, 0.8, "translate(0 0) scale(1)", f"translate(0 {ys[0] - ys[1]}) scale(1)", "power2.inOut")
    tr = W(c, "relegation,", t0)
    c.tween(b, tr - 0.1, 0.8, "translate(0 0) scale(1)", f"translate(0 {ys[1] - ys[0]}) scale(1)", "power2.inOut")


# 769.3 "a radical departure from the traditional American professional sports model."
def radical(c, sh, t0, t1):
    bg(sh, "paper")
    for k, key in enumerate(("nfl", "nba", "mlb")):
        lg = logo(key, 0, 0, 90)
        box = f'<rect x="-120" y="-120" width="240" height="240" rx="16" fill="{WHITE}" {p.S}/>' + (lg or p._t(key.upper(), 0, 16, 50, INK))
        c.item(sh, box, 300, 260 + k * 280, 0.85, t0 + 0.05 + k * 0.1, "pop")
        c.item(sh, f'<rect x="-30" y="-24" width="60" height="48" rx="8" fill="{MUSTARD}" {p.S} stroke-width="4"/>', 420, 330 + k * 280, 0.8, t0 + 0.2 + k * 0.1, "pop")
    label(c, sh, W(c, "traditional", t0), "CLOSED LEAGUES", 300, 1010, "tag", 36)
    ys = levels(c, sh, None, ("USL TOP", "CHAMPIONSHIP", "LEAGUE ONE"), x=1240, y0=360, gap=220, w0=440)
    c.item(sh, arrows_updown(0, 0, 120), 1640, 480, 1, None)
    label(c, sh, W(c, "radical", t0), "A RADICAL DEPARTURE", 1240, 140, "red", 48)


# 774.6 "It then hired Tony Scholes,"
def scholes(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("scholes")
    ts = W(c, "Tony Scholes,", t0)
    if ph:
        K.photo(c, sh, ts - 0.3, ph, "Tony Scholes", 700, 520, 520, rot=-3, credit="scholes")
    else:
        sc = char(c, sh, 700, 1010, 1.4, SCHOLES, face=1, t0=t0, t1=t1, seed=6)
        sc.enter(ts - 0.4, "left", 0.5, dist=800)
        label(c, sh, ts, "TONY SCHOLES", 700, 220, "pill", 52)
    c.item(sh, usl_badge(), 1360, 400, 1, t0 + 0.05, "pop")
    c.item(sh, Y.signboard("HIRED", 260, MONEY, WHITE, 48), 1360, 640, 1, W(c, "hired", t0), "stamp", rot=-6, sfx="stamp")


# 776.5 "the Premier League's chief football officer,"
def scholes_title(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("scholes")
    if ph:
        K.photo(c, sh, None, ph, "Tony Scholes", 700, 520, 520, rot=-3, credit="scholes")
    else:
        char(c, sh, 700, 1010, 1.4, SCHOLES, face=1, t0=t0, t1=t1, seed=6)
        label(c, sh, t0, "TONY SCHOLES", 700, 220, "pill", 52)
    lg = logo("premierleague", 0, 0, 120)
    c.item(sh, f'<rect x="-190" y="-110" width="380" height="220" rx="18" fill="{WHITE}" {p.S}/>' + (lg or p._t("PREMIER LEAGUE", 0, 14, 36, INK)),
           1360, 380, 1, W(c, "Premier League's", t0) - 0.2, "pop")
    label(c, sh, W(c, "chief football officer,", t0) - 0.3, "CHIEF FOOTBALL OFFICER", 1360, 620, "tag", 38)


# 779.0 "to run the new league."
def run_league(c, sh, t0, t1):
    bg(sh, "wall")
    sc = char(c, sh, 960, 900, 1.15, SCHOLES, face=0, t0=t0, t1=t1, seed=7)
    c.item(sh, f'<rect x="-420" y="0" width="840" height="40" fill="{WOOD}" {p.S}/><rect x="-400" y="40" width="800" height="180" fill="#8E6A48" {p.S}/>', 960, 840, 1, None)
    c.item(sh, f'<rect x="-150" y="-36" width="300" height="72" rx="8" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t("NEW LEAGUE", 0, 12, 34, INK), 960, 810, 1, t0 + 0.1, "pop")
    c.item(sh, usl_badge(h=70), 1500, 300, 1, t0 + 0.2, "pop")
    sc.pose(W(c, "run", t0), "present")


# 780.9 "In January 2026, it gave it a name, USL Premier,"
def name_reveal(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "JANUARY", "2026", 330, 300, 0.85)
    tn = W(c, "USL Premier,", t0)
    banner = (f'<path d="M-560 -110 L560 -110 L520 0 L560 110 L-560 110 L-520 0 Z" fill="{USL_GREEN}" {p.S}/>'
              + p._t("USL PREMIER", 0, 30, 100, WHITE))
    c.item(sh, banner, 1100, 520, 1, tn - 0.4, "drop", sfx="ding")
    c.item(sh, usl_badge(h=70), 1100, 820, 1, tn, "pop")


# 784.5 "with a target launch in 2028."
def target_2028(c, sh, t0, t1):
    bg(sh, "sky")
    tgt = "".join(f'<circle r="{r}" fill="{col}" {p.S} stroke-width="5"/>' for r, col in ((200, WHITE), (140, BRICK), (80, WHITE), (30, BRICK)))
    c.item(sh, tgt, 1360, 480, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "2028", 1360, 760, "pill", 70)
    rk = (f'<path d="M0 -150 Q40 -100 40 0 L-40 0 Q-40 -100 0 -150 Z" fill="{WHITE}" {p.S}/>'
          f'<path d="M-40 -30 L-80 30 L-40 10 Z M40 -30 L80 30 L40 10 Z" fill="{USL_GREEN}" {p.S} stroke-width="5"/><path d="M-24 10 Q0 90 24 10 Z" fill="{MUSTARD}"/>')
    i = c.item(sh, rk, 400, 900, 1, t0 + 0.1, "pop", rot=60)
    c.tween(i, W(c, "launch", t0), 1.0, "translate(0 0) scale(1)", "translate(860 -420) scale(1)", "power2.inOut")
    label(c, sh, W(c, "target", t0), "TARGET LAUNCH", 560, 200, "tag", 44)


# 788.0 "Clubs would move between USL Premier, the Championship and League One based on results."
def usl_pyramid_moves(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels(c, sh, None, ("USL PREMIER", "CHAMPIONSHIP", "LEAGUE ONE"), x=860, y0=300, gap=250, w0=640, cols=(USL_GREEN, SKY, "#E6DBBE"))
    tm = W(c, "move", t0)
    pairs = [(0, 1, BRICK), (1, 0, MONEY), (1, 2, NAVY), (2, 1, MUSTARD)]
    for k, (a, b, col) in enumerate(pairs):
        x = 860 + (k - 1.5) * 150
        i = c.item(sh, shield(col, 60), x, ys[a] - 105, 1, t0 + 0.1 + k * 0.05, "pop")
        c.tween(i, tm + k * 0.25, 0.7, "translate(0 0) scale(1)", f"translate(0 {ys[b] - ys[a]}) scale(1)", "power2.inOut")
    label(c, sh, W(c, "results.", t0) - 0.3, "BASED ON RESULTS", 1560, 520, "pill", 40)
    c.item(sh, usl_badge(h=50), 1560, ys[0], 1, W(c, "USL Premier,", t0) - 0.1, "pop")
    c.item(sh, usl_badge("uslc", 50, "CH"), 1560, ys[1] + 120, 1, W(c, "the Championship", t0) - 0.1, "pop")
    c.item(sh, usl_badge("usl1", 50, "L1"), 1560, ys[2] + 60, 1, W(c, "League One", t0) - 0.1, "pop")


# 794.9 "That wouldn't create a path into MLS, though."
def no_path(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mls_badge(110), 1500, 260, 1, None)
    ys = levels(c, sh, None, ("USL PREMIER", "CHAMPIONSHIP", "LEAGUE ONE"), x=620, y0=460, gap=200, w0=520, cols=(USL_GREEN, SKY, "#E6DBBE"))
    path = c.uid("pth")
    sh.add(f'<path id="{path}" d="M760 380 Q1100 260 1360 280" fill="none" stroke="{INK}" stroke-width="12" stroke-dasharray="26 18"/>')
    tp = W(c, "path", t0)
    c.item(sh, f'<rect x="-30" y="-160" width="60" height="320" rx="10" fill="{BRICK}" {p.S}/>', 1180, 300, 1, tp, "down")
    label(c, sh, tp + 0.3, "NO PATH INTO MLS", 1500, 620, "red", 48)


# 798.0 "The two systems would stay separate."
def separate(c, sh, t0, t1):
    bg(sh, "paper")
    a = c.item(sh, f'<rect x="-330" y="-300" width="660" height="600" rx="30" fill="#DDE7EF" stroke="#2F5D9E" stroke-width="8"/>', 560, 560, 1, t0 + 0.05, "pop")
    c.item(sh, mls_badge(110), 560, 420, 1, t0 + 0.1, "pop")
    label(c, sh, t0 + 0.2, "CLOSED", 560, 640, "tag", 44)
    b = c.item(sh, f'<rect x="-330" y="-300" width="660" height="600" rx="30" fill="#DCEBE2" stroke="{USL_GREEN}" stroke-width="8"/>', 1360, 560, 1, t0 + 0.1, "pop")
    c.item(sh, usl_badge(h=80), 1360, 380, 1, t0 + 0.2, "pop")
    c.item(sh, arrows_updown(0, 0, 120), 1360, 620, 1, t0 + 0.3, "pop")
    c.item(sh, f'<line x1="0" y1="-320" x2="0" y2="320" stroke="{BRICK}" stroke-width="10" stroke-dasharray="30 18"/>', 960, 560, 1, W(c, "separate.", t0) - 0.2, "down")


# 800.2 "For fans in smaller cities, that's the appeal."
def small_cities(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    for k in range(5):
        look = dict(hair=["short", "long", "curly", "short", "long"][k], **C.fan(["sacramento", "generic_a", "generic_b", "sacramento", "generic_a"][k]))
        f = char(c, sh, 360 + k * 300, 1010, 1.0, look, face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=8 + k)
        f.jump(W(c, "appeal.", t0) + k * 0.05, 30)
    label(c, sh, t0 + 0.2, "SMALLER CITIES", 960, 200, "tag", 48)


# 803.2 "In a connected pyramid, a club like Sacramento could, in theory, earn a place at the top level"
def sac_climb(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels(c, sh, None, ("TOP LEVEL", "", ""), x=860, y0=300, gap=250, w0=640, cols=(USL_GREEN, SKY, "#E6DBBE"))
    i = c.item(sh, crest("sacramento", 130, "SAC", "#B8333B"), 860 + 260, ys[2], 1, W(c, "Sacramento", t0) - 0.2, "pop")
    te = W(c, "earn a place", t0)
    c.tween(i, te - 0.2, 1.2, "translate(0 0) scale(1)", f"translate(-260 {ys[0] - ys[2] - 140}) scale(1)", "power2.inOut")
    label(c, sh, W(c, "in theory,", t0) - 0.2, "IN THEORY", 1600, 300, "card", 44)
    label(c, sh, W(c, "connected", t0), "A CONNECTED PYRAMID", 860, 120, "tag", 44)


# 809.1 "on the pitch rather than in a boardroom."
def pitch_not_boardroom(c, sh, t0, t1):
    bg(sh, "paper")
    pitch = (f'<rect x="-340" y="-220" width="680" height="440" rx="14" fill="#6FA36A" {p.S}/>'
             f'<line x1="0" y1="-220" x2="0" y2="220" stroke="{WHITE}" stroke-width="6"/><circle r="70" fill="none" stroke="{WHITE}" stroke-width="6"/>')
    c.item(sh, pitch, 520, 520, 1, t0 + 0.05, "pop")
    c.item(sh, p.tick(130), 520, 860, 1, W(c, "pitch", t0) + 0.1, "stamp")
    room = (f'<rect x="-340" y="-220" width="680" height="440" rx="14" fill="{X.WALL}" {p.S}/>'
            f'<ellipse cx="0" cy="80" rx="260" ry="60" fill="{WOOD}" {p.S} stroke-width="5"/>'
            + "".join(f'<rect x="{x - 26}" y="-30" width="52" height="70" rx="10" fill="#5B4636" {p.S} stroke-width="4"/>' for x in (-180, -60, 60, 180)))
    tb = W(c, "boardroom.", t0)
    c.item(sh, room, 1400, 520, 1, tb - 0.4, "pop")
    c.item(sh, f'<path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="{BRICK}" stroke-width="14" stroke-linecap="round"/>', 1400, 860, 1, tb + 0.1, "pop")


# 812.8 "But USL can't simply declare itself a top division."
def cant_declare(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 620, 1010, 1.3, USL_EXEC, face=1, t0=t0, t1=t1, seed=13)
    ex.pose(t0 + 0.1, "holdup").mouth(t0 + 0.1, "open")
    c.item(sh, usl_badge(h=60), 620, 300, 1, t0 + 0.05, "pop")
    bub = f'<rect x="-300" y="-90" width="600" height="180" rx="40" fill="{WHITE}" {p.S}/><path d="M-200 80 L-260 150 L-130 90" fill="{WHITE}" {p.S}/>' + p._t("WE'RE TOP DIVISION!", 0, 16, 40, INK)
    c.item(sh, bub, 1260, 360, 1, W(c, "declare", t0) - 0.2, "pop")
    stop = f'<path d="M-60 -145 L60 -145 L145 -60 L145 60 L60 145 L-60 145 L-145 60 L-145 -60 Z" fill="{BRICK}" {p.S}/>' + p._t("STOP", 0, 22, 66, WHITE)
    c.item(sh, stop, 1440, 760, 0.9, W(c, "top division.", t0) - 0.2, "stamp", sfx="stamp")


# 817.0 "To be sanctioned at that level by U.S. Soccer,"
def ussoccer(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    lg = logo("ussoccer", 0, 0, 260)
    c.item(sh, f'<rect x="-220" y="-200" width="440" height="400" rx="24" fill="{WHITE}" {p.S}/>' + (lg or p._t("U.S. SOCCER", 0, 16, 50, INK)),
           620, 500, 1, W(c, "U.S. Soccer,", t0) - 0.3, "pop")
    c.item(sh, f'<circle r="130" fill="{WHITE}" stroke="{MONEY}" stroke-width="12"/>' + p._t("SANCTIONED", 0, 12, 34, MONEY), 1320, 520, 1,
           W(c, "sanctioned", t0), "stamp", rot=-12)


# 819.4 "a league needs to meet a series of requirements,"
def requirements(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    pg = (f'<rect x="-380" y="-440" width="760" height="880" rx="12" fill="{WHITE}" {p.S}/>' + p._t("TOP-DIVISION REQUIREMENTS", 0, -360, 34, INK))
    c.item(sh, pg, 960, 560, 1, t0 + 0.05, "up")
    for k in range(5):
        c.item(sh, f'<rect x="-24" y="-24" width="48" height="48" rx="8" fill="{CREAM}" {p.S} stroke-width="4"/>', 680, 330 + k * 120, 1, t0 + 0.3 + k * 0.08, "pop")
        c.item(sh, f'<line x1="0" y1="0" x2="{380 - (k % 2) * 80}" y2="0" stroke="{INK2}" stroke-width="6" opacity=".5"/>', 740, 330 + k * 120, 1, t0 + 0.35 + k * 0.08, "left")


# 822.6 "including at least 12 teams"
def twelve_teams(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(12):
        x, y = 470 + (k % 6) * 196, 400 + (k // 6) * 220
        c.item(sh, shield(GROUP_COLS[k % 5], 130), x, y, 1, t0 + 0.05 + k * 0.05, "pop")
    c.handwrite(sh, t0 + 0.6, "at least 12 teams", 560, 920, 90, INK, d=0.8)


# 824.9 "and stadiums with capacities of at least 15,000."
def capacity_15k(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, p.stadium(820), 800, 760, 1, t0 + 0.05, "up")
    tc = W(c, "15,000.", t0)
    c.handwrite(sh, tc - 0.2, "15,000+ seats", 1120, 300, 96, INK, d=0.7)
    label(c, sh, W(c, "capacities", t0), "MINIMUM CAPACITY", 1440, 440, "tag", 40)


# 829.2 "Only a handful of current USL clubs meet that stadium standard."
def handful(c, sh, t0, t1):
    bg(sh, "paper")
    ok = (2, 7, 11)
    for k in range(15):
        x, y = 360 + (k % 5) * 300, 300 + (k // 5) * 260
        big = k in ok
        c.item(sh, p.stadium(240 if big else 160), x, y + 60, 1, t0 + 0.03 + k * 0.03, "pop")
        if big:
            c.item(sh, p.tick(70), x + 120, y - 30, 1, W(c, "handful", t0) + ok.index(k) * 0.12, "stamp")
    label(c, sh, W(c, "stadium standard.", t0) - 0.2, "ONLY A HANDFUL", 960, 1010, "red", 44)


# 834.4 "That's the kind of hurdle USL clubs face."
def hurdle(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=False))
    sh.surface = "grass"
    hd = f'<rect x="-10" y="-220" width="20" height="220" fill="{WHITE}" {p.S} stroke-width="4"/><rect x="190" y="-220" width="20" height="220" fill="{WHITE}" {p.S} stroke-width="4"/>' \
         f'<rect x="-20" y="-240" width="240" height="40" rx="6" fill="{BRICK}" {p.S} stroke-width="5"/>'
    c.item(sh, hd, 1000, 1000, 1.2, None)
    pl = player(c, sh, "sacramento", 300, 1010, 1.15, face=1, number="9", t0=t0, t1=t1, seed=14)
    pl.walk(t0 + 0.05, t0 + 1.3, 860, step=0.2, swing=28)
    pl.jump(t0 + 1.3, 220)
    pl.move(t0 + 1.3, 0.6, x=1400)
    label(c, sh, t0 + 0.4, "THE HURDLE", 960, 200, "red", 54)


# 837.3 "Sacramento's new stadium in the city's Railyards district"
def railyards(c, sh, t0, t1):
    bg(sh, "paper")
    tracks = "".join(f'<path d="M-900 {y} Q0 {y - 60} 900 {y}" fill="none" stroke="#7D8A90" stroke-width="10"/>'
                     + "".join(f'<line x1="{x}" y1="{y - 14 - 30 * (1 - (x / 900) ** 2)}" x2="{x}" y2="{y + 14 - 30 * (1 - (x / 900) ** 2)}" stroke="#8E6A48" stroke-width="10"/>'
                               for x in range(-860, 900, 70)) for y in (860, 960))
    c.item(sh, tracks, 960, 0, 1, None)
    c.item(sh, p.blueprint(760, 440), 960, 460, 1, t0 + 0.05, "pop")
    c.item(sh, crest("sacramento", 110, "SAC", "#B8333B"), 1260, 340, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "Railyards", t0) - 0.2, "THE RAILYARDS", 960, 760, "tag", 44)
    c.handwrite(sh, W(c, "new stadium", t0) - 0.1, "new stadium", 700, 480, 70, CREAM, d=0.6, box=(590, 250, 1330, 670), surface="#2E5E8A")


# 841.0 "was initially planned to open with around 12,000 seats."
def seats_12k(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.blueprint(900, 520), 960, 520, 1, None)
    c.item(sh, p.stadium(420), 960, 560, 1, t0 + 0.1, "pop")
    c.handwrite(sh, W(c, "12,000", t0) - 0.1, "~12,000 seats", 720, 740, 70, CREAM, d=0.7, box=(520, 660, 1400, 780), surface="#2E5E8A")
    label(c, sh, W(c, "initially", t0), "THE FIRST PLAN", 960, 880, "tag", 44)


# 845.2 "In March 2026, the club announced that it would build a venue with more than 20,000 seats from the outset."
def seats_20k(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "MARCH", "2026", 260, 220, 0.75)
    c.item(sh, p.blueprint(900, 520), 1060, 520, 1, None)
    st = c.item(sh, p.stadium(420), 1060, 540, 1, None)
    tb = W(c, "20,000", t0)
    c.tween(st, tb - 0.4, 0.8, "translate(0 0) scale(1)", "translate(0 -20) scale(1.4)", "back.out(1.4)")
    c.handwrite(sh, tb, "20,000+ seats", 820, 740, 70, CREAM, d=0.7, box=(620, 660, 1500, 780), surface="#2E5E8A")
    c.item(sh, crest("sacramento", 110, "SAC", "#B8333B"), 260, 520, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "from the outset.", t0) - 0.2, "FROM THE OUTSET", 1060, 880, "pill", 44)


# 852.6 "And here's the most interesting part."
def most_interesting(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=15)
    host.pose(t0 + 0.1, "fistup").mouth(t0 + 0.1, "o")
    c.item(sh, p.sparkle_star(50), 1220, 320, 1, t0 + 0.3, "pop")


# 854.9 "In September 2026, USL ratified a five-year collective bargaining agreement with its players,"
def cba(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "SEPTEMBER", "2026", 300, 230, 0.8)
    ex = char(c, sh, 760, 1010, 1.2, USL_EXEC, face=1, t0=t0, t1=t1, seed=16)
    pl = player(c, sh, "generic_a", 1240, 1010, 1.2, face=-1, number="4", t0=t0, t1=t1, seed=17, crest=None)
    doc = (f'<rect x="-200" y="-140" width="400" height="280" rx="10" fill="{WHITE}" {p.S}/>' + p._t("PLAYERS' AGREEMENT", 0, -80, 28, INK)
           + p._t("5 YEARS", 0, 0, 56, USL_GREEN) + f'<line x1="-140" y1="70" x2="140" y2="70" stroke="{INK2}" stroke-width="4"/>')
    tr = W(c, "ratified", t0)
    c.item(sh, doc, 1000, 520, 1, tr - 0.3, "pop")
    ex.pose(tr + 0.2, "shake").mouth(tr + 0.2, "grin")
    pl.pose(tr + 0.2, "shakeL").mouth(tr + 0.2, "grin")
    label(c, sh, W(c, "collective bargaining", t0), "COLLECTIVE BARGAINING AGREEMENT", 1100, 160, "tag", 36)


# 862.0 "covering both the Championship and the future USL Premier."
def covers_both(c, sh, t0, t1):
    bg(sh, "paper")
    um = f'<path d="M-520 0 Q0 -360 520 0 Q390 -60 260 0 Q130 -60 0 0 Q-130 -60 -260 0 Q-390 -60 -520 0 Z" fill="{USL_GREEN}" {p.S}/><line x1="0" y1="0" x2="0" y2="300" {p.S} stroke-width="12"/>'
    c.item(sh, um, 960, 380, 1, t0 + 0.05, "drop")
    c.item(sh, usl_badge("uslc", 80, "CHAMPIONSHIP"), 680, 760, 1, W(c, "Championship", t0) - 0.2, "pop")
    lbl = f'<rect x="-200" y="-60" width="400" height="120" rx="14" fill="{USL_GREEN}" {p.S}/>' + p._t("USL PREMIER", 0, 16, 44, WHITE)
    c.item(sh, lbl, 1240, 760, 1, W(c, "USL Premier.", t0) - 0.3, "pop")


# 866.4 "When USL Premier launches, minimum pay will start at $67,500, including housing."
def min_pay(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    slip = (f'<rect x="-420" y="-260" width="840" height="520" rx="14" fill="{WHITE}" {p.S}/>'
            f'<rect x="-420" y="-260" width="840" height="80" rx="14" fill="{USL_GREEN}" {p.S}/>' + p._t("USL PREMIER · MINIMUM PAY", 0, -206, 34, WHITE)
            + f'<rect x="-340" y="-130" width="680" height="150" rx="10" fill="{CREAM}" {p.S} stroke-width="4"/>')
    c.item(sh, slip, 820, 540, 1, t0 + 0.05, "up")
    c.item(sh, p.sparkle_star(36), 1180, 240, 1, W(c, "launches", t0), "pop")
    label(c, sh, W(c, "minimum", t0) - 0.1, "MINIMUM", 820, 700, "tag", 40)
    tm = W(c, "$67,500", t0)
    c.handwrite(sh, tm - 0.1, "$67,500", 560, 520, 110, INK, d=0.7, box=(480, 410, 1160, 560), surface="cream")
    th = W(c, "housing.", t0)
    house = (f'<path d="M-130 0 L0 -120 L130 0 Z" fill="{BRICK}" {p.S}/><rect x="-100" y="0" width="200" height="150" fill="{WHITE}" {p.S}/>'
             f'<rect x="-30" y="60" width="60" height="90" fill="{WOOD}" {p.S} stroke-width="4"/>')
    c.item(sh, house, 1560, 560, 1, th - 0.4, "pop")
    label(c, sh, th - 0.2, "INCLUDING HOUSING", 1560, 820, "tag", 36)


# 874.0 "That same month, its clubs approved the league's first revenue-sharing model,"
def revenue_sharing(c, sh, t0, t1):
    bg(sh, "paper")
    n = 8
    ta = W(c, "revenue-sharing", t0) - 0.3
    for k in range(n):
        a0, a1 = k / n * 2 * math.pi - math.pi / 2, (k + 1) / n * 2 * math.pi - math.pi / 2
        r = 280
        d = f"M0 0 L{r * math.cos(a0):.1f} {r * math.sin(a0):.1f} A{r} {r} 0 0 1 {r * math.cos(a1):.1f} {r * math.sin(a1):.1f} Z"
        c.item(sh, f'<path d="{d}" fill="{GROUP_COLS[k % 5]}" {p.S} stroke-width="5"/>', 760, 560, 1, ta + k * 0.05, "grow")
    c.item(sh, f'<circle r="90" fill="{WHITE}" {p.S}/>' + p._t("USL", 0, 18, 50, USL_GREEN), 760, 560, 1, ta + 0.5, "pop")
    label(c, sh, W(c, "approved", t0), "APPROVED", 1460, 400, "pill", 50)
    label(c, sh, W(c, "first", t0), "FIRST REVENUE-SHARING MODEL", 1360, 620, "tag", 34)


# 878.5 "giving every club a share of national league income."
def every_share(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, money_pile(8), 960, 340, 1.1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.1, "NATIONAL LEAGUE INCOME", 960, 160, "tag", 40)
    te = W(c, "every club", t0)
    for k in range(6):
        x = 360 + k * 240
        c.item(sh, shield(GROUP_COLS[k % 5], 110), x, 860, 1, te - 0.2 + k * 0.05, "pop")
        coin = c.item(sh, p.euro_coin(32).replace("€", "$"), 960, 400, 1, None)
        c.tween(coin, te + 0.3 + k * 0.08, 0.7, "translate(0 0) scale(1)", f"translate({x - 960} 340) scale(1)", "power2.inOut")


# 882.4 "So even the league bringing promotion and relegation to America"
def even_usl(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels(c, sh, None, ("USL PREMIER", "CHAMPIONSHIP", "LEAGUE ONE"), x=960, y0=300, gap=230, w0=640, cols=(USL_GREEN, SKY, "#E6DBBE"))
    for k in range(2):
        c.item(sh, arrows_updown(0, 0, 120), 1520, (ys[k] + ys[k + 1]) / 2, 1, t0 + 0.2 + k * 0.1, "pop")
    c.item(sh, Y.flag_us(130, 86), 300, 220, 1, W(c, "America", t0), "pop")
    up = c.item(sh, shield(MONEY, 60), 800, ys[1] - 105, 1, W(c, "promotion", t0) - 0.2, "pop")
    c.tween(up, W(c, "promotion", t0), 0.6, "translate(0 0) scale(1)", f"translate(0 {ys[0] - ys[1]}) scale(1)", "power2.inOut")
    dn = c.item(sh, shield(BRICK, 60), 1120, ys[0] - 105, 1, W(c, "relegation", t0) - 0.2, "pop")
    c.tween(dn, W(c, "relegation", t0), 0.6, "translate(0 0) scale(1)", f"translate(0 {ys[1] - ys[0]}) scale(1)", "power2.inOut")


# 886.0 "wants some of the financial safeguards associated with American sport."
def safety_net(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels(c, sh, None, ("USL PREMIER", "CHAMPIONSHIP", "LEAGUE ONE"), x=960, y0=240, gap=200, w0=600, cols=(USL_GREEN, SKY, "#E6DBBE"))
    c.item(sh, Y.flag_us(120, 80), 1680, 200, 1, W(c, "American sport.", t0) - 0.2, "pop")
    c.item(sh, money_pile(2), 300, 200, 0.8, W(c, "financial", t0), "pop")
    tn = W(c, "safeguards", t0)
    net = (f'<path d="M-720 0 Q0 120 720 0" fill="none" stroke="{INK}" stroke-width="8"/>'
           + "".join(f'<line x1="{x}" y1="{60 * (1 - (x / 720) ** 2):.0f}" x2="{x}" y2="-60" stroke="{INK}" stroke-width="4"/>' for x in range(-720, 721, 80))
           + f'<line x1="-720" y1="-60" x2="720" y2="-60" stroke="{INK}" stroke-width="4"/>')
    c.item(sh, net, 960, 900, 1, tn - 0.3, "up")
    label(c, sh, tn + 0.2, "FINANCIAL SAFEGUARDS", 960, 1010, "pill", 44)
    for k, txt in enumerate(("PAY RULES", "REVENUE SHARING")):
        c.item(sh, f'<rect x="-190" y="-36" width="380" height="72" rx="12" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 11, 28, INK),
               420 + k * 1080, 780, 1, tn + 0.4 + k * 0.15, "pop")


# 891.3 "MLS is borrowing from global football."
def mls_borrows(c, sh, t0, t1):
    bg(sh, "wall")
    shelf = f'<rect x="-420" y="0" width="840" height="30" fill="{WOOD}" {p.S}/>'
    c.item(sh, shelf, 1380, 560, 1, None)
    label(c, sh, t0, "GLOBAL FOOTBALL", 1380, 200, "tag", 40)
    for k, txt in enumerate(("CALENDAR", "TWO LEGS", "ONE TABLE")):
        b = f'<rect x="-120" y="-90" width="240" height="180" rx="12" fill="{[SKY, MUSTARD, WHITE][k]}" {p.S}/>' + p._t(txt, 0, 12, 30, INK)
        i = c.item(sh, b, 1140 + k * 240, 470, 1, None)
        if k < 2:
            c.tween(i, t0 + 0.4 + k * 0.25, 0.7, "translate(0 0) scale(1)", f"translate({-840 + k * 60} {300 - k * 40}) scale(0.8)", "power2.inOut")
    ex = char(c, sh, 420, 1010, 1.25, COMMISH, face=1, pose="hold", t0=t0, t1=t1, seed=18)
    c.item(sh, mls_badge(60), 420, 330, 1, t0 + 0.1, "pop")


# 894.4 "USL is trying to combine global football's competitive structure with a more coordinated business model."
def usl_combines(c, sh, t0, t1):
    bg(sh, "paper")
    a = f'<rect x="-300" y="-200" width="300" height="400" fill="{SKY}" {p.S}/>' + p._t("PYRAMID", -150, 14, 40, INK)
    b = f'<rect x="0" y="-200" width="300" height="400" fill="{MUSTARD}" {p.S}/>' + p._t("SHARED", 150, -10, 40, INK) + p._t("BUSINESS", 150, 40, 40, INK)
    i = c.item(sh, a, 560, 560, 1, W(c, "competitive structure", t0) - 0.3, "pop")
    j = c.item(sh, b, 1360, 560, 1, W(c, "coordinated", t0) - 0.3, "pop")
    tm = W(c, "business model.", t0)
    c.tween(i, tm - 0.4, 0.6, "translate(0 0) scale(1)", "translate(400 0) scale(1)", "power2.inOut")
    c.tween(j, tm - 0.4, 0.6, "translate(0 0) scale(1)", "translate(-400 0) scale(1)", "power2.inOut")
    c.item(sh, usl_badge(h=70), 960, 200, 1, t0 + 0.1, "pop")
