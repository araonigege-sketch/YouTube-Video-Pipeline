"""Part 3 — the pandemic: Madrid cuts hard and makes €874,000, Barcelona loses €481m; Deloitte's review; Messi leaves."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import shopfront


def empty_stadium(w=900, crowd=False):
    return p.stadium(w, crowd=crowd, lights=False)


def ink_bar(c, sh, x, base, h, col, t, w=200, grow_t=None):
    """A bar growing up (h > 0) or down (h < 0) from base."""
    i = c.uid("ib")
    y, hh = (base - h, h) if h > 0 else (base, -h)
    sh.add(f'<g transform="translate({x} {base})"><g id="{i}" transform="translate(0 0) scale(1 0.001)">'
           f'<rect x="{-w / 2}" y="{y - base}" width="{w}" height="{hh}" fill="{col}" {p.S}/></g></g>')
    if t is None or t <= sh.t0 + 0.02:
        c.tw(f'tl.set("#{i}",{{attr:{{transform:"translate(0 0) scale(1 1)"}}}},{sh.t0:.3f});')
    else:
        c.tween(i, t, 0.7, "translate(0 0) scale(1 0.001)", "translate(0 0) scale(1 1)", "power2.out")
    return i


# ================================================================ 204.8 "When the pandemic arrived in 2020, it emptied both stadiums and wiped out ticket and tour money overnight."
def pandemic(c, sh, t0, t1):
    bg(sh, "sky")
    for k, (x, club) in enumerate(((480, "mad"), (1440, "bar"))):
        c.item(sh, empty_stadium(600), x, 700, 1, None)
        c.item(sh, mad_crest(80) if club == "mad" else bar_crest(80), x, 430, 1, None)
    cal(c, sh, t0 + 0.1, "", "2020", 960, 200, 0.8, tab=BRICK)
    virus = (f'<circle r="70" fill="#7FA6A0" {p.S} stroke-width="6"/>'
             + "".join(f'<line x1="{70 * math.cos(a):.0f}" y1="{70 * math.sin(a):.0f}" x2="{100 * math.cos(a):.0f}" y2="{100 * math.sin(a):.0f}" {p.S} stroke-width="6"/>'
                       f'<circle cx="{104 * math.cos(a):.0f}" cy="{104 * math.sin(a):.0f}" r="12" fill="{BRICK}" {p.S} stroke-width="4"/>' for a in [k * math.pi / 4 for k in range(8)]))
    c.item(sh, virus, 960, 470, 0.8, W(c, "pandemic arrived", t0), "pop")
    te = W(c, "emptied both stadiums", t0)
    label(c, sh, te, "EMPTY STADIUMS", 960, 960, "tag", 44)
    tw = W(c, "wiped out ticket", t0) - 0.1
    for k, (x, txt) in enumerate(((460, "TICKETS"), (1460, "TOURS"))):
        i = c.item(sh, ticket(txt, "", 300, 130, MUSTARD, stub=False), x, 260, 0.9, tw + k * 0.2, "pop")
        c.tween(i, tw + 0.9 + k * 0.2, 0.5, "translate(0 0) scale(0.9)", "translate(0 0) scale(0.001)", "back.in(2)")


# 212.2 "Madrid estimated that the pandemic cost it around €300 million in lost revenue between March 2020 and June 2021."
def madrid_cost(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mad_crest(130), 300, 260, 1, t0 + 0.05, "pop")
    X_ = timeline(c, sh, None, (2020, 2021), 500, 1700, 820)
    cal(c, sh, W(c, "March 2020", t0) - 0.1, "MARCH", "2020", 560, 560, 0.7, tab=INK2)
    cal(c, sh, W(c, "June 2021.", t0) - 0.1, "JUNE", "2021", 1620, 560, 0.7, tab=INK2)
    tc = W(c, "around €300 million", t0) - 0.2
    c.handwrite(sh, tc, "≈ €300m lost", 900, 420, 110, BRICK, anchor="middle")
    label(c, sh, W(c, "lost revenue", t0) - 0.1, "LOST REVENUE (ESTIMATE)", 1090, 560, "red", 36)


# 221.7 "So the club cut hard."
def cut_hard(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("COSTS", 4, 620, MAD), 820, 560, 1, None)
    sc = (f'<circle cx="-60" cy="60" r="44" fill="none" stroke="{INK}" stroke-width="14"/><circle cx="60" cy="60" r="44" fill="none" stroke="{INK}" stroke-width="14"/>'
          f'<path d="M-40 30 L120 -200 L90 -210 L0 10 Z" fill="#9AA3A8" {p.S} stroke-width="5"/><path d="M40 30 L-120 -200 L-90 -210 L0 10 Z" fill="#9AA3A8" {p.S} stroke-width="5"/>')
    i = c.item(sh, sc, 1380, 560, 1.2, t0 + 0.1, "pop")
    c.tween(i, t0 + 0.6, 0.18, "translate(0 0) scale(1.2)", "translate(0 0) scale(1.05)", "power1.inOut", repeat=3, yoyo=True)
    c.strike(sh, t0 + 0.8, 820, 600, 460)
    label(c, sh, t0 + 0.4, "CUT HARD", 820, 180, "red", 56)


# 224.0 "Players and senior staff took pay cuts."
def pay_cuts(c, sh, t0, t1):
    bg(sh, "wall")
    pl = player(c, sh, "realmadrid_c", 520, 1010, 1.2, face=1, pose="shrug", mouth="frown", number="7", t0=t0, t1=t1, seed=40)
    ex = char(c, sh, 920, 1010, 1.2, MAD_EXEC, face=1, pose="shrug", mouth="frown", t0=t0, t1=t1, seed=41)
    tp = W(c, "pay cuts.", t0) - 0.4
    for k, x in enumerate((520, 920)):
        c.item(sh, f'<rect x="-120" y="-60" width="240" height="120" rx="10" fill="{CREAM}" {p.S}/>' + p._t("PAY", 0, 16, 44, INK), x, 360, 1, tp - 0.3 + k * 0.1, "pop")
        c.item(sh, f'<path d="M-30 -40 L30 -40 L30 10 L60 10 L0 70 L-60 10 L-30 10 Z" fill="{BRICK}" {p.S} stroke-width="5"/>', x + 160, 360, 1, tp + k * 0.15, "drop")
    label(c, sh, tp + 0.2, "PAY CUTS", 1460, 500, "red", 60)


# 226.7 "In the twenty twenty to twenty-one season, Madrid didn't make a single new first-team signing from outside the club, while selling several players."
def no_signings(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, door(320, 560, MADP, "SIGNINGS"), 600, 900, 1, None)
    cal(c, sh, t0 + 0.1, "SEASON", "2020–21", 1500, 230, 0.8, tab=MADP)
    tz = W(c, "single new first-team", t0) - 0.1
    c.item(sh, f'<rect x="-120" y="-70" width="240" height="140" rx="16" fill="{CREAM}"/><rect x="-110" y="-60" width="220" height="120" rx="12" fill="none" stroke="{BRICK}" stroke-width="10"/>'
           + p._t("0 IN", 0, 22, 66, BRICK), 600, 480, 1, tz, "stamp", rot=-6, sfx="stamp")
    ts = W(c, "while selling several", t0) - 0.1
    for k in range(3):
        pl = player(c, sh, "realmadrid_c", 1100 + k * 160, 1010, 0.85, face=1, number=str(14 + k), t0=t0, t1=t1, seed=42 + k)
        pl.move(ts + k * 0.25, 1.0, x=2300 + k * 100)
    label(c, sh, ts + 0.2, "SELLING SEVERAL", 1400, 520, "tag", 40)


# 235.7 "It also arranged around €205 million in bank financing in April 2020 to protect its cash position."
def bank_205(c, sh, t0, t1):
    bg(sh, "sky")
    bank = (f'<path d="M-300 -330 L0 -460 L300 -330 Z" fill="{CREAM}" {p.S}/><rect x="-300" y="-330" width="600" height="40" fill="{CREAM}" {p.S}/>'
            + "".join(f'<rect x="{x - 25}" y="-290" width="50" height="250" fill="{WHITE}" {p.S} stroke-width="5"/>' for x in (-220, -110, 0, 110, 220))
            + f'<rect x="-320" y="-40" width="640" height="40" fill="{CREAM}" {p.S}/>' + p._t("BANK", 0, -360, 44, INK))
    c.item(sh, bank, 1400, 900, 1, t0 + 0.05, "up")
    cal(c, sh, W(c, "April 2020", t0) - 0.1, "APRIL", "2020", 260, 230, 0.7, tab=INK2)
    tm = W(c, "€205 million", t0) - 0.2
    cheque_eur(c, sh, tm, "REAL MADRID", "€205m", 690, 540, s=0.8, header="BANK FINANCING", w=1000)
    tc = W(c, "protect its cash", t0) - 0.1
    c.item(sh, Y.umbrella(MADP), 330, 820, 0.8, tc, "drop")


# 243.8 "And at the end of that season, Real Madrid reported a profit."
def madrid_profit(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("2020–21 RESULT", 4, 640, MAD), 960, 560, 1, t0 + 0.05, "up")
    c.item(sh, mad_crest(90), 960, 250, 1, t0 + 0.2, "pop")
    tp = W(c, "reported a profit.", t0) - 0.3
    c.handwrite(sh, tp, "PROFIT", 960, 570, 90, MONEY, anchor="middle", surface="cream")


# 248.1 "A very small one. €874,000. But a profit."
def tiny_profit(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("2020–21 RESULT", 4, 640, MAD), 960, 560, 1, None)
    c.item(sh, mad_crest(90), 960, 250, 1, None)
    c.handwrite(sh, t0 - 3, "PROFIT", 960, 570, 90, MONEY, anchor="middle", surface="cream")
    c.item(sh, p.magnifier(110), 1440, 640, 1, t0 + 0.1, "pop")
    tn = W(c, "€874,000.", t0) - 0.1
    c.handwrite(sh, tn, "+€874,000", 960, 700, 80, MONEY, anchor="middle", surface="cream")
    label(c, sh, W(c, "But a profit.", t0), "BUT A PROFIT", 960, 960, "pill", 44)


# 252.9 "Barcelona reported a loss of €481 million."
def barca_loss(c, sh, t0, t1):
    bg(sh, "paper")
    base = 360
    sh.add(f'<line x1="300" y1="{base}" x2="1620" y2="{base}" {p.S} stroke-width="6"/>')
    ink_bar(c, sh, 620, base, 6, MONEY, t0 + 0.1, 240)
    c.item(sh, mad_crest(80), 620, base - 90, 1, None)
    label(c, sh, t0, "+€874,000", 620, base - 190, "plain", 40, color=MONEY)
    tl_ = W(c, "loss of €481", t0) - 0.3
    ink_bar(c, sh, 1300, base, -560, BRICK, tl_, 240)
    c.item(sh, bar_crest(80), 1300, base - 90, 1, t0 + 0.1, "pop")
    c.handwrite(sh, tl_ + 0.5, "−€481m", 1300, base + 640, 96, BRICK, anchor="middle")


# 257.9 "Now, it would be easy to blame all of that on Covid."
def blame_covid(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 540, 1010, 1.35, HOST, face=1, pose="point", t0=t0, t1=t1, seed=50)
    virus = f'<circle r="120" fill="#7FA6A0" {p.S} stroke-width="7"/>' + "".join(
        f'<circle cx="{150 * math.cos(a):.0f}" cy="{150 * math.sin(a):.0f}" r="20" fill="{BRICK}" {p.S} stroke-width="5"/>' for a in [k * math.pi / 4 for k in range(8)])
    c.item(sh, virus, 1300, 520, 1, t0 + 0.2, "pop")
    c.item(sh, Y.signboard("TO BLAME?", 340, MUSTARD, INK, 50), 1300, 820, 1, W(c, "blame", t0), "pop", rot=-4)


# 261.2 "But that loss also included a pile of one-off write-downs, and by the club's own calculation, it would still have lost around €390 million even without the pandemic."
def write_downs(c, sh, t0, t1):
    bg(sh, "paper")
    base = 260
    sh.add(f'<line x1="300" y1="{base}" x2="1620" y2="{base}" {p.S} stroke-width="6"/>')
    ink_bar(c, sh, 640, base, -560, BRICK, None, 260)
    label(c, sh, t0, "−€481m", 640, base + 640, "plain", 52, color=BRICK)
    tw = W(c, "one-off write-downs,", t0) - 0.3
    for k in range(4):
        c.item(sh, f'<rect x="-110" y="-30" width="220" height="60" rx="8" fill="{CREAM}" {p.S} stroke-width="4"/>' + p._t("WRITE-DOWN", 0, 12, 26, INK),
               1000, 760 - k * 66, 1, tw + k * 0.12, "drop")
    tc = W(c, "around €390 million", t0) - 0.3
    ink_bar(c, sh, 1360, base, -455, "#C75D4D", tc, 260)
    c.handwrite(sh, tc + 0.6, "≈ −€390m", 1360, base + 540, 80, BRICK, anchor="middle")
    label(c, sh, W(c, "even without the pandemic.", t0) - 0.3, "WITHOUT THE PANDEMIC", 1360, 880, "tag", 34)
    label(c, sh, W(c, "own calculation,", t0) - 0.2, "CLUB’S OWN CALCULATION", 1300, 150, "pill", 34)


# 273.2 "That's because the pandemic didn't create Barcelona's problems. It exposed them."
def exposed(c, sh, t0, t1):
    bg(sh, "wall")
    curtain = (f'<rect x="-420" y="-320" width="840" height="560" fill="{BAR_R}" {p.S}/>'
               + "".join(f'<path d="M{x} -320 q 14 280 0 560" fill="none" stroke="#7A0033" stroke-width="6"/>' for x in range(-360, 420, 90)))
    probs = ("DEBT", "WAGES", "TRANSFERS")
    for k, t in enumerate(probs):
        c.item(sh, f'<rect x="-150" y="-55" width="300" height="110" rx="14" fill="{CREAM}" {p.S}/>' + p._t(t, 0, 18, 46, BRICK), 960, 360 + k * 150, 1, None)
    cv = c.item(sh, curtain, 960, 520, 1, None)
    te = W(c, "It exposed them.", t0) - 0.2
    c.tween(cv, te, 0.6, "translate(0 0) scale(1)", "translate(0 -1000) scale(1)", "power2.in")
    label(c, sh, te + 0.4, "EXPOSED", 960, 940, "red", 54)
    label(c, sh, t0 + 0.1, "THE PANDEMIC DIDN’T CREATE THEM", 960, 120, "tag", 40)


# 278.9 "When Laporta's new board arrived, it hired Deloitte to look through the books."
def deloitte_review(c, sh, t0, t1):
    bg(sh, "wall")
    lp = char(c, sh, 420, 1010, 1.2, LAPORTA, face=1, pose="present", t0=t0, t1=t1, seed=51)
    lp.enter(t0 + 0.05, "left", 0.5, dist=700)
    au = char(c, sh, 1280, 1010, 1.15, AUDITOR, face=-1, pose="hold", t0=t0, t1=t1, seed=52)
    td = W(c, "hired Deloitte", t0) - 0.1
    au.enter(td, "right", 0.5, dist=800)
    c.item(sh, badge("deloitte", 70, "DELOITTE"), 1280, 220, 1, td + 0.2, "pop")
    tb = W(c, "look through the books.", t0) - 0.5
    for k in range(3):
        c.item(sh, f'<rect x="-90" y="-120" width="180" height="240" rx="10" fill="{[BAR_R, BAR_B, MUSTARD][k]}" {p.S}/><rect x="-60" y="-80" width="120" height="60" fill="{WHITE}" {p.S} stroke-width="4"/>',
               820 + k * 40, 700 - k * 30, 0.8, tb + k * 0.12, "drop")
    c.item(sh, p.magnifier(90), 1040, 560, 1, tb + 0.5, "pop")


# 283.5 "The review found that the club's net financial debt had risen from €159 million in June 2018 to €673 million by March 2021."
def debt_rise(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="300" y1="{base}" x2="1620" y2="{base}" {p.S} stroke-width="6"/>')
    ta = W(c, "€159 million", t0) - 0.2
    ink_bar(c, sh, 640, base, 159 * 0.85, "#C75D4D", ta, 260)
    c.handwrite(sh, ta + 0.5, "€159m", 640, base - 170, 76, BRICK, anchor="middle")
    label(c, sh, W(c, "June 2018", t0) - 0.1, "JUNE 2018", 640, base + 70, "plain", 40)
    tb = W(c, "€673 million", t0) - 0.2
    ink_bar(c, sh, 1280, base, 673 * 0.85, BRICK, tb, 260)
    c.handwrite(sh, tb + 0.6, "€673m", 1280, base - 610, 90, BRICK, anchor="middle")
    label(c, sh, W(c, "March 2021.", t0) - 0.1, "MARCH 2021", 1280, base + 70, "plain", 40)
    label(c, sh, t0 + 0.1, "NET FINANCIAL DEBT", 760, 150, "tag", 44)
    c.item(sh, bar_crest(110), 1560, 260, 1, t0 + 0.2, "pop")


# 295.7 "Its payroll had risen by 61% in three years."
def payroll_61(c, sh, t0, t1):
    bg(sh, "wall")
    pls = []
    for k in range(5):
        pls.append(player(c, sh, "barcelona", 330 + k * 180, 1010, 0.85, face=1, number=str(k + 3), t0=t0, t1=t1, seed=55 + k))
    tp = W(c, "61%", t0) - 0.3
    c.item(sh, f'<rect x="-220" y="-300" width="440" height="600" rx="20" fill="{CREAM}" {p.S}/>' + p._t("PAYROLL", 0, -220, 52, INK), 1460, 560, 1, t0 + 0.1, "pop")
    arrow = f'<path d="M0 120 L0 -100" stroke="{BRICK}" stroke-width="30" stroke-linecap="round"/><path d="M-70 -80 L0 -170 L70 -80 Z" fill="{BRICK}"/>'
    c.item(sh, arrow, 1460, 520, 1, tp, "grow")
    c.handwrite(sh, tp + 0.4, "+61%", 1460, 790, 100, BRICK, anchor="middle", surface="cream")
    label(c, sh, W(c, "three years.", t0) - 0.2, "IN THREE YEARS", 1460, 960, "tag", 36)


# 300.0 "And once you added up debt and other future commitments, the total came to around €1.35 billion."
def total_135(c, sh, t0, t1):
    bg(sh, "paper")
    tb = W(c, "added up debt", t0)
    blocks = [("DEBT", BRICK), ("WAGES OWED", "#C75D4D"), ("TRANSFER FEES", MUSTARD), ("OTHER", "#9AA3A8")]
    for k, (txt, col) in enumerate(blocks):
        c.item(sh, f'<rect x="-260" y="-70" width="520" height="140" fill="{col}" {p.S}/>' + p._t(txt, 0, 16, 40, INK if col != BRICK else WHITE),
               620, 860 - k * 150, 1, tb + k * 0.35 if k == 0 else W(c, "future commitments,", t0) - 0.3 + (k - 1) * 0.2, "drop")
    tt = W(c, "around €1.35 billion.", t0) - 0.3
    brace = f'<path d="M0 -300 q 40 0 40 40 v 220 q 0 40 40 40 q -40 0 -40 40 v 220 q 0 40 -40 40" fill="none" {p.S} stroke-width="8"/>'
    c.item(sh, brace, 930, 640, 1, tt - 0.2, "pop")
    c.handwrite(sh, tt, "≈ €1.35bn", 1340, 670, 120, BRICK, anchor="middle")
    label(c, sh, t0 + 0.1, "BARCELONA’S TOTAL", 1340, 400, "tag", 44)


# 307.9 "Which brings us to August 2021."
def august_2021(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "AUGUST", "2021", 960, 520, 1.5, tab=BAR_R, sfx="thud")


# 310.7 "Barcelona and Messi had agreed terms for a new contract."
def messi_terms(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "messi", "Lionel Messi", 520, 470, 500, rot=-3, head=(709, 80)):
        stand_in(c, sh, "barcelona", "Lionel Messi", 520, 900, 1.2, face=1, number="10", t0=t0, t1=t1, seed=60)
    contract = (f'<rect x="-260" y="-340" width="520" height="680" rx="12" fill="{WHITE}" {p.S}/>' + p._t("NEW CONTRACT", 0, -260, 46, INK)
                + "".join(f'<line x1="-200" y1="{-170 + k * 56}" x2="{200 - (k % 3) * 60}" y2="{-170 + k * 56}" stroke="{INK2}" stroke-width="5" opacity=".4"/>' for k in range(7))
                + f'<line x1="-200" y1="260" x2="0" y2="260" {p.S} stroke-width="4"/>')
    c.item(sh, contract, 1340, 560, 0.9, W(c, "agreed terms", t0) - 0.3, "drop")
    c.item(sh, bar_crest(80), 1340, 240, 1, W(c, "agreed terms", t0), "pop")
    c.handwrite(sh, W(c, "new contract.", t0) - 0.2, "agreed", 1150, 830, 64, MONEY, surface="cream")


# 314.4 "But the club announced that it couldn't complete the agreement, because of what it called financial and structural obstacles under LaLiga's rules."
def couldnt_complete(c, sh, t0, t1):
    bg(sh, "paper")
    contract = (f'<rect x="-260" y="-340" width="520" height="680" rx="12" fill="{WHITE}" {p.S}/>' + p._t("NEW CONTRACT", 0, -260, 46, INK)
                + "".join(f'<line x1="-200" y1="{-170 + k * 56}" x2="{200 - (k % 3) * 60}" y2="{-170 + k * 56}" stroke="{INK2}" stroke-width="5" opacity=".4"/>' for k in range(7)))
    c.item(sh, contract, 700, 560, 0.9, None)
    tc = W(c, "couldn’t complete", t0) - 0.1
    c.item(sh, f'<rect x="-230" y="-70" width="460" height="140" rx="14" fill="{CREAM}"/><rect x="-220" y="-60" width="440" height="120" rx="12" fill="none" stroke="{BRICK}" stroke-width="12"/>'
           + p._t("NOT COMPLETED", 0, 20, 52, BRICK), 700, 560, 1, tc, "stamp", rot=-10, sfx="stamp")
    tf = W(c, "financial and structural", t0) - 0.2
    for k, txt in enumerate(("FINANCIAL", "STRUCTURAL")):
        c.item(sh, f'<rect x="-200" y="-60" width="400" height="120" fill="#9AA3A8" {p.S}/>' + p._t(txt, 0, 16, 42, INK) +
               "".join(f'<line x1="{-200 + j * 80}" y1="-60" x2="{-200 + j * 80}" y2="60" stroke="{INK2}" stroke-width="3"/>' for j in range(1, 5)),
               1440, 420 + k * 160, 1, tf + k * 0.25, "drop")
    c.item(sh, badge("laliga", 70, "LALIGA"), 1440, 780, 1, W(c, "LaLiga’s rules.", t0) - 0.2, "pop")
    label(c, sh, tf + 0.3, "OBSTACLES", 1440, 230, "red", 46)


# 323.0 "Barcelona didn't lose Lionel Messi because the world had stopped wanting to watch him."
def world_watching(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(6):
        x, y = 300 + (k % 3) * 660, 330 + (k // 3) * 430
        c.item(sh, tv_screen(340, 200, f'<rect x="-170" y="-100" width="340" height="200" fill="#5C9A57"/><line x1="0" y1="-100" x2="0" y2="100" stroke="{WHITE}" stroke-width="4"/>'
                                       f'<circle cx="0" cy="0" r="40" fill="none" stroke="{WHITE}" stroke-width="4"/>'
                                       + p._t("10", 60, 20, 60, BAR_R)), x, y, 0.8, t0 + 0.05 + k * 0.1, "pop")
    label(c, sh, W(c, "stopped wanting", t0) - 0.1, "STILL WATCHED EVERYWHERE", 960, 540, "pill", 46)


# 328.0 "It lost him because years of financial decisions had finally caught up with the business."
def caught_up(c, sh, t0, t1):
    bg(sh, "sky")
    shopfront(c, sh, None, "bar", 1300, 900, 1.0, crest_t=t0, product=False)
    tc = W(c, "years of financial", t0)
    for k in range(5):
        i = c.item(sh, f'<rect x="-90" y="-60" width="180" height="120" rx="12" fill="{CREAM}" {p.S}/>' + p._t(str(2016 + k), 0, 16, 44, BRICK),
                   200, 860 - k * 10, 1, tc + k * 0.2, "left")
        c.tween(i, W(c, "caught up", t0) - 0.2 + k * 0.08, 0.7, "translate(0 0) scale(1)", f"translate({780 + k * 30} {-200 - k * 70}) scale(0.9)", "power2.in")
    label(c, sh, W(c, "caught up", t0), "CAUGHT UP WITH THE BUSINESS", 760, 160, "red", 40)
