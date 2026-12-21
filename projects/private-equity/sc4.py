"""Part 8–9 — the exit problem (10–12 year funds, the castle), the CTA; how firms adapt: Apollo Sports Capital
(permanent capital), KKR–Arctos (minority stakes, PSG), Comvest lending to RedBird, CVC's debt and preferred equity."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import PE, fans_row
from sc2 import crest_card, loan_doc


def castle(w=760):
    k = w / 760
    out = (f'<g transform="scale({k:.3f})"><rect x="-300" y="-360" width="600" height="360" fill="#C9BFA8" {p.S}/>'
           + "".join(f'<rect x="{x - 80}" y="-560" width="160" height="560" fill="#BDB29A" {p.S}/>'
                     + "".join(f'<rect x="{x - 80 + j * 40}" y="-600" width="24" height="40" fill="#BDB29A" {p.S} stroke-width="4"/>' for j in range(4)) for x in (-300, 300))
           + "".join(f'<rect x="{-300 + j * 50}" y="-400" width="30" height="40" fill="#C9BFA8" {p.S} stroke-width="4"/>' for j in range(12))
           + f'<path d="M-70 0 L-70 -150 Q0 -230 70 -150 L70 0 Z" fill="{WOOD}" {p.S}/>'
           + "".join(f'<rect x="{x - 25}" y="-460" width="50" height="80" rx="20" fill="#5A6A72" {p.S} stroke-width="4"/>' for x in (-300, 300))
           + '</g>')
    return out


# ================================================================ 636.9 "And that's the deeper problem with football. Traditional private equity funds usually have a fixed life of around 10 to 12 years."
def fund_life(c, sh, t0, t1):
    bg(sh, "paper")
    label(c, sh, t0 + 0.05, "THE DEEPER PROBLEM", 960, 150, "red", 44)
    X_ = timeline(c, sh, None, (0, 14), 260, 1660, 640)
    tf = W(c, "fixed life", t0) - 0.2
    c.item(sh, f'<rect x="0" y="-26" width="{X_(10) - X_(0):.0f}" height="52" rx="18" fill="{PE}" {p.S}/>', X_(0), 640, 1, tf, "grow")
    c.item(sh, f'<rect x="0" y="-26" width="{X_(12) - X_(10):.0f}" height="52" rx="18" fill="#7FA6A0" {p.S}/>', X_(10), 640, 1, tf + 0.6, "grow")
    label(c, sh, W(c, "10 to 12 years.", t0) - 0.3, "A FUND’S LIFE: 10–12 YEARS", 960, 480, "tag", 40)
    label(c, sh, t0, "YEARS", 1740, 700, "plain", 30)


# 645.3 "There can be extensions, but eventually, the people who put the money in expect to get it back."
def expect_back(c, sh, t0, t1):
    bg(sh, "wall")
    X_ = None
    c.item(sh, f'<rect x="-420" y="-30" width="840" height="60" rx="20" fill="{PE}" {p.S}/>', 760, 300, 1, None)
    c.item(sh, f'<rect x="0" y="-30" width="140" height="60" rx="20" fill="#7FA6A0" {p.S}/>', 1180, 300, 1, W(c, "extensions,", t0) - 0.1, "grow")
    label(c, sh, W(c, "extensions,", t0), "EXTENSIONS", 1260, 200, "pill", 32)
    te = W(c, "the people who put", t0) - 0.1
    for k in range(4):
        pn = char(c, sh, 560 + k * 260, 1010, 0.95, PENSION if k % 2 == 0 else FUND2, face=0, pose="holdup", mouth="o", t0=t0, t1=t1, seed=80 + k)
        pn.enter(te + k * 0.12, "up", 0.45, dist=500)
    c.item(sh, Y.stopwatch(80), 1660, 300, 1, W(c, "expect to get it back.", t0) - 0.4, "pop")


# 651.9 "Imagine spending years restoring a castle, only to discover that very few people can afford to buy it from you."
def castle_restore(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, castle(760), 760, 920, 1, t0 + 0.05, "up")
    c.item(sh, X.crane(520), 300, 920, 0.6, t0 + 0.2, "up")
    f = char(c, sh, 1360, 1010, 1.1, FUND, face=-1, pose="present", t0=t0, t1=t1, seed=84)
    tf = W(c, "very few people", t0) - 0.1
    c.item(sh, Y.signboard("FOR SALE", 300, WHITE, INK, 50), 1600, 420, 1, tf - 0.4, "pop", rot=5)
    b = char(c, sh, 1700, 1010, 0.85, BILLIONAIRE, face=-1, pose="cross", t0=t0, t1=t1, seed=85)
    b.enter(tf + 0.2, "right", 0.5, dist=500)
    label(c, sh, tf + 0.4, "VERY FEW BUYERS", 1100, 150, "red", 40)


# 659.1 "And none of them particularly want to buy it when you need to sell."
def when_you_sell(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, castle(620), 620, 920, 1, None)
    c.item(sh, Y.signboard("FOR SALE", 300, WHITE, INK, 50), 1000, 420, 1, None, rot=5)
    b = char(c, sh, 1500, 1010, 0.95, BILLIONAIRE, face=-1, pose="cross", mouth="frown", t0=t0, t1=t1, seed=86)
    b.shake_head(t0 + 0.4, 3)
    c.item(sh, Y.stopwatch(90), 1500, 340, 1, W(c, "need to sell.", t0) - 0.4, "pop")
    label(c, sh, W(c, "need to sell.", t0) - 0.2, "NOT WHEN YOU NEED TO SELL", 960, 140, "tag", 38)


# 663.1 "Football has the same problem. Millions of people love a club. Very few can afford to buy one."
def few_afford(c, sh, t0, t1):
    bg(sh, "paper")
    tm = W(c, "Millions of people", t0) - 0.1
    r = random.Random(3)
    for k in range(60):
        x, y = 260 + (k % 15) * 70, 320 + (k // 15) * 90
        c.item(sh, f'<circle r="20" fill="{FACE}" {p.S} stroke-width="3"/><rect x="-22" y="18" width="44" height="20" rx="8" fill="{[MILAN_R, INTER_B, ATL_R, CHE_B][k % 4]}" {p.S} stroke-width="3"/>',
               x, y, 1, tm + (k % 15) * 0.02, "pop")
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 750, 760, 0.9, W(c, "love a club.", t0) - 0.3, "pop")
    tf = W(c, "Very few can afford", t0) - 0.1
    b = char(c, sh, 1560, 1010, 1.0, BILLIONAIRE, face=-1, pose="cross", t0=t0, t1=t1, seed=87)
    b.enter(tf, "right", 0.5, dist=500)
    label(c, sh, tf + 0.3, "VERY FEW BUYERS", 1560, 340, "red", 36)
    label(c, sh, t0 + 0.1, "THE SAME PROBLEM", 960, 140, "tag", 40)


# 670.3 "And any buyer also has to take on its debts, its future spending needs and the risk of a bad season."
def buyer_takes(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 520, 1010, 1.2, BILLIONAIRE, face=1, pose="hold", mouth="o", t0=t0, t1=t1, seed=88)
    for k, (w, txt, col) in enumerate((("its debts,", "DEBTS", BRICK), ("future spending", "FUTURE SPENDING", MUSTARD), ("bad season.", "A BAD SEASON", "#9AA3A8"))):
        tk = W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-230" y="-60" width="460" height="120" fill="{col}" {p.S}/>' + p._t(txt, 0, 16, 40, WHITE if col == BRICK else INK), 1300, 760 - k * 140, 1, tk, "drop")
    label(c, sh, t0 + 0.1, "WHAT A BUYER TAKES ON", 1300, 160, "tag", 38)


# 677.9 "By the way, if you enjoy discovering where the money in football actually goes, consider subscribing to Football Telly. Some of the most interesting competitions in this sport never appear on a league table."
def mid_cta(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.4, HOST, face=1, t0=t0, t1=t1, seed=90)
    host.pose(t0 + 0.2, "wave").wave(t0 + 0.5, 3)
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 1730, 600, 0.85, W(c, "if you enjoy", t0) - 0.1, "pop")
    tm = W(c, "where the money", t0) - 0.2
    for k in range(3):
        i = c.item(sh, p.euro_coin(30), 1730, 360, 1, tm + k * 0.15, "pop")
        c.tween(i, tm + 0.2 + k * 0.15, 0.7, "translate(0 0) scale(1)", f"translate({(k - 1) * 90} 60) scale(1)", "power2.out")
    ts = W(c, "consider subscribing", t0)
    sub = (f'<rect x="-280" y="-80" width="560" height="160" rx="80" fill="{BRICK}" {p.S} stroke-width="8"/>' + p._t("SUBSCRIBE", 0, 30, 70, CREAM))
    si = c.item(sh, sub, 1300, 860, 1, ts - 0.2, "pop")
    c.tween(si, ts + 0.5, 0.16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + 0.5, "click")
    label(c, sh, W(c, "Football Telly.", t0) - 0.2, "FOOTBALL TELLY", 1300, 300, "pill", 54)
    c.item(sh, p.table([("1", "???", "", PE), ("2", "???", "", MUSTARD)], hl=(0,), w=380), 1300, 560, 0.8, W(c, "never appear", t0) - 0.3, "pop")


# 690.5 "Now, you might reasonably assume that all these difficulties would persuade investment firms to stay away from football. But something rather interesting has happened instead. Some of them are changing the way they invest."
def stay_away(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, p.stadium(620), 560, 860, 1, None)
    f = char(c, sh, 1300, 1010, 1.15, FUND, face=1, pose="rest", t0=t0, t1=t1, seed=91)
    ta = W(c, "stay away", t0) - 0.1
    f.move(ta, 0.8, x=1600)
    tc = W(c, "changing the way", t0) - 0.2
    f.move(tc, 0.8, x=1200)
    f.pose(tc + 0.8, "think")
    c.item(sh, p.bulb(), 1200, 320, 1, tc + 0.8, "pop")
    label(c, sh, tc + 0.4, "A NEW WAY TO INVEST", 1200, 150, "pill", 40)


# 704.5 "Start with Apollo again. In September 2025, it launched Apollo Sports Capital as a permanent-capital company, built to invest in sport over the long term."
def apollo_sports(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, tower("APOLLO SPORTS CAPITAL", 520, 600), 640, 960, 1, W(c, "Apollo Sports Capital", t0) - 0.4, "up")
    cal(c, sh, W(c, "In September 2025,", t0) - 0.1, "SEPTEMBER", "2025", 1260, 260, 0.6, tab=PE)
    tp = W(c, "permanent-capital", t0) - 0.2
    c.item(sh, f'<rect x="-260" y="-60" width="520" height="120" rx="16" fill="{MONEY}" {p.S}/>' + p._t("PERMANENT CAPITAL", 0, 18, 40, WHITE), 1380, 520, 1, tp, "pop")
    X_ = timeline(c, sh, None, (2025, 2045), 1060, 1800, 760)
    c.item(sh, f'<rect x="0" y="-18" width="{X_(2045) - X_(2025):.0f}" height="36" rx="16" fill="{MUSTARD}" {p.S} stroke-width="4"/>', X_(2025), 760, 1, W(c, "over the long term.", t0) - 0.4, "grow")
    label(c, sh, W(c, "long term.", t0) - 0.1, "THE LONG TERM →", 1430, 880, "plain", 34)


# 715.9 "Its majority stake in Atlético Madrid followed in March 2026."
def atletico_follow(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, firm_card("Apollo Sports Capital", w=640), 960, 220, 1, t0 + 0.05, "pop")
    c.item(sh, crest_card("atletico", 200, "ATM"), 960, 600, 1, t0 + 0.2, "pop")
    cal(c, sh, W(c, "March 2026.", t0) - 0.3, "MARCH", "2026", 1500, 600, 0.6, tab=ATL_R)


# 721.2 "Permanent capital doesn't come with the same fixed deadline as a traditional fund. That means it can, in theory, hold an investment through bad seasons and long stadium projects without being forced to sell at the wrong moment. It still needs a return. It just has more time to find one."
def no_deadline(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<rect x="-300" y="-40" width="600" height="80" rx="20" fill="{PE}" {p.S}/>' + p._t("TRADITIONAL FUND: 10–12 YRS", 0, 14, 32, WHITE), 600, 260, 1, None)
    c.item(sh, Y.stopwatch(70), 1010, 250, 1, None)
    tp = W(c, "Permanent capital", t0) - 0.1
    c.item(sh, f'<rect x="0" y="-40" width="1400" height="80" rx="20" fill="{MONEY}" {p.S}/>' + p._t("PERMANENT CAPITAL →", 700, 14, 34, WHITE), 300, 440, 1, tp, "grow")
    tb = W(c, "bad seasons", t0) - 0.2
    c.item(sh, X.scoreboard(["0 — 3"], 300, 130), 560, 680, 1, tb, "pop")
    c.item(sh, X.crane(400), 1060, 900, 0.6, W(c, "long stadium projects", t0) - 0.2, "up")
    c.item(sh, Y.signboard("FORCED SALE", 340, WHITE, BRICK, 40), 1500, 680, 1, W(c, "forced to sell", t0) - 0.2, "pop", rot=-3)
    c.strike(sh, W(c, "forced to sell", t0) + 0.4, 1500, 680, 340)
    label(c, sh, W(c, "more time", t0) - 0.1, "MORE TIME TO FIND A RETURN", 960, 980, "pill", 38)


# 740.3 "Then there's KKR, one of the biggest investment firms in the world. In May 2026, it completed its takeover of Arctos Partners, a firm that specialises in buying minority stakes in sports teams, including Paris Saint-Germain."
def kkr_arctos(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, tower("KKR", 380, 680), 420, 960, 1, t0 + 0.05, "up")
    cal(c, sh, W(c, "In May 2026,", t0) - 0.1, "MAY", "2026", 960, 220, 0.55, tab=PE)
    ta = W(c, "Arctos Partners,", t0) - 0.3
    c.item(sh, tower("ARCTOS", 300, 440, "#4A5A6A"), 960, 960, 1, ta, "up")
    c.item(sh, f'<path d="M0 0 L240 0" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M-20 -20 L-40 0 L-20 20" fill="none" stroke="{INK}" stroke-width="10"/>', 650, 600, 1, W(c, "takeover", t0), "grow")
    tm = W(c, "minority stakes", t0) - 0.2
    for k, (n, fb) in enumerate((("psg", "PSG"), ("nba", "NBA"), ("mlb", "MLB"))):
        c.item(sh, crest_card(n, 90, fb), 1360 + (k % 2) * 220, 420 + k * 170, 1, tm + k * 0.15, "pop")
        pie_slices(c, sh, 1360 + (k % 2) * 220 + 100, 420 + k * 170 - 70, 30, (0.15, 0.85), (PE, "#E9D9C9"), tm + 0.2 + k * 0.15)
    label(c, sh, W(c, "Paris Saint-Germain.", t0) - 0.3, "INCLUDING PSG", 1460, 960, "tag", 34)


# 757.2 "The deal was initially valued at $1.4 billion in cash and shares, with up to another $550 million in equity tied to future performance."
def kkr_price(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, firm_card("KKR"), 420, 220, 1, t0 + 0.05, "pop")
    c.item(sh, firm_card("Arctos", col="#4A5A6A"), 760, 220, 1, t0 + 0.15, "pop")
    c.handwrite(sh, W(c, "$1.4 billion", t0) - 0.2, "$1.4bn", 640, 560, 130, MONEY, anchor="middle")
    label(c, sh, W(c, "in cash and shares,", t0) - 0.2, "CASH & SHARES", 640, 720, "tag", 36)
    tu = W(c, "up to another $550 million", t0) - 0.2
    c.handwrite(sh, tu, "+ up to $550m", 1360, 560, 96, INK, anchor="middle")
    label(c, sh, W(c, "future performance.", t0) - 0.4, "TIED TO FUTURE PERFORMANCE", 1360, 720, "pill", 32)


# 768.7 "Owning small pieces of many teams spreads the risk. And because Arctos also specialises in helping investors buy and sell existing stakes, it gives investors more ways to cash out than waiting to sell a whole club."
def spread_risk(c, sh, t0, t1):
    bg(sh, "paper")
    tp = W(c, "small pieces", t0) - 0.2
    for k in range(8):
        x, y = 300 + (k % 4) * 200, 320 + (k // 4) * 220
        c.item(sh, shield(["#1E2F5C", BRICK, "#5C9A57", MUSTARD, INTER_B, ATL_R, "#7FA6A0", PE][k], 110), x, y, 1, tp + k * 0.06, "pop")
        pie_slices(c, sh, x + 50, y - 50, 24, (0.15, 0.85), (PE, "#E9D9C9"), tp + 0.3 + k * 0.06)
    label(c, sh, W(c, "spreads the risk.", t0) - 0.3, "RISK SPREAD", 600, 800, "tag", 40)
    tc = W(c, "buy and sell existing stakes,", t0) - 0.3
    door_ = f'<rect x="-120" y="-260" width="240" height="260" fill="{MONEY}" {p.S}/><circle cx="70" cy="-130" r="12" fill="{MUSTARD}" {p.S} stroke-width="3"/>'
    for k in range(3):
        c.item(sh, door_, 1240 + k * 220, 760, 0.8, tc + k * 0.15, "up")
    label(c, sh, W(c, "more ways to cash out", t0) - 0.2, "MORE WAYS OUT", 1460, 430, "pill", 40)


# 784.2 "Others prefer to lend rather than own. When RedBird refinanced Milan's acquisition debt in January 2026, it replaced Elliott's loan with new institutional debt arranged by the credit firm Comvest."
def comvest(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, crest_card("milan", 120, "ACM"), 300, 260, 1, t0 + 0.05, "pop")
    c.item(sh, firm_card("RedBird", col="#C8202F"), 640, 260, 1, W(c, "RedBird refinanced", t0) - 0.2, "pop")
    cal(c, sh, W(c, "January 2026,", t0) - 0.2, "JANUARY", "2026", 1650, 230, 0.55, tab=MILAN_R)
    te = W(c, "Elliott’s loan", t0) - 0.2
    old = c.item(sh, loan_doc("ELLIOTT", None, "#22282C"), 620, 680, 0.7, te, "pop")
    c.tween(old, te + 0.8, 0.6, "translate(0 0) scale(0.7)", "translate(-900 0) scale(0.7)", "power2.in")
    tn = W(c, "new institutional debt", t0) - 0.2
    c.item(sh, loan_doc("NEW DEBT", None, MONEY), 1060, 680, 0.7, tn, "drop")
    c.item(sh, firm_card("Comvest", col="#2F5D9E"), 1500, 680, 1, W(c, "Comvest.", t0) - 0.3, "pop")


# 799.1 "A lender like that earns interest and expects to be repaid. It doesn't need the club to be sold at a higher price."
def lender_interest(c, sh, t0, t1):
    bg(sh, "wall")
    l = char(c, sh, 520, 1010, 1.25, LENDER, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=95)
    ti = W(c, "earns interest", t0) - 0.2
    for k in range(4):
        c.item(sh, p.euro_coin(36), 900 + k * 90, 520, 1, ti + k * 0.12, "pop")
    label(c, sh, ti + 0.2, "INTEREST", 1040, 400, "pill", 36)
    c.item(sh, Y.signboard("SELL HIGHER", 340, WHITE, INK, 40), 1500, 640, 1, W(c, "sold at a higher price.", t0) - 0.5, "pop", rot=3)
    c.strike(sh, W(c, "sold at a higher price.", t0), 1500, 640, 340)


# 806.7 "Even CVC, when it couldn't sell a large stake in its sports business at the price it wanted in 2026, raised most of its new money through debt and preferred equity instead."
def cvc_debt(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("cvc", 80, "CVC"), 420, 260, 1, t0 + 0.05, "pop")
    tc = W(c, "couldn’t sell", t0) - 0.1
    c.item(sh, price_tag("STAKE FOR SALE", None, MUSTARD, INK), 560, 520, 1, tc - 0.2, "pop", rot=-5)
    c.strike(sh, tc + 0.3, 545, 520, 500)           # crossed out, still readable (an X hid "FOR")
    cal(c, sh, W(c, "in 2026,", t0) - 0.2, "", "2026", 260, 760, 0.55, tab=PE)
    tr = W(c, "through debt", t0) - 0.2
    c.item(sh, f'<rect x="-200" y="-90" width="400" height="180" fill="{BRICK}" {p.S}/>' + p._t("DEBT", 0, 18, 54, WHITE), 1320, 700, 1, tr, "drop")
    c.item(sh, f'<rect x="-200" y="-70" width="400" height="140" fill="{MUSTARD}" {p.S}/>' + p._t("PREFERRED EQUITY", 0, 14, 34, INK), 1320, 470, 1, W(c, "preferred equity", t0) - 0.2, "drop")
    label(c, sh, tr + 0.4, "MOST OF THE NEW MONEY", 1320, 250, "tag", 36)


# 819.1 "Look closely, and these approaches have something in common. Some give investors more time to earn a return. Others give them more control over how they get their money back."
def in_common(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (w, txt, col) in enumerate((("Apollo", "PERMANENT CAPITAL", MONEY), ("KKR", "MINORITY STAKES", "#4A5A6A"), ("Comvest", "LENDING", "#2F5D9E"), ("CVC", "DEBT", BRICK))):
        c.item(sh, f'<rect x="-190" y="-50" width="380" height="100" rx="16" fill="{col}" {p.S}/>' + p._t(txt, 0, 16, 30, WHITE), 300 + k * 440, 300, 1, t0 + 0.05 + k * 0.1, "pop")
    tt = W(c, "more time", t0) - 0.2
    c.item(sh, Y.stopwatch(100), 640, 680, 1, tt, "pop")
    label(c, sh, tt + 0.2, "MORE TIME", 640, 860, "pill", 40)
    tc = W(c, "more control", t0) - 0.2
    c.item(sh, (f'<circle r="90" fill="none" stroke="{INK}" stroke-width="16"/><circle r="22" fill="{INK}"/>'   # a steering wheel
            + "".join(f'<line x1="0" y1="0" x2="{90 * math.cos(math.radians(a_)):.0f}" y2="{90 * math.sin(math.radians(a_)):.0f}" stroke="{INK}" stroke-width="14"/>' for a_ in (180, 0, 90))), 1280, 680, 1, tc, "pop")
    label(c, sh, tc + 0.2, "MORE CONTROL", 1280, 860, "tag", 40)


# 830.4 "None has to rely entirely on finding someone willing to buy a football club at a higher price."
def none_rely(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.signboard("WANTED: BUYER AT A HIGHER PRICE", 760, WHITE, INK, 34), 960, 400, 1, t0 + 0.05, "pop")
    c.strike(sh, W(c, "at a higher price.", t0) - 0.2, 960, 400, 760)
    b = char(c, sh, 960, 1010, 1.0, BILLIONAIRE, face=0, pose="shrug", t0=t0, t1=t1, seed=97)


# 837.3 "So the most interesting thing about Wall Street's arrival in European football might not be how these investment firms are changing the sport. It might be how the sport is forcing them to rethink their own rules."
def rethink_rules(c, sh, t0, t1):
    bg(sh, "wall")
    for k, nm in enumerate(("APOLLO", "KKR", "CVC")):
        c.item(sh, tower(nm, 240, 460), 300 + k * 260, 900, 0.9, t0 + 0.05 + k * 0.1, "up")
    label(c, sh, W(c, "Wall Street’s", t0) - 0.1, "WALL STREET", 560, 220, "tag", 40)
    tr = W(c, "rethink their own rules.", t0) - 0.5
    book = (f'<rect x="-240" y="-300" width="480" height="600" rx="14" fill="{PE}" {p.S}/><rect x="-210" y="-270" width="420" height="540" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>'
            + p._t("THE RULES", 0, -170, 50, INK)
            + "".join(f'<line x1="-150" y1="{-80 + k * 56}" x2="{150 - (k % 3) * 50}" y2="{-80 + k * 56}" stroke="{INK2}" stroke-width="5" opacity=".4"/>' for k in range(6)))
    c.item(sh, book, 1420, 560, 0.85, W(c, "forcing them", t0) - 0.2, "drop")
    c.item(sh, p.football(60), 1600, 260, 1, tr, "drop", sfx="thud")
    c.handwrite(sh, tr + 0.4, "rewrite", 1420, 700, 64, BRICK, anchor="middle", surface="cream")
