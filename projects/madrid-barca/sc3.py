"""Part 4–5 — the transfer spree and amortisation, Madrid's younger/free signings and mistakes; the two Sixth Street deals
and the homeowner analogy."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import shopfront
from sc2 import ink_bar


def fee_card(c, sh, t, who, frm, fee, x, y, key=None, kit="barcelona", s=1.0, crest_name=None, w=420):
    """A signing: polaroid (or a kit player), the selling club's crest and the fee written in."""
    if not (key and ph(c, sh, t, key, who, x, y - 60 * s, int(w * s), rot=random.Random(x).choice((-3, -2, 2, 3)), how="pop")):
        stand_in(c, sh, kit, who, x, y + 300 * s, 1.0 * s, face=0, t0=sh.t0, t1=sh.t1, seed=int(x), t=t)
    if crest_name:
        c.item(sh, f'<rect x="-60" y="-60" width="120" height="120" rx="16" fill="{WHITE}" {p.S} stroke-width="4"/>' + crest(crest_name, 90, frm[:3].upper()),
               x + w * s / 2 + 110, y + 60 * s, 1, t + 0.2, "pop")
    if fee:
        c.item(sh, price_tag(fee, None, MUSTARD, INK), x, y + 300 * s, 0.9, t + 0.4, "pop", rot=-6)


# ================================================================ 334.2 "And if you want to understand where some of those decisions began, you have to go back four years, to the summer Barcelona received a world-record transfer fee."
def go_back(c, sh, t0, t1):
    bg(sh, "paper")
    X_ = timeline(c, sh, None, (2016, 2022), 260, 1660, 760)
    i = c.item(sh, f'<path d="M0 0 L-30 -50 L30 -50 Z" fill="{BRICK}" {p.S} stroke-width="4"/>', X_(2021), 700, 1.4, None)
    tb = W(c, "go back four years,", t0) - 0.2
    c.tween(i, tb, 1.2, "translate(0 0) scale(1.4)", f"translate({X_(2017) - X_(2021):.0f} 0) scale(1.4)", "power2.inOut")
    tr = W(c, "world-record transfer fee.", t0) - 0.5
    label(c, sh, tr, "WORLD-RECORD FEE", X_(2017), 470, "pill", 44)
    c.item(sh, p.cash_stack(5, 200), X_(2017), 600, 0.8, tr + 0.2, "drop")


