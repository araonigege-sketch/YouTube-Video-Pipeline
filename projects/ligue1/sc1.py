"""v2 (owner 2026-12-22: staged and acted like a film). Parts 1–2 — the hook in the league president's office
(beIN's €332m for two matches, then the whole league for ~€300m; the diner who pays less for the whole pizza; the
cheque's signer revealed), the investigation board of five decisions; then Canal Plus, the 2018 auction where a
newcomer blows everyone away, the Mediapro bet and its empty subscriber counter."""
import math
import random

from common import *  # noqa: F401,F403
from stage import *  # noqa: F401,F403

NASSER = dict(hair="slick", hair_color="#22282C", beard=True, **C.executive("navy", tie=BEIN_P, pin=BEIN_P))
KITCOLS = ["#1E2F5C", BRICK, "#7FB3D5", "#5C9A57", MUSTARD, "#C8202F", "#22282C", "#1F3A7A", WHITE, "#8E2A35"]


def match_card(home=BRICK, away="#1E2F5C", w=170, h=110):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>'
            f'<rect x="{-w / 2 + 16}" y="-26" width="44" height="52" rx="8" fill="{home}" {p.S} stroke-width="4"/>'
            f'<rect x="{w / 2 - 60}" y="-26" width="44" height="52" rx="8" fill="{away}" {p.S} stroke-width="4"/>' + p._t("v", 0, 12, 34, INK))


def rights_box(txt, w=300, h=200, col=LFP_B, logo=True):
    """A parcel of TV rights: a box tied with ribbon, the league's logo and what's inside on its label."""
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="10" fill="{col}" {p.S}/>'
            f'<rect x="-14" y="{-h}" width="28" height="{h}" fill="{MUSTARD}" {p.S} stroke-width="3"/>'
            f'<rect x="{-w / 2 + 24}" y="{-h * 0.62}" width="{w - 48}" height="{h * 0.34}" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>'
            + p._t(txt, 0, -h * 0.62 + h * 0.23, min(30, (w - 70) / (0.66 * max(1, len(txt)))), INK))


def flag_cn(w=180, h=120):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#DE2910" {p.S} stroke-width="5"/>'
            f'<path d="M{-w / 2 + 34} {-h / 2 + 22} l7 20 21 0 -17 12 7 20 -18 -12 -18 12 7 -20 -17 -12 21 0 Z" fill="#FFDE00"/>')


