"""Part 4–5 — making money from a club: the €100m→€150m example, Apollo's Ciudad del Deporte, lending (Elliott/Milan,
Oaktree/Inter), secured lenders, multi-club ownership (Chelsea/Strasbourg)."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import PE, fans_row, pitchbook


def crest_card(name, h=200, fb=None):
    return f'<rect x="{-h * 0.62}" y="{-h * 0.62}" width="{h * 1.24}" height="{h * 1.24}" rx="{h * 0.12}" fill="{WHITE}" {p.S} stroke-width="6"/>' + crest(name, h, fb or name[:3].upper())


def loan_doc(title="LOAN", amount=None, col=BRICK):
    return (f'<rect x="-200" y="-260" width="400" height="520" rx="12" fill="{WHITE}" {p.S}/>'
            f'<rect x="-200" y="-260" width="400" height="90" rx="12" fill="{col}" {p.S}/>' + p._t(title, 0, -200, 44, WHITE)
            + "".join(f'<line x1="-150" y1="{-120 + k * 52}" x2="{150 - (k % 3) * 50}" y2="{-120 + k * 52}" stroke="{INK2}" stroke-width="5" opacity=".35"/>' for k in range(7)))


def padlock(col=MUSTARD):
    return (f'<path d="M-50 -20 L-50 -70 Q0 -130 50 -70 L50 -20" fill="none" stroke="{INK}" stroke-width="16"/>'
            f'<rect x="-80" y="-30" width="160" height="130" rx="16" fill="{col}" {p.S}/><circle cy="30" r="14" fill="{INK}"/>')


# ================================================================ 238.4 "But buying a famous club at what you think is a good price is one thing. Making money from it is another. Especially when the business keeps finding new ways to spend everything it earns."
def buy_vs_make(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 520, 1010, 1.25, FUND, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=40)
    c.item(sh, price_tag("GOOD PRICE", None, MONEY, WHITE), 860, 520, 1, t0 + 0.2, "pop", rot=-5)
    tm = W(c, "Making money", t0) - 0.1
    c.item(sh, p.question(110), 1360, 420, 1, tm, "pop")
    ts = W(c, "spend everything", t0) - 0.2
    for k in range(6):
        i = c.item(sh, p.euro_coin(34), 1360, 700, 1, ts + k * 0.08, "pop")
        c.tween(i, ts + 0.2 + k * 0.08, 0.7, "translate(0 0) scale(1)", f"translate({(k - 2.5) * 120} 360) scale(0.6)", "power2.in")
        c.hide(i, ts + 0.9 + k * 0.08, 0.2)
    f.mouth(ts + 0.5, "frown")
    label(c, sh, ts + 0.3, "IT SPENDS EVERYTHING IT EARNS", 1300, 200, "red", 36)


# 250.5 "The simplest way is for the club to become worth more."
def worth_more(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="300" y1="{base}" x2="1620" y2="{base}" {p.S} stroke-width="6"/><line x1="300" y1="{base}" x2="300" y2="240" {p.S} stroke-width="6"/>')
    curve = f'<path d="M320 {base - 60} C 700 {base - 100} 1000 {base - 300} 1560 300" fill="none" stroke="{MONEY}" stroke-width="16" stroke-linecap="round" stroke-dasharray="1700" stroke-dashoffset="1700" id="wm{sh.i}"/>'
    sh.add(curve)
    c.draw_on(f"#wm{sh.i}", t0 + 0.2, 1.4, 1700)
    label(c, sh, W(c, "worth more.", t0) - 0.2, "CLUB VALUE ↑", 1300, 180, "pill", 44)


# 254.4 "Imagine a fund buys a club for €100 million and sells it a few years later for €150 million. That looks like a €50 million gain."
def buy100_sell150(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="380" y1="{base}" x2="1540" y2="{base}" {p.S} stroke-width="6"/>')
    tb = W(c, "€100 million", t0) - 0.2
    c.item(sh, f'<rect x="-130" y="-400" width="260" height="400" fill="{PE}" {p.S}/>', 640, base, 1, tb, "grow")
    label(c, sh, tb + 0.2, "BUY €100m", 640, base + 60, "plain", 40)
    ts = W(c, "€150 million.", t0) - 0.3
    c.item(sh, f'<rect x="-130" y="-600" width="260" height="600" fill="{MONEY}" {p.S}/>', 1100, base, 1, ts, "grow")
    label(c, sh, ts + 0.2, "SELL €150m", 1100, base + 60, "plain", 40)
    tg = W(c, "€50 million gain.", t0) - 0.4
    c.handwrite(sh, tg, "+€50m?", 1400, 330, 96, MONEY, anchor="middle")


# 265.3 "But if the fund had to put in another €60 million along the way to cover losses or build a squad, that gain becomes a loss. In football, that second number is often the one that matters."
def extra60(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="380" y1="{base}" x2="1540" y2="{base}" {p.S} stroke-width="6"/>')
    c.item(sh, f'<rect x="-130" y="-400" width="260" height="400" fill="{PE}" {p.S}/>', 640, base, 1, None)
    label(c, sh, t0, "€100m", 640, base + 60, "plain", 40)
    t6 = W(c, "another €60 million", t0) - 0.3
    c.item(sh, f'<rect x="-130" y="-240" width="260" height="240" fill="#C75D4D" {p.S}/>' + p._t("+€60m", 0, -110, 44, WHITE), 640, base - 400, 1, t6, "drop", sfx="thud")
    c.item(sh, f'<rect x="-130" y="-600" width="260" height="600" fill="{MONEY}" {p.S}/>', 1100, base, 1, None)
    label(c, sh, t0, "€150m", 1100, base + 60, "plain", 40)
    tl = W(c, "becomes a loss.", t0) - 0.4
    c.handwrite(sh, tl, "−€10m", 1400, 300, 100, BRICK, anchor="middle")
    label(c, sh, W(c, "second number", t0) - 0.1, "THE NUMBER THAT MATTERS", 1570, 440, "red", 34)


# 279.2 "That's why some investors look beyond the pitch."
def beyond_pitch(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, p.pitch_mini(620, 360), 520, 640, 1, None)
    f = char(c, sh, 960, 1010, 1.1, FUND, face=1, pose="point", t0=t0, t1=t1, seed=42)
    c.item(sh, X.crane(520), 1450, 920, 0.8, t0 + 0.2, "up")
    c.item(sh, Y.townhouse(), 1720, 920, 0.6, t0 + 0.4, "up")
    label(c, sh, t0 + 0.3, "BEYOND THE PITCH", 1300, 160, "tag", 44)


# 282.8 "In March 2026, Apollo completed its deal to become the majority owner of Atlético Madrid."
def apollo_majority(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "MARCH", "2026", 260, 230, 0.65, tab=ATL_R)
    c.item(sh, crest_card("atletico", 200, "ATM"), 620, 560, 1, t0 + 0.1, "pop")
    tm = W(c, "majority owner", t0) - 0.2
    pie_slices(c, sh, 1280, 560, 230, (0.55, 0.45), (PE, "#E9D9C9"), tm)
    c.item(sh, firm_card("Apollo"), 1280, 220, 1, W(c, "Apollo", t0) - 0.1, "pop")
    label(c, sh, tm + 0.4, "MAJORITY OWNER", 1280, 880, "tag", 40)


# 289.8 "And part of its plan involves Ciudad del Deporte, a sports and entertainment district being built next to the club's stadium."
def ciudad(c, sh, t0, t1):
    bg(sh, "sky")
    if not ph(c, sh, t0 + 0.05, "metropolitano", "Atlético’s stadium, Madrid", 600, 480, 640, rot=-2, person=False):
        c.item(sh, Y.new_stadium(620, ATL_R, "METROPOLITANO"), 600, 900, 1, t0 + 0.05, "up")
    tc = W(c, "Ciudad del Deporte,", t0) - 0.3
    for k, (w, h, col) in enumerate(((150, 240, "#9AA3A8"), (120, 320, "#7FA6A0"), (170, 200, MUSTARD), (130, 280, "#C75D4D"))):
        c.item(sh, f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{col}" {p.S}/>', 1180 + k * 170, 920, 1, tc + k * 0.12, "up")
    c.item(sh, f'<g transform="scale(-1 1)">{X.crane(480)}</g>', 1800, 920, 0.6, tc + 0.5, "up")   # jib over the buildings, not off-frame
    label(c, sh, tc + 0.2, "CIUDAD DEL DEPORTE", 1420, 360, "tag", 40)
    label(c, sh, W(c, "being built", t0) - 0.1, "BEING BUILT NEXT DOOR", 1420, 460, "pill", 32)


# 298.1 "A stadium might host only a few dozen first-team matches a year. Restaurants, hospitality, concerts and other businesses can earn money on the other 300 days."
def other_300(c, sh, t0, t1):
    bg(sh, "paper")
    tm = W(c, "a few dozen", t0) - 0.2
    for k in range(30):
        c.item(sh, f'<rect x="-14" y="-14" width="28" height="28" rx="5" fill="{ATL_R}" {p.S} stroke-width="3"/>', 300 + (k % 15) * 40, 300 + (k // 15) * 40, 1, tm + k * 0.015, "pop")
    label(c, sh, tm + 0.4, "MATCH DAYS", 580, 440, "tag", 34)
    to = W(c, "other 300 days.", t0) - 0.6
    for k in range(300):
        x, y = 980 + (k % 25) * 32, 260 + (k // 25) * 32
        c.item(sh, f'<rect x="-11" y="-11" width="22" height="22" rx="4" fill="{MONEY}"/>', x, y, 1, to + (k % 25) * 0.012, "pop")
    for k, txt in enumerate(("RESTAURANTS", "HOSPITALITY", "CONCERTS")):
        c.item(sh, f'<rect x="-170" y="-40" width="340" height="80" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 14, 32, INK), 580, 640 + k * 110, 1, W(c, "Restaurants,", t0) + k * 0.3, "pop")
    label(c, sh, to + 0.4, "THE OTHER 300 DAYS", 1370, 720, "pill", 40)


# 309.3 "To a supporter, it's a football stadium. To an investment manager, it might also be an enormous piece of real estate with several million potential customers."
def real_estate(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.new_stadium(760, ATL_R, None), 960, 900, 1, None)
    fn = char(c, sh, 300, 1010, 1.0, ATLETI_FAN, face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=44)
    label(c, sh, t0 + 0.1, "A FOOTBALL STADIUM", 360, 420, "tag", 32)
    tm = W(c, "To an investment manager,", t0) - 0.1
    f = char(c, sh, 1640, 1010, 1.0, FUND, face=-1, pose="hold", t0=t0, t1=t1, seed=45)
    f.enter(tm, "right", 0.5, dist=500)
    c.item(sh, f'<rect x="-280" y="-60" width="560" height="120" rx="12" fill="{CREAM}"/><rect x="-270" y="-50" width="540" height="100" rx="10" fill="none" stroke="{MONEY}" stroke-width="8"/>'
           + p._t("REAL ESTATE", 0, 18, 54, MONEY), 960, 420, 1, W(c, "real estate", t0) - 0.3, "stamp", rot=-4, sfx="stamp")
    label(c, sh, W(c, "several million", t0) - 0.1, "MILLIONS OF CUSTOMERS", 1500, 300, "pill", 32)


# 320.0 "Another way to make money from football is to lend to it."
def lend_to_it(c, sh, t0, t1):
    bg(sh, "wall")
    l = char(c, sh, 1300, 1010, 1.25, LENDER, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=46)
    c.item(sh, loan_doc("LOAN"), 760, 560, 0.85, W(c, "lend to it.", t0) - 0.4, "drop")
    label(c, sh, t0 + 0.2, "LEND IT MONEY", 960, 150, "tag", 44)


# 323.7 "In 2018, the American fund Elliott took control of AC Milan after the club's Chinese owner failed to repay money it had borrowed from Elliott."
def elliott_milan(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "", "2018", 230, 200, 0.6, tab=MILAN_R)
    o = char(c, sh, 520, 1010, 1.15, OWNER_CN, face=1, pose="shrug", mouth="frown", t0=t0, t1=t1, seed=47)
    label(c, sh, W(c, "Chinese owner", t0) - 0.1, "MILAN’S OWNER", 520, 300, "tag", 34)
    e = char(c, sh, 1440, 1010, 1.15, LENDER, face=-1, pose="hold", t0=t0, t1=t1, seed=48)
    c.item(sh, firm_card("Elliott"), 1440, 300, 1, W(c, "Elliott", t0) - 0.1, "pop")
    tf = W(c, "failed to repay", t0) - 0.1
    c.item(sh, f'<rect x="-150" y="-50" width="300" height="100" rx="12" fill="{CREAM}"/><rect x="-140" y="-40" width="280" height="80" rx="10" fill="none" stroke="{BRICK}" stroke-width="8"/>'
           + p._t("UNPAID", 0, 16, 44, BRICK), 520, 640, 1, tf, "stamp", rot=-8, sfx="stamp")
    tt = W(c, "took control", t0)
    i = c.item(sh, crest_card("milan", 140, "ACM"), 960, 520, 1, W(c, "AC Milan", t0) - 0.2, "pop")
    # one crest: it pops up between them, then moves to Elliott's side (beside him, not on his head)
    c.tween(i, tt + 0.6, 0.8, "translate(0 0) scale(1)", "translate(250 130) scale(0.85)", "power2.inOut")


# 334.1 "Four years later, Elliott sold Milan to RedBird for €1.2 billion."
def redbird(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, firm_card("Elliott"), 420, 300, 1, t0 + 0.05, "pop")
    c.item(sh, crest_card("milan", 160, "ACM"), 960, 520, 1, t0 + 0.1, "pop")
    c.item(sh, firm_card("RedBird", col="#C8202F"), 1500, 300, 1, W(c, "RedBird", t0) - 0.2, "pop")
    c.item(sh, f'<path d="M0 0 L300 0" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M280 -24 L320 0 L280 24 Z" fill="{INK}"/>', 1110, 520, 1, W(c, "sold Milan", t0), "grow")
    c.handwrite(sh, W(c, "€1.2 billion.", t0) - 0.2, "€1.2bn", 960, 860, 110, INK, anchor="middle")
    label(c, sh, t0 + 0.2, "FOUR YEARS LATER · 2022", 960, 130, "tag", 36)


# 340.1 "Inter Milan went through something similar. In 2021, the holding company through which Suning controlled Inter borrowed €275 million from the American investment firm Oaktree, with the ownership structure pledged as security."
def suning_oaktree(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, crest_card("inter", 150, "INT"), 400, 300, 1, t0 + 0.05, "pop")
    cal(c, sh, W(c, "In 2021,", t0) - 0.1, "", "2021", 400, 700, 0.6, tab=INTER_B)
    hold = f'<rect x="-200" y="-70" width="400" height="140" rx="14" fill="{CREAM}" {p.S}/>' + p._t("SUNING", 0, -8, 40, INK) + p._t("HOLDING COMPANY", 0, 40, 24, INK2)
    c.item(sh, hold, 860, 300, 1, W(c, "holding company", t0) - 0.2, "pop")
    c.item(sh, f'<line x1="0" y1="0" x2="-330" y2="0" {p.S} stroke-width="6"/>', 660, 300, 1, W(c, "controlled Inter", t0), "grow")
    to = W(c, "Oaktree,", t0) - 0.3
    c.item(sh, firm_card("Oaktree", col="#2F7D4A"), 1480, 300, 1, to, "pop")
    cheque_eur(c, sh, W(c, "€275 million", t0) - 0.2, "SUNING HOLDING", "€275m", 1180, 640, s=0.6, header="LOAN · OAKTREE", w=1000)
    tp = W(c, "pledged as security.", t0) - 0.5
    c.item(sh, padlock(), 860, 480, 0.7, tp, "drop")
    label(c, sh, tp + 0.2, "OWNERSHIP PLEDGED AS SECURITY", 960, 980, "red", 32)


# 355.7 "By May 2024, the debt had grown to around €395 million. Suning couldn't repay it, so Oaktree took ownership."
def debt_395(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="400" y1="{base}" x2="1200" y2="{base}" {p.S} stroke-width="6"/>')
    c.item(sh, f'<rect x="-120" y="-275" width="240" height="275" fill="#C75D4D" {p.S}/>', 620, base, 1, None)
    label(c, sh, t0, "2021 · €275m", 620, base + 50, "plain", 32)
    tg = W(c, "around €395 million.", t0) - 0.3
    c.item(sh, f'<rect x="-120" y="-395" width="240" height="395" fill="{BRICK}" {p.S}/>', 980, base, 1, tg, "grow")
    c.handwrite(sh, tg + 0.4, "≈ €395m", 980, base - 430, 72, BRICK, anchor="middle")
    label(c, sh, W(c, "By May 2024,", t0), "MAY 2024", 980, base + 50, "plain", 32)
    to = W(c, "Oaktree took ownership.", t0) - 0.4
    c.item(sh, crest_card("inter", 130, "INT"), 1520, 420, 1, to - 0.3, "pop")
    c.item(sh, firm_card("Oaktree", col="#2F7D4A"), 1520, 700, 1, to, "drop", sfx="thud")
    label(c, sh, W(c, "couldn’t repay", t0), "COULDN’T REPAY", 1520, 200, "red", 34)


# 366.3 "That doesn't mean lenders are trying to engineer defaults. Most simply want their money back with interest."
def want_interest(c, sh, t0, t1):
    bg(sh, "wall")
    l = char(c, sh, 560, 1010, 1.25, LENDER, face=1, pose="shrug", mouth="smile", t0=t0, t1=t1, seed=50)
    c.item(sh, Y.signboard("ENGINEER DEFAULTS?", 520, WHITE, BRICK, 42), 1280, 300, 1, W(c, "engineer defaults.", t0) - 0.4, "pop", rot=-3)
    c.strike(sh, W(c, "Most simply want", t0), 1280, 300, 520)
    ti = W(c, "money back", t0) - 0.2
    c.item(sh, money_pile(4), 1200, 700, 0.8, ti, "drop")
    c.item(sh, price_tag("+ INTEREST", 230, MONEY, WHITE), 1500, 640, 1, W(c, "with interest.", t0) - 0.3, "pop", rot=-6)


# 373.2 "But when a loan is secured against a club, the lender can end up as the owner. And as a secured lender, it has protections that an ordinary shareholder doesn't."
def secured(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, crest_card("inter", 140, "INT"), 480, 420, 1, t0 + 0.05, "pop")
    c.item(sh, padlock(), 480, 720, 0.8, t0 + 0.3, "pop")
    label(c, sh, t0 + 0.4, "SECURED LOAN", 480, 900, "tag", 34)
    to = W(c, "end up as the owner.", t0) - 0.4
    c.item(sh, firm_card("Lender", col=BRICK), 960, 420, 1, to, "pop")
    c.item(sh, f'<path d="M0 0 L-220 0" stroke="{INK}" stroke-width="10"/>', 840, 420, 1, to + 0.2, "grow")
    tp = W(c, "protections", t0) - 0.2
    shield_ = f'<path d="M-90 -110 L90 -110 L90 10 Q90 90 0 130 Q-90 90 -90 10 Z" fill="{MONEY}" {p.S}/>' + p._t("FIRST", 0, 0, 34, WHITE) + p._t("IN LINE", 0, 40, 26, WHITE)
    c.item(sh, shield_, 1460, 380, 1, tp, "pop")
    label(c, sh, tp + 0.2, "SECURED LENDER", 1460, 580, "pill", 32)
    sh_ = char(c, sh, 1680, 1010, 0.8, PENSION, face=-1, pose="shrug", mouth="frown", t0=t0, t1=t1, seed=52)
    label(c, sh, W(c, "ordinary shareholder", t0) - 0.1, "ORDINARY SHAREHOLDER", 1300, 820, "tag", 30)


# 384.1 "And some investors don't stop at one club. Chelsea's owners, for example, also control Strasbourg in France."
def chelsea_strasbourg(c, sh, t0, t1):
    pts = europe_map(c, sh, ("United Kingdom", "France"), box=[[-6.5, 46.0], [10.5, 54.0]], pad=80)
    for key, cr, w in (("london", "chelsea", "Chelsea’s owners,"), ("strasbourg", "strasbourg", "also control Strasbourg")):
        x, y = pts[key]
        tk = W(c, w, t0) - 0.2
        c.item(sh, pin(BRICK, 22), x, y, 1, tk, "drop")
        c.item(sh, crest_card(cr, 110, "RCS" if cr == "strasbourg" else "CFC"), x + (150 if key == "strasbourg" else -160), y - 140, 1, tk + 0.1, "pop")
    lx, ly = pts["london"]; sx, sy = pts["strasbourg"]
    c.item(sh, f'<path d="M{lx} {ly} Q{(lx + sx) / 2} {min(ly, sy) - 220} {sx} {sy}" fill="none" stroke="{INK}" stroke-width="7" stroke-dasharray="16 12"/>', 0, 0, 1,
           W(c, "also control", t0), "fade")
    label(c, sh, W(c, "don’t stop at one club.", t0) - 0.3, "MORE THAN ONE CLUB", 960, 120, "tag", 40)


# 391.8 "Owning several clubs can mean sharing scouting, data and player development. But it also raises awkward questions when clubs with the same owners end up in the same competitions."
def multi_club(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, crest_card("chelsea", 120, "CFC"), 520, 300, 1, t0 + 0.05, "pop")
    c.item(sh, crest_card("strasbourg", 120, "RCS"), 1400, 300, 1, t0 + 0.1, "pop")
    for k, (w, txt) in enumerate((("sharing scouting,", "SCOUTING"), ("data", "DATA"), ("player development.", "PLAYER DEVELOPMENT"))):
        c.item(sh, f'<rect x="-220" y="-40" width="440" height="80" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 14, 32, INK), 960, 240 + k * 110, 1, W(c, w, t0) - 0.2, "pop")
    tq = W(c, "awkward questions", t0) - 0.2
    c.item(sh, badge("ucl", 70, "UCL"), 960, 720, 1, W(c, "same competitions.", t0) - 0.5, "pop")
    c.item(sh, p.question(90), 640, 720, 1, tq, "pop")
    c.item(sh, p.question(90), 1280, 720, 1, tq + 0.15, "pop")
    label(c, sh, tq + 0.3, "SAME OWNERS, SAME COMPETITION?", 960, 900, "red", 34)
