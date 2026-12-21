"""Part 1–3 — the hook (a €40bn industry that loses €1.5bn), what private equity is, and why football tempts it:
impossible to copy, loyal customers, cheap next to US sport, open to full ownership, a third of clubs already backed."""
import math
import random

from common import *  # noqa: F401,F403

PE = "#2E3E48"      # fund grey-blue


def pitchbook(c, sh, t, x=960, y=560, s=1.0, title="OPPORTUNITY"):
    doc = (f'<rect x="-300" y="-380" width="600" height="760" rx="16" fill="{WHITE}" {p.S}/>'
           f'<rect x="-300" y="-380" width="600" height="120" rx="16" fill="{PE}" {p.S}/>' + p._t(title, 0, -305, 44, WHITE)
           + "".join(f'<line x1="-230" y1="{-180 + k * 60}" x2="{230 - (k % 3) * 60}" y2="{-180 + k * 60}" stroke="{INK2}" stroke-width="5" opacity=".35"/>' for k in range(9)))
    return c.item(sh, doc, x, y, s, t, "up")


def fans_row(c, sh, t0, t1, x0, n, looks, y=1010, s=0.85, pose="celebrate", seed=0, face=1, gap=190):
    out = []
    for k in range(n):
        out.append(char(c, sh, x0 + k * gap, y, s, looks[k % len(looks)], face=face, pose=pose, mouth="grin", t0=t0, t1=t1, seed=seed + k))
    return out


# ================================================================ 0.0 "Imagine someone comes to you with an investment opportunity."
def opportunity(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 1380, 1010, 1.3, FUND, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=1)
    f.enter(t0 + 0.05, "right", 0.5, dist=800)
    h = char(c, sh, 480, 1010, 1.3, HOST, face=1, pose="think", t0=t0, t1=t1, seed=2)
    pitchbook(c, sh, W(c, "investment opportunity.", t0) - 0.4, 960, 560, 0.7)


# 3.4 "It's an industry that generates more than €40 billion a year."
def forty_bn(c, sh, t0, t1):
    bg(sh, "wall")
    pitchbook(c, sh, None, 620, 560, 0.85, "THE INDUSTRY")
    tm = W(c, "more than €40 billion", t0) - 0.2
    c.handwrite(sh, tm, "€40bn+", 620, 520, 96, INK, anchor="middle", surface="cream")
    label(c, sh, W(c, "a year.", t0) - 0.2, "A YEAR", 620, 640, "pill", 40)
    c.item(sh, money_pile(9), 1400, 760, 1, tm - 0.2, "drop")


# 7.8 "Its biggest brands have existed for over a century, and its customers are so loyal that most would rather suffer years of disappointment than switch to a competitor."
def century_brands(c, sh, t0, t1):
    bg(sh, "paper")
    for k, n in enumerate(("liverpool", "milan", "atletico", "inter")):
        c.item(sh, f'<rect x="-80" y="-80" width="160" height="160" rx="20" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest(n, 120, n[:3].upper()),
               330 + k * 220, 300, 1, t0 + 0.1 + k * 0.12, "pop")
    label(c, sh, W(c, "over a century,", t0) - 0.2, "100+ YEARS OLD", 660, 470, "tag", 40)
    tl = W(c, "so loyal", t0) - 0.2
    fans = fans_row(c, sh, t0, t1, 1180, 4, [LFC_FAN, MILAN_FAN, ATLETI_FAN, INTER_FAN], pose="hold", seed=3)
    for fn in fans:
        fn.mouth(W(c, "years of disappointment", t0), "frown")
    c.item(sh, Y.signboard("SWITCH?", 260, WHITE, BRICK, 46), 1470, 430, 1, W(c, "switch to a competitor.", t0) - 0.4, "pop", rot=4)
    c.strike(sh, W(c, "switch to a competitor.", t0) + 0.3, 1470, 430, 260)