# 344.5 "In 2017, Neymar left for Paris Saint-Germain after his €222 million release clause was activated."
def neymar_psg(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "neymar", "Neymar", 560, 460, 500, rot=-3):
        stand_in(c, sh, "barcelona", "Neymar", 560, 900, 1.2, face=1, number="11", t0=t0, t1=t1, seed=70)
    cal(c, sh, t0 + 0.2, "SUMMER", "2017", 200, 820, 0.6, tab=BAR_R)
    tp = W(c, "Paris Saint-Germain", t0) - 0.2
    c.item(sh, f'<path d="M0 0 L240 0" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M220 -30 L270 0 L220 30 Z" fill="{INK}"/>', 900, 460, 1, tp, "grow")
    c.item(sh, f'<rect x="-90" y="-90" width="180" height="180" rx="20" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 140, "PSG"), 1320, 460, 1, tp + 0.2, "pop")
    tc = W(c, "€222 million", t0) - 0.2
    cheque_eur(c, sh, tc, "FC BARCELONA", "€222m", 1340, 820, s=0.55, header="RELEASE CLAUSE", w=1000)


# 353.3 "Barcelona suddenly had a fortune to spend, and it spent it fast."
def fortune(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 520, 1010, 1.3, BARTOMEU, face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=71)
    c.item(sh, money_pile(9), 1240, 780, 1.0, W(c, "a fortune", t0) - 0.2, "drop")
    tf = W(c, "spent it fast.", t0) - 0.3
    for k in range(6):
        i = c.item(sh, money_pile(1), 1240, 700, 0.7, tf - 0.05, "pop")
        c.tween(i, tf + k * 0.08, 0.6, "translate(0 0) scale(0.7)", f"translate({300 + k * 50} {-380 + k * 90}) scale(0.7)", "power2.in")
        c.hide(i, tf + 0.6 + k * 0.08, 0.2)
    c.item(sh, Y.stopwatch(80), 1500, 300, 1, tf, "pop")


# 358.1 "Ousmane Dembélé arrived from Dortmund for €105 million."
def dembele(c, sh, t0, t1):
    bg(sh, "paper")
    fee_card(c, sh, t0 + 0.05, "Ousmane Dembélé", "Dortmund", "€105m", 960, 500, "dembele", crest_name="dortmund", w=500)
    c.item(sh, bar_crest(90), 1420, 260, 1, t0 + 0.3, "pop")
    cal(c, sh, t0 + 0.2, "", "2017", 360, 260, 0.6, tab=BAR_R)


# 363.1 "Philippe Coutinho came from Liverpool for around €120 million."
def coutinho(c, sh, t0, t1):
    bg(sh, "paper")
    fee_card(c, sh, t0 + 0.05, "Philippe Coutinho", "Liverpool", "≈ €120m", 960, 500, "coutinho", crest_name="liverpool", w=500)
    c.item(sh, bar_crest(90), 1420, 260, 1, t0 + 0.3, "pop")
    cal(c, sh, t0 + 0.2, "", "2018", 360, 260, 0.6, tab=BAR_R)


# 368.1 "In 2019, Antoine Griezmann arrived from Atlético Madrid for another €120 million."
def griezmann(c, sh, t0, t1):
    bg(sh, "paper")
    fee_card(c, sh, t0 + 0.4, "Antoine Griezmann", "Atlético", "€120m", 960, 500, "griezmann", crest_name="atletico", w=500)
    c.item(sh, bar_crest(90), 1420, 260, 1, t0 + 0.5, "pop")
    cal(c, sh, t0 + 0.05, "", "2019", 360, 260, 0.6, tab=BAR_R)


# 375.2 "Two of those deals also came with tens of millions in possible add-ons."
def add_ons(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (fee, x) in enumerate((("€105m", 460), ("≈ €120m", 960), ("€120m", 1460))):
        c.item(sh, price_tag(fee, None, MUSTARD, INK), x, 520, 1.1, None)
    ta = W(c, "possible add-ons.", t0) - 0.6
    for k, x in enumerate((460, 960)):
        c.item(sh, price_tag("+ ADD-ONS", None, "#C75D4D", WHITE), x + 40, 680, 0.9, ta + k * 0.25, "drop", rot=4)
    label(c, sh, W(c, "tens of millions", t0) - 0.1, "TENS OF MILLIONS MORE", 960, 220, "red", 44)


# 380.0 "The issue here isn't whether those players were any good. It's what those deals did to the accounts."
def not_quality(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(3):
        player(c, sh, "barcelona", 360 + k * 220, 1000, 1.0, face=1, number=str([11, 7, 17][k]), pose="celebrate" if k == 1 else "rest", t0=t0, t1=t1, seed=72 + k)
    c.item(sh, p.question(90), 580, 300, 1, t0 + 0.2, "pop")
    ta = W(c, "did to the accounts.", t0) - 0.6
    c.item(sh, Y.ledger(9, 0, 480), 1420, 560, 1, ta, "up")
    label(c, sh, ta + 0.3, "THE ACCOUNTS", 1420, 180, "tag", 46)


# 386.0 "When a club pays €100 million for a player on a five-year contract, it doesn't usually record that cost all at once."
def pays_100(c, sh, t0, t1):
    bg(sh, "paper")
    player(c, sh, "generic_a", 360, 1000, 1.2, face=1, number="9", t0=t0, t1=t1, seed=80, crest=None)
    tp = W(c, "€100 million", t0) - 0.2
    c.item(sh, price_tag("€100m", 260, MUSTARD, INK), 360, 380, 1.1, tp, "pop", rot=-5)
    tf = W(c, "five-year contract,", t0) - 0.3
    for k in range(5):
        c.item(sh, year_card(k + 1), 820 + k * 220, 400, 1, tf + k * 0.08, "pop")
    ta = W(c, "all at once.", t0) - 0.3
    c.item(sh, f'<rect x="-520" y="-70" width="1040" height="140" rx="16" fill="{CREAM}" {p.S}/>' + p._t("€100m IN YEAR 1?", 0, 18, 56, INK), 1260, 700, 1, ta - 0.6, "pop")
    c.strike(sh, ta + 0.1, 1260, 700, 560)


# 394.1 "It spreads it out, in this case €20 million a year, every year, for five years."
def spread_out(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="280" y1="{base}" x2="1660" y2="{base}" {p.S} stroke-width="6"/>')
    ts = W(c, "€20 million a year,", t0) - 0.2
    for k in range(5):
        x = 420 + k * 280
        label(c, sh, t0, f"YEAR {k + 1}", x, base + 60, "plain", 36)
        ink_bar(c, sh, x, base, 260, MUSTARD, ts + k * 0.35, 180)
        c.handwrite(sh, ts + 0.3 + k * 0.35, "€20m", x, base - 300, 60, INK, anchor="middle", d=0.35, sfx=None)
    label(c, sh, t0 + 0.1, "€100m SPREAD OVER FIVE YEARS", 960, 150, "tag", 44)


# 400.1 "That's called amortisation."
def amortisation(c, sh, t0, t1):
    bg(sh, "paper")
    c.text(sh, t0 + 0.1, "AMORTISATION", 960, 470, 130, INK, style="card", sfx="pop")
    label(c, sh, t0 + 0.5, "the fee, spread over the contract", 960, 680, "plain", 50, color=INK2)


# 402.1 "And it sits on top of the player's wages, bonuses and other associated costs."
def on_top(c, sh, t0, t1):
    bg(sh, "paper")
    stack = (("AMORTISATION €20m", MUSTARD, None), ("WAGES", "#C75D4D", "wages,"), ("BONUSES", "#7FA6A0", "bonuses"), ("OTHER COSTS", "#9AA3A8", "other associated"))
    for k, (txt, col, w) in enumerate(stack):
        tk = sh.t0 if w is None else W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-330" y="-60" width="660" height="120" fill="{col}" {p.S}/>' + p._t(txt, 0, 16, 42, INK if col != "#C75D4D" else WHITE),
               960, 880 - k * 140, 1, tk, "drop" if w else None)
    label(c, sh, t0 + 0.2, "EVERY YEAR OF THE CONTRACT", 960, 160, "tag", 40)


# 407.7 "It's an accounting entry, not necessarily the payment schedule."
def entry_not_payment(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, Y.ledger(9, 0, 500), 560, 560, 1, t0 + 0.05, "up")
    label(c, sh, t0 + 0.2, "ACCOUNTING ENTRY", 560, 170, "tag", 40)
    tp = W(c, "payment schedule.", t0) - 0.5
    sched = (f'<rect x="-300" y="-260" width="600" height="520" rx="16" fill="{WHITE}" {p.S}/>' + p._t("PAYMENTS", 0, -190, 46, INK)
             + "".join(f'<rect x="-220" y="{-120 + k * 80}" width="{[440, 120, 300, 80][k]}" height="44" rx="8" fill="{MONEY}" {p.S} stroke-width="4"/>' for k in range(4)))
    c.item(sh, sched, 1380, 580, 0.9, tp, "up")
    c.item(sh, f'<path d="M-60 0 L60 0 M-60 30 L60 -30" stroke="{BRICK}" stroke-width="16"/>', 960, 560, 1, tp + 0.3, "pop")
    label(c, sh, tp + 0.2, "NOT NECESSARILY THE SAME", 1380, 950, "red", 34)


# 411.8 "But it means a signing can stop helping you on the pitch long before it stops costing you in the accounts."
def stop_helping(c, sh, t0, t1):
    bg(sh, "paper")
    X_ = timeline(c, sh, None, (1, 5), 360, 1560, 820)
    pl = player(c, sh, "generic_b", 520, 740, 0.85, face=1, number="9", pose="celebrate", t0=t0, t1=t1, seed=81, crest=None)
    th = W(c, "stop helping you", t0)
    pl.pose(th, "shrug")
    pl.move(th, 0.8, x=700)
    c.item(sh, f'<rect x="0" y="-22" width="{X_(5) - X_(1):.0f}" height="44" fill="{MUSTARD}" {p.S} stroke-width="5"/>', X_(1), 900, 1, None)
    label(c, sh, t0 + 0.1, "COST IN THE ACCOUNTS", 960, 150, "tag", 36)
    tc = W(c, "long before", t0)
    c.item(sh, f'<rect x="-6" y="-60" width="12" height="120" fill="{BRICK}"/>' + p._t("STOPS HELPING", 0, 100, 32, BRICK), X_(2), 820, 1, tc, "pop")
    c.item(sh, f'<rect x="-6" y="-60" width="12" height="120" fill="{INK}"/>' + p._t("STOPS COSTING", 0, 100, 32, INK), X_(5), 820, 1, W(c, "stops costing", t0), "pop")


# 419.0 "Sign several expensive players in a short space of time, on big wages, and you lock in years of costs before you know which ones will work."
def lock_in(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(4):
        pl = player(c, sh, "barcelona", 300 + k * 200, 1010, 0.9, face=1, number=str(k + 7), t0=t0, t1=t1, seed=82 + k)
        pl.enter(t0 + 0.05 + k * 0.15, "left", 0.45, dist=600)
    tw = W(c, "big wages,", t0) - 0.1
    for k in range(4):
        c.item(sh, price_tag("€€€", 150, "#C75D4D", WHITE), 300 + k * 200, 470, 0.7, tw + k * 0.08, "pop", rot=-6)
    tl_ = W(c, "lock in years", t0) - 0.1
    c.item(sh, Y.chain_ball("COSTS"), 1420, 700, 0.9, tl_, "drop", sfx="thud")
    c.item(sh, p.question(80), 1420, 300, 1, W(c, "which ones will work.", t0) - 0.4, "pop")


# 428.6 "Madrid's approach evolved in a different direction."
def madrid_direction(c, sh, t0, t1):
    bg(sh, "sky")
    post = (f'<rect x="-14" y="-460" width="28" height="460" fill="{WOOD}" {p.S} stroke-width="5"/>'
            f'<path d="M0 -420 L-340 -420 L-380 -370 L-340 -320 L0 -320 Z" fill="{BAR_R}" {p.S}/>'
            f'<path d="M0 -280 L340 -280 L380 -230 L340 -180 L0 -180 Z" fill="{MAD}" {p.S}/>')
    c.item(sh, post, 960, 920, 1, t0 + 0.05, "up")
    c.item(sh, bar_crest(70), 780, 550, 1, t0 + 0.3, "pop")
    c.item(sh, mad_crest(70), 1140, 690, 1, W(c, "different direction.", t0) - 0.4, "pop")


# 431.7 "The club that built its name on the Galácticos started buying talent earlier."
def galacticos(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(5):
        star = p.sparkle_star(70, MADG)
        c.item(sh, star, 260 + k * 170, 260 + (k % 2) * 80, 1, t0 + 0.05 + k * 0.08, "pop")
    label(c, sh, W(c, "Galácticos", t0) - 0.1, "THE GALÁCTICOS", 600, 460, "pill", 48)
    te = W(c, "buying talent earlier.", t0) - 0.5
    for k, (age, s) in enumerate(((17, 0.75), (19, 0.85), (21, 0.95))):
        pl = player(c, sh, "realmadrid_c", 1150 + k * 220, 1010, s, face=-1, number=str(age), t0=t0, t1=t1, seed=90 + k)
        pl.enter(te + k * 0.15, "right", 0.5, dist=700)
    label(c, sh, te + 0.3, "YOUNGER", 1370, 360, "tag", 44)


# 436.6 "Vinícius Júnior and Rodrygo were signed as teenagers from Brazil."
def vini_rodrygo(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, W(c, "Vinícius", t0) - 0.2, "vinicius", "Vinícius Júnior", 560, 470, 480, rot=-3):
        player(c, sh, "brazil_y", 560, 900, 1.2, face=1, number="7", t0=t0, t1=t1, seed=93)
    if not ph(c, sh, W(c, "Rodrygo", t0) - 0.2, "rodrygo2", "Rodrygo", 1300, 470, 480, rot=3):
        stand_in(c, sh, "brazil_y", "Rodrygo", 1300, 900, 1.1, face=-1, number="10", t0=t0, t1=t1, seed=94, t=W(c, "Rodrygo", t0) - 0.2)
    tt = W(c, "as teenagers", t0) - 0.1
    label(c, sh, tt, "SIGNED AS TEENAGERS", 930, 940, "pill", 40)
    c.item(sh, f'<rect x="-75" y="-50" width="150" height="100" fill="#2F9E4F" {p.S} stroke-width="4"/><path d="M-60 0 L0 -38 L60 0 L0 38 Z" fill="#F2C511"/><circle r="22" fill="#1F4FA0"/>',
           930, 200, 1, W(c, "from Brazil.", t0) - 0.2, "pop")


# 441.4 "Eduardo Camavinga arrived from Rennes at 18."
def camavinga(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "camavinga2", "Eduardo Camavinga", 760, 470, 500, rot=-2):
        stand_in(c, sh, "realmadrid_c", "Eduardo Camavinga", 760, 900, 1.2, face=1, number="12", t0=t0, t1=t1, seed=95)
    c.item(sh, f'<rect x="-80" y="-80" width="160" height="160" rx="20" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("rennes", 120, "SRF"), 1300, 360, 1, W(c, "from Rennes", t0) - 0.1, "pop")
    ta = W(c, "at 18.", t0) - 0.2
    c.item(sh, f'<circle r="110" fill="{MUSTARD}" {p.S} stroke-width="7"/>' + p._t("18", 0, 36, 100, INK), 1300, 680, 1, ta, "pop")
    label(c, sh, ta + 0.2, "AGE", 1300, 830, "plain", 40)


# 445.1 "Players like that can grow in value on the pitch and commercially over many years."
def grow_value(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="300" y1="{base}" x2="1620" y2="{base}" {p.S} stroke-width="6"/><line x1="300" y1="{base}" x2="300" y2="260" {p.S} stroke-width="6"/>')
    curve = f'<path d="M300 {base - 40} C 700 {base - 60} 1000 {base - 200} 1560 320" fill="none" stroke="{MONEY}" stroke-width="16" stroke-linecap="round" stroke-dasharray="1700" stroke-dashoffset="1700" id="gv{sh.i}"/>'
    sh.add(curve)
    c.draw_on(f"#gv{sh.i}", t0 + 0.3, 2.0, 1700)
    pl = player(c, sh, "realmadrid_c", 460, base, 0.7, face=1, number="20", t0=t0, t1=t1, seed=96)
    pl.move(t0 + 0.5, 2.2, x=1380, y=base, s=1.05)
    label(c, sh, W(c, "on the pitch", t0) - 0.1, "ON THE PITCH", 760, 300, "tag", 36)
    label(c, sh, W(c, "commercially", t0) - 0.1, "COMMERCIALLY", 760, 390, "pill", 36)
    label(c, sh, W(c, "many years.", t0) - 0.3, "YEARS →", 1560, 940, "plain", 36)


# 450.8 "Madrid still paid big money when it thought the opportunity was worth it, as it did for Jude Bellingham in 2023."
def bellingham(c, sh, t0, t1):
    bg(sh, "paper")
    tb = W(c, "Jude Bellingham", t0) - 0.4
    c.item(sh, mad_crest(100), 1380, 140, 1, t0 + 0.1, "pop")
    c.item(sh, money_pile(6), 1380, 760, 0.9, W(c, "big money", t0) - 0.2, "drop")
    if not ph(c, sh, tb, "bellingham", "Jude Bellingham", 660, 470, 500, rot=-3):
        player(c, sh, "realmadrid_c", 660, 900, 1.2, face=1, number="5", t0=t0, t1=t1, seed=97)
    cal(c, sh, W(c, "in 2023.", t0) - 0.2, "", "2023", 1640, 330, 0.7, tab=MADP)
    label(c, sh, W(c, "worth it,", t0) - 0.2, "WORTH IT", 1380, 520, "pill", 40)


# 458.3 "But it also waited for contracts to run out."
def contracts_run_out(c, sh, t0, t1):
    bg(sh, "paper")
    cont = (f'<rect x="-240" y="-320" width="480" height="640" rx="12" fill="{WHITE}" {p.S}/>' + p._t("CONTRACT", 0, -240, 46, INK)
            + "".join(f'<line x1="-180" y1="{-150 + k * 56}" x2="{180 - (k % 3) * 60}" y2="{-150 + k * 56}" stroke="{INK2}" stroke-width="5" opacity=".4"/>' for k in range(6)))
    c.item(sh, cont, 700, 560, 0.9, t0 + 0.05, "pop")
    c.item(sh, Y.stopwatch(120), 1320, 520, 1, t0 + 0.2, "pop")
    tr = W(c, "run out.", t0) - 0.3
    c.item(sh, f'<rect x="-200" y="-60" width="400" height="120" rx="14" fill="{CREAM}"/><rect x="-190" y="-50" width="380" height="100" rx="12" fill="none" stroke="{MONEY}" stroke-width="10"/>'
           + p._t("EXPIRED", 0, 18, 52, MONEY), 700, 560, 1, tr, "stamp", rot=-8, sfx="stamp")


# 461.7 "Antonio Rüdiger arrived from Chelsea in 2022, and Kylian Mbappé arrived from PSG in 2024, both without a conventional transfer fee."
def free_arrivals(c, sh, t0, t1):
    bg(sh, "paper")
    tr = W(c, "Antonio Rüdiger", t0) - 0.2
    if not ph(c, sh, tr, "rudiger", "Antonio Rüdiger", 560, 440, 440, rot=-3):
        stand_in(c, sh, "realmadrid_c", "Antonio Rüdiger", 560, 900, 1.1, face=1, number="22", t0=t0, t1=t1, seed=98, t=tr)
    c.item(sh, badge("chelsea", 70, "CHELSEA"), 560, 820, 1, W(c, "from Chelsea", t0) - 0.1, "pop")
    label(c, sh, W(c, "in 2022,", t0) - 0.1, "2022", 560, 950, "tag", 36)
    tm = W(c, "and Kylian Mbappé", t0) - 0.1
    if not ph(c, sh, tm, "mbappe", "Kylian Mbappé", 1360, 440, 440, rot=3):
        stand_in(c, sh, "realmadrid_c", "Kylian Mbappé", 1360, 900, 1.1, face=-1, number="9", t0=t0, t1=t1, seed=99, t=tm)
    c.item(sh, badge("psg", 70, "PSG"), 1360, 820, 1, W(c, "from PSG", t0) - 0.1, "pop")
    label(c, sh, W(c, "in 2024,", t0) - 0.1, "2024", 1360, 950, "tag", 36)
    tf = W(c, "without a conventional", t0) - 0.1
    c.item(sh, price_tag("€0 FEE", 230, MONEY, WHITE), 960, 260, 1.1, tf, "stamp", sfx="stamp", rot=-6)


# 472.9 "Although a free transfer is not a free footballer."
def not_free(c, sh, t0, t1):
    bg(sh, "paper")
    c.text(sh, t0 + 0.1, "FREE TRANSFER", 960, 380, 100, INK, style="card")
    tn = W(c, "not a free footballer.", t0) - 0.4
    c.text(sh, tn, "≠ FREE FOOTBALLER", 960, 640, 96, BRICK, style="plain")


# 476.8 "Signing bonuses, wages and agent fees can still be enormous."
def bonuses_wages(c, sh, t0, t1):
    bg(sh, "wall")
    pl = player(c, sh, "realmadrid_c", 420, 1010, 1.2, face=1, pose="present", mouth="grin", number="9", t0=t0, t1=t1, seed=100)
    items = (("Signing bonuses,", "SIGNING BONUS", MUSTARD), ("wages", "WAGES", "#C75D4D"), ("agent fees", "AGENT FEES", "#7FA6A0"))
    for k, (w, txt, col) in enumerate(items):
        tk = W(c, w, t0) - 0.1
        c.item(sh, f'<rect x="-260" y="-70" width="520" height="140" rx="20" fill="{col}" {p.S}/>' + p._t(txt, 0, 16, 46, INK if col != "#C75D4D" else WHITE),
               1260, 300 + k * 180, 1, tk, "right")
    label(c, sh, W(c, "enormous.", t0) - 0.3, "STILL ENORMOUS", 1260, 880, "red", 46)


# 481.8 "And Madrid has made expensive mistakes too."
def madrid_mistakes(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 960, 1010, 1.4, PEREZ, face=0, pose="facepalm", mouth="frown", t0=t0, t1=t1, seed=101)
    c.item(sh, mad_crest(90), 960, 220, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "expensive mistakes", t0) - 0.1, "EXPENSIVE MISTAKES TOO", 960, 360, "red", 44)


# 485.2 "Eden Hazard and Luka Jović both arrived for big fees in 2019 and never came close to delivering the value Madrid had expected."
def hazard_jovic(c, sh, t0, t1):
    bg(sh, "paper")
    th = W(c, "Eden Hazard", t0) - 0.2
    if not ph(c, sh, th, "hazard", "Eden Hazard", 560, 440, 460, rot=-3):
        stand_in(c, sh, "realmadrid_c", "Eden Hazard", 560, 900, 1.1, face=1, number="7", t0=t0, t1=t1, seed=102, t=th)
    tj = W(c, "Luka Jović", t0) - 0.2
    if not ph(c, sh, tj, "jovic2", "Luka Jović", 1360, 440, 460, rot=3):
        stand_in(c, sh, "realmadrid_c", "Luka Jović", 1360, 900, 1.1, face=-1, number="18", t0=t0, t1=t1, seed=103, t=tj)
    tf = W(c, "big fees", t0) - 0.1
    label(c, sh, tf, "BIG FEES · 2019", 960, 160, "tag", 40)
    te = W(c, "never came close", t0) - 0.1
    arrow = f'<path d="M-200 -120 C -60 -120 40 0 160 120" fill="none" stroke="{BRICK}" stroke-width="22" stroke-linecap="round"/><path d="M120 120 L180 140 L170 80 Z" fill="{BRICK}"/>'
    c.item(sh, arrow, 960, 860, 1, te, "pop")
    label(c, sh, te + 0.3, "VALUE EXPECTED?", 960, 980, "red", 36)


# 495.2 "Barcelona, for its part, has increasingly benefited from its academy."
def barca_academy(c, sh, t0, t1):
    bg(sh, "sky")
    house = (f'<rect x="-320" y="-300" width="640" height="300" fill="#E9D9C9" {p.S}/><path d="M-360 -300 L0 -470 L360 -300 Z" fill="{BAR_R}" {p.S}/>'
             f'<rect x="-60" y="-160" width="120" height="160" fill="{BAR_B}" {p.S} stroke-width="5"/>'
             + "".join(f'<rect x="{x - 55}" y="-250" width="110" height="80" fill="#BFD8E0" {p.S} stroke-width="5"/>' for x in (-200, 200)))
    c.item(sh, house, 560, 900, 1, t0 + 0.05, "up")
    label(c, sh, t0 + 0.2, "ACADEMY", 560, 520, "tag", 40)
    ta = W(c, "benefited from", t0) - 0.2
    for k in range(4):
        pl = player(c, sh, "barcelona", 560, 1010, 0.8, face=1, number=str(k + 2), t0=t0, t1=t1, seed=104 + k)
        pl.move(ta + k * 0.3, 0.9, x=1100 + k * 190)


# 500.1 "So this isn't a story about one patient club and one reckless one."
def not_patient_reckless(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.signboard("PATIENT", 340, MONEY, WHITE, 50), 600, 420, 1, W(c, "patient club", t0) - 0.2, "pop", rot=-4)
    c.item(sh, Y.signboard("RECKLESS", 360, BRICK, WHITE, 50), 1320, 420, 1, W(c, "reckless one.", t0) - 0.3, "pop", rot=4)
    c.item(sh, mad_crest(90), 600, 620, 1, W(c, "patient club", t0), "pop")
    c.item(sh, bar_crest(90), 1320, 620, 1, W(c, "reckless one.", t0), "pop")
    ts = W(c, "this isn’t a story", t0) + 1.6
    c.strike(sh, ts, 600, 420, 360)
    c.strike(sh, ts + 0.3, 1320, 420, 380)


# 504.9 "It's about what a whole portfolio of decisions does to a club's freedom."
def portfolio(c, sh, t0, t1):
    bg(sh, "paper")
    r = random.Random(7)
    for k in range(12):
        x, y = 320 + (k % 4) * 170, 330 + (k // 4) * 170
        col = [MONEY, BRICK, MUSTARD][r.randrange(3)]
        c.item(sh, f'<rect x="-70" y="-70" width="140" height="140" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/><circle r="34" fill="{col}" {p.S} stroke-width="4"/>',
               x, y, 1, t0 + 0.05 + k * 0.05, "pop")
    label(c, sh, W(c, "portfolio", t0), "A PORTFOLIO OF DECISIONS", 580, 870, "tag", 40)
    tf = W(c, "club’s freedom.", t0) - 0.5
    bird = (f'<path d="M-120 0 Q -60 -80 0 -10 Q 60 -80 120 0 Q 60 -30 0 20 Q -60 -30 -120 0 Z" fill="{SKY}" {p.S}/>')
    i = c.item(sh, bird, 1400, 600, 1.4, tf, "pop")
    c.tween(i, tf + 0.4, 1.4, "translate(0 0) scale(1.4)", "translate(120 -240) scale(1.4)", "sine.out")
    label(c, sh, tf + 0.2, "FREEDOM", 1400, 820, "pill", 50)


# 510.0 "But buying footballers is only one way these clubs spend their money."
def one_way(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.shopwindow(f'<g transform="translate(0 40)">{p.football(50)}</g>', "TRANSFER MARKET"), 560, 600, 0.85, t0 + 0.05, "pop")
    label(c, sh, W(c, "only one way", t0) - 0.1, "ONLY ONE WAY", 1400, 180, "tag", 44)
    to = W(c, "spend their money.", t0) - 0.3
    for k, txt in enumerate(("STADIUMS", "DEALS", "INVESTORS")):
        c.item(sh, f'<rect x="-200" y="-60" width="400" height="120" rx="16" fill="{CREAM}" {p.S}/>' + p._t(txt, 0, 16, 44, INK2), 1400, 360 + k * 170, 1, to + k * 0.15, "pop")


# 514.5 "In 2022, both of them made deals that reveal an even more fascinating difference in how they think about the future."
def deals_2022(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    cal(c, sh, t0 + 0.05, "", "2022", 960, 220, 0.8, tab=INK2)
    for k, (x, club) in enumerate(((560, "mad"), (1360, "bar"))):
        doc = (f'<rect x="-230" y="-290" width="460" height="580" rx="12" fill="{WHITE}" {p.S}/>' + p._t("DEAL", 0, -210, 50, INK)
               + "".join(f'<line x1="-170" y1="{-120 + j * 56}" x2="{170 - (j % 3) * 50}" y2="{-120 + j * 56}" stroke="{INK2}" stroke-width="5" opacity=".4"/>' for j in range(6)))
        c.item(sh, doc, x, 640, 0.8, W(c, "made deals", t0) - 0.2 + k * 0.2, "drop")
        c.item(sh, mad_crest(70) if club == "mad" else bar_crest(70), x, 500, 1, W(c, "made deals", t0) + k * 0.2, "pop")
    tf = W(c, "about the future.", t0) - 0.4
    c.item(sh, p.bulb(), 960, 620, 1.1, tf, "pop")


# 523.2 "The firm both clubs turned to was Sixth Street, an American investment company."
def sixth_street(c, sh, t0, t1):
    bg(sh, "sky")
    tower = (f'<rect x="-220" y="-700" width="440" height="700" fill="#2E3E48" {p.S}/>'
             + "".join(f'<rect x="{-180 + (k % 4) * 95}" y="{-650 + (k // 4) * 90}" width="60" height="56" fill="{MUSTARD}" opacity=".75"/>' for k in range(28))
             + f'<rect x="-200" y="-780" width="400" height="90" rx="12" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t("SIXTH STREET", 0, -720, 44, INK))
    c.item(sh, tower, 1340, 960, 1, t0 + 0.05, "up")
    s6 = char(c, sh, 760, 1010, 1.3, SIXTH, face=1, pose="cross", mouth="grin", t0=t0, t1=t1, seed=110)
    c.item(sh, p.briefcase(), 560, 900, 0.8, t0 + 0.3, "pop")
    c.item(sh, Y.flag_us(160, 104), 1700, 360, 1, W(c, "American", t0) - 0.1, "pop")
    label(c, sh, W(c, "investment company.", t0) - 0.3, "US INVESTMENT FIRM", 760, 200, "tag", 40)


# 528.7 "In May 2022, Real Madrid announced a partnership with Sixth Street and Legends, an events and hospitality company."
def madrid_partners(c, sh, t0, t1):
    bg(sh, "wall")
    pz = char(c, sh, 420, 1010, 1.2, PEREZ, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=111)
    s6 = char(c, sh, 960, 1010, 1.2, SIXTH, face=-1, pose="present", t0=t0, t1=t1, seed=112)
    lg = char(c, sh, 1500, 1010, 1.2, dict(hair="short", hair_color="#5A4632", **C.executive("grey", tie=MUSTARD, pin=MUSTARD)), face=-1, pose="present", t0=t0, t1=t1, seed=113)
    s6.enter(W(c, "Sixth Street", t0) - 0.3, "right", 0.5, dist=900)
    lg.enter(W(c, "and Legends,", t0) - 0.2, "right", 0.5, dist=600)
    cal(c, sh, t0 + 0.1, "MAY", "2022", 220, 200, 0.6, tab=MADP)
    c.item(sh, mad_crest(80), 420, 310, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "Sixth Street", t0), "SIXTH STREET", 960, 330, "tag", 36)
    label(c, sh, W(c, "and Legends,", t0), "LEGENDS", 1500, 330, "tag", 36)
    label(c, sh, W(c, "events and hospitality", t0) - 0.1, "EVENTS & HOSPITALITY", 1500, 430, "pill", 30)
    c.item(sh, p.handshake_burst(), 690, 560, 1, W(c, "a partnership", t0) - 0.1, "pop")


# 537.0 "In return for around €360 million, Sixth Street got the right to take part in certain new businesses at the rebuilt Bernabéu for 20 years."
def bernabeu_rights(c, sh, t0, t1):
    bg(sh, "paper")
    tc = W(c, "around €360 million,", t0) - 0.3
    cheque_eur(c, sh, tc, "REAL MADRID", "≈ €360m", 560, 330, s=0.75, header="SIXTH STREET & LEGENDS", w=1000)
    if not ph(c, sh, W(c, "rebuilt Bernabéu", t0) - 0.3, "bernabeu", "Santiago Bernabéu", 1340, 470, 620, rot=2, person=False):
        c.item(sh, Y.new_stadium(700, MADP, "BERNABÉU"), 1340, 600, 1, W(c, "rebuilt Bernabéu", t0) - 0.3, "up")
    tb = W(c, "new businesses", t0) - 0.2
    for k, txt in enumerate(("EVENTS", "TOURS", "HOSPITALITY")):
        c.item(sh, f'<rect x="-150" y="-44" width="300" height="88" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 14, 36, INK), 380 + k * 330, 720, 1, tb + k * 0.15, "pop")
    ty = W(c, "for 20 years.", t0) - 0.2
    c.item(sh, f'<circle r="100" fill="{MUSTARD}" {p.S} stroke-width="7"/>' + p._t("20", 0, 20, 80, INK) + p._t("YEARS", 0, 62, 26, INK), 1340, 920, 1, ty, "pop")


# 547.5 "The proceeds from those businesses were reportedly to be split 70% to Madrid and 30% to its new partners."
def split_70_30(c, sh, t0, t1):
    bg(sh, "paper")
    ts = W(c, "70%", t0) - 0.3
    pie_slices(c, sh, 760, 560, 300, (0.7, 0.3), (MAD, "#2E3E48"), ts)
    c.item(sh, mad_crest(100), 640, 600, 1, ts + 0.2, "pop")
    label(c, sh, ts + 0.1, "70% MADRID", 1380, 420, "tag", 50)
    label(c, sh, W(c, "30%", t0) - 0.1, "30% NEW PARTNERS", 1380, 600, "pill", 46)
    label(c, sh, W(c, "reportedly", t0), "REPORTEDLY", 760, 960, "plain", 34, color=INK2)


# 555.5 "The idea was to turn the Bernabéu into an entertainment venue that makes money all year round."
def year_round(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.new_stadium(820, MADP, "BERNABÉU"), 700, 700, 1, None)
    te = W(c, "entertainment venue", t0) - 0.2
    for k, (txt, col) in enumerate((("CONCERT", BRICK), ("TOUR", SKY), ("EVENT", MUSTARD))):
        c.item(sh, Y.signboard(txt, 260, col, WHITE if col == BRICK else INK, 40), 450 + k * 250, 330, 1, te + k * 0.15, "drop")
    ty = W(c, "all year round.", t0) - 0.5
    for k, m in enumerate(("JAN", "APR", "JUL", "OCT")):
        c.item(sh, month_card(m), 1440 + (k % 2) * 210, 460 + (k // 2) * 200, 1, ty + k * 0.1, "pop")


# 562.0 "And Madrid said the money could be invested across any of the club's activities."
def any_activity(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, money_pile(5), 960, 640, 1, t0 + 0.05, "pop")
    acts = ("FOOTBALL", "BASKETBALL", "STADIUM", "ACADEMY", "WOMEN’S TEAM")
    ta = W(c, "any of the club’s", t0) - 0.2
    for k, txt in enumerate(acts):
        a = -math.pi * (0.1 + 0.2 * k)
        x, y = 960 + 600 * math.cos(a), 640 + 420 * math.sin(a)
        c.item(sh, f'<rect x="-170" y="-44" width="340" height="88" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 14, 32, INK), x, y, 1, ta + k * 0.12, "pop")
    label(c, sh, t0 + 0.2, "MADRID’S MONEY TO USE", 960, 960, "tag", 38)


# 567.2 "A few weeks later, Sixth Street did a deal with Barcelona too."
def barca_deal(c, sh, t0, t1):
    bg(sh, "wall")
    lp = char(c, sh, 560, 1010, 1.25, LAPORTA, face=1, pose="present", t0=t0, t1=t1, seed=114)
    s6 = char(c, sh, 1360, 1010, 1.25, SIXTH, face=-1, pose="present", t0=t0, t1=t1, seed=115)
    s6.enter(t0 + 0.1, "right", 0.5, dist=800)
    c.item(sh, bar_crest(80), 560, 300, 1, t0 + 0.2, "pop")
    c.item(sh, p.handshake_burst(), 960, 560, 1, W(c, "did a deal", t0) - 0.1, "pop")
    label(c, sh, W(c, "A few weeks later,", t0), "A FEW WEEKS LATER", 960, 140, "tag", 40)


# 571.3 "In June 2022, Sixth Street agreed to invest €207.5 million for 10% of Barcelona's LaLiga television income."
def tv_10(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "JUNE", "2022", 220, 200, 0.6, tab=BAR_R)
    tv_ = tv_screen(520, 300, f'<rect x="-260" y="-150" width="520" height="300" fill="#5C9A57"/>' + f'<g transform="translate(0 0)">{bar_crest(100)}</g>')
    c.item(sh, tv_, 640, 560, 1, t0 + 0.1, "pop")
    c.item(sh, badge("laliga", 60, "LALIGA"), 640, 300, 1, W(c, "LaLiga television", t0) - 0.1, "pop")
    tm = W(c, "€207.5 million", t0) - 0.2
    c.handwrite(sh, tm, "€207.5m", 1400, 360, 100, MONEY, anchor="middle")
    tp = W(c, "for 10%", t0) - 0.2
    pie_slices(c, sh, 1400, 680, 180, (0.1, 0.9), ("#2E3E48", "#E9D9C9"), tp)
    label(c, sh, tp + 0.2, "10% OF LEAGUE TV INCOME", 1400, 920, "tag", 34)


# 581.9 "In July, another €311 million increased that share to 25%."
def tv_25(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "JULY", "2022", 220, 200, 0.6, tab=BAR_R)
    tm = W(c, "€311 million", t0) - 0.2
    c.handwrite(sh, tm, "+ €311m", 640, 460, 110, MONEY, anchor="middle")
    tp = W(c, "to 25%.", t0) - 0.4
    pie_slices(c, sh, 1300, 560, 260, (0.1, 0.9), ("#2E3E48", "#E9D9C9"), None)
    pie_slices(c, sh, 1300, 560, 260, (0.25, 0.75), ("#2E3E48", "#E9D9C9"), tp)
    label(c, sh, tp + 0.3, "25%", 1300, 900, "pill", 60)


# 588.5 "In total, Barcelona secured more than €518 million in external capital in exchange for a quarter of its league television rights over an agreed 25-year period."
def total_518(c, sh, t0, t1):
    bg(sh, "paper")
    tm = W(c, "more than €518 million", t0) - 0.2
    c.item(sh, money_pile(8), 560, 700, 1, tm - 0.3, "drop")
    c.handwrite(sh, tm + 0.2, "€518m+", 560, 360, 120, MONEY, anchor="middle")
    tq = W(c, "a quarter", t0) - 0.2
    pie_slices(c, sh, 1360, 460, 200, (0.25, 0.75), ("#2E3E48", "#E9D9C9"), tq)
    label(c, sh, tq + 0.2, "¼ OF LEAGUE TV RIGHTS", 1360, 720, "tag", 34)
    ty = W(c, "25-year period.", t0) - 0.4
    c.item(sh, f'<rect x="-260" y="-50" width="520" height="100" rx="16" fill="{MUSTARD}" {p.S}/>' + p._t("FOR 25 YEARS", 0, 16, 46, INK), 1360, 880, 1, ty, "pop")


# 601.6 "Barcelona needed room to register players and stay competitive, while it repaired its balance sheet."
def need_room(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, door(300, 520, BAR_B, "REGISTRATION"), 1360, 900, 1, None)
    for k in range(3):
        pl = player(c, sh, "barcelona", 520 + k * 200, 1010, 0.95, face=1, number=str(k + 14), t0=t0, t1=t1, seed=120 + k)
    tr = W(c, "register players", t0) - 0.1
    c.item(sh, f'<rect x="-140" y="-50" width="280" height="100" rx="12" fill="{CREAM}"/><rect x="-130" y="-40" width="260" height="80" rx="10" fill="none" stroke="{BRICK}" stroke-width="8"/>'
           + p._t("NO ROOM", 0, 14, 40, BRICK), 1360, 300, 1, tr, "stamp", sfx="stamp")
    tb = W(c, "repaired its balance", t0) - 0.2
    c.item(sh, X.crane(360), 220, 900, 0.6, tb, "up")
    label(c, sh, tb + 0.2, "REPAIRING THE BALANCE SHEET", 760, 190, "tag", 36)


# 607.9 "So it pulled what Laporta called economic levers."
def levers(c, sh, t0, t1):
    bg(sh, "wall")
    lp = char(c, sh, 560, 1010, 1.3, LAPORTA, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=123)
    panel = f'<rect x="-360" y="-260" width="720" height="520" rx="24" fill="#9AA3A8" {p.S}/>'
    c.item(sh, panel, 1360, 620, 1, None)
    for k in range(3):
        lv = f'<rect x="-14" y="-220" width="28" height="220" rx="12" fill="{INK}"/><circle cx="0" cy="-230" r="40" fill="{BAR_R}" {p.S} stroke-width="5"/><rect x="-60" y="-10" width="120" height="40" rx="10" fill="{INK}"/>'
        i = c.item(sh, lv, 1160 + k * 200, 760, 1, None)
        tp = W(c, "economic levers.", t0) - 0.3 + k * 0.25
        c.tween(i, tp, 0.4, "translate(0 0) rotate(-30)", "translate(0 0) rotate(30)", "back.out(1.6)")
    label(c, sh, W(c, "economic levers.", t0) - 0.2, "“ECONOMIC LEVERS”", 1360, 240, "pill", 48)


# 611.8 "They turned the value of future income into money and accounting gains it could use straight away."
def future_now(c, sh, t0, t1):
    bg(sh, "paper")
    X_ = timeline(c, sh, None, (2022, 2047), 300, 1620, 760)
    tf = W(c, "future income", t0) - 0.2
    ids = []
    for k in range(5):
        ids.append(c.item(sh, p.cash_stack(2, 110), X_(2027 + k * 5), 680, 0.8, tf + k * 0.08, "pop"))
    tm = W(c, "into money", t0)
    for k, i in enumerate(ids):
        c.tween(i, tm + k * 0.1, 0.8, "translate(0 0) scale(0.8)", f"translate({X_(2022) - X_(2027 + k * 5):.0f} {-260 - k * 20}) scale(0.8)", "power2.inOut")
    label(c, sh, W(c, "straight away.", t0) - 0.4, "NOW", X_(2022) + 120, 190, "red", 54)
    label(c, sh, t0 + 0.1, "FUTURE INCOME", 1100, 560, "tag", 36)


# 618.5 "The first TV deal alone allowed the club to book a €267 million accounting gain, helping create the financial conditions for registering new signings."
def gain_267(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("ACCOUNTS 2021–22", 3, 640, "#E9D9C9"), 640, 560, 1, t0 + 0.05, "up")
    tg = W(c, "€267 million", t0) - 0.2
    c.handwrite(sh, tg, "+€267m gain", 640, 600, 86, MONEY, anchor="middle", surface="cream")
    label(c, sh, W(c, "first TV deal", t0) - 0.1, "FROM THE FIRST TV DEAL", 640, 230, "tag", 36)
    tr = W(c, "registering new signings.", t0) - 0.6
    c.item(sh, door(280, 480, BAR_B, "REGISTRATION"), 1460, 900, 1, None)
    pl = player(c, sh, "barcelona", 1220, 1010, 0.9, face=1, number="7", t0=t0, t1=t1, seed=124)
    pl.move(tr, 0.8, x=1460, s=0.85)
    c.item(sh, f'<circle r="44" fill="{MONEY}" {p.S} stroke-width="5"/><path d="M-20 0 L-6 16 L22 -16" fill="none" stroke="{WHITE}" stroke-width="10"/>', 1600, 330, 1, tr + 0.6, "pop")


# 629.9 "Think of it like two homeowners raising money."
def two_homeowners(c, sh, t0, t1):
    bg(sh, "sky")
    for k, (x, look) in enumerate(((560, MAD_EXEC), (1360, BAR_EXEC))):
        c.item(sh, Y.townhouse(), x, 900, 0.9, t0 + 0.05 + k * 0.15, "up")
        ch = char(c, sh, x + 250, 1010, 0.95, look, face=-1, pose="hold", t0=t0, t1=t1, seed=125 + k)
        c.item(sh, mad_crest(60) if k == 0 else bar_crest(60), x, 360, 1, t0 + 0.4 + k * 0.15, "pop")
    label(c, sh, W(c, "raising money.", t0) - 0.3, "TWO HOMEOWNERS RAISING MONEY", 960, 140, "tag", 40)


# 632.9 "One offers an investor a share of the profits from a restaurant that's being built on the property."
def restaurant_share(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.townhouse(), 420, 900, 0.8, None)
    c.item(sh, mad_crest(60), 420, 400, 1, None)
    tr = W(c, "a restaurant", t0) - 0.2
    c.item(sh, Y.restaurant("RESTAURANT", BRICK, False), 1080, 900, 0.75, tr, "up")
    c.item(sh, X.crane(520), 1460, 900, 0.7, tr + 0.2, "up")
    label(c, sh, W(c, "being built", t0), "BEING BUILT", 1080, 420, "pill", 40)
    s6 = char(c, sh, 1700, 1010, 0.9, SIXTH, face=-1, pose="hold", t0=t0, t1=t1, seed=127)
    tp = W(c, "share of the profits", t0) - 0.2
    pie_slices(c, sh, 1700, 300, 90, (0.3, 0.7), ("#2E3E48", MUSTARD), tp)
    label(c, sh, tp + 0.2, "A SHARE OF THE PROFITS", 960, 140, "tag", 38)


# 638.7 "The other offers an investor a share of the rent from a flat that's already let."
def rent_share(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.townhouse(), 760, 900, 0.95, None)
    c.item(sh, bar_crest(60), 760, 330, 1, None)
    tl_ = W(c, "already let.", t0) - 0.4
    tenant = char(c, sh, 1100, 1010, 0.9, dict(hair="curly", hair_color="#3A2A1E", **C.casual("#7FA6A0", "#4A5A6A")), face=-1, t0=t0, t1=t1, seed=128)
    tenant.enter(t0 + 0.3, "right", 0.5, dist=700)
    c.item(sh, Y.signboard("LET", 160, MONEY, WHITE, 50), 760, 560, 1, tl_, "stamp", sfx="stamp", rot=-6)
    s6 = char(c, sh, 1640, 1010, 0.9, SIXTH, face=-1, pose="hold", t0=t0, t1=t1, seed=129)
    tr = W(c, "share of the rent", t0) - 0.2
    for k in range(3):
        i = c.item(sh, p.cash_stack(2, 90), 1100, 760, 0.8, tr + k * 0.3, "pop")
        c.tween(i, tr + 0.3 + k * 0.3, 0.6, "translate(0 0) scale(0.8)", "translate(500 0) scale(0.8)", "power2.inOut")
    label(c, sh, tr + 0.1, "A SHARE OF THE RENT", 960, 140, "tag", 38)


# 644.3 "Both get money straight away. Both give up part of their future income."
def both_get(c, sh, t0, t1):
    bg(sh, "paper")
    for k, x in enumerate((560, 1360)):
        c.item(sh, Y.townhouse(), x, 820, 0.7, None)
        c.item(sh, mad_crest(50) if k == 0 else bar_crest(50), x, 420, 1, None)
        c.item(sh, money_pile(3), x - 160, 900, 0.7, t0 + 0.1 + k * 0.15, "drop")
    tg = W(c, "give up part", t0) - 0.1
    for k, x in enumerate((560, 1360)):
        pie_slices(c, sh, x + 250, 260, 80, (0.3, 0.7), ("#2E3E48", "#E9D9C9"), tg + k * 0.2)
    label(c, sh, t0 + 0.2, "MONEY NOW", 960, 150, "pill", 44)
    label(c, sh, tg + 0.3, "LESS LATER", 960, 1000, "red", 40)


# 649.1 "But they're selling very different kinds of opportunity."
def different_kinds(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.restaurant("NEW", BRICK, False), 560, 760, 0.6, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "SOMETHING NEW", 560, 900, "tag", 36)
    c.item(sh, Y.townhouse(), 1360, 760, 0.6, t0 + 0.2, "pop")
    label(c, sh, t0 + 0.4, "INCOME ALREADY THERE", 1360, 900, "tag", 34)
    c.item(sh, p.vs_badge(70), 960, 560, 1, W(c, "very different", t0), "pop")


# 653.0 "Same investor. Same year. Two of the biggest football clubs on earth."
def same_investor(c, sh, t0, t1):
    bg(sh, "wall")
    s6 = char(c, sh, 960, 1010, 1.3, SIXTH, face=0, pose="cross", mouth="grin", t0=t0, t1=t1, seed=130)
    label(c, sh, t0 + 0.05, "SAME INVESTOR", 960, 200, "tag", 44)
    cal(c, sh, W(c, "Same year.", t0) - 0.1, "", "2022", 1500, 360, 0.7, tab=INK2)
    tb = W(c, "Two of the biggest", t0) - 0.1
    c.item(sh, mad_crest(130), 420, 560, 1, tb, "pop")
    c.item(sh, bar_crest(130), 1500, 640, 1, tb + 0.2, "pop")


# 658.3 "One was sharing the proceeds of businesses it was trying to build. The other was selling a portion of income it already expected to receive."
def build_vs_receive(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mad_crest(90), 520, 260, 1, None)
    c.item(sh, X.crane(480), 520, 860, 0.8, t0 + 0.05, "up")
    label(c, sh, W(c, "trying to build.", t0) - 0.4, "SHARING WHAT IT BUILDS", 520, 960, "tag", 34)
    to = W(c, "The other was selling", t0) - 0.1
    c.item(sh, bar_crest(90), 1400, 260, 1, to, "pop")
    c.item(sh, tv_screen(380, 220, f'<rect x="-190" y="-110" width="380" height="220" fill="#5C9A57"/>'), 1400, 600, 1, to + 0.1, "pop")
    tr = W(c, "expected to receive.", t0) - 0.5
    c.item(sh, price_tag("SOLD", 190, BRICK, WHITE), 1560, 460, 1, tr, "stamp", rot=-8)
    label(c, sh, tr + 0.2, "SELLING WHAT IT EXPECTS", 1400, 960, "red", 34)


# 667.3 "Both were thinking about the future. But only one had the luxury of doing so without quite as much pressure from the present."
def pressure_present(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 560, 1010, 1.25, PEREZ, face=1, pose="think", mouth="smile", t0=t0, t1=t1, seed=131)
    b = char(c, sh, 1360, 1010, 1.25, LAPORTA, face=-1, pose="think", mouth="smile", t0=t0, t1=t1, seed=132)
    for x in (560, 1360):
        c.item(sh, p.bulb(), x, 300, 0.8, t0 + 0.2, "pop")
    tl_ = W(c, "the luxury", t0) - 0.1
    c.item(sh, p.sparkle_star(50), 720, 260, 1, tl_, "pop")
    label(c, sh, tl_ + 0.2, "THE LUXURY OF TIME", 560, 160, "pill", 36)
    tp = W(c, "pressure from the present.", t0) - 0.6
    weight = f'<path d="M-120 100 L-90 -40 L90 -40 L120 100 Z" fill="#4A5A6A" {p.S}/><circle cy="-60" r="34" fill="none" stroke="{INK}" stroke-width="12"/>' + p._t("NOW", 0, 60, 52, WHITE)
    c.item(sh, weight, 1360, 330, 1, tp, "drop", sfx="thud")
    b.pose(tp + 0.6, "shrug")
    b.mouth(tp + 0.6, "frown")
