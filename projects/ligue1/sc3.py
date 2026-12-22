"""Parts 5–7 — CVC buys 13% of LFP Media (a preferred dividend on an adjusted result, no repayment date, €200m for PSG,
€33m for small clubs, €38m in fees); 2024: Mbappé leaves, DAZN at €400m, half a million subscribers, the split;
Ligue 1+ launches, the €80m forecast, the champions' <€5m, Southampton's £100m+, and the owner's CTA."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import match_card, KITCOLS, thermo
from sc2 import contract


def person_icon(col=SKY):
    return f'<circle cy="-60" r="24" fill="{FACE}" {p.S} stroke-width="4"/><path d="M-36 0 Q0 -50 36 0 Z" fill="{col}" {p.S} stroke-width="4"/>'


def hq_box(name, w=560, h=440, col=LFP_B):
    """A company's office block with its name over the door."""
    win = "".join(f'<rect x="{-w / 2 + 50 + (k % 4) * (w - 100) / 4 + 10:.0f}" y="{-h + 50 + (k // 4) * 90}" width="{(w - 100) / 4 - 20:.0f}" height="60" fill="#BFD8E0" {p.S} stroke-width="4"/>' for k in range(8))
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="#E9DFC4" {p.S}/>{win}'
            f'<rect x="{-w / 2 - 20}" y="{-h - 90}" width="{w + 40}" height="90" rx="12" fill="{col}" {p.S}/>' + p._t(name, 0, -h - 30, 48, WHITE)
            + f'<rect x="-60" y="-150" width="120" height="150" fill="{INK2}" {p.S}/>')


def payslip(title="FUTURE SALARY", w=520, h=320):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="{WHITE}" {p.S}/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="80" rx="12" fill="{MONEY}" {p.S}/>' + p._t(title, 0, -h / 2 + 54, 38, WHITE)
            + "".join(f'<line x1="{-w / 2 + 40}" y1="{-h / 2 + 130 + k * 50}" x2="{w / 2 - 40 - k * 40}" y2="{-h / 2 + 130 + k * 50}" stroke="{INK2}" stroke-width="5" opacity=".35"/>' for k in range(3)))


def couch_fan(c, sh, x, y, s, look, t0, t1, seed, mouth="smile", pose="rest"):
    c.item(sh, couch(560), x, y - 90 * s, s * 0.9, None)
    return char(c, sh, x, y, 0.9 * s, look, face=0, pose=pose, mouth=mouth, t0=t0, t1=t1, seed=seed)


# ================================================================ PART 5
# "Of course, by 2022, the clubs had much bigger problems than an unhappy broadcaster."
def bigger_problems(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "BY", "2022", 260, 230, 0.75, tab=INK2)
    for k in range(3):
        ch = char(c, sh, 620 + k * 260, 1010, 1.0, [CLUB_PRES, CLUB_PRES2][k % 2], face=0, pose="facepalm" if k == 1 else "think",
                  mouth="frown", t0=t0, t1=t1, seed=300 + k)
    c.item(sh, Y.signboard("BIGGER PROBLEMS", 460, WHITE, BRICK, 44), 880, 300, 1, W(c, "much bigger problems", t0) - 0.2, "pop")
    cx = char(c, sh, 1620, 1010, 0.8, CANAL_EXEC, face=-1, pose="cross", mouth="frown", t0=t0, t1=t1, seed=303)
    c.item(sh, plate("canal", 40), 1620, 560, 1, W(c, "an unhappy broadcaster.", t0) - 0.3, "pop")


# "They had lost television income, spent months playing in empty stadiums and needed money rather urgently."
def needed_money(c, sh, t0, t1):
    bg(sh, "paper")
    tl = W(c, "lost television income,", t0) - 0.3
    c.item(sh, tvset("", 300, 190), 360, 480, 1, tl, "pop")
    c.item(sh, arrow(560, 380, 560, 600, BRICK, 16), 0, 0, 1, tl + 0.3, "fade")
    label(c, sh, tl + 0.2, "TV INCOME LOST", 360, 760, "tag", 34)
    te = W(c, "empty stadiums", t0) - 0.3
    c.item(sh, p.stadium(520, crowd=False), 960, 640, 1, te, "up")
    label(c, sh, te + 0.2, "EMPTY STADIUMS", 960, 760, "tag", 34)
    tu = W(c, "rather urgently.", t0) - 0.4
    c.item(sh, Y.stopwatch(110), 1560, 480, 1, tu, "pop")
    label(c, sh, tu + 0.2, "MONEY, URGENTLY", 1560, 760, "red", 34)


# "Which brings us to perhaps the most consequential decision in this entire story."
def consequential(c, sh, t0, t1):
    bg(sh, "dark")
    sh.add(f'<path d="M760 0 L1160 0 L1420 1080 L500 1080 Z" fill="{MUSTARD}" opacity=".22"/>')
    c.item(sh, dossier("THE BIG DECISION", MUSTARD, 520, 360), 960, 620, 1, t0 + 0.15, "drop", sfx="thud")
    label(c, sh, W(c, "most consequential", t0) - 0.2, "THE MOST CONSEQUENTIAL", 960, 200, "pill", 46)