def thermo(c, sh, x, y, h, frac, t, need_lbl, have_lbl=None, t_have=None, col=MONEY):
    """A tall gauge on a wall: the target line near the top; the fill rises to `frac` of it."""
    w = 130
    sh.add(f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="60" fill="{CREAM}" {p.S} stroke-width="7"/>')
    sh.add(f'<line x1="{x - w / 2 - 40}" y1="{y - h + 60}" x2="{x + w / 2 + 40}" y2="{y - h + 60}" stroke="{BRICK}" stroke-width="8" stroke-dasharray="18 12"/>')
    label(c, sh, sh.t0 if t is None else t, need_lbl, x + 300, y - h + 60, "red", 40)
    if t_have is not None:
        bar_grow(c, sh, x, y - 14, w - 36, (h - 120) * frac, col, t_have, 1.2)
        if have_lbl:
            c.handwrite(sh, t_have + 0.8, have_lbl, x + 260, y - 14 - (h - 120) * frac, 76, INK, anchor="middle")


# ================================================================ 0.0 "At the start of this decade, beIN Sports was paying French football €332 million a year just for the right to show two matches a week."
def hook_office(c, sh, t0, t1):
    """The LFP president's office, 2020: beIN's man pays €332m and leaves with a small box of two matches a week."""
    office(sh, "lfp", ("EARLY", "2020s", LFP_B))
    lb = char(c, sh, 520, 1010, 1.15, LEAGUE_PRES, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=1)
    sh.add(desk(760, 1000, 640))
    b = char(c, sh, 1640, 1010, 1.15, BEIN_EXEC, face=-1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=2)
    te = W(c, "beIN Sports was", t0) - 0.4
    b.enter(te, "right", 0.6, dist=700)
    c.item(sh, plate("bein", 46), 1640, 470, 1, te + 0.3, "pop")
    tp = W(c, "was paying French", t0) - 0.1
    b.pose(tp, "present")
    cheque_eur(c, sh, tp + 0.2, "FRENCH FOOTBALL", "€332m", 940, 760, memo="A YEAR", header="beIN SPORTS", s=0.42,
               write_t=W(c, "€332 million", t0) - 0.2, w=1100)
    tb = W(c, "two matches a week.", t0) - 0.5
    bx = c.item(sh, rights_box("2 MATCHES A WEEK", 300, 190), 700, 830, 0.9, W(c, "just for the right", t0) - 0.2, "pop")
    lb.pose(tb - 0.2, "present")
    c.tween(bx, tb, 0.9, "translate(0 0) scale(0.9)", "translate(760 40) scale(0.9)", "power2.inOut")
    b.pose(tb + 0.8, "hold")


# 8.3 "In December 2026, that exact same broadcaster came back and bought the entire league."
def hook_whole(c, sh, t0, t1):
    office(sh, "lfp", ("DECEMBER", "2026", BEIN_P))
    sh.add(window(1500, 360, 460, 330, snow=True))
    lb = char(c, sh, 520, 1010, 1.15, LEAGUE_PRES, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=3)
    b = char(c, sh, 1640, 1010, 1.15, BEIN_EXEC, face=-1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=4)
    tc = W(c, "came back", t0) - 0.3
    b.enter(tc, "right", 0.6, dist=700)
    c.item(sh, plate("bein", 46), 1640, 470, 1, tc + 0.3, "pop")
    tw = W(c, "bought the entire league.", t0) - 0.4
    crate = (f'<rect x="-330" y="-400" width="660" height="400" rx="16" fill="{L1_N}" {p.S}/>'
             f'<rect x="-14" y="-400" width="28" height="400" fill="{MUSTARD}" {p.S} stroke-width="3"/>'
             f'<rect x="-160" y="-330" width="320" height="170" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>'
             f'<g transform="translate(0 -245)">{ligue1_logo(120)}</g>' + p._t("THE WHOLE LEAGUE", 0, -70, 40, WHITE))
    c.item(sh, crate, 1060, 1000, 0.85, tw, "drop", sfx="thud")
    lb.pose(tw + 0.5, "present")
    b.pose(tw + 0.7, "celebrate")


# 13.4 "Every match, every derby, every single weekend for five full seasons, for an average of about €300 million a year."
def hook_screens(c, sh, t0, t1):
    """beIN's control room: a wall of screens lights up match by match, then five seasons, then the price."""
    sh.add(Y.control_room(12))
    sh.surface = "dark"
    # each screen starts dark and switches on with the words
    on = [W(c, "Every match,", t0) - 0.2 + k * 0.05 for k in range(4)] + [W(c, "every derby,", t0) - 0.2 + k * 0.05 for k in range(4)] \
        + [W(c, "every single weekend", t0) - 0.2 + k * 0.05 for k in range(4)]
    for k in range(12):
        x, y = 260 + (k % 4) * 360, 90 + (k // 4) * 220
        i = c.item(sh, f'<rect x="0" y="0" width="320" height="190" rx="10" fill="#22282C"/>', x, y, 1, None)
        c.hide(i, on[k], 0.15)
    op = char(c, sh, 960, 1010, 0.9, BEIN_EXEC, face=0, pose="hold", mouth="grin", t0=t0, t1=t1, seed=5)
    ts = W(c, "five full seasons,", t0) - 0.2
    for k in range(5):
        c.item(sh, year_card(f"{27 + k}–{28 + k}", 170, 130, BEIN_P).replace(">YEAR<", ">SEASON<"), 400 + k * 280, 990, 0.8, ts + k * 0.12, "up")
    c.handwrite(sh, W(c, "about €300 million", t0) - 0.2, "~€300m a year", 1500, 900, 64, CREAM, anchor="middle", surface="dark")


# 21.3 "To put it simply, beIN is now paying less for the whole of Ligue 1 than it used to pay for a fifth of it."
def hook_pizza(c, sh, t0, t1):
    """The same diner, two meals: in 2020 one slice cost €332m; in 2026 the whole pie costs €300m."""
    room(sh, wall="#EADBC0", floor="#B98F62")
    sh.add(f'<line x1="960" y1="0" x2="960" y2="1080" {p.S} stroke-width="8"/>')
    for side, (x, cal_, frac, price, tk) in enumerate(((480, ("THEN", "2020"), 0.2, "€332m", W(c, "a fifth of it.", t0) - 0.5),
                                                       (1440, ("NOW", "2027–32"), 1.0, "€300m", W(c, "the whole of", t0) - 0.3))):
        sh.add(wall_calendar(cal_[0], cal_[1], x - 300, 210, 0.45, BEIN_P))
        sh.add(f'<rect x="{x - 300}" y="760" width="600" height="30" rx="6" fill="{CREAM}" {p.S}/><rect x="{x - 260}" y="790" width="40" height="290" fill="{DARKWOOD}"/><rect x="{x + 220}" y="790" width="40" height="290" fill="{DARKWOOD}"/>')
        d = char(c, sh, x + 120, 1010, 1.0, BEIN_EXEC, face=-1, pose="hold", mouth="grin" if side else "smile", t0=t0, t1=t1, seed=6 + side)
        pie = (f'<ellipse cx="0" cy="0" rx="170" ry="70" fill="#E9C46A" {p.S} stroke-width="6"/><g transform="scale(1 0.42)">'
               + (f'<path d="M0 0 L0 -150 A150 150 0 0 1 143 -46 Z" fill="#E07A5F" {p.S} stroke-width="5"/>' if frac < 1
                  else f'<circle r="150" fill="#E07A5F" {p.S} stroke-width="5"/>') + '</g>' + f'<g transform="translate(0 -6) scale(0.5)">{ligue1_logo(80)}</g>')
        c.item(sh, pie, x - 100, 740, 1, tk, "pop")
        bill = f'<rect x="-90" y="-60" width="180" height="120" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t("BILL", 0, -24, 26, INK2)
        c.item(sh, bill, x - 200, 520, 1, tk + 0.3, "pop", rot=-6)
        c.handwrite(sh, tk + 0.6, price, x - 200, 560, 50, BRICK if side == 0 else INK, anchor="middle", surface="cream",
                    box=(x - 280, 500, x - 120, 580))
        label(c, sh, tk + 0.2, "A FIFTH" if side == 0 else "THE WHOLE LEAGUE", x - 100, 640, "tag", 30)


# 27.9 "And the story gets even stranger when you look at who's signing the cheque."
def hook_signer(c, sh, t0, t1):
    """Close on a hand signing beIN's cheque; the signer is in shadow (revealed in the next shot)."""
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#3B2F2A"/>')
    sh.surface = "dark"
    sh.add(f'<path d="M560 0 L1360 0 L1700 1080 L220 1080 Z" fill="{MUSTARD}" opacity=".18"/>')
    shadow = char(c, sh, 960, 1150, 2.0, dict(NASSER, shirt="#2A2420", jacket="#2A2420", tie="#2A2420", hair_color="#1A1512", pin=None), face=0, pose="rest",
                  mouth="flat", t0=t0, t1=t1, seed=8)                     # the signer, in shadow behind his cheque
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#3B2F2A" opacity=".5"/>')
    c.item(sh, X.cheque("LIGUE 1", 1100, 440, "", "beIN MEDIA GROUP", cur="€"), 960, 760, 0.95, None)
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#3B2F2A" opacity="0"/>')
    pen = (f'<g transform="rotate(30)"><rect x="-16" y="-200" width="32" height="240" rx="10" fill="#22282C" {p.S} stroke-width="4"/>'
           f'<path d="M-16 40 L0 90 L16 40 Z" fill="{MUSTARD}" {p.S} stroke-width="3"/></g>')
    tw = W(c, "who’s signing", t0) - 0.3
    i = c.item(sh, pen, 1150, 820, 1, tw, "pop")
    c.tween(i, tw + 0.3, 1.0, "translate(0 0) scale(1)", "translate(170 -10) scale(1)", "sine.inOut")
    c.item(sh, p.question(110), 1560, 300, 1, W(c, "the cheque.", t0) - 0.3, "pop")


# 32.0 "The chairman of beIN Media Group is Nasser al-Khelaïfi, who also happens to be the president of Paris Saint-Germain."
def hook_nasser(c, sh, t0, t1):
    """His desk carries two nameplates: chairman of beIN Media Group, president of Paris Saint-Germain."""
    office(sh, None, None)
    sh.add(wall_plaque(plate("bein", 54), 300, 260, 300, 130))
    sh.add(wall_plaque(f'<g transform="scale(0.8)">{crest("psg", 120, "PSG")}</g>', 660, 260, 180, 150))
    n = char(c, sh, 960, 900, 1.15, NASSER, face=0, pose="rest", mouth="smile", t0=t0, t1=t1, seed=9)
    sh.add(desk(960, 1080, 1100))
    tn = W(c, "Nasser al-Khelaïfi,", t0) - 0.3
    ph(c, sh, tn, "khelaifi", "NASSER AL-KHELAÏFI", 1420, 520, 340, rot=4, out=W(c, "who also happens", t0) - 0.15)
    sh.add(nameplate("CHAIRMAN · beIN MEDIA GROUP", 720, 916, BEIN_P, 460))
    tp = W(c, "Paris Saint-Germain.", t0) - 0.4
    c.item(sh, nameplate("PRESIDENT · PARIS SAINT-GERMAIN", 1220, 916, "#1E2F5C", 500), 0, 0, 1, tp, "fade")
    n.pose(tp + 0.2, "present")


# 39.4 "Now, the new deal might provide some much-needed financial security."
def hook_umbrella(c, sh, t0, t1):
    bg(sh, "sky", sky="#AEBFC0")
    rain(c, sh, t0, 50, 4)
    for k, x in enumerate((620, 820, 1100, 1300)):
        ch = char(c, sh, x, 1010, 0.85, [CLUB_PRES, CLUB_PRES2][k % 2], face=0, pose="cross", mouth="frown", t0=t0, t1=t1, seed=10 + k)
        ch.mouth(W(c, "financial security.", t0), "smile")
    tu = W(c, "financial security.", t0) - 0.6
    b = char(c, sh, 960, 1010, 0.95, BEIN_EXEC, face=0, pose="fistup", mouth="grin", t0=t0, t1=t1, seed=14)
    hx, hy = hand_xy(960, 1010, 0.95, "fistup", "R")
    c.item(sh, Y.umbrella(BEIN_P), hx, 470, 1.9, tu, "pop")
    c.item(sh, plate("bein", 40), hx, 330, 1, tu + 0.3, "pop")


# 43.4 "But how did a league that once commanded offers worth more than a billion euros a year end up here?"
def hook_stairs(c, sh, t0, t1):
    """The league's man walks down a staircase from the €1bn landing to a €300m step."""
    bg(sh, "paper")
    steps = "".join(f'<rect x="{240 + k * 300}" y="{220 + k * 150}" width="{1680 - k * 300}" height="150" fill="{["#7FA6A0", "#9DB9B3", "#BCCFC9", "#D9E3DE", "#E9EFEB"][k]}" {p.S} stroke-width="5"/>'
                    for k in range(5))
    sh.add(steps)
    c.handwrite(sh, W(c, "more than a billion", t0) - 0.2, "€1bn+", 400, 300, 64, MONEY, anchor="middle")
    lg = char(c, sh, 360, 220, 0.75, LEAGUE_EXEC, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=15)
    td = W(c, "end up here?", t0) - 1.6
    for k in range(4):
        lg.move(td + k * 0.4, 0.38, x=360 + (k + 1) * 300, y=220 + (k + 1) * 150)
    lg.mouth(td + 1.6, "o")
    c.handwrite(sh, td + 1.7, "€300m", 1700, 740, 64, BRICK, anchor="middle")
    c.item(sh, p.question(100), 1380, 520, 1, td + 1.8, "pop")


# 49.7 "Well, it took five rather expensive decisions."
def hook_board(c, sh, t0, t1):
    """The host's investigation board: five case folders pinned up, threads between them."""
    corkboard(sh)
    xs = [(300, 300), (760, 420), (1220, 300), (520, 760), (1100, 760)]
    tf = W(c, "five rather", t0) - 0.4
    for k, (x, y) in enumerate(xs):
        c.item(sh, dossier(f"DECISION {k + 1}", [MUSTARD, SKY, "#7FA6A0", MUSTARD, SKY][k], 300, 220), x, y, 1, tf + k * 0.15, "drop", rot=(k % 2 * 2 - 1) * 3)
        c.item(sh, f'<circle r="12" fill="{BRICK}" {p.S} stroke-width="3"/>', x, y - 100, 1, tf + k * 0.15 + 0.4, "pop")
    for (a, b) in ((0, 1), (1, 2), (1, 3), (3, 4)):
        c.item(sh, thread(xs[a][0], xs[a][1] - 100, xs[b][0], xs[b][1] - 100), 0, 0, 1, W(c, "expensive decisions.", t0) - 0.2 + a * 0.1, "fade")
    h = char(c, sh, 1640, 1010, 1.1, HOST, face=-1, pose="point", mouth="smile", t0=t0, t1=t1, seed=16)
    for k in range(5):
        c.item(sh, price_tag("€€€", 140, BRICK, WHITE), xs[k][0] + 110, xs[k][1] + 80, 0.6, W(c, "expensive decisions.", t0) + k * 0.08, "pop", rot=-10)


# 52.6 "And one of them gave an investment fund a stake in French football that could outlast just about everybody watching this video."
def hook_cinema(c, sh, t0, t1):
    """A cinema audience watching this film; a fund's man in the front row holds his slice of French football — and
    stays in his seat while the clock on the wall spins and the audience grows old and leaves."""
    room(sh, wall="#2A2230", floor="#3B2F3A", horizon=1000, skirting=False)     # we are the screen they watch
    sh.surface = "dark"
    sh.add(f'<path d="M0 0 L1920 0 L1920 420 Q960 300 0 420 Z" fill="#5A2A3A" opacity=".6"/>')
    clock = c.item(sh, p.clock(70), 1740, 140, 1, None)
    sh.add(chairs_row(1060, [380 + k * 240 for k in range(6)], "#5A2A3A", 1.6))
    viewers = []
    for k in range(6):
        v = char(c, sh, 380 + k * 240, 1080, 0.85, FANS6[k % 5], face=0, pose="rest", mouth="smile", t0=t0, t1=t1, seed=20 + k)
        viewers.append(v)
    sh.add(f'<rect x="0" y="930" width="1920" height="150" fill="#2A2230"/>' + "".join(f'<rect x="{300 + k * 240}" y="920" width="160" height="40" rx="10" fill="#7A2F45" {p.S} stroke-width="4"/>' for k in range(6)))
    tf = W(c, "an investment fund", t0) - 0.3
    cv = char(c, sh, 1420, 1080, 0.95, CVC_EXEC, face=0, pose="hold", mouth="grin", t0=t0, t1=t1, seed=30)
    cv.enter(tf, "pop")
    slice_ = f'<path d="M0 0 L0 -90 A90 90 0 0 1 64 -63 Z" fill="{CVC_G}" {p.S} stroke-width="5"/>'
    c.item(sh, slice_, 1500, 930, 1, W(c, "a stake in French", t0) - 0.2, "pop")
    to = W(c, "could outlast", t0) - 0.2
    hand = f'<line x1="0" y1="0" x2="0" y2="-56" stroke="{BRICK}" stroke-width="8" stroke-linecap="round"/>'
    hi = c.item(sh, hand, 1740, 140, 1, to, "pop")
    c.tween(hi, to, 2.4, "translate(0 0) rotate(0) scale(1)", "translate(0 0) rotate(1440) scale(1)", "none")
    for k, v in enumerate(viewers):
        if k != 4:
            v.walk(to + 0.6 + k * 0.25, to + 1.8 + k * 0.25, -300 if k < 3 else 2200)


# ================================================================ PART 2
# "For almost forty years, French football had one very rich friend: Canal Plus."
def friend_walk(c, sh, t0, t1):
    """The league and Canal walk the Paris street together for decades; Canal pays at every café."""
    sh.add(paris_street())
    sh.surface = "sky"
    lg = char(c, sh, 360, 1010, 1.0, LEAGUE_EXEC, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=40)
    cx = char(c, sh, 520, 1010, 1.0, CANAL_EXEC, face=1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=41)
    tw = t0 + 0.3
    lg.walk(tw, t1 - 0.4, 1060)
    cx.walk(tw, t1 - 0.4, 1220)
    c.item(sh, plate("canal", 40), 1220, 540, 1, W(c, "Canal Plus.", t0) - 0.3, "pop")
    label(c, sh, W(c, "forty years,", t0) - 0.3, "ALMOST 40 YEARS", 960, 150, "pill", 44)
    c.item(sh, money_pile(3), 1500, 980, 0.5, W(c, "very rich friend:", t0) - 0.2, "pop")


# "The broadcaster had been showing the league since 1984, and before the 2018 auction, the French domestic rights market was worth hundreds of millions of euros a year."
def friend_1984(c, sh, t0, t1):
    """A 1984 living room: a family in front of the Canal set; money flows back from the TV to the league."""
    room(sh, wall="#D9B98A", floor="#8E6A48")
    sh.add(wall_calendar("SINCE", "1984", 300, 260, 0.6, CANAL))
    c.item(sh, Y.tv90s(plate("canal", 56)), 1380, 700, 1.1, None)
    c.item(sh, couch(600), 620, 1010, 0.9, None)
    for k, look in enumerate((FR_FAN, FR_FAN2, FR_FAN3)):
        char(c, sh, 460 + k * 160, 980, 0.75 + (k == 2) * -0.1, look, face=1, pose="celebrate" if k == 0 else "rest", mouth="grin", t0=t0, t1=t1, seed=45 + k)
    tm = W(c, "rights market", t0) - 0.3
    for k in range(4):
        i = c.item(sh, p.money_bag("€"), 1380, 560, 0.5, tm + k * 0.2, "pop")
        c.tween(i, tm + 0.2 + k * 0.2, 1.0, "translate(0 0) scale(0.5)", f"translate({200 + k * 40} {-320}) scale(0.5)", "power2.out")
    c.handwrite(sh, W(c, "hundreds of millions", t0) - 0.3, "€ hundreds of millions a year", 1300, 160, 58, INK, anchor="middle")
    label(c, sh, W(c, "the 2018 auction,", t0) - 0.3, "BEFORE 2018", 1300, 260, "tag", 34)


# "Ligue 1 never had the Premier League's global audience. What it had was Canal Plus."
def friend_world(c, sh, t0, t1):
    """The map: England's signal reaches the whole world; France's goes to one tower — Canal's."""
    pts = europe_map(c, sh, keys=("United Kingdom", "France"), box=[[-12, 38], [14, 58]])
    lon = pts["london"]
    tp = W(c, "Premier League’s global", t0) - 0.2
    for k in range(9):
        a = -2.6 + k * 0.34
        r = 620
        for lim, comp in ((lon[1] - 70, -math.sin(a)), (1010 - lon[1], math.sin(a)), (lon[0] - 70, -math.cos(a)), (1850 - lon[0], math.cos(a))):
            if comp > 0.01:
                r = min(r, lim / comp)
        c.item(sh, f'<path d="M0 0 L{r * math.cos(a):.0f} {r * math.sin(a):.0f}" stroke="{BRICK}" stroke-width="6" stroke-dasharray="14 10" fill="none"/>'
               f'<circle cx="{r * math.cos(a):.0f}" cy="{r * math.sin(a):.0f}" r="16" fill="{BRICK}" {p.S} stroke-width="4"/>', lon[0], lon[1], 1, tp + k * 0.06, "grow")
    c.item(sh, badge("premierleague", 56, "PREMIER LEAGUE"), lon[0] - 40, lon[1] - 110, 1, tp, "pop")
    par = pts["paris"]
    tc = W(c, "What it had", t0) - 0.2
    tower = f'<path d="M-40 0 L0 -220 L40 0 Z" fill="#22282C" {p.S}/>' + "".join(f'<path d="M-{30 + k * 22} -{200 + k * 10} Q0 -{250 + k * 26} {30 + k * 22} -{200 + k * 10}" fill="none" stroke="{MUSTARD}" stroke-width="6"/>' for k in range(3))
    c.item(sh, tower, par[0], par[1] + 40, 1, tc, "up")
    c.item(sh, plate("canal", 50), par[0] + 160, par[1] - 160, 1, tc + 0.4, "pop")


# "Then, in May 2018, the league opened a new broadcasting auction, and a complete newcomer blew everyone away."
def auction18(c, sh, t0, t1):
    """The 2018 auction: the room full of bidders; the doors burst open; a newcomer's paddle; jaws drop."""
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2018", ("MAY", "2018", LFP_B))
    sh.add(chairs_row(1080, [300 + k * 260 for k in range(4)], "#3B4650", 1.0))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="present", mouth="smile", t0=t0, t1=t1, seed=50)
    lectern(sh)
    gav = c.item(sh, f'<g transform="rotate(-20)"><rect x="-50" y="-22" width="100" height="44" rx="8" fill="{DARKWOOD}" {p.S} stroke-width="4"/><rect x="-6" y="20" width="12" height="80" fill="{DARKWOOD}"/></g>',
                 1080, 430, 1, None)
    bidders = []
    for k, (look, key) in enumerate(((CANAL_EXEC, "canal"), (BEIN_EXEC, "bein"), (CLUB_PRES2, None), (AMAZON_EXEC, None))):
        x = 300 + k * 260
        b = char(c, sh, x, 1010, 0.95, look, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=51 + k)
        bidders.append(b)
        if key:
            c.item(sh, plate(key, 36), x, 560, 1, None)
    to = W(c, "opened a new", t0) - 0.2
    for k, b in enumerate(bidders[:2]):
        b.pose(to + 0.3 + k * 0.3, "holdup")
    # the doors (right wall) burst open
    sh.add(f'<rect x="1700" y="300" width="200" height="460" fill="#22282C" {p.S}/>')
    tn = W(c, "a complete newcomer", t0) - 0.3
    dL = c.item(sh, f'<rect x="0" y="0" width="100" height="460" fill="{DARKWOOD}" {p.S}/>', 1700, 300, 1, None)
    c.tween(dL, tn, 0.25, "translate(0 0) scale(1)", "translate(0 0) scale(0.15 1)", "power3.out")
    n = char(c, sh, 1780, 1010, 1.0, MEDIAPRO_EXEC, face=-1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=60)
    n.enter(tn + 0.1, "right", 0.5, dist=300)
    n.walk(tn + 0.6, tn + 1.4, 1560)
    tb = W(c, "blew everyone away.", t0) - 0.5
    n.pose(tb, "holdup")
    c.item(sh, paddle("€€€", MEDIAPRO_R, WHITE, 90), 1640, 520, 1.1, tb + 0.1, "pop", sfx="pop")
    for b in bidders:
        b.mouth(tb + 0.3, "o")


# "Mediapro, a Spanish-Chinese media group that had never operated a television channel in France, agreed to pay €780 million a year for most of the matches, while beIN took another package for €332 million."
def auction18_bids(c, sh, t0, t1):
    """The same room, the bids chalked up: Mediapro €780m a year, beIN €332m; the newcomer's flags on his lapel."""
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2018", ("MAY", "2018", LFP_B))
    sh.add(chairs_row(1080, [300, 560, 820], "#3B4650", 1.0))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=1, pose="point", mouth="smile", t0=t0, t1=t1, seed=50)
    lectern(sh)
    n = char(c, sh, 1560, 1010, 1.0, MEDIAPRO_EXEC, face=-1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=60)
    c.item(sh, paddle("€€€", MEDIAPRO_R, WHITE, 90), 1640, 640, 1.0, None)
    c.item(sh, plate("mediapro", 44), 1380, 620, 1, t0 + 0.1, "pop")
    ts = W(c, "Spanish-Chinese", t0) - 0.2
    c.item(sh, Y.flag_es(80, 54), 1500, 700, 1, ts, "pop")
    c.item(sh, flag_cn(80, 54), 1600, 700, 1, ts + 0.15, "pop")
    tn = W(c, "had never operated", t0) - 0.2
    bub = (f'<rect x="-190" y="-120" width="380" height="240" rx="40" fill="{WHITE}" {p.S} stroke-width="5"/>'
           f'<path d="M120 110 L170 170 L60 116 Z" fill="{WHITE}" {p.S} stroke-width="5"/>'
           + f'<g transform="translate(0 -10) scale(0.5)">{tvset("", 300, 190, True)}</g>' + p._t("NONE IN FRANCE", 0, 96, 24, BRICK))
    c.item(sh, bub, 1300, 360, 1, tn, "pop")
    chalk(c, sh, W(c, "€780 million a year", t0) - 0.3, "€780m", 1610, 330, 74)
    label(c, sh, W(c, "most of the matches,", t0) - 0.3, "MEDIAPRO · MOST MATCHES", 1610, 580, "tag", 22)
    b = char(c, sh, 560, 1010, 0.95, BEIN_EXEC, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=52)
    c.item(sh, plate("bein", 36), 560, 560, 1, None)
    tb = W(c, "while beIN took", t0) - 0.2
    b.pose(tb, "holdup")
    chalk(c, sh, W(c, "for €332 million.", t0) - 0.2, "€332m", 1610, 420, 60)