# 17.6 "Sounds like the perfect investment, doesn't it?"
def perfect(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 760, 1010, 1.4, FUND, face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=7)
    c.item(sh, p.tick(140), 1300, 460, 1, t0 + 0.3, "pop")
    label(c, sh, t0 + 0.2, "THE PERFECT INVESTMENT?", 1300, 220, "pill", 44)


# 20.2 "Well, that industry is football."
def is_football(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, p.stadium(980), 960, 820, 1, None)
    c.item(sh, p.football(110), 960, 360, 1, W(c, "football.", t0) - 0.3, "drop", sfx="thud")


# 22.7 "And during the twenty twenty-four to twenty-five season, clubs across Europe's five biggest leagues collectively lost €1.5 billion before tax."
def lost_15(c, sh, t0, t1):
    bg(sh, "paper")
    five_leagues(c, sh, t0 + 0.1, 960, 220, 64, 300)
    cal(c, sh, t0 + 0.05, "SEASON", "2024–25", 1700, 860, 0.7, tab=INK2)
    base = 420
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    tl = W(c, "lost €1.5 billion", t0) - 0.3
    i = c.uid("lb")
    sh.add(f'<g transform="translate(960 {base})"><g id="{i}" transform="translate(0 0) scale(1 0.001)"><rect x="-200" y="0" width="400" height="420" fill="{BRICK}" {p.S}/></g></g>')
    c.tween(i, tl, 0.8, "translate(0 0) scale(1 0.001)", "translate(0 0) scale(1 1)", "power2.out")
    c.handwrite(sh, tl + 0.5, "−€1.5bn", 960, base + 560, 96, BRICK, anchor="middle")
    label(c, sh, W(c, "before tax.", t0) - 0.2, "BEFORE TAX", 1400, base + 200, "tag", 36)


# 33.0 "One terrible season can send a business worth hundreds of millions into a lower division."
def relegation(c, sh, t0, t1):
    bg(sh, "paper")
    steps = (f'<rect x="-500" y="-160" width="1000" height="160" fill="#7FA6A0" {p.S}/>' + p._t("TOP DIVISION", -260, -60, 40, INK)
             + f'<rect x="-500" y="0" width="1000" height="160" fill="#D9CBAA" {p.S}/>' + p._t("LOWER DIVISION", 260, 100, 40, INK))
    c.item(sh, steps, 960, 620, 1, None)
    club = f'<rect x="-110" y="-140" width="220" height="140" fill="{WHITE}" {p.S}/><path d="M-130 -140 L0 -220 L130 -140 Z" fill="{PE}" {p.S}/>' + p._t("€€€", 0, -50, 44, MONEY)
    i = c.item(sh, club, 700, 460, 1, t0 + 0.05, "pop")
    td = W(c, "lower division.", t0) - 0.5
    c.tween(i, td, 0.7, "translate(0 0) scale(1)", "translate(520 160) scale(1)", "bounce.out")
    c.item(sh, f'<path d="M0 -60 L0 60 M-50 10 L0 60 L50 10" fill="none" stroke="{BRICK}" stroke-width="16" stroke-linecap="round"/>', 1220, 360, 1, td, "pop")
    label(c, sh, t0 + 0.2, "ONE TERRIBLE SEASON", 960, 180, "red", 44)


# 38.4 "And its customers tend to get rather angry whenever the owners try to make more money from them."
def angry_customers(c, sh, t0, t1):
    bg(sh, "wall")
    o = char(c, sh, 1500, 1010, 1.2, BILLIONAIRE, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=10)
    c.item(sh, price_tag("€€€ TICKETS", None, MUSTARD, INK), 1500, 420, 0.9, W(c, "make more money", t0) - 0.2, "pop", rot=-6)
    fans = fans_row(c, sh, t0, t1, 260, 5, [LFC_FAN, MILAN_FAN, CHELSEA_FAN, INTER_FAN, ATLETI_FAN], pose="angry", seed=11, gap=200)
    for fn in fans:
        fn.mouth(t0 + 0.3, "frown")
    label(c, sh, W(c, "rather angry", t0) - 0.1, "ANGRY CUSTOMERS", 700, 300, "red", 44)


