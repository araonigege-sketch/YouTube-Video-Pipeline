"""v2 (staged and acted). Parts 3–4 — Covid: Europe's leagues play on behind closed doors while Ligue 1 locks its
gates; the government press conference; Canal and beIN tear up their contracts; the bank loan; the debt chained to
the clubs; Mediapro at the door asking for a discount, refused; the league caught between two phones; Mediapro's
man slipping out before Christmas. Then the resale: beIN's two matches passed to Canal, Amazon's €250m, the studio
flat and the penthouse next door, Canal's fury, the competition authority's courtroom, Labrune at the Senate, the
lost bidding war, Canal walking out, the best customer locked in the shop."""
import math
import random

from common import *  # noqa: F401,F403
from stage import *  # noqa: F401,F403
from sc1 import match_card, KITCOLS, rights_box, NASSER, thermo


def virus(r=70, col="#7FA6A0"):
    spikes = "".join(f'<g transform="rotate({a})"><line x1="0" y1="{-r}" x2="0" y2="{-r - 26}" {p.S} stroke-width="6"/>'
                     f'<circle cy="{-r - 30}" r="11" fill="{BRICK}" {p.S} stroke-width="4"/></g>' for a in range(0, 360, 40))
    return spikes + f'<circle r="{r}" fill="{col}" {p.S} stroke-width="6"/><circle cx="-20" cy="-18" r="12" fill="{CREAM}" opacity=".6"/>'


def contract(title="CONTRACT", w=320, h=420, col=WHITE):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="{col}" {p.S}/>' + p._t(title, 0, -h / 2 + 60, min(34, (w - 40) / (0.66 * max(1, len(title)))), INK)
            + "".join(f'<line x1="{-w / 2 + 34}" y1="{-h / 2 + 110 + k * 46}" x2="{w / 2 - 34 - (k % 3) * 30}" y2="{-h / 2 + 110 + k * 46}" stroke="{INK2}" stroke-width="5" opacity=".35"/>' for k in range(max(1, int((h - 160) / 46))))
            + f'<path d="M{w / 2 - 130} {h / 2 - 50} q20 -30 40 0 t40 0 t40 0" fill="none" stroke="{INK}" stroke-width="4"/>')


def torn_halves(c, sh, t, x, y, title="CONTRACT", w=240, h=320):
    """A contract that tears in two at t: each half falls away and turns."""
    L = f'<clipPath id="cl{c.uid()}"></clipPath>'
    half = lambda side: (f'<rect x="{-w / 2 if side < 0 else 0}" y="{-h / 2}" width="{w / 2}" height="{h}" fill="{WHITE}" {p.S}/>'
                         f'<path d="M0 {-h / 2} l-10 40 l14 40 l-12 40 l12 40 l-14 40 l10 40 l-10 40 l10 40" fill="none" stroke="{INK}" stroke-width="4"/>'
                         + p._t(title[:4] if side < 0 else title[4:], -w / 4 if side < 0 else w / 4, -h / 2 + 50, 26, INK))
    a = c.item(sh, half(-1), x, y, 1, None)
    b = c.item(sh, half(1), x, y, 1, None)
    c.tween(a, t, 0.8, "translate(0 0) rotate(0) scale(1)", "translate(-120 200) rotate(-30) scale(1)", "power2.in")
    c.tween(b, t, 0.8, "translate(0 0) rotate(0) scale(1)", "translate(120 220) rotate(28) scale(1)", "power2.in")
    c.sfx_at(t, "whoosh")


def phone(col="#22282C"):
    return (f'<rect x="-34" y="-60" width="68" height="120" rx="12" fill="{col}" {p.S} stroke-width="4"/>'
            f'<rect x="-24" y="-46" width="48" height="80" rx="4" fill="#BFD8E0"/>')


def ring_marks():
    return "".join(f'<path d="M{50 + k * 16} -30 q12 30 0 60" fill="none" stroke="{BRICK}" stroke-width="5"/>' for k in range(2))


def gavel():
    return (f'<g transform="rotate(-20)"><rect x="-60" y="-26" width="120" height="52" rx="10" fill="{DARKWOOD}" {p.S} stroke-width="4"/>'
            f'<rect x="-7" y="24" width="14" height="100" fill="{DARKWOOD}" {p.S} stroke-width="3"/></g>')


def chip(txt, col=BRICK):
    """A small red chip (owner rule: small marks, no big X stamps)."""
    w = len(txt) * 17 + 50
    return f'<rect x="{-w / 2}" y="-26" width="{w}" height="52" rx="26" fill="{col}" {p.S} stroke-width="4"/>' + p._t(txt, 0, 10, 26, WHITE)


# ================================================================ PART 3
# "Unfortunately, things were about to get considerably worse."
def storm(c, sh, t0, t1):
    stadium_ext(sh)
    sh.add('<rect x="0" y="0" width="1920" height="860" fill="#7E8E94" opacity=".35"/>')
    cloud = (f'<ellipse cx="0" cy="0" rx="300" ry="120" fill="#5E6E76" {p.S}/><ellipse cx="-200" cy="30" rx="180" ry="100" fill="#5E6E76" {p.S}/>'
             f'<ellipse cx="220" cy="30" rx="190" ry="100" fill="#5E6E76" {p.S}/>')
    c.item(sh, cloud, 960, 200, 1.1, t0 + 0.1, "left")
    c.item(sh, cloud, 1500, 260, 0.8, t0 + 0.3, "right")
    c.item(sh, p.bolt(MUSTARD, 1.5), 1060, 480, 1, W(c, "considerably worse.", t0) - 0.3, "pop", sfx="thud")
    rain(c, sh, t0 + 0.4, 46, 9)