# "Between those two deals alone, French football had secured more than €1.1 billion a year."
def haul(c, sh, t0, t1):
    """Club presidents pop champagne around the two sacks of money; the total chalked on the board."""
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2018", ("MAY", "2018", LFP_B))
    lectern(sh)
    for k, x in enumerate((420, 700, 1220, 1500)):
        char(c, sh, x, 1010, 0.95, [CLUB_PRES, CLUB_PRES2, LEAGUE_EXEC, CLUB_PRES][k], face=1 if x < 960 else -1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=70 + k)
    for k, (key, n) in enumerate((("mediapro", 7), ("bein", 3))):
        c.item(sh, money_pile(n), 860 + k * 240, 1000, 0.8, t0 + 0.2 + k * 0.2, "drop")
    c.item(sh, p.firework(110, MUSTARD), 560, 300, 1, W(c, "had secured", t0) - 0.2, "pop")
    chalk(c, sh, W(c, "more than €1.1 billion", t0) - 0.3, "€1.1bn+", 1610, 360, 80)
    label(c, sh, W(c, "a year.", t0) - 0.2, "A YEAR", 1610, 470, "pill", 32)


# "And the timing seemed perfect. Kylian Mbappé was 19, Neymar had arrived at PSG the summer before, and France was just weeks away from winning the World Cup."
def timing_parc(c, sh, t0, t1):
    """Outside the Parc: the stars on the stadium's poster wall (real photos); then the World Cup fireworks."""
    stadium_ext(sh, night=True)
    sh.add(f'<rect x="200" y="120" width="1080" height="560" rx="16" fill="#1E2F5C" {p.S}/>')
    tm = W(c, "Kylian Mbappé", t0) - 0.3
    ph(c, sh, tm, "mbappe", "KYLIAN MBAPPÉ, PSG, 2018", 470, 380, 440, rot=-3, head=(500, 122), frac=0.3, force=True)
    c.item(sh, f'<circle r="56" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p._t("19", 0, 20, 54, INK), 150, 300, 1, W(c, "was 19,", t0) - 0.2, "pop")
    tn = W(c, "Neymar had arrived", t0) - 0.3
    ph(c, sh, tn, "neymar", "NEYMAR, PSG, 2018", 1010, 400, 440, rot=2, head=(468, 92), frac=0.3, force=True)
    tw = W(c, "winning the World Cup.", t0) - 0.6
    for k in range(3):
        c.item(sh, p.firework(90 + k * 20, [MUSTARD, BRICK, SKY][k]), 1450 + k * 160, 200 + (k % 2) * 120, 1, tw + k * 0.15, "pop")
    for k in range(3):
        char(c, sh, 1440 + k * 160, 1010, 0.8, dict(FR_FAN, scarf=[BRICK, WHITE, "#22385E"][k]), face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=80 + k).enter(W(c, "and France", t0) - 0.2 + k * 0.1, "pop")
    c.item(sh, Y.trophy("big", MUSTARD), 1600, 600, 0.6, tw + 0.3, "drop")


# "Now, there's nothing inherently wrong with accepting a higher bid. The question is whether the person making that bid can actually afford it."
def sold_moths(c, sh, t0, t1):
    """SOLD: the gavel comes down for the highest bid; then the newcomer opens his wallet — moths fly out."""
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2018", ("MAY", "2018", LFP_B))
    sh.add(chairs_row(1080, [300, 560, 820], "#3B4650", 1.0))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="rest", mouth="grin", t0=t0, t1=t1, seed=50)
    lectern(sh)
    tg = W(c, "a higher bid.", t0) - 0.5
    g = c.item(sh, f'<g transform="rotate(-20)"><rect x="-50" y="-22" width="100" height="44" rx="8" fill="{DARKWOOD}" {p.S} stroke-width="4"/><rect x="-6" y="20" width="12" height="80" fill="{DARKWOOD}"/></g>', 1060, 380, 1, None)
    c.tween(g, tg, 0.2, "translate(0 0) scale(1)", "translate(-20 60) scale(1)", "power3.in", repeat=1, yoyo=True)
    c.sfx_at(tg + 0.2, "thud")
    label(c, sh, tg + 0.2, "SOLD", 1260, 440, "red", 50)
    n = char(c, sh, 1500, 1010, 1.1, MEDIAPRO_EXEC, face=-1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=60)
    tq = W(c, "The question is", t0) - 0.1
    n.pose(tq, "hold")
    wallet = (f'<rect x="-110" y="-60" width="220" height="120" rx="16" fill="{WOOD}" {p.S}/><rect x="30" y="-20" width="80" height="40" rx="10" fill="#8E6A48" {p.S} stroke-width="4"/>')
    wx, wy = hand_xy(1500, 1010, 1.1, "hold", "R")
    c.item(sh, wallet, wx - 30, wy - 20, 0.8, tq + 0.2, "pop")
    ta = W(c, "actually afford it.", t0) - 0.6
    moth = f'<path d="M0 0 C-20 -24 -40 -6 0 0 C40 -6 20 -24 0 0 Z" fill="#9AA3A8" {p.S} stroke-width="3"/>'
    for k in range(3):
        i = c.item(sh, moth, wx - 30, wy - 40, 1, ta + k * 0.18, "pop")
        c.tween(i, ta + k * 0.18, 1.2, "translate(0 0) scale(1)", f"translate({(k - 1) * 120} {-260 - k * 40}) scale(1)", "sine.out")
    n.mouth(ta + 0.3, "o")