# 43.5 "Yet some of the most sophisticated investment firms in the world are spending billions to get inside it."
def firms_inside(c, sh, t0, t1):
    bg(sh, "sky")
    for k, nm in enumerate(("APOLLO", "CVC", "KKR", "OAKTREE")):
        c.item(sh, tower(nm, 300, 520 + (k % 2) * 80), 300 + k * 260, 960, 1, t0 + 0.1 + k * 0.12, "up")
    c.item(sh, p.stadium(620), 1500, 880, 1, None)
    tb = W(c, "spending billions", t0) - 0.2
    for k in range(5):
        i = c.item(sh, p.cash_stack(2, 110), 700, 420, 0.8, tb + k * 0.12, "pop")
        c.tween(i, tb + 0.2 + k * 0.12, 0.8, "translate(0 0) scale(0.8)", f"translate({780 + k * 20} {260 - k * 30}) scale(0.5)", "power2.inOut")
    label(c, sh, tb + 0.3, "BILLIONS GOING IN", 1500, 330, "pill", 40)


# 49.8 "One of them even signed a deal with Spanish football that stretches 50 years into the future."
def fifty_years(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("cvc", 70, "CVC"), 420, 220, 1, t0 + 0.05, "pop")
    c.item(sh, p.handshake_burst(), 640, 220, 1, t0 + 0.3, "pop")
    c.item(sh, badge("laliga", 70, "LALIGA"), 860, 220, 1, W(c, "Spanish football", t0) - 0.1, "pop")
    X_ = timeline(c, sh, None, (2020, 2075), 260, 1660, 700)
    ty = W(c, "50 years", t0) - 0.2
    i = c.item(sh, f'<rect x="0" y="-22" width="{X_(2071) - X_(2021):.0f}" height="44" rx="18" fill="{MUSTARD}" {p.S} stroke-width="5"/>', X_(2021), 700, 1, None)
    c.tween(i, ty, 1.4, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power1.inOut")
    label(c, sh, ty + 0.4, "50 YEARS", (X_(2021) + X_(2071)) / 2, 580, "tag", 48)


# 55.5 "So what exactly are these people buying? Because it clearly isn't just a football team."
def what_buying(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 560, 1010, 1.3, FUND, face=1, pose="hold", t0=t0, t1=t1, seed=14)
    box = (f'<rect x="-260" y="-200" width="520" height="400" fill="{WOOD}" {p.S}/><path d="M-260 -200 L-200 -260 L320 -260 L260 -200 Z" fill="#B58A5E" {p.S}/>'
           f'<path d="M260 -200 L320 -260 L320 140 L260 200 Z" fill="#8E6A48" {p.S}/>')
    c.item(sh, box, 1280, 700, 1, t0 + 0.05, "pop")
    c.item(sh, p.question(140), 1280, 360, 1, t0 + 0.3, "pop")
    tj = W(c, "just a football team.", t0) - 0.4
    c.item(sh, Y.signboard("JUST A TEAM?", 380, WHITE, INK, 46), 1280, 700, 1, tj, "pop")
    c.strike(sh, tj + 0.6, 1280, 700, 380)


# 61.8 "To answer that, you first need to know what private equity actually is."
def what_is_pe(c, sh, t0, t1):
    bg(sh, "paper")
    c.text(sh, t0 + 0.1, "PRIVATE EQUITY", 960, 420, 120, INK, style="card", sfx="pop")
    c.item(sh, p.magnifier(110), 1500, 620, 1, W(c, "actually is.", t0) - 0.4, "pop")


# 66.7 "Private equity firms pool money from big institutions, like pension funds, insurers and university endowments, as well as wealthy investors."
def pool_money(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, tower("PE FUND", 380, 560), 1420, 960, 1, t0 + 0.05, "up")
    srcs = (("pension funds,", "PENSION FUNDS", "#7FA6A0"), ("insurers", "INSURERS", MUSTARD), ("university endowments,", "UNIVERSITIES", SKY), ("wealthy investors.", "WEALTHY INVESTORS", MONEY))
    for k, (w, txt, col) in enumerate(srcs):
        tk = W(c, w, t0) - 0.2
        y = 220 + k * 190
        c.item(sh, f'<rect x="-210" y="-60" width="420" height="120" rx="18" fill="{col}" {p.S}/>' + p._t(txt, 0, 16, 34, INK if col != MONEY else WHITE), 420, y, 1, tk, "left")
        i = c.item(sh, p.cash_stack(2, 90), 680, y, 0.7, tk + 0.3, "pop")
        c.tween(i, tk + 0.5, 0.8, "translate(0 0) scale(0.7)", f"translate({700} {360 - y + 120}) scale(0.5)", "power2.inOut")
    label(c, sh, W(c, "pool money", t0) - 0.1, "POOLED MONEY", 1420, 250, "tag", 40)


# 76.8 "They use that money to buy stakes in private businesses, try to make those businesses more valuable, and eventually sell them for more than they paid."
def buy_improve_sell(c, sh, t0, t1):
    bg(sh, "paper")
    steps = (("buy stakes", "BUY", PE), ("more valuable,", "IMPROVE", MUSTARD), ("eventually sell", "SELL", MONEY))
    for k, (w, txt, col) in enumerate(steps):
        tk = W(c, w, t0) - 0.2
        x = 420 + k * 540
        c.item(sh, f'<circle r="150" fill="{col}" {p.S} stroke-width="7"/>' + p._t(txt, 0, 18, 52, WHITE if col != MUSTARD else INK), x, 520, 1, tk, "pop")
        if k < 2:
            c.item(sh, f'<path d="M0 0 L150 0" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M130 -24 L170 0 L130 24 Z" fill="{INK}"/>', x + 175, 520, 1, tk + 0.3, "grow")
    tm = W(c, "more than they paid.", t0) - 0.4
    c.item(sh, price_tag("+PROFIT", 300, MONEY, WHITE), 1500, 760, 1, tm, "pop", rot=-6)


# 85.9 "And that last part matters."
def last_part(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<circle r="170" fill="{MONEY}" {p.S} stroke-width="8"/>' + p._t("SELL", 0, 24, 80, WHITE), 960, 520, 1, None)
    c.item(sh, f'<circle r="210" fill="none" stroke="{BRICK}" stroke-width="14"/>', 960, 520, 1, t0 + 0.2, "pop")
    label(c, sh, t0 + 0.3, "THE PART THAT MATTERS", 960, 860, "red", 44)


# 88.0 "A billionaire might buy a football club because he wants to win the Champions League."
def billionaire_wants(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 560, 1010, 1.3, BILLIONAIRE, face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=20)
    c.item(sh, badge("ucl", 90, "UCL"), 1300, 300, 1, W(c, "Champions League.", t0) - 0.4, "pop")
    c.item(sh, Y.trophy("big"), 1300, 700, 0.8, W(c, "wants to win", t0) - 0.1, "drop")


# 93.0 "An investment fund has a slightly different problem. Eventually, somebody is going to ask what happened to the money."
def where_money(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 520, 1010, 1.2, FUND, face=1, pose="shrug", mouth="o", t0=t0, t1=t1, seed=21)
    ta = W(c, "somebody is going", t0) - 0.1
    for k in range(3):
        pn = char(c, sh, 1180 + k * 230, 1010, 0.95, PENSION if k != 1 else FUND2, face=-1, pose="point", mouth="frown", t0=t0, t1=t1, seed=22 + k)
        pn.enter(ta + k * 0.15, "right", 0.5, dist=700)
    c.item(sh, f'<rect x="-280" y="-70" width="560" height="140" rx="24" fill="{WHITE}" {p.S}/>' + p._t("WHERE’S OUR MONEY?", 0, 16, 40, BRICK),
           1410, 330, 1, W(c, "what happened to the money.", t0) - 0.5, "pop")
    label(c, sh, t0 + 0.1, "A DIFFERENT PROBLEM", 520, 200, "tag", 40)


# 100.9 "So why would these firms look at an industry that loses money and see an opportunity?"
def why_look(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 760, 1010, 1.3, FUND, face=1, pose="think", t0=t0, t1=t1, seed=25)
    c.item(sh, p.magnifier(120), 1260, 480, 1, t0 + 0.2, "pop")
    c.item(sh, price_tag("LOSES MONEY", None, BRICK, WHITE), 1400, 780, 1, W(c, "loses money", t0) - 0.1, "pop", rot=-5)
    c.item(sh, p.bulb(), 760, 280, 1, W(c, "see an opportunity?", t0) - 0.3, "pop")


# 106.3 "For a start, football clubs are almost impossible to copy. There is only one AC Milan. Only one Liverpool. Only one Atlético Madrid."
def one_only(c, sh, t0, t1):
    bg(sh, "paper")
    mach = f'<rect x="-200" y="-160" width="400" height="320" rx="24" fill="#9AA3A8" {p.S}/>' + p._t("COPIER", 0, -90, 40, INK)
    c.item(sh, mach, 330, 560, 1, t0 + 0.05, "pop")
    c.item(sh, p.stamp_x(120), 330, 600, 1, W(c, "impossible to copy.", t0) - 0.3, "stamp")
    for k, (w, n, nm) in enumerate((("one AC Milan.", "milan", "AC MILAN"), ("one Liverpool.", "liverpool", "LIVERPOOL"), ("one Atlético", "atletico", "ATLÉTICO MADRID"))):
        tk = W(c, w, t0) - 0.2
        x = 820 + k * 380
        c.item(sh, f'<rect x="-130" y="-130" width="260" height="260" rx="26" fill="{WHITE}" {p.S} stroke-width="6"/>' + crest(n, 200, nm[:3]), x, 520, 1, tk, "pop")
        label(c, sh, tk + 0.1, "ONLY ONE", x, 760, "pill", 34)


# 117.5 "No competitor can manufacture a century of history and the loyalty that comes with it."
def century_history(c, sh, t0, t1):
    bg(sh, "paper")
    X_ = timeline(c, sh, None, (1899, 2025), 260, 1660, 760)
    c.item(sh, f'<rect x="0" y="-20" width="{X_(2025) - X_(1900):.0f}" height="40" rx="16" fill="{MUSTARD}" {p.S} stroke-width="4"/>', X_(1900), 760, 1, t0 + 0.2, "grow")
    label(c, sh, W(c, "a century of history", t0) - 0.1, "A CENTURY OF HISTORY", 960, 600, "tag", 44)
    tl = W(c, "the loyalty", t0) - 0.2
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 960, 300, 1.2, tl, "pop")
    label(c, sh, tl + 0.2, "LOYALTY", 960, 430, "red", 40)


# 123.8 "Think about how unusual that loyalty is. A restaurant can lose a regular customer after two disappointing meals."
def restaurant(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.restaurant("RESTAURANT", BRICK, False), 640, 900, 0.85, t0 + 0.05, "up")
    tm = W(c, "two disappointing meals.", t0) - 0.6
    for k in range(2):
        c.item(sh, f'<ellipse rx="90" ry="26" fill="{WHITE}" {p.S} stroke-width="5"/>' + f'<circle cx="-14" cy="-14" r="4" fill="{BRICK}"/><circle cx="14" cy="-14" r="4" fill="{BRICK}"/><path d="M-16 6 Q0 -6 16 6" fill="none" stroke="{BRICK}" stroke-width="5"/>', 1260 + k * 220, 520, 1, tm + k * 0.25, "pop")
    cu = char(c, sh, 1360, 1010, 1.0, PENSION, face=1, pose="rest", mouth="frown", t0=t0, t1=t1, seed=28)
    cu.move(tm + 0.8, 1.0, x=2300)
    label(c, sh, t0 + 0.2, "HOW UNUSUAL IS THAT LOYALTY?", 960, 140, "tag", 40)


# 131.3 "A football club can disappoint someone for 20 years and still sell them a season ticket."
def twenty_years(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 520, 1010, 1.3, LFC_FAN, face=1, pose="facepalm", mouth="frown", t0=t0, t1=t1, seed=29)
    c.item(sh, f'<circle r="120" fill="{MUSTARD}" {p.S} stroke-width="7"/>' + p._t("20", 0, 26, 90, INK) + p._t("YEARS", 0, 70, 26, INK), 1000, 360, 1, W(c, "for 20 years", t0) - 0.2, "pop")
    tt = W(c, "season ticket.", t0) - 0.4
    c.item(sh, ticket("SEASON TICKET", "2026–27", 520, 230, MUSTARD), 1420, 620, 1, tt, "drop")
    f.pose(tt + 0.3, "holdup")
    f.mouth(tt + 0.3, "grin")


# 137.3 "That loyalty supports everything else a club sells, from broadcasting rights and sponsorship to shirts, hospitality and memberships."
def loyalty_supports(c, sh, t0, t1):
    bg(sh, "paper")
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 960, 880, 1.5, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "LOYALTY", 960, 1000, "red", 34)
    items = (("broadcasting rights", "TV RIGHTS"), ("sponsorship", "SPONSORS"), ("to shirts,", "SHIRTS"), ("hospitality", "HOSPITALITY"), ("and memberships.", "MEMBERSHIPS"))
    for k, (w, txt) in enumerate(items):
        a = math.pi * (1.1 + 0.2 * k)
        x, y = 960 + 640 * math.cos(a), 760 + 520 * math.sin(a)
        c.item(sh, f'<rect x="-170" y="-50" width="340" height="100" rx="16" fill="{CREAM}" {p.S}/>' + p._t(txt, 0, 16, 36, INK), x, y, 1, W(c, w, t0) - 0.2, "pop")
        c.item(sh, f'<line x1="0" y1="0" x2="{(960 - x) * 0.55:.0f}" y2="{(800 - y) * 0.55:.0f}" stroke="{INK2}" stroke-width="5" stroke-dasharray="12 10"/>', x, y + 50, 1, W(c, w, t0), "grow")