# "When Covid brought European football to a halt in 2020, the Premier League, La Liga, Serie A and the Bundesliga eventually found ways to finish their seasons behind closed doors."
def covid_map(c, sh, t0, t1):
    pts = europe_map(c, sh, keys=("United Kingdom", "Spain", "Italy", "Germany", "France"), box=[[-11, 35.5], [19, 57]])
    th = W(c, "to a halt", t0) - 0.4
    for k, (nm, key) in enumerate((("london", "premierleague"), ("madrid", "laliga"), ("milan", "seriea"), ("munich", "bundesliga"), ("paris", "ligue1"))):
        x, y = pts[nm]
        c.item(sh, virus(26), x + 40, y - 40, 1, t0 + 0.2 + k * 0.1, "pop")
        c.item(sh, badge(key, 40, key.upper()), x, y + 50, 1, W(c, ("the Premier League," if k == 0 else "La Liga," if k == 1 else "Serie A" if k == 2 else "the Bundesliga" if k == 3 else "in 2020,"), t0) - 0.2, "pop")
    cal(c, sh, W(c, "in 2020,", t0) - 0.2, "SPRING", "2020", 1720, 200, 0.6, tab=BRICK)
    tf = W(c, "found ways to finish", t0) - 0.2
    for k, nm in enumerate(("london", "madrid", "milan", "munich")):
        x, y = pts[nm]
        c.item(sh, p.tick(46), x - 50, y - 30, 1, tf + k * 0.12, "pop")


# (the same sentence, its end) "...behind closed doors."
def closed_doors(c, sh, t0, t1):
    """Inside an empty stadium: players play on, the stands are bare, a lone TV camera films it."""
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "grass"
    sh.add('<rect x="0" y="300" width="1920" height="300" fill="#C9C0AC"/>')        # the empty stands (no crowd dots)
    sh.add("".join(f'<rect x="{k * 64}" y="{330 + (k % 3) * 80}" width="44" height="30" rx="6" fill="#B8AE98"/>' for k in range(30)))
    for k, (kit, x) in enumerate((("generic_a", 700), ("generic_b", 1100), ("generic_a", 1360))):
        pl = char(c, sh, x, 980, 0.85, C.player(kit, str([9, 4, 10][k])), face=1 if k else -1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=200 + k)
        pl.walk(t0 + 0.2, t1 - 0.2, x + (120 if k != 1 else -120))
    b = c.item(sh, p.football(30), 880, 990, 1, None)
    c.tween(b, t0 + 0.3, 1.6, "translate(0 0) scale(1)", "translate(360 0) scale(1)", "power1.inOut")
    sh.add(studio_camera(200, 1080, 0.8, 1))
    label(c, sh, t0 + 0.3, "BEHIND CLOSED DOORS", 960, 160, "tag", 40)


# "Of Europe's five biggest leagues, only Ligue 1 abandoned its campaign altogether."
def locked_gates(c, sh, t0, t1):
    stadium_ext(sh, gates_locked=True)
    chain = "".join(f'<ellipse cx="{k * 38}" cy="0" rx="22" ry="12" fill="none" stroke="#9AA3A8" stroke-width="7"/>' for k in range(11))
    c.item(sh, chain, 760, 780, 1, t0 + 0.2, "fade")
    c.item(sh, f'<rect x="-40" y="-30" width="80" height="70" rx="10" fill="{MUSTARD}" {p.S} stroke-width="5"/><path d="M-24 -30 Q0 -70 24 -30" fill="none" {p.S} stroke-width="8"/>',
           960, 790, 1, t0 + 0.4, "pop")
    ta = W(c, "abandoned its campaign", t0) - 0.3
    sign = f'<rect x="-190" y="-60" width="380" height="120" rx="12" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t("SEASON ABANDONED", 0, 12, 34, BRICK)
    c.item(sh, sign, 960, 650, 1, ta, "drop")
    g = char(c, sh, 1450, 1010, 0.9, C.worker(), face=-1, pose="rest", mouth="frown", t0=t0, t1=t1, seed=210)
    c.item(sh, badge("ligue1", 50, "LIGUE 1"), 960, 520, 1, t0 + 0.1, "pop")
    leaves = "".join(f'<ellipse cx="{k * 40}" cy="{(k % 2) * 12}" rx="14" ry="7" fill="{WOOD}"/>' for k in range(5))
    i = c.item(sh, leaves, 1200, 1000, 1, t0 + 0.3, "fade")
    c.tween(i, t0 + 0.5, 2.0, "translate(0 0) scale(1)", "translate(-300 0) scale(1)", "power1.out")


# "That decision was shaped by restrictions imposed by the French government, so it would be unfair to blame the league alone."
def gov_presser(c, sh, t0, t1):
    """A government press conference: a minister at the podium under the tricolour, cameras flashing."""
    room(sh, wall="#DCD3C0", floor="#B8AE98", horizon=820)
    sh.add(f'<g transform="translate(560 320) scale(1.2)">{Y.flag_fr(180, 120)}</g><g transform="translate(1360 320) scale(1.2)">{Y.flag_fr(180, 120)}</g>')
    m = char(c, sh, 960, 900, 1.0, SENATOR, face=0, pose="present", mouth="flat", t0=t0, t1=t1, seed=220)
    m.talk(W(c, "restrictions imposed", t0), W(c, "French government,", t0) + 0.6, c.words)
    sh.add(f'<g transform="translate(960 1060)">{X.podium(None)}</g>')
    sh.add(X.camera_crowd(4, 140, 520, 1080))
    tr = W(c, "restrictions imposed", t0) - 0.3
    c.item(sh, dossier("RESTRICTIONS", BRICK, 340, 220), 1500, 640, 0.9, tr, "pop", rot=4)
    tu = W(c, "unfair to blame", t0) - 0.3
    lg = char(c, sh, 300, 1010, 0.85, LEAGUE_EXEC, face=1, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=221)
    lg.enter(tu, "left", 0.5, dist=500)
    c.item(sh, plate("lfp", 36), 300, 560, 1, tu + 0.3, "pop")