# "Mediapro planned to earn the money back through its own subscription channel, Téléfoot."
def telefoot_launch(c, sh, t0, t1):
    """Mediapro opens its own channel: the curtain falls away from the Téléfoot studio sign."""
    tv_studio(sh, "telefoot")
    sh.add(studio_camera(300, 1080, 0.9, 1) + studio_camera(1640, 1080, 0.9, -1))
    m = char(c, sh, 760, 1010, 1.1, MEDIAPRO_EXEC, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=90)
    curtain = f'<rect x="0" y="0" width="820" height="400" fill="{BRICK}" {p.S}/>' + "".join(f'<line x1="{40 + k * 80}" y1="0" x2="{40 + k * 80}" y2="400" stroke="#8E2A35" stroke-width="10"/>' for k in range(10))
    cu = c.item(sh, curtain, 550, 170, 1, None)
    tt = W(c, "subscription channel,", t0) - 0.3
    c.tween(cu, tt, 0.6, "translate(0 0) scale(1)", "translate(0 -480) scale(1)", "power2.in")
    c.hide(cu, tt + 0.6, 0.05)
    te = W(c, "earn the money back", t0) - 0.2
    for k in range(4):
        i = c.item(sh, p.euro_coin(30), 1500, 760, 1, te + k * 0.15, "pop")
        c.tween(i, te + 0.2 + k * 0.15, 0.9, "translate(0 0) scale(1)", f"translate({-600 + k * 30} {-120}) scale(1)", "power2.inOut")