# 146.5 "And in a world where most entertainment can be watched whenever you like, live football is one of the few things people still want to see at the exact moment it happens."
def live_moment(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv_screen(420, 250, f'<rect x="-210" y="-125" width="420" height="250" fill="#5C9A57"/>' + f'<circle cx="-188" cy="-90" r="10" fill="{BRICK}"/>' + p._t("LIVE", -128, -76, 40, WHITE)),
           1260, 480, 1, W(c, "live football", t0) - 0.2, "pop")
    for k in range(3):
        c.item(sh, f'<rect x="-90" y="-60" width="180" height="120" rx="10" fill="#9AA3A8" {p.S} stroke-width="4"/><path d="M-20 -25 L30 0 L-20 25 Z" fill="{WHITE}"/>',
               300 + k * 220, 320, 0.8, t0 + 0.1 + k * 0.1, "pop")
    label(c, sh, W(c, "whenever you like,", t0) - 0.2, "ON DEMAND", 520, 480, "tag", 36)
    tx = W(c, "exact moment", t0) - 0.2
    c.item(sh, Y.stopwatch(90), 1560, 260, 1, tx, "pop")
    char(c, sh, 1260, 1010, 0.85, MILAN_FAN, face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=30).jump(tx + 0.4, 50)


# 156.8 "None of that is guaranteed. But it's valuable, and to American investors in particular, it can look cheap."
def looks_cheap(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.signboard("NOT GUARANTEED", 440, WHITE, BRICK, 44), 520, 300, 1, t0 + 0.1, "pop", rot=-3)
    a = char(c, sh, 1300, 1010, 1.25, FUND2, face=-1, pose="point", mouth="grin", t0=t0, t1=t1, seed=31)
    c.item(sh, Y.flag_us(150, 100), 1300, 300, 1, W(c, "American investors", t0) - 0.2, "pop")
    c.item(sh, price_tag("CHEAP?", 220, MONEY, WHITE), 760, 640, 1, W(c, "look cheap.", t0) - 0.4, "pop", rot=-8)