# "The league transferred its commercial rights into a new company called LFP Media and sold 13% of it to the private equity firm CVC for €1.5 billion."
def lfp_media(c, sh, t0, t1):
    bg(sh, "sky")
    tm = W(c, "a new company", t0) - 0.3
    c.item(sh, hq_box("LFP MEDIA", 540, 420), 620, 960, 1, tm, "up")
    bx = c.item(sh, f'<rect x="-150" y="-90" width="300" height="180" rx="14" fill="{MUSTARD}" {p.S}/>' + p._t("COMMERCIAL", 0, -10, 34, INK)
                + p._t("RIGHTS", 0, 40, 34, INK), 260, 300, 1, W(c, "commercial rights", t0) - 0.3, "pop")
    c.tween(bx, tm + 0.4, 0.9, "translate(0 0) scale(1)", "translate(360 380) scale(0.7)", "power2.inOut")
    ts = W(c, "sold 13% of it", t0) - 0.3
    pie_slices(c, sh, 1320, 380, 170, [0.13, 0.87], [CVC_G, "#7FA6A0"], ts)
    c.handwrite(sh, ts + 0.4, "13%", 1580, 260, 80, INK, anchor="middle")
    tc = W(c, "the private equity firm", t0) - 0.2
    c.item(sh, plate("cvc", 60), 1320, 640, 1, tc, "pop")
    tb = W(c, "for €1.5 billion.", t0) - 0.3
    c.handwrite(sh, tb, "€1.5bn", 1320, 800, 96, MONEY, anchor="middle")


# "Private equity, in simple terms, involves investors buying a stake in a business with the expectation of making money from it in the future."
def pe_simple(c, sh, t0, t1):
    bg(sh, "paper")
    c.text(sh, t0 + 0.1, "PRIVATE EQUITY", 960, 150, 80, INK, style="card")
    inv = char(c, sh, 400, 1010, 1.1, CVC_EXEC, face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=310)
    tb = W(c, "buying a stake", t0) - 0.2
    pie_slices(c, sh, 960, 560, 170, [0.2, 0.8], [CVC_G, "#E4D8B8"], tb)
    tf = W(c, "in the future.", t0) - 0.5
    c.item(sh, arrow(1170, 560, 1400, 560, INK, 12), 0, 0, 1, tf - 0.3, "fade")
    c.item(sh, money_pile(6), 1600, 640, 0.8, tf, "pop")
    label(c, sh, tf + 0.2, "LATER", 1600, 420, "tag", 38)


# "The deal valued the commercial business at roughly €11.5 billion, based on ambitious projections for the growth of French football's income."
def valued_115(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, hq_box("LFP MEDIA", 420, 340), 420, 900, 0.9, None)
    tv = W(c, "roughly €11.5 billion,", t0) - 0.3
    c.item(sh, price_tag("€11.5bn", None, MUSTARD, INK), 420, 380, 1.1, tv, "pop", rot=-6)
    label(c, sh, tv + 0.3, "VALUATION", 420, 250, "tag", 36)
    ta = W(c, "ambitious projections", t0) - 0.3
    sh.add(f'<line x1="880" y1="860" x2="1760" y2="860" {p.S} stroke-width="6"/><line x1="880" y1="860" x2="880" y2="300" {p.S} stroke-width="6"/>')
    line = f'<path d="M0 0 L180 -40 L360 -110 L540 -220 L720 -400" fill="none" stroke="{MONEY}" stroke-width="12" stroke-dasharray="1200" stroke-dashoffset="1200" stroke-linecap="round" class="proj"/>'
    i = c.uid("proj")
    sh.add(f'<g transform="translate(900 820)"><path id="{i}" d="M0 0 L180 -40 L360 -110 L540 -220 L720 -400" fill="none" stroke="{MONEY}" stroke-width="12" stroke-dasharray="1200" stroke-dashoffset="1200" stroke-linecap="round"/></g>')
    c.draw_on(f"#{i}", ta, 1.4, 1200)
    label(c, sh, ta + 0.8, "PROJECTED INCOME", 1320, 300, "pill", 38)


# "But there was something rather unusual about the arrangement."
def unusual(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, contract("THE DEAL", 420, 540), 960, 560, 1, None)
    i = c.item(sh, p.magnifier(110), 760, 520, 1.2, t0 + 0.2, "pop")
    c.tween(i, t0 + 0.6, 1.4, "translate(0 0) scale(1.2)", "translate(360 120) scale(1.2)", "sine.inOut")
    c.item(sh, p.question(110), 1440, 280, 1, W(c, "rather unusual", t0) - 0.1, "pop")


# "According to the French Senate, CVC received a preferred dividend, meaning it has priority over other shareholders when dividends are paid."
def preferred(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, dossier("FRENCH SENATE", "#7FA6A0", 360, 240), 260, 200, 0.8, t0 + 0.05, "drop", rot=-4)
    win = (f'<rect x="-160" y="-420" width="320" height="420" fill="{WOOD}" {p.S}/><rect x="-120" y="-380" width="240" height="160" fill="#BFD8E0" {p.S} stroke-width="5"/>'
           + p._t("DIVIDENDS", 0, -440, 38, INK))
    c.item(sh, win, 1660, 1000, 1, None)
    tp = W(c, "a preferred dividend,", t0) - 0.3
    cv = char(c, sh, 1380, 1010, 1.0, CVC_EXEC, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=320)
    cv.enter(tp, "right", 0.5, dist=500)
    c.item(sh, plate("cvc", 40), 1380, 570, 1, tp + 0.3, "pop")
    label(c, sh, tp + 0.5, "FIRST IN LINE", 1380, 450, "pill", 36)
    to = W(c, "other shareholders", t0) - 0.3
    for k in range(4):
        char(c, sh, 1120 - k * 220, 1010, 0.9, [CLUB_PRES, CLUB_PRES2][k % 2], face=1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=321 + k).enter(to + k * 0.12, "pop")
    td = W(c, "dividends are paid.", t0) - 0.3
    i = c.item(sh, p.euro_coin(36), 1660, 700, 1, td, "pop")
    c.tween(i, td + 0.3, 0.7, "translate(0 0) scale(1)", "translate(-240 150) scale(1)", "power2.inOut")