# "According to a subsequent French Senate investigation, the economics required roughly 2.8 million paying subscribers just to cover the cost of its Ligue 1 rights."
def senate_math(c, sh, t0, t1):
    """At the Senate: the investigation's sum on the hearing room's screen — 2.8 million subscribers needed."""
    screen = "".join(f'<g transform="translate({-200 + (k % 10) * 44} {-80 + (k // 10) * 50})"><circle cy="-14" r="10" fill="{FACE}" stroke="{INK}" stroke-width="3"/>'
                     f'<path d="M-15 8 Q0 -14 15 8 Z" fill="{SKY}" stroke="{INK}" stroke-width="3"/></g>' for k in range(40))
    senate(sh, screen)
    s = senators(c, sh, t0, t1, 7, 520)
    tr = W(c, "roughly 2.8 million", t0) - 0.3
    label(c, sh, tr, "2.8 MILLION SUBSCRIBERS NEEDED", 960, 450, "red", 34)
    c.item(sh, dossier("SENATE INVESTIGATION", "#7FA6A0", 420, 230), 960, 900, 0.9, t0 + 0.1, "drop")
    tc = W(c, "cover the cost", t0) - 0.2
    c.item(sh, price_tag("THE RIGHTS", None, MEDIAPRO_R, WHITE), 1500, 860, 0.9, tc, "pop", rot=-6)
    s[3].pose(tr + 0.2, "point")