# "But the financial consequences were enormous."
def empty_vault(c, sh, t0, t1):
    bank(sh)
    sh.add(f'<rect x="1330" y="310" width="340" height="340" rx="20" fill="#3B4650" {p.S}/>')        # the open vault, empty
    door_ = c.item(sh, f'<circle r="170" fill="#9AA3A8" {p.S} stroke-width="8"/><circle r="120" fill="#B8C0C4" {p.S} stroke-width="6"/>', 1500, 480, 1, None)
    c.tween(door_, t0 + 0.2, 0.8, "translate(0 0) scale(1)", "translate(-260 0) scale(0.35 1)", "power2.inOut")
    lb = char(c, sh, 760, 1010, 1.15, LEAGUE_PRES, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=230)
    lb.pose(t0 + 1.0, "facepalm").mouth(t0 + 1.0, "o")
    c.item(sh, Y.crack_coins(), 1500, 600, 1.4, t0 + 1.0, "pop")


# "Canal Plus and beIN terminated their existing broadcasting contracts, and the league had to take out a government-backed loan worth around €225 million to cover the missing television money."
def tear_up(c, sh, t0, t1):
    office(sh, "lfp", ("SPRING", "2020", BRICK))
    for k, (look, key, x) in enumerate(((CANAL_EXEC, "canal", 520), (BEIN_EXEC, "bein", 1400))):
        ch = char(c, sh, x, 1010, 1.05, look, face=1 if k == 0 else -1, pose="hold", mouth="frown", t0=t0, t1=t1, seed=240 + k)
        c.item(sh, plate(key, 40), x, 520, 1, None)
        hx, hy = hand_xy(x, 1010, 1.05, "hold", "R" if k == 0 else "L")
        torn_halves(c, sh, W(c, "terminated their", t0) + k * 0.3, hx + (70 if k == 0 else -70), hy - 80, "CONTRACT", 200, 260)
    lb = char(c, sh, 960, 1010, 1.0, LEAGUE_PRES, face=0, pose="rest", mouth="o", t0=t0, t1=t1, seed=242)


def loan_bank(c, sh, t0, t1):
    """At the bank: the banker hands over the loan cheque; a government official stamps the guarantee."""
    bank(sh)
    bk = char(c, sh, 420, 900, 0.95, C.official(), face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=250)
    lb = char(c, sh, 1440, 1010, 1.1, LEAGUE_PRES, face=-1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=251)
    tl = W(c, "government-backed loan", t0) - 0.3
    cheque_eur(c, sh, tl, "THE LEAGUE (LFP)", "€225m", 820, 640, memo="LOAN", header="BANK LOAN", s=0.55, write_t=W(c, "around €225 million", t0) - 0.2, w=1100)
    go = char(c, sh, 1060, 900, 0.85, SENATOR, face=-1, pose="point", mouth="flat", t0=t0, t1=t1, seed=252)
    go.enter(tl + 0.2, "right", 0.5, dist=500)
    sh.add(f'<rect x="300" y="760" width="900" height="40" rx="8" fill="{DARKWOOD}" {p.S}/><rect x="330" y="800" width="840" height="280" fill="#8E6A48" {p.S}/>')   # the counter, in front of them
    stamp = f'<rect x="-90" y="-36" width="180" height="72" rx="10" fill="none" stroke="{BRICK}" stroke-width="6"/>' + p._t("STATE-BACKED", 0, 10, 26, BRICK)
    c.item(sh, stamp, 980, 720, 1, tl + 0.9, "stamp", rot=-8)
    tm = W(c, "missing television money.", t0) - 0.5
    c.item(sh, tvset("", 220, 140), 260, 900, 0.8, tm, "pop")
    c.item(sh, p.question(60), 260, 890, 1, tm + 0.3, "pop")


# "The clubs received their money, but French football had effectively replaced broadcasting income with debt."
def chained(c, sh, t0, t1):
    """The presidents leave the bank with their envelopes — each now drags a ball and chain marked DEBT."""
    sh.add(paris_street())
    sh.surface = "sky"
    tr = W(c, "received their money,", t0) - 0.3
    pres = []
    for k in range(4):
        x = 360 + k * 260
        pr = char(c, sh, x, 1010, 0.9, [CLUB_PRES, CLUB_PRES2][k % 2], face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=260 + k)
        pres.append(pr)
        hx, hy = hand_xy(x, 1010, 0.9, "hold", "R")
        c.item(sh, f'<rect x="-50" y="-30" width="100" height="60" rx="6" fill="{CREAM}" {p.S} stroke-width="4"/><path d="M-50 -30 L0 6 L50 -30" fill="none" {p.S} stroke-width="4"/>',
               hx + 20, hy - 30, 0.8, tr + k * 0.1, "pop")
    td = W(c, "with debt.", t0) - 0.4
    for k, pr in enumerate(pres):
        x = 360 + k * 260
        ball = (f'<path d="M0 0 C40 10 60 0 90 10" fill="none" stroke="#5A6A70" stroke-width="6" stroke-dasharray="10 6"/>'
                f'<circle cx="110" cy="10" r="34" fill="#22282C" {p.S} stroke-width="4"/>' + p._t("DEBT", 110, 20, 18, WHITE))
        c.item(sh, ball, x + 10, 1000, 1, td + k * 0.12, "drop", sfx="thud" if k == 0 else None)
        pr.mouth(td + 0.5, "frown")
    label(c, sh, W(c, "replaced broadcasting income", t0) - 0.2, "TV MONEY → DEBT", 1500, 300, "red", 40)