# "And that dividend is calculated using a specially adjusted financial result, which includes much of the league's broadcasting and commercial income."
def adjusted_result(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.machine(560, 400, "ADJUSTED RESULT", SKY), 1200, 820, 1, t0 + 0.05, "up")
    tb = W(c, "broadcasting and commercial", t0) - 0.2
    for k, (txt, col) in enumerate((("TV RIGHTS", MUSTARD), ("SPONSORS", "#7FA6A0"), ("COMMERCIAL", MONEY))):
        i = c.item(sh, f'<rect x="-150" y="-50" width="300" height="100" rx="16" fill="{col}" {p.S}/>' + p._t(txt, 0, 14, 34, INK if col != MONEY else WHITE),
                   300, 300 + k * 170, 1, tb + k * 0.15, "left")
        c.tween(i, tb + 0.8 + k * 0.15, 0.9, "translate(0 0) scale(1)", f"translate({700} {380 - k * 170 + 40}) scale(0.4)", "power2.in")
    label(c, sh, W(c, "specially adjusted", t0) - 0.2, "A SPECIAL CALCULATION", 1200, 220, "tag", 38)


# "In other words, CVC's return isn't simply 13% of whatever ordinary profit happens to be left over."
def not_simply(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.cash_stack(2, 160), 700, 640, 1, t0 + 0.05, "pop")
    label(c, sh, W(c, "ordinary profit", t0) - 0.2, "PROFIT LEFT OVER", 700, 460, "tag", 38)
    tn = W(c, "isn’t simply", t0) - 0.1
    c.handwrite(sh, tn, "13% of it", 1300, 560, 96, INK, anchor="middle")
    c.strike(sh, W(c, "happens to be left", t0), 1300, 540, 420)
    c.item(sh, plate("cvc", 50), 960, 220, 1, t0 + 0.2, "pop")


# "And unlike a conventional loan, the investment has no scheduled repayment date."
def no_repayment(c, sh, t0, t1):
    bg(sh, "desk")
    tl = W(c, "a conventional loan,", t0) - 0.3
    c.item(sh, contract("LOAN", 320, 420), 560, 540, 1, tl, "pop")
    cal(c, sh, tl + 0.3, "REPAY BY", "A DATE", 560, 820, 0.6, tab=MONEY)
    tn = W(c, "no scheduled repayment", t0) - 0.3
    c.item(sh, contract("CVC STAKE", 320, 420), 1360, 540, 1, tn - 0.3, "pop")
    c.item(sh, f'<rect x="-150" y="-60" width="300" height="120" rx="14" fill="{WHITE}" {p.S}/>' + p._t("REPAY BY: —", 0, 14, 36, BRICK), 1360, 820, 1, tn, "pop")
    c.item(sh, f'<path d="M-90 0 C-90 -60 -30 -60 0 0 C30 60 90 60 90 0 C90 -60 30 -60 0 0 C-30 60 -90 60 -90 0 Z" fill="none" stroke="{INK}" stroke-width="14"/>',
           1360, 300, 1, tn + 0.4, "pop")


# "So what did French football get in exchange?"
def in_exchange(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.scale(pie_slice_svg(), p.question(70), -6), 960, 960, 1, t0 + 0.05, "up")


def pie_slice_svg():
    return f'<path d="M0 0 L0 -70 A70 70 0 0 1 50 -49 Z" fill="{CVC_G}" {p.S} stroke-width="4"/>' + p._t("13%", 0, 40, 30, INK)