# 164.4 "In 2025, the Boston Celtics were sold in a deal that valued the NBA team at more than $6.1 billion."
def celtics(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "tdgarden", "TD Garden, Boston", 560, 480, 640, rot=-2, person=False):
        c.item(sh, Y.new_stadium(600, "#2F7D4A", "TD GARDEN"), 560, 640, 1, t0 + 0.05, "up")
    c.item(sh, badge("nba", 80, "NBA"), 1180, 230, 1, W(c, "NBA team", t0) - 0.2, "pop")
    label(c, sh, W(c, "Boston Celtics", t0), "BOSTON CELTICS", 1450, 230, "tag", 36)
    cal(c, sh, t0 + 0.1, "", "2025", 1700, 820, 0.6, tab="#2F7D4A")
    c.handwrite(sh, W(c, "more than $6.1 billion.", t0) - 0.3, "$6.1bn+", 1330, 560, 120, MONEY, anchor="middle")


# 173.2 "That same year, Apollo agreed to take control of Atlético Madrid, one of the biggest clubs in Europe, in a deal reported to value the club at around €2.5 billion."
def atletico_deal(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, firm_card("Apollo"), 480, 260, 1, W(c, "Apollo", t0) - 0.2, "pop")
    c.item(sh, f'<rect x="-120" y="-120" width="240" height="240" rx="24" fill="{WHITE}" {p.S} stroke-width="6"/>' + crest("atletico", 180, "ATM"),
           480, 620, 1, W(c, "Atlético Madrid,", t0) - 0.2, "pop")
    c.item(sh, f'<path d="M0 -40 L0 40" stroke="{INK}" stroke-width="10"/><path d="M-24 20 L0 50 L24 20 Z" fill="{INK}"/>', 480, 430, 1, W(c, "take control", t0), "grow")
    c.handwrite(sh, W(c, "around €2.5 billion.", t0) - 0.3, "≈ €2.5bn", 1300, 520, 120, INK, anchor="middle")
    label(c, sh, W(c, "reported to value", t0) - 0.1, "REPORTED VALUE", 1300, 700, "tag", 38)