# "Meanwhile, its new broadcasting partner was already asking for a discount."
def knock_discount(c, sh, t0, t1):
    office(sh, "lfp", ("AUTUMN", "2020", BRICK))
    c.item(sh, door(280, 540, INK2, "LFP"), 1600, 1010, 1, None)
    lb = char(c, sh, 520, 1010, 1.1, LEAGUE_PRES, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=270)
    m = char(c, sh, 1300, 1010, 1.1, MEDIAPRO_EXEC, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=271)
    m.enter(t0 + 0.2, "right", 0.5, dist=500)
    c.item(sh, plate("mediapro", 40), 1300, 520, 1, t0 + 0.4, "pop")
    td = W(c, "asking for a discount.", t0) - 0.5
    hx, hy = hand_xy(1300, 1010, 1.1, "hold", "L")
    c.item(sh, price_tag("−% PLEASE?", None, BRICK, WHITE), hx - 40, hy - 60, 0.8, td, "pop", rot=-8)


# "Mediapro wanted the league to renegotiate the first year of its contract, arguing that the pandemic had substantially changed the commercial circumstances."
def negotiate(c, sh, t0, t1):
    """Across the table: Mediapro's man pushes the Year 1 contract back and points at the pandemic on the TV news."""
    office(sh, "lfp", ("AUTUMN", "2020", BRICK))
    lb = char(c, sh, 520, 1010, 1.1, LEAGUE_PRES, face=1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=270)
    m = char(c, sh, 1400, 1010, 1.1, MEDIAPRO_EXEC, face=-1, pose="present", mouth="smile", t0=t0, t1=t1, seed=271)
    sh.add(desk(960, 1080, 1000))
    k_ = c.item(sh, contract("YEAR 1", 220, 160), 1100, 860, 1, t0 + 0.1, "pop")
    c.tween(k_, W(c, "renegotiate the first", t0) - 0.2, 0.8, "translate(0 0) scale(1)", "translate(-260 0) scale(1)", "power2.out")
    m.talk(W(c, "arguing that", t0), W(c, "commercial circumstances.", t0) + 0.8, c.words)
    tp = W(c, "the pandemic had", t0) - 0.3
    c.item(sh, tvset(f'<g transform="scale(0.7)">{virus(60)}</g>', 300, 180), 1500, 360, 0.9, tp, "pop")
    label(c, sh, tp + 0.3, "NEWS", 1500, 230, "red", 28)


# "The league refused."
def refuse(c, sh, t0, t1):
    office(sh, "lfp", ("AUTUMN", "2020", BRICK))
    lb = char(c, sh, 520, 1010, 1.1, LEAGUE_PRES, face=1, pose="cross", mouth="flat", t0=t0, t1=t1, seed=270)
    lb.shake_head(t0 + 0.2, 3)
    m = char(c, sh, 1400, 1010, 1.1, MEDIAPRO_EXEC, face=-1, pose="present", mouth="o", t0=t0, t1=t1, seed=271)
    sh.add(desk(960, 1080, 1000))
    k_ = c.item(sh, contract("YEAR 1", 220, 160), 840, 860, 1, None)
    c.tween(k_, t0 + 0.3, 0.6, "translate(0 0) scale(1)", "translate(300 0) scale(1)", "power2.out")
    c.item(sh, chip("NO DISCOUNT"), 520, 400, 1, t0 + 0.3, "pop")