# "Well, the clubs received a substantial injection of money at a time when many of them desperately needed it. PSG alone was allocated €200 million, while several smaller top-flight clubs were allocated just €33 million each."
def allocations(c, sh, t0, t1):
    bg(sh, "paper")
    ti = W(c, "a substantial injection", t0) - 0.2
    c.item(sh, money_pile(8), 300, 300, 0.7, ti, "drop")
    label(c, sh, t0 + 0.2, "WHAT THE CLUBS GOT", 1100, 140, "pill", 44)
    label(c, sh, W(c, "desperately needed it.", t0) - 0.3, "DESPERATELY NEEDED", 1100, 260, "red", 38)
    base = 880
    sh.add(f'<line x1="560" y1="{base}" x2="1760" y2="{base}" {p.S} stroke-width="6"/>')
    tp = W(c, "PSG alone", t0) - 0.2
    c.item(sh, f'<rect x="-80" y="-80" width="160" height="160" rx="18" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 120, "PSG"), 760, base + 100, 0.8, tp, "pop")
    bar_grow(c, sh, 760, base, 220, 600, "#1E2F5C", W(c, "€200 million,", t0) - 0.3)
    c.handwrite(sh, W(c, "€200 million,", t0) + 0.3, "€200m", 760, base - 640, 76, INK, anchor="middle")
    ts = W(c, "smaller top-flight", t0) - 0.2
    for k in range(3):
        bar_grow(c, sh, 1160 + k * 220, base, 150, 99, ["#7FA6A0", MUSTARD, SKY][k], ts + 0.3 + k * 0.12)
        c.item(sh, shield(["#7FA6A0", MUSTARD, SKY][k], 70), 1160 + k * 220, base + 80, 1, ts + k * 0.12, "pop")
    c.handwrite(sh, W(c, "just €33 million", t0) - 0.1, "€33m each", 1380, base - 190, 72, BRICK, anchor="middle")


# "According to the Senate's investigation, nearly €38 million was also allocated to fees and remuneration associated with the transaction. That included an exceptional bonus of €3 million for Vincent Labrune."
def fees_38(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, dossier("SENATE INVESTIGATION", "#7FA6A0", 460, 260), 340, 200, 0.85, t0 + 0.05, "drop", rot=-3)
    tf = W(c, "nearly €38 million", t0) - 0.3
    c.item(sh, money_pile(6), 420, 640, 0.8, tf, "pop")
    c.handwrite(sh, tf + 0.3, "~€38m", 420, 470, 80, INK, anchor="middle")
    label(c, sh, W(c, "fees and remuneration", t0) - 0.2, "FEES & PAY", 420, 820, "tag", 38)
    tb = W(c, "an exceptional bonus", t0) - 0.3
    lb = char(c, sh, 1380, 1010, 1.2, LEAGUE_PRES, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=330)
    lb.enter(tb - 0.2, "pop")
    env = (f'<rect x="-130" y="-80" width="260" height="160" rx="10" fill="{CREAM}" {p.S}/><path d="M-130 -80 L0 10 L130 -80" fill="none" {p.S} stroke-width="5"/>'
           + p._t("BONUS", 0, 60, 34, INK))
    c.item(sh, env, 1640, 560, 1, tb + 0.2, "pop", rot=6)
    c.handwrite(sh, W(c, "€3 million for", t0) - 0.2, "€3m", 1640, 400, 80, BRICK, anchor="middle")
    label(c, sh, W(c, "Vincent Labrune.", t0) - 0.3, "VINCENT LABRUNE", 1380, 300, "tag", 36)


# "Whatever the immediate benefits, French football had done something quite different from borrowing money to get through a difficult period."
def not_borrowing(c, sh, t0, t1):
    bg(sh, "paper")
    tw = W(c, "immediate benefits,", t0) - 0.3
    c.item(sh, money_pile(5), 360, 600, 0.8, tw, "pop")
    tb = W(c, "borrowing money", t0) - 0.3
    c.item(sh, contract("BORROW", 300, 380), 960, 540, 1, tb, "pop")
    c.strike(sh, tb + 0.6, 960, 520, 340)
    label(c, sh, W(c, "quite different", t0) - 0.2, "SOMETHING DIFFERENT", 1460, 300, "red", 40)
    c.item(sh, p.question(120), 1460, 600, 1, W(c, "a difficult period.", t0) - 0.4, "pop")


# "It had sold a slice of its future salary to help pay last month's rent."
def salary_slice(c, sh, t0, t1):
    bg(sh, "desk")
    ts = W(c, "future salary", t0) - 0.4
    c.item(sh, payslip("FUTURE SALARY"), 640, 480, 1, ts, "pop")
    cut = f'<path d="M0 0 L130 0 L130 160 Z" fill="{CVC_G}" {p.S} stroke-width="5"/>'
    i = c.item(sh, cut, 770, 400, 1, ts + 0.4, "pop")
    c.tween(i, ts + 0.9, 0.8, "translate(0 0) scale(1)", "translate(560 120) scale(1)", "power2.inOut")
    tr = W(c, "last month’s rent.", t0) - 0.4
    bill = (f'<rect x="-170" y="-210" width="340" height="420" rx="10" fill="{WHITE}" {p.S}/>' + p._t("RENT", 0, -140, 50, INK)
            + p._t("LAST MONTH", 0, -80, 30, INK2) + p._t("DUE", 0, 120, 44, BRICK))
    c.item(sh, bill, 1440, 560, 1, tr, "drop")


# ================================================================ PART 6
# "And much of the financial optimism surrounding the deal depended on French football being able to rebuild its television business."
def rebuild_tv(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, X.crane(620), 1420, 960, 0.9, None)
    tr = W(c, "rebuild its television", t0) - 0.4
    i = c.item(sh, tvset(ligue1_logo(70), 420, 260), 1100, 300, 1, tr, "down")
    c.tween(i, tr + 0.6, 1.2, "translate(0 0) scale(1)", "translate(-140 360) scale(1)", "power2.inOut")
    c.item(sh, Y.signboard("OPTIMISM", 340, WHITE, MONEY, 46), 420, 300, 1, W(c, "financial optimism", t0) - 0.2, "pop")


# "Well, let's see how that worked out."
def see_how(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 760, 1010, 1.4, HOST, face=1, pose="think", mouth="smile", t0=t0, t1=t1, seed=340)
    c.item(sh, p.magnifier(110), 1300, 520, 1, t0 + 0.2, "pop")


# "When Amazon's agreement expired in 2024, the league was still pursuing its ambition of a billion-euro domestic broadcasting deal. Unfortunately, it was also the summer Kylian Mbappé left PSG for Real Madrid."
def mbappe_leaves(c, sh, t0, t1):
    bg(sh, "paper")
    ta = W(c, "agreement expired", t0) - 0.3
    c.item(sh, plate("amazon", 50), 300, 180, 1, t0 + 0.05, "pop")
    cal(c, sh, ta, "EXPIRED", "2024", 300, 430, 0.7, tab=PRIME_B)
    tb = W(c, "a billion-euro domestic", t0) - 0.3
    c.item(sh, price_tag("TARGET: €1bn", None, MONEY, WHITE), 300, 720, 0.9, tb, "pop", rot=-5)
    tm = W(c, "Kylian Mbappé left", t0) - 0.3
    c.item(sh, f'<rect x="-90" y="-90" width="180" height="180" rx="20" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 140, "PSG"), 900, 300, 1, tm - 0.2, "pop")
    c.item(sh, arrow(1010, 300, 1350, 300, INK, 12), 0, 0, 1, tm + 0.3, "fade")
    c.item(sh, f'<rect x="-90" y="-90" width="180" height="180" rx="20" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("realmadrid", 140, "RMA"), 1460, 300, 1, W(c, "for Real Madrid.", t0) - 0.3, "pop")
    ph(c, sh, tm + 0.2, "mbappe_rm", "MBAPPÉ, REAL MADRID, 2025", 1180, 700, 420, rot=3, force=True)


# "Trying to sell your league for a billion euros just as its biggest global star walks out of the door is a rather difficult sales pitch."
def sales_pitch(c, sh, t0, t1):
    bg(sh, "wall")
    s = char(c, sh, 460, 1010, 1.2, LEAGUE_EXEC, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=350)
    c.item(sh, X.easel_cover(520, 340, MUSTARD, c.uid("ec")) + X.easel_legs(340), 920, 660, 0.85, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.3, "LIGUE 1 · €1bn", 920, 480, "pill", 40)
    c.item(sh, door(300, 520, INK2, "EXIT"), 1560, 1010, 1, None)
    tw = W(c, "walks out of", t0) - 0.3
    ph(c, sh, t0 + 0.4, "mbappe", "KYLIAN MBAPPÉ, PSG", 1380, 470, 380, rot=4, head=(500, 122), frac=0.3,
       force=True, out=tw + 0.3)                     # the real photo leaves the frame (owner: never a drawn Mbappé)
    c.item(sh, p.sparkle_star(40), 1600, 250, 1, W(c, "its biggest global star", t0), "pop")
    label(c, sh, W(c, "difficult sales pitch.", t0) - 0.4, "A DIFFICULT PITCH", 960, 160, "red", 44)


# "Canal Plus stayed away, Amazon didn't renew, and with the new season approaching, Ligue 1 still hadn't secured its main domestic broadcasting agreement."
def no_deal_2024(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (key, w) in enumerate((("canal", "Canal Plus stayed"), ("amazon", "Amazon didn’t renew,"))):
        tk = W(c, w, t0) - 0.2
        c.item(sh, plate(key, 70), 420, 300 + k * 260, 1, tk, "pop")
        c.item(sh, p.stamp_x(100), 420, 300 + k * 260, 1, tk + 0.4, "stamp")
    tn = W(c, "new season approaching,", t0) - 0.3
    c.item(sh, Y.stopwatch(120), 1100, 420, 1, tn, "pop")
    label(c, sh, tn + 0.2, "NEW SEASON SOON", 1100, 600, "tag", 36)
    th = W(c, "still hadn’t secured", t0) - 0.2
    c.item(sh, tvset("", 360, 220), 1560, 760, 1, th, "pop")
    c.item(sh, p.question(90), 1560, 740, 1, th + 0.3, "pop")
    label(c, sh, th + 0.4, "NO MAIN TV DEAL", 1560, 460, "red", 36)


# "Eventually, DAZN agreed to pay an average of around €400 million a season for eight matches per round, while beIN secured the remaining match for a package worth roughly €100 million."
def dazn_400(c, sh, t0, t1):
    bg(sh, "paper")
    td = W(c, "DAZN agreed", t0) - 0.3
    c.item(sh, plate("dazn", 80), 600, 160, 1, td, "pop")
    r = random.Random(11)
    te = W(c, "eight matches per", t0) - 0.3
    for k in range(8):
        c.item(sh, match_card(KITCOLS[r.randrange(10)], KITCOLS[r.randrange(10)], 170, 104), 330 + (k % 4) * 180, 380 + (k // 4) * 140, 1, te + k * 0.06, "pop")
    c.handwrite(sh, W(c, "around €400 million", t0) - 0.2, "~€400m a season", 600, 760, 80, INK, anchor="middle")
    tb = W(c, "while beIN secured", t0) - 0.2
    c.item(sh, plate("bein", 70), 1480, 160, 1, tb, "pop")
    c.item(sh, match_card(KITCOLS[2], KITCOLS[5], 170, 104), 1480, 450, 1, W(c, "the remaining match", t0) - 0.2, "pop")
    c.handwrite(sh, W(c, "roughly €100 million.", t0) - 0.2, "~€100m", 1480, 760, 80, INK, anchor="middle")


# "Half of what the league had been hoping for."
def half_hoped(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="500" y1="{base}" x2="1420" y2="{base}" {p.S} stroke-width="6"/>')
    sh.add(f'<rect x="680" y="{base - 640}" width="240" height="640" fill="none" stroke="{INK2}" stroke-width="6" stroke-dasharray="20 14"/>')
    label(c, sh, t0 + 0.05, "HOPED: €1bn", 800, base - 690, "tag", 36)
    bar_grow(c, sh, 800, base, 240, 320, BRICK, t0 + 0.2)
    c.handwrite(sh, t0 + 0.7, "~€500m", 1180, base - 330, 84, BRICK, anchor="middle")
    label(c, sh, W(c, "Half of what", t0) + 0.3, "HALF", 1180, base - 200, "red", 44)


# "And even that arrangement didn't last. DAZN reportedly attracted around half a million subscribers, well short of the 1.5 million threshold built into its contract."
def dazn_subs(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("dazn", 60), 380, 200, 1, t0 + 0.05, "pop")
    c.text(sh, W(c, "didn’t last.", t0) - 0.3, "DIDN’T LAST", 380, 360, 54, BRICK, style="card")
    tt = W(c, "1.5 million threshold", t0) - 0.3
    th = W(c, "half a million", t0) - 0.3
    thermo(c, sh, 1100, 960, 820, 0.5 / 1.5, th, "1.5m IN THE CONTRACT", "~0.5m", th + 0.1, BRICK)
    for k in range(3):
        c.item(sh, person_icon(SKY if k == 0 else "#E4D8B8"), 300 + k * 120, 720, 1.3, th + k * 0.1, "pop")


# "There were disagreements over pricing, piracy and the commercial performance of the service. By the spring of 2025, the two sides had agreed to separate, with DAZN reportedly paying around €100 million in compensation for terminating the deal early."
def dazn_split(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (w, txt) in enumerate((("over pricing,", "PRICING"), ("piracy", "PIRACY"), ("commercial performance", "PERFORMANCE"))):
        c.item(sh, price_tag(txt, None, [MUSTARD, BRICK, SKY][k], INK if k != 1 else WHITE), 360 + k * 560, 170, 0.9, W(c, w, t0) - 0.2, "pop", rot=(k - 1) * 4)
    ts = W(c, "the spring of 2025,", t0) - 0.3
    cal(c, sh, ts, "SPRING", "2025", 300, 520, 0.7, tab=MONEY)
    lg = char(c, sh, 760, 1010, 1.1, LEAGUE_EXEC, face=1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=360)
    dz = char(c, sh, 1100, 1010, 1.1, DAZN_EXEC, face=-1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=361)
    tsep = W(c, "agreed to separate,", t0) - 0.2
    dz.walk(tsep, tsep + 1.0, 1400)
    tc = W(c, "€100 million in compensation", t0) - 0.3
    cheque_eur(c, sh, tc, "LIGUE 1", "~€100m", 1200, 410, memo="COMPENSATION", header="DAZN", s=0.5, write_t=tc + 0.4, w=1100)


# "French football had spent years trying to price its product for the league it wished it had, rather than the one it actually had."
def wished_league(c, sh, t0, t1):
    bg(sh, "wall")
    frame = f'<rect x="-330" y="-260" width="660" height="520" rx="20" fill="#DDE7E4" stroke="{WOOD}" stroke-width="22"/>'
    c.item(sh, price_tag("PRICE?", None, MUSTARD, INK), 900, 300, 0.9, W(c, "price its product", t0) - 0.2, "pop", rot=-6)
    tw = W(c, "it wished it had,", t0) - 0.3
    c.item(sh, frame + f'<g transform="translate(0 150) scale(0.7)">{p.stadium(700, towers=True)}</g>', 1360, 480, 1, tw, "pop")
    label(c, sh, tw + 0.2, "THE LEAGUE IT WISHED IT HAD", 1360, 100, "tag", 34)
    c.item(sh, price_tag("€1bn", 200, MONEY, WHITE), 1360, 820, 1, tw + 0.4, "pop", rot=-5)
    ta = W(c, "it actually had.", t0) - 0.3
    c.item(sh, p.stadium(500), 480, 820, 1, t0 + 0.1, "up")
    label(c, sh, ta, "THE ONE IT HAD", 480, 520, "tag", 34)


# "And some French supporters had changed football subscriptions more often than they changed their phones."
def subscriptions(c, sh, t0, t1):
    bg(sh, "wall")
    f = couch_fan(c, sh, 480, 1010, 1.1, FR_FAN, t0, t1, 370, "flat")
    tc = W(c, "changed football subscriptions", t0) - 0.3
    for k, key in enumerate(("canal", "bein", "telefoot", "amazon", "dazn")):
        c.item(sh, plate(key, 46), 1180 + (k % 2) * 360, 230 + k * 130, 1, tc + k * 0.15, "drop", rot=(k % 2 * 2 - 1) * 4)
    tp = W(c, "their phones.", t0) - 0.3
    phone = f'<rect x="-50" y="-90" width="100" height="180" rx="16" fill="#22282C" {p.S}/><rect x="-38" y="-72" width="76" height="130" rx="6" fill="#BFD8E0"/>'
    c.item(sh, phone, 760, 520, 1, tp, "pop")


# ================================================================ PART 7
# "Now, you have to give the league credit for what it tried next, because it was genuinely impressive."
def credit_next(c, sh, t0, t1):
    bg(sh, "wall")
    lg = char(c, sh, 960, 1010, 1.4, LEAGUE_EXEC, face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=380)
    c.item(sh, plate("lfp", 60), 960, 240, 1, None)
    for k in range(5):
        c.item(sh, p.sparkle_star(36), 600 + k * 180, 400 - (k % 2) * 60, 1, W(c, "genuinely impressive.", t0) - 0.4 + k * 0.08, "pop")


# "Rather than relying on another broadcaster to build a subscription service, the league decided to create its own. Ligue 1 Plus launched in August 2025 at around €15 a month and attracted more than 600,000 subscribers around its opening weekend."
def l1plus_launch(c, sh, t0, t1):
    bg(sh, "paper")
    tr = W(c, "relying on another", t0) - 0.2
    c.item(sh, plate("dazn", 70), 380, 330, 1, t0 + 0.1, "pop")
    c.item(sh, plate("amazon", 70), 380, 560, 1, t0 + 0.2, "pop")
    label(c, sh, tr, "ANOTHER BROADCASTER?", 380, 160, "tag", 34)
    c.strike(sh, W(c, "create its own.", t0) - 0.3, 380, 445, 380)
    tl = W(c, "Ligue 1 Plus launched", t0) - 0.3
    c.item(sh, tvset(plate("l1plus", 70), 480, 300), 1150, 460, 1.05, W(c, "create its own.", t0) - 0.4, "pop")
    cal(c, sh, tl + 0.2, "AUGUST", "2025", 1720, 200, 0.65, tab=L1_N)
    c.item(sh, price_tag("~€15/MONTH", None, MUSTARD, INK), 1680, 720, 0.85, W(c, "around €15 a month", t0) - 0.2, "pop", rot=-5)
    ts = W(c, "more than 600,000", t0) - 0.3
    c.handwrite(sh, ts, "600,000+", 1100, 920, 96, MONEY, anchor="middle")
    for k in range(5):
        c.item(sh, person_icon(SKY), 260 + k * 90, 900, 1, ts + 0.2 + k * 0.06, "pop")


# "Within its first month, it had passed a million."
def passed_million(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("l1plus", 60), 400, 220, 1, None)
    tm = W(c, "passed a million.", t0) - 0.5
    for k in range(12):
        c.item(sh, person_icon([SKY, MUSTARD, "#7FA6A0"][k % 3]), 240 + (k % 6) * 110, 520 + (k // 6) * 130, 1.2, t0 + 0.1 + k * 0.05, "pop")
    c.handwrite(sh, tm, "1,000,000+", 1340, 560, 110, MONEY, anchor="middle")
    label(c, sh, W(c, "first month,", t0) - 0.3, "IN ONE MONTH", 1340, 340, "pill", 44)


# "So the problem was never simply that French supporters didn't care about their football."
def fans_care(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tvset(pitch_tv(420, 260), 420, 260), 1500, 520, 1, None)
    for k in range(3):
        f = char(c, sh, 380 + k * 300, 1010, 1.0, FANS6[k], face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=390 + k)
    c.item(sh, f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>', 700, 300, 0.9, W(c, "didn’t care", t0) - 0.2, "pop")


# "But hidden inside that encouraging start was a rather uncomfortable financial reality."
def hidden_reality(c, sh, t0, t1):
    bg(sh, "paper")
    gift = (f'<rect x="-220" y="-180" width="440" height="360" rx="14" fill="{MONEY}" {p.S}/><rect x="-30" y="-180" width="60" height="360" fill="{MUSTARD}" {p.S} stroke-width="4"/>'
            f'<rect x="-240" y="-230" width="480" height="70" rx="12" fill="{MONEY}" {p.S}/>')
    i = c.item(sh, gift, 960, 620, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "AN ENCOURAGING START", 960, 260, "pill", 40)
    tr = W(c, "uncomfortable financial reality.", t0) - 0.4
    c.item(sh, p.magnifier(120), 1300, 560, 1, tr, "pop")
    c.item(sh, Y.crack_coins(), 1300, 560, 1.2, tr + 0.3, "pop")


# "In August 2025, the league issued its initial distribution forecasts for the season. After accounting for various costs, payments to CVC and financial support for relegated clubs, the 18 Ligue 1 clubs were initially expected to share just over €80 million."
def forecast_80(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "AUGUST", "2025", 240, 200, 0.6, tab=L1_N)
    c.item(sh, dossier("DISTRIBUTION FORECAST", MUSTARD, 460, 260), 640, 200, 0.85, W(c, "distribution forecasts", t0) - 0.3, "drop")
    pile = c.item(sh, money_pile(9), 960, 600, 1, None)
    for k, (w, txt, col) in enumerate((("various costs,", "COSTS", INK2), ("payments to CVC", "CVC", CVC_G), ("relegated clubs,", "RELEGATED CLUBS", BRICK))):
        tk = W(c, w, t0) - 0.2
        tag = f'<rect x="-170" y="-46" width="340" height="92" rx="14" fill="{col}" {p.S}/>' + p._t(txt, 0, 14, 34, WHITE)
        c.item(sh, tag, 1560, 360 + k * 150, 1, tk, "right")
        i = c.item(sh, p.cash_stack(2, 140), 960, 560, 0.8, tk + 0.2, "pop")
        c.tween(i, tk + 0.4, 0.7, "translate(0 0) scale(0.8)", f"translate({460} {-200 + k * 150}) scale(0.5)", "power2.in")
    t18 = W(c, "the 18 Ligue 1", t0) - 0.3
    for k in range(18):
        c.item(sh, shield(KITCOLS[k % 10], 52), 300 + (k % 9) * 90, 860 + (k // 9) * 90, 1, t18 + k * 0.03, "pop")
    c.handwrite(sh, W(c, "just over €80 million.", t0) - 0.2, "€80m+", 1400, 900, 96, BRICK, anchor="middle")


# "The French champions were in line to receive less than €5 million. That was less than Montpellier had received the previous season for finishing bottom."
def champions_5(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.trophy("big", MUSTARD), 480, 700, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "THE CHAMPIONS", 480, 200, "tag", 40)
    c.handwrite(sh, W(c, "less than €5 million.", t0) - 0.3, "< €5m", 480, 900, 96, BRICK, anchor="middle")
    tm = W(c, "less than Montpellier", t0) - 0.2
    mono = MEDIA / "montpellier_mono.png"
    badge_ = (f'<circle r="120" fill="#1F3A7A" {p.S} stroke-width="6"/>' + (X.logo(L("montpellier"), 0, 0, 200) if L("montpellier")
              else X.logo(mono, 0, 0, 200) if mono.exists() else p._t("MHSC", 0, 16, 50, WHITE)))
    c.item(sh, badge_, 1400, 430, 1, tm, "pop")
    label(c, sh, W(c, "finishing bottom.", t0) - 0.3, "FINISHED BOTTOM, 2024–25", 1400, 640, "red", 34)
    c.item(sh, arrow(1400, 700, 1400, 860, BRICK, 14), 0, 0, 1, W(c, "finishing bottom.", t0) - 0.1, "fade")
    label(c, sh, W(c, "had received the", t0) - 0.2, "GOT MORE", 1400, 930, "tag", 36)


# "And if that doesn't quite put things into perspective, consider Southampton."
def consider_saints(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.flag_en(170, 110), 620, 520, 1, t0 + 0.1, "pop")
    c.item(sh, f'<rect x="-130" y="-140" width="260" height="280" rx="24" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("southampton", 230, "SFC"),
           1200, 520, 1, W(c, "consider Southampton.", t0) - 0.3, "pop")


# "For finishing last in the Premier League in 2025, Southampton received more than £100 million from broadcasting rights alone."
def saints_100(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("premierleague", 70, "PREMIER LEAGUE"), 420, 180, 1, t0 + 0.05, "pop")
    rows = [(str(k), "", "", INK2 if k < 20 else BRICK) for k in (17, 18, 19, 20)]
    c.item(sh, p.table([("17", "· · ·", "", INK2), ("18", "· · ·", "", INK2), ("19", "· · ·", "", INK2), ("20", "SOUTHAMPTON", "", BRICK)], hl=(3,), w=520),
           420, 560, 1, W(c, "finishing last", t0) - 0.2, "pop")
    cal(c, sh, W(c, "in 2025,", t0) - 0.2, "SEASON", "2024–25", 420, 900, 0.55, tab=BRICK)
    tb = W(c, "more than £100 million", t0) - 0.3
    c.item(sh, money_pile(9), 1360, 640, 1, tb - 0.2, "drop")
    c.handwrite(sh, tb + 0.3, "£100m+", 1360, 330, 110, MONEY, anchor="middle")
    label(c, sh, W(c, "broadcasting rights alone.", t0) - 0.3, "TV MONEY ALONE", 1360, 860, "tag", 38)


# "One relegated English club received more than the entire French top division was initially expecting to share under its audiovisual distribution forecast."
def one_vs_all(c, sh, t0, t1):
    bg(sh, "paper")
    left = f'<g transform="translate(0 -60)">{p.money_bag("£")}</g>' + f'<g transform="translate(0 -170) scale(0.35)">{crest("southampton", 230, "SFC")}</g>'
    right = "".join(f'<g transform="translate({(k % 6 - 2.5) * 34} {-40 - (k // 6) * 40})">{shield(KITCOLS[k % 10], 30)}</g>' for k in range(18))
    c.item(sh, Y.scale(left, right, -10), 960, 980, 1, t0 + 0.05, "up")
    label(c, sh, W(c, "One relegated English", t0) + 0.2, "ONE RELEGATED CLUB", 560, 200, "tag", 36)
    label(c, sh, W(c, "the entire French", t0) - 0.2, "ALL 18 LIGUE 1 CLUBS", 1360, 200, "tag", 36)
    c.handwrite(sh, W(c, "received more than", t0) - 0.2, "£100m+", 560, 330, 76, MONEY, anchor="middle")
    c.handwrite(sh, W(c, "distribution forecast.", t0) - 0.4, "€80m+", 1360, 330, 76, BRICK, anchor="middle")


# "By the way, if you want more stories about the money behind the game, subscribe to Football Telly."
def mid_cta(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.4, HOST, face=1, t0=t0, t1=t1, seed=400)
    host.pose(t0 + 0.2, "wave").wave(t0 + 0.5, 3)
    tm = W(c, "the money behind", t0) - 0.2
    for k in range(3):
        i = c.item(sh, p.euro_coin(30), 1730, 360, 1, tm + k * 0.15, "pop")
        c.tween(i, tm + 0.2 + k * 0.15, 0.7, "translate(0 0) scale(1)", f"translate({(k - 1) * 90} 60) scale(1)", "power2.out")
    ts = W(c, "subscribe to Football", t0)
    sub = (f'<rect x="-280" y="-80" width="560" height="160" rx="80" fill="{BRICK}" {p.S} stroke-width="8"/>' + p._t("SUBSCRIBE", 0, 30, 70, CREAM))
    si = c.item(sh, sub, 1300, 860, 1, ts - 0.2, "pop")
    c.tween(si, ts + 0.5, 0.16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + 0.5, "click")
    label(c, sh, W(c, "Football Telly.", t0) - 0.2, "FOOTBALL TELLY", 1300, 300, "pill", 54)