# "And that's before considering the other expenses involved in running a television channel."
def telefoot_costs(c, sh, t0, t1):
    """Téléfoot's studio running: crew, presenters, lights — a price tag pops on each."""
    tv_studio(sh, "telefoot")
    for k, (look, x) in enumerate(((CLUB_PRES2, 760), (FR_FAN3, 1160))):
        char(c, sh, x, 820, 0.8, look, face=0, pose="present" if k == 0 else "rest", mouth="smile", t0=t0, t1=t1, seed=100 + k)
    sh.add(f'<path d="M540 820 L1380 820 L1320 680 L600 680 Z" fill="#E9DFC4" {p.S}/>')
    sh.add(studio_camera(300, 1080, 0.9, 1) + studio_camera(1640, 1080, 0.9, -1))
    te = W(c, "other expenses", t0) - 0.3
    for k, (txt, x, y) in enumerate((("CREWS", 300, 560), ("STUDIO", 960, 130), ("LIGHTS", 420, 130), ("MARKETING", 1560, 560))):
        c.item(sh, price_tag(txt, None, MUSTARD, INK), x, y, 0.8, te + k * 0.2, "pop", rot=(k % 2 * 2 - 1) * 5)


# "It eventually attracted around half a million subscribers."
def half_counter(c, sh, t0, t1):
    """Mediapro's office: the subscriber gauge on the wall stops far below the 2.8m line; the boss slumps."""
    office(sh, "mediapro", None, win_x=1560, plaque_x=320)
    th = W(c, "half a million", t0) - 0.5
    thermo(c, sh, 960, 980, 820, 0.5 / 2.8, None, "2.8m NEEDED", "~0.5m", th, BRICK)
    m = char(c, sh, 1400, 1010, 1.15, MEDIAPRO_EXEC, face=-1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=110)
    m.pose(th + 1.0, "facepalm").mouth(th + 1.0, "frown")
    weed = f'<circle r="34" fill="none" stroke="{WOOD}" stroke-width="6"/><circle r="20" fill="none" stroke="{WOOD}" stroke-width="5"/>'
    i = c.item(sh, weed, 200, 990, 1, th + 1.2, "pop")
    c.tween(i, th + 1.2, 2.0, "translate(0 0) rotate(0) scale(1)", "translate(600 0) rotate(540) scale(1)", "none")