# "To be fair, accepting a substantial reduction would have created problems with its other broadcasting agreements. But insisting on the original price carried a risk of its own, particularly when the buyer was already struggling."
def two_phones(c, sh, t0, t1):
    """The league president between two phones: beIN and Canal on one (a discount for one means one for us), the
    struggling Mediapro man sweating on the other."""
    office(sh, None, ("AUTUMN", "2020", BRICK))
    lb = char(c, sh, 960, 1010, 1.2, LEAGUE_PRES, face=0, pose="hold", mouth="flat", t0=t0, t1=t1, seed=280)
    lx, ly = hand_xy(960, 1010, 1.2, "hold", "L")
    rx, ry = hand_xy(960, 1010, 1.2, "hold", "R")
    ta = W(c, "accepting a substantial", t0) - 0.3
    c.item(sh, phone(), lx - 60, ly - 90, 1, ta, "pop")
    c.item(sh, ring_marks(), lx - 60, ly - 90, 1, ta + 0.2, "fade")
    to = W(c, "other broadcasting agreements.", t0) - 0.5
    for k, (look, key, x) in enumerate(((BEIN_EXEC, "bein", 260), (CANAL_EXEC, "canal", 500))):
        char(c, sh, x, 760, 0.6, look, face=1, pose="point", mouth="frown", t0=t0, t1=t1, seed=281 + k).enter(to + k * 0.15, "pop")
        c.item(sh, plate(key, 30), x, 460, 1, to + 0.2 + k * 0.15, "pop")
    bub = (f'<rect x="-170" y="-50" width="340" height="100" rx="30" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t("US TOO, THEN?", 0, 12, 30, INK))
    c.item(sh, bub, 380, 260, 1, to + 0.4, "pop")
    ti = W(c, "insisting on the original", t0) - 0.3
    c.item(sh, phone(), rx + 60, ry - 90, 1, ti, "pop")
    c.item(sh, ring_marks(), rx + 60, ry - 90, 1, ti + 0.2, "fade")
    m = char(c, sh, 1560, 760, 0.6, MEDIAPRO_EXEC, face=-1, pose="facepalm", mouth="frown", t0=t0, t1=t1, seed=283)
    m.enter(W(c, "the buyer was", t0) - 0.3, "pop")
    c.item(sh, plate("mediapro", 30), 1560, 460, 1, W(c, "the buyer was", t0), "pop")
    drop = '<path d="M0 0 C-10 16 -10 26 0 30 C10 26 10 16 0 0 Z" fill="#7FB3D5" stroke="#165A5C" stroke-width="3"/>'
    for k in range(3):
        c.item(sh, drop, 1520 + k * 40, 560, 1, W(c, "already struggling.", t0) - 0.3 + k * 0.1, "pop")


# "Mediapro made its first payment in August 2020, missed subsequent instalments and reached an agreement to exit the contract before Christmas."
def exit_xmas(c, sh, t0, t1):
    """The league's letterbox: August's cheque arrives; then nothing; by Christmas Mediapro's man slips out the back
    with his suitcase."""
    office(sh, "lfp", None)
    cal_items = []
    for k, (top, col) in enumerate((("AUGUST", MONEY), ("OCTOBER", INK2), ("DECEMBER", BRICK))):
        tk = [W(c, "first payment", t0) - 0.3, W(c, "missed subsequent", t0) - 0.2, W(c, "before Christmas.", t0) - 0.6][k]
        cal(c, sh, tk, top, "2020", 820, 290, 0.55, tab=col)
    box = (f'<rect x="-110" y="-150" width="220" height="150" rx="10" fill="{BRICK}" {p.S}/><rect x="-70" y="-110" width="140" height="20" rx="6" fill="#22282C"/>'
           + p._t("POST", 0, -40, 28, WHITE))
    c.item(sh, box, 420, 900, 1, None)
    tp = W(c, "first payment", t0) - 0.2
    env = f'<rect x="-60" y="-36" width="120" height="72" rx="6" fill="{CREAM}" {p.S} stroke-width="4"/><path d="M-60 -36 L0 6 L60 -36" fill="none" {p.S} stroke-width="4"/>'
    e = c.item(sh, env, 420, 600, 1, tp, "drop")
    c.tween(e, tp + 0.8, 0.5, "translate(0 0) scale(1)", "translate(0 180) scale(0.6)", "power2.in")
    tm = W(c, "missed subsequent", t0) - 0.1
    c.item(sh, chip("NO PAYMENT"), 420, 640, 1, tm + 0.2, "pop")
    lb = char(c, sh, 700, 1010, 1.0, LEAGUE_PRES, face=-1, pose="think", mouth="frown", t0=t0, t1=t1, seed=290)
    tx = W(c, "exit the contract", t0) - 0.3
    c.item(sh, xmas_tree(260), 1100, 1000, 1, W(c, "before Christmas.", t0) - 0.5, "pop")
    sh.add(window(1500, 360, 460, 330, snow=True))
    m = char(c, sh, 1360, 1010, 1.0, dict(MEDIAPRO_EXEC, scarf=MEDIAPRO_R), face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=291)
    case = c.item(sh, f'<rect x="-60" y="-50" width="120" height="100" rx="12" fill="{WOOD}" {p.S}/><path d="M-26 -50 Q0 -76 26 -50" fill="none" {p.S} stroke-width="6"/>', 1420, 870, 0.8, tx, "pop")
    m.walk(tx + 0.3, tx + 1.6, 2100)
    c.tween(case, tx + 0.3, 1.3, "translate(0 0) scale(0.8)", "translate(740 0) scale(0.8)", "none")


def xmas_tree(h=260):
    return (f'<rect x="-20" y="-40" width="40" height="40" fill="{WOOD}" {p.S} stroke-width="4"/>'
            f'<path d="M0 {-h} L{h * .32} {-h * .55} L{h * .18} {-h * .55} L{h * .4} -40 L{-h * .4} -40 L{-h * .18} {-h * .55} L{-h * .32} {-h * .55} Z" fill="{MONEY}" {p.S}/>'
            f'<circle cy="{-h}" r="14" fill="{MUSTARD}" {p.S} stroke-width="4"/>'
            + "".join(f'<circle cx="{(k % 3 - 1) * h * .16}" cy="{-h * (0.3 + k * 0.1)}" r="10" fill="{[BRICK, MUSTARD, SKY][k % 3]}" {p.S} stroke-width="3"/>' for k in range(5)))


# "A billion-euro television revolution had lasted less than half a season."
def lights_out(c, sh, t0, t1):
    """The Téléfoot studio, empty: the lights switch off one by one; a cleaner sweeps; the season chart half-empty."""
    tv_studio(sh, "telefoot")
    for k, x in enumerate((420, 960, 1500)):
        i = c.item(sh, f'<rect x="-90" y="0" width="180" height="440" fill="#22282C" opacity=".55"/>', x, 120, 1, None)
        c.show(i, t0 + 0.4 + k * 0.4)
    cl = char(c, sh, 1300, 1010, 0.95, C.worker(), face=-1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=300)
    c.item(sh, f'<line x1="0" y1="0" x2="-80" y2="300" stroke="{WOOD}" stroke-width="10"/><rect x="-130" y="290" width="110" height="30" rx="6" fill="{MUSTARD}" {p.S} stroke-width="4"/>',
           1260, 720, 1, None)
    sh.add(f'<rect x="200" y="900" width="560" height="60" rx="26" fill="{CREAM}" {p.S} stroke-width="5"/>')
    tl = W(c, "less than half", t0) - 0.3
    bar = c.item(sh, f'<rect x="0" y="-30" width="240" height="60" rx="26" fill="{MEDIAPRO_R}" {p.S} stroke-width="5"/>', 200, 930, 1, None)
    c.tween(bar, tl, 0.8, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power2.out")
    label(c, sh, tl + 0.3, "ONE SEASON", 480, 840, "tag", 30)


# ================================================================ PART 4
# "Now, with Mediapro gone, the league had eight matches a week to sell again. And this is where things got personal."
def resale(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2020", ("DECEMBER", "2020", LFP_B))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="present", mouth="smile", t0=t0, t1=t1, seed=310)
    lectern(sh)
    r = random.Random(8)
    te = W(c, "eight matches a week", t0) - 0.3
    for k in range(8):
        c.item(sh, match_card(KITCOLS[r.randrange(10)], KITCOLS[r.randrange(10)], 140, 90), 360 + (k % 4) * 170 + (k // 4) * 900, 640, 1, te + k * 0.06, "pop")
    c.item(sh, chip("FOR SALE AGAIN", MUSTARD), 960, 760, 1, W(c, "to sell again.", t0) - 0.3, "pop")
    sh.add(chairs_row(1080, [300, 1620], "#3B4650", 1.0))
    cx = char(c, sh, 1620, 1010, 1.0, CANAL_EXEC, face=-1, pose="cross", mouth="flat", t0=t0, t1=t1, seed=311)
    c.item(sh, plate("canal", 36), 1620, 540, 1, W(c, "got personal.", t0) - 0.5, "pop")


# "Remember that €332 million package beIN had acquired? It had subsequently licensed those two weekly matches to Canal Plus, which was still responsible for paying the original price."
def handover(c, sh, t0, t1):
    """beIN's man passes the two-match box to Canal's — and Canal hands over the full €332m cheque."""
    office(sh, "bein", None, plaque_x=960)
    b = char(c, sh, 560, 1010, 1.1, BEIN_EXEC, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=320)
    c.item(sh, plate("bein", 40), 560, 500, 1, None)
    bx, by = hand_xy(560, 1010, 1.1, "hold", "R")
    box = c.item(sh, rights_box("2 MATCHES · €332m", 280, 170, BEIN_P), bx + 60, by + 150, 0.9, W(c, "€332 million package", t0) - 0.3, "pop")
    cx = char(c, sh, 1380, 1010, 1.1, CANAL_EXEC, face=-1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=321)
    tl = W(c, "licensed those two", t0) - 0.2
    c.item(sh, plate("canal", 40), 1380, 500, 1, tl - 0.3, "pop")
    c.tween(box, tl, 1.0, "translate(0 0) scale(0.9)", f"translate({1380 - bx - 160} 0) scale(0.9)", "power2.inOut")
    tp = W(c, "paying the original price.", t0) - 0.6
    cheque_eur(c, sh, tp, "beIN SPORTS", "€332m", 960, 560, memo="A YEAR · SAME PRICE", header="CANAL+", s=0.42, write_t=tp + 0.5, w=1100)


# "Yet in June 2021, the league awarded Amazon the rights to eight matches a week for just €250 million a season."
def amazon_win(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2021", ("JUNE", "2021", PRIME_B))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=1, pose="point", mouth="grin", t0=t0, t1=t1, seed=330)
    lectern(sh)
    am = char(c, sh, 1360, 1010, 1.05, AMAZON_EXEC, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=331)
    ta = W(c, "awarded Amazon", t0) - 0.3
    am.enter(ta, "right", 0.5, dist=600)
    c.item(sh, plate("amazon", 50), 1360, 520, 1, ta + 0.3, "pop")
    hx, hy = hand_xy(1360, 1010, 1.05, "hold", "R")
    c.item(sh, rights_box("8 MATCHES A WEEK", 300, 180, PRIME_B), hx - 10, hy + 150, 0.85, W(c, "eight matches a week", t0) - 0.3, "drop")
    chalk(c, sh, W(c, "just €250 million", t0) - 0.3, "€250m", 1610, 360, 76)
    label(c, sh, W(c, "a season.", t0) - 0.2, "A SEASON", 1610, 470, "pill", 30)
    cx = char(c, sh, 400, 1010, 1.0, CANAL_EXEC, face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=332)
    cx.mouth(W(c, "just €250 million", t0) + 0.4, "o").pose(W(c, "just €250 million", t0) + 0.4, "facepalm")
    cup = f'<path d="M-24 0 L24 0 L18 40 L-18 40 Z" fill="{WHITE}" {p.S} stroke-width="4"/>'
    cpx, cpy = hand_xy(400, 1010, 1.0, "hold", "R")
    cu = c.item(sh, cup, cpx + 10, cpy - 30, 1, None)
    c.tween(cu, W(c, "just €250 million", t0) + 0.4, 0.5, "translate(0 0) rotate(0) scale(1)", "translate(30 300) rotate(80) scale(1)", "power2.in")


# "Think about what that feels like."
def think_host(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 960, 1150, 1.9, HOST, face=0, pose="think", mouth="smile", t0=t0, t1=t1, seed=340)


# "You're paying €3,000 a month for a studio flat." / "Then you find out your landlord has just rented the penthouse next door to a stranger for €1,000."
def flats(c, sh, t0, t1):
    """The cut-away block: the tenant pays the landlord €3,000 in his cramped studio; next door the landlord hands the
    penthouse keys to a stranger for €1,000; the tenant presses against the wall to look."""
    apartment(sh)
    tn = char(c, sh, 360, 550, 0.7, TENANT, face=1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=350)
    ll = char(c, sh, 700, 550, 0.7, LANDLORD, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=351)
    tp = W(c, "€3,000 a month", t0) - 0.4
    hx, hy = hand_xy(360, 550, 0.7, "hold", "R")
    cash = c.item(sh, p.cash_stack(4, 120), hx + 30, hy, 0.7, tp, "pop")
    c.tween(cash, tp + 0.4, 0.8, "translate(0 0) scale(0.7)", "translate(230 0) scale(0.7)", "power2.inOut")
    c.handwrite(sh, tp + 0.2, "€3,000/month", 520, 220, 48, BRICK, anchor="middle", surface="cream")
    tf = W(c, "Then you find out", t0) - 0.2
    ll.walk(tf, tf + 1.2, 1200)
    st = char(c, sh, 1560, 550, 0.7, STRANGER, face=-1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=352)
    st.enter(W(c, "to a stranger", t0) - 0.4, "right", 0.5, dist=400)
    tk = W(c, "for €1,000.", t0) - 0.4
    key = f'<circle r="16" fill="none" stroke="{MUSTARD}" stroke-width="8"/><rect x="12" y="-5" width="44" height="10" fill="{MUSTARD}"/>'
    c.item(sh, key, 1380, 370, 1, tk - 0.4, "pop")
    c.handwrite(sh, tk, "€1,000", 1450, 300, 48, MONEY, anchor="middle", surface="cream")
    tn.walk(tf + 0.4, tf + 1.2, 840)
    tn.mouth(tk + 0.3, "o")


# "Canal Plus was furious."
def furious(c, sh, t0, t1):
    office(sh, "canal", None)
    cx = char(c, sh, 960, 1010, 1.4, CANAL_EXEC, face=0, pose="angry", mouth="frown", t0=t0, t1=t1, seed=360)
    sh.add(desk(960, 1080, 1100))
    for k in range(5):
        i = c.item(sh, f'<rect x="-50" y="-34" width="100" height="68" rx="4" fill="{WHITE}" {p.S} stroke-width="4"/>', 700 + k * 120, 880, 1, None)
        c.tween(i, t0 + 0.3 + k * 0.05, 0.9, "translate(0 0) rotate(0) scale(1)", f"translate({(k - 2) * 160} {-480 + (k % 2) * 80}) rotate({(k - 2) * 40}) scale(1)", "power2.out")
    cx.jump(t0 + 0.25, 40)
    c.item(sh, '<path d="M-40 0 L-10 -30 L10 10 L40 -20" fill="none" stroke="#A9433A" stroke-width="10" stroke-linecap="round"/>', 1200, 420, 1.4, t0 + 0.3, "pop", sfx="thud")


# "Both Canal Plus and beIN challenged the arrangement through legal and competition proceedings, although France's competition authority rejected their complaint for insufficient evidence."
def court(c, sh, t0, t1):
    """The competition authority hears it: Canal and beIN's counsel present their file; the gavel; rejected."""
    courtroom(sh)
    j = char(c, sh, 960, 560, 0.8, dict(hair="bald", hair_color="#B9B4A8", glasses=True, **C.executive("black", tie=None, pocket=None)),
             face=0, pose="rest", mouth="flat", t0=t0, t1=t1, seed=370)
    sh.add(f'<rect x="660" y="440" width="600" height="320" fill="{DARKWOOD}" {p.S}/><rect x="640" y="420" width="640" height="40" rx="6" fill="#8E6A48" {p.S}/>')   # the bench, in front of the judge
    for k, (look, key, x) in enumerate(((CANAL_EXEC, "canal", 380), (BEIN_EXEC, "bein", 1540))):
        ch = char(c, sh, x, 1010, 1.0, look, face=1 if k == 0 else -1, pose="present", mouth="smile", t0=t0, t1=t1, seed=371 + k)
        c.item(sh, plate(key, 36), x, 540, 1, None)
        ch.talk(W(c, "challenged the arrangement", t0), W(c, "competition proceedings,", t0) + 0.6, c.words)
    tl = W(c, "legal and competition", t0) - 0.3
    c.item(sh, dossier("COMPLAINT", "#7FA6A0", 300, 210), 960, 700, 0.9, tl, "drop")
    ta = W(c, "competition authority", t0) - 0.3
    g = c.item(sh, gavel(), 1160, 380, 1, None)
    tr = W(c, "rejected their complaint", t0) - 0.3
    c.tween(g, tr, 0.2, "translate(0 0) scale(1)", "translate(-20 50) scale(1)", "power3.in", repeat=1, yoyo=True)
    c.sfx_at(tr + 0.2, "thud")
    c.item(sh, chip("REJECTED"), 960, 800, 1, tr + 0.3, "pop")
    j.shake_head(tr + 0.2, 2)
    label(c, sh, W(c, "insufficient evidence.", t0) - 0.3, "INSUFFICIENT EVIDENCE", 960, 880, "tag", 30)


# "Even the league's president, Vincent Labrune, later acknowledged to French senators that Canal Plus felt betrayed."
def labrune_testifies(c, sh, t0, t1):
    senate(sh, plate("canal", 70))
    senators(c, sh, t0, t1, 7, 380)
    lb = char(c, sh, 860, 1150, 1.1, LEAGUE_PRES, face=0, pose="present", mouth="smile", t0=t0, t1=t1, seed=390)
    witness_table(sh, 960, 1080, "V. LABRUNE")
    lb.talk(W(c, "later acknowledged", t0), W(c, "felt betrayed.", t0) + 0.7, c.words)
    label(c, sh, W(c, "Vincent Labrune,", t0) - 0.3, "VINCENT LABRUNE · LFP PRESIDENT", 1200, 820, "tag", 30)
    tb = W(c, "felt betrayed.", t0) - 0.4
    bub = (f'<rect x="-220" y="-70" width="440" height="140" rx="40" fill="{WHITE}" {p.S} stroke-width="6"/>'
           f'<path d="M-60 66 L-110 120 L0 70 Z" fill="{WHITE}" {p.S} stroke-width="6"/>' + p._t("“CANAL FELT BETRAYED”", 0, 14, 30, BRICK))
    c.item(sh, bub, 1280, 520, 1, tb, "pop")


# "And here's why that matters. The best way to drive up the price of television rights is to have several serious broadcasters competing for them."
def bidding_war(c, sh, t0, t1):
    """A bidding war, as it should be: four broadcasters' paddles go up in turn and the price on the board climbs."""
    auction_hall(sh, "HOW AN AUCTION SHOULD WORK", None)
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="present", mouth="grin", t0=t0, t1=t1, seed=400)
    lectern(sh)
    ts = W(c, "several serious broadcasters", t0) - 0.4
    for k, (look, key) in enumerate(((CANAL_EXEC, "canal"), (BEIN_EXEC, "bein"), (AMAZON_EXEC, "amazon"), (DAZN_EXEC, "dazn"))):
        x = [300, 600, 1320, 1620][k]
        ch = char(c, sh, x, 1010, 0.95, look, face=1 if k < 2 else -1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=401 + k)
        c.item(sh, plate(key, 34), x, 560, 1, None)
        ch.pose(ts + k * 0.35, "holdup")
        c.item(sh, paddle("€" * (k + 1), MUSTARD, INK, 56), x + 70, 640, 1, ts + k * 0.35 + 0.1, "pop")
    td = W(c, "drive up the price", t0) - 0.3
    arrow_ = f'<path d="M0 0 L0 -180" stroke="{MONEY}" stroke-width="22" stroke-linecap="round"/><path d="M-40 -150 L0 -210 L40 -150 Z" fill="{MONEY}"/>'
    c.item(sh, arrow_, 1610, 480, 1, td, "grow")


# "French football had managed to alienate the broadcaster that had supported it for decades."
def walkout(c, sh, t0, t1):
    office(sh, "lfp", None)
    frame_ = (f'<rect x="-150" y="-110" width="300" height="220" fill="{WHITE}" stroke="{WOOD}" stroke-width="16"/>'
              f'<circle cx="-50" cy="-10" r="30" fill="{FACE}" {p.S} stroke-width="4"/><circle cx="50" cy="-10" r="30" fill="{FACE}" {p.S} stroke-width="4"/>'
              + p._t("SINCE 1984", 0, 80, 24, INK))
    fr = c.item(sh, frame_, 960, 300, 1, None)
    lg = char(c, sh, 520, 1010, 1.1, LEAGUE_EXEC, face=1, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=410)
    cx = char(c, sh, 1100, 1010, 1.1, CANAL_EXEC, face=1, pose="cross", mouth="frown", t0=t0, t1=t1, seed=411)
    cp = c.item(sh, plate("canal", 40), 1100, 520, 1, None)
    ta = W(c, "to alienate", t0) - 0.2
    cx.walk(ta, ta + 1.4, 2100)
    c.hide(cp, ta + 0.2, 0.3)
    c.tween(fr, W(c, "for decades.", t0) - 0.4, 0.5, "translate(0 0) rotate(0) scale(1)", "translate(0 640) rotate(20) scale(1)", "power2.in")


# "Mistaking your best customer for a hostage is rarely a good business strategy."
def hostage_shop(c, sh, t0, t1):
    """The shopkeeper locks his best customer in — and the customer climbs out of the back window."""
    room(sh, wall="#E9DFC4", floor="#B8AE98")
    sh.add(f'<rect x="200" y="140" width="1520" height="90" rx="10" fill="{LFP_B}" {p.S}/>' + p._t("TV RIGHTS · BEST PRICES", 960, 200, 46, WHITE))
    sh.add(f'<rect x="1500" y="360" width="260" height="200" fill="#BFD6DA" {p.S}/>')
    lg = char(c, sh, 420, 1010, 1.05, LEAGUE_EXEC, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=420)
    cx = char(c, sh, 1060, 1010, 1.05, CANAL_EXEC, face=-1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=421)
    cp = c.item(sh, plate("canal", 36), 1060, 440, 1, None)
    th = W(c, "for a hostage", t0) - 0.3
    bars_ = "".join(f'<rect x="{-200 + k * 58}" y="-500" width="14" height="500" fill="{INK2}"/>' for k in range(8))
    c.item(sh, f'<rect x="-220" y="-520" width="440" height="22" fill="{INK2}"/>' + bars_, 1060, 1010, 1, th, "down")
    c.item(sh, f'<rect x="-40" y="-30" width="80" height="70" rx="10" fill="{MUSTARD}" {p.S} stroke-width="5"/><path d="M-24 -30 Q0 -70 24 -30" fill="none" {p.S} stroke-width="8"/>', 860, 760, 1, th + 0.3, "pop")
    tr = W(c, "rarely a good", t0) - 0.2
    cx.move(tr, 0.8, x=1630, y=560, s=0.6)
    c.hide(cp, tr, 0.3)
    lg.mouth(tr + 0.5, "o")