# 184.8 "And in 2022, AC Milan, a seven-time European champion, changed hands for €1.2 billion."
def milan_deal(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<rect x="-120" y="-120" width="240" height="240" rx="24" fill="{WHITE}" {p.S} stroke-width="6"/>' + crest("milan", 180, "ACM"), 480, 460, 1, t0 + 0.05, "pop")
    cal(c, sh, t0 + 0.1, "", "2022", 480, 820, 0.6, tab=MILAN_R)
    tt = W(c, "seven-time", t0) - 0.2
    for k in range(7):
        c.item(sh, Y.trophy("small"), 900 + k * 120, 300, 0.45, tt + k * 0.07, "pop")
    label(c, sh, tt + 0.5, "7× EUROPEAN CHAMPION", 1260, 430, "tag", 36)
    c.handwrite(sh, W(c, "€1.2 billion.", t0) - 0.3, "€1.2bn", 1260, 700, 120, INK, anchor="middle")


# 193.9 "Those deals aren't directly comparable. American teams play in closed leagues, with no relegation and very different spending rules. But the gap catches investors' attention."
def not_comparable(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    for k, (v, lab, col) in enumerate(((6.1, "CELTICS $6.1bn", "#2F7D4A"), (2.5, "ATLÉTICO ≈ €2.5bn", ATL_R), (1.2, "MILAN €1.2bn", "#22282C"))):
        i = c.uid("cb")
        x = 640 + k * 320; h = v * 80
        sh.add(f'<g transform="translate({x} {base})"><rect x="-110" y="{-h}" width="220" height="{h}" fill="{col}" {p.S}/></g>')
        label(c, sh, t0, lab, x, base + 50, "plain", 34)
    tc = W(c, "closed leagues,", t0) - 0.2
    c.item(sh, Y.signboard("CLOSED LEAGUES · NO RELEGATION", 720, WHITE, INK, 36), 960, 160, 1, tc, "pop")
    tg = W(c, "the gap catches", t0) - 0.2
    c.item(sh, p.magnifier(90), 1500, 520, 1, tg, "pop")
    label(c, sh, tg + 0.2, "THE GAP", 1500, 680, "red", 40)
    label(c, sh, t0 + 0.1, "NOT DIRECTLY COMPARABLE", 960, 290, "tag", 36)


# 205.6 "So does the access. When the NFL finally let private equity funds buy into its teams in 2024, it capped their combined stake at 10% of a team, with no real say in how it's run."
def nfl_cap(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("nfl", 90, "NFL"), 480, 260, 1, W(c, "the NFL", t0) - 0.2, "pop")
    cal(c, sh, W(c, "in 2024,", t0) - 0.2, "", "2024", 480, 560, 0.6, tab="#22385E")
    tp = W(c, "10% of a team,", t0) - 0.4
    pie_slices(c, sh, 1260, 520, 260, (0.1, 0.9), (PE, "#E9D9C9"), tp)
    label(c, sh, tp + 0.4, "MAX 10% FOR FUNDS", 1260, 860, "tag", 40)
    c.item(sh, Y.signboard("NO REAL SAY", 340, WHITE, BRICK, 40), 1580, 260, 1, W(c, "no real say", t0) - 0.1, "stamp", rot=6)


# 219.1 "In European football, a fund can often buy the whole club."
def whole_club(c, sh, t0, t1):
    bg(sh, "paper")
    pie_slices(c, sh, 960, 520, 280, (1.0,), (PE,), t0 + 0.2)
    c.item(sh, f'<rect x="-110" y="-110" width="220" height="220" rx="24" fill="{WHITE}" {p.S} stroke-width="6"/>' + crest("milan", 160, "ACM"), 960, 520, 1, t0 + 0.6, "pop")
    label(c, sh, W(c, "the whole club.", t0) - 0.4, "100%", 960, 900, "pill", 60)


# 223.5 "And the trend is clear. By the start of the twenty twenty-five to twenty-six season, more than a third of clubs in Europe's five biggest leagues had backing of some kind from private equity, venture capital or private lenders."
def third_backed(c, sh, t0, t1):
    bg(sh, "paper")
    five_leagues(c, sh, t0 + 0.1, 960, 170, 56, 300)
    r = random.Random(5)
    backed = set(r.sample(range(96), 36))
    tb = W(c, "more than a third", t0) - 0.2
    for k in range(96):
        x, y = 420 + (k % 16) * 72, 360 + (k // 16) * 80
        col = PE if k in backed else "#E9D9C9"
        c.item(sh, shield(col, 52), x, y, 1, tb + (k % 16) * 0.02 if k in backed else t0 + 0.2, "pop")
    label(c, sh, tb + 0.5, "MORE THAN 1 IN 3 CLUBS", 960, 900, "tag", 44)
    label(c, sh, W(c, "private equity,", t0) - 0.1, "PE · VC · PRIVATE LENDERS", 960, 1000, "pill", 34)
    cal(c, sh, W(c, "By the start", t0), "START OF", "2025–26", 1720, 300, 0.55, tab=INK2)