# "So French football's first mistake wasn't necessarily chasing a billion-euro deal. It was placing so much of its financial future in the hands of a broadcaster with an unproven business model."
def mistake1(c, sh, t0, t1):
    """The league hands French football's future (a glass globe) to Mediapro's man, who stands on a wobbling
    stack of crates marked UNPROVEN."""
    bg(sh, "wall")
    c.text(sh, t0 + 0.1, "MISTAKE #1", 960, 130, 80, BRICK, style="card", sfx="pop")
    lb = char(c, sh, 520, 1010, 1.1, LEAGUE_PRES, face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=120)
    tp = W(c, "placing so much", t0) - 0.2
    globe = (f'<circle r="90" fill="#BFD6DA" fill-opacity=".85" {p.S} stroke-width="6"/><g transform="scale(0.55)">{ligue1_logo(110)}</g>'
             f'<path d="M-50 -50 Q-20 -76 10 -70" fill="none" stroke="{WHITE}" stroke-width="8" stroke-linecap="round"/>')
    gx, gy = hand_xy(520, 1010, 1.1, "hold", "R")
    g = c.item(sh, globe, gx + 40, gy - 90, 1, t0 + 0.2, "pop")
    crates = "".join(f'<rect x="{-130 + (k % 2) * 20}" y="{-k * 120 - 120}" width="260" height="120" fill="{WOOD}" {p.S}/>' for k in range(3)) + p._t("UNPROVEN", 0, -170, 40, WHITE)
    cr = c.item(sh, crates, 1300, 1010, 1, None)
    m = char(c, sh, 1300, 650, 0.85, MEDIAPRO_EXEC, face=-1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=121)
    mx, my = hand_xy(1300, 650, 0.85, "hold", "R")
    c.tween(g, tp + 0.3, 1.2, "translate(0 0) scale(1)", f"translate({mx - 40 - gx - 40:.0f} {my - 60 - gy + 90:.0f}) scale(1)", "power2.inOut")
    tu = W(c, "unproven business model.", t0) - 0.5
    c.tween(cr, tu, 0.3, "translate(0 0) rotate(0) scale(1)", "translate(0 0) rotate(3) scale(1)", "sine.inOut", repeat=5, yoyo=True)
    m.mouth(tu, "o")
