"""Part 6–7 — CVC buys into LaLiga (Boost LaLiga), why a league beats a club for an investor, how the money was used,
the 10% example; France (CVC's markdown) and Chelsea (record loss, Clearlake buys out its partners)."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import PE, fans_row
from sc2 import crest_card


def league_tower(c, sh, t, x=960, y=900, s=1.0, logo_name="laliga", fb="LALIGA", how="up"):
    i = c.item(sh, tower(fb, 420, 600, "#2E3E48"), x, y, s, t, how)
    c.item(sh, badge(logo_name, 60, fb), x, y - 300 * s, s, None if t is None else t + 0.2, "pop")
    return i


# ================================================================ 404.2 "All of these strategies, though, still leave investors exposed to something they can't control. What happens on the pitch."
def cant_control(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, p.pitch_mini(760, 440), 960, 620, 1, None)
    f = char(c, sh, 300, 1010, 1.1, FUND, face=1, pose="facepalm", mouth="frown", t0=t0, t1=t1, seed=60)
    ball = c.item(sh, p.football(40), 800, 620, 1, None)
    tp = W(c, "What happens on the pitch.", t0) - 0.2
    c.tween(ball, tp, 0.9, "translate(0 0) scale(1)", "translate(380 -160) scale(1)", "power1.out")
    c.item(sh, p.question(90), 1400, 300, 1, tp + 0.4, "pop")
    label(c, sh, W(c, "can’t control.", t0) - 0.3, "OUT OF THEIR CONTROL", 960, 150, "red", 40)


# 412.6 "So some firms decided to move one level higher, and buy into the competition itself."
def level_higher(c, sh, t0, t1):
    bg(sh, "paper")
    pyr = Y.pyramid(("THE COMPETITION", "THE CLUBS", "THE PLAYERS"), (0, 1, 2))
    c.item(sh, pyr, 960, 620, 1.1, t0 + 0.05, "pop")
    th = W(c, "one level higher,", t0) - 0.2
    arrow = f'<path d="M0 120 L0 -100" stroke="{MONEY}" stroke-width="24" stroke-linecap="round"/><path d="M-50 -80 L0 -150 L50 -80 Z" fill="{MONEY}"/>'
    c.item(sh, arrow, 1500, 520, 1, th, "grow")
    label(c, sh, W(c, "the competition itself.", t0) - 0.4, "BUY INTO THE LEAGUE", 1500, 250, "pill", 38)


# 418.8 "In December 2021, the investment firm CVC agreed a deal with LaLiga called Boost LaLiga."
def boost(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "DECEMBER", "2021", 250, 230, 0.6, tab="#E0533D")
    c.item(sh, badge("cvc", 90, "CVC"), 620, 520, 1, W(c, "CVC", t0) - 0.2, "pop")
    c.item(sh, p.handshake_burst(), 960, 520, 1, W(c, "agreed a deal", t0) - 0.1, "pop")
    c.item(sh, badge("laliga", 90, "LALIGA"), 1300, 520, 1, W(c, "with LaLiga", t0) - 0.2, "pop")
    c.text(sh, W(c, "Boost LaLiga.", t0) - 0.3, "BOOST LALIGA", 960, 820, 90, INK, style="card")


# 427.2 "CVC committed almost €2 billion to Spanish football."
def two_bn(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("cvc", 70, "CVC"), 360, 250, 1, t0 + 0.05, "pop")
    c.item(sh, money_pile(10), 900, 760, 1.1, t0 + 0.2, "drop")
    c.handwrite(sh, W(c, "almost €2 billion", t0) - 0.2, "≈ €2bn", 900, 420, 130, MONEY, anchor="middle")
    c.item(sh, Y.flag_es(200, 134), 1500, 420, 1, W(c, "Spanish football.", t0) - 0.3, "pop")


# 431.9 "The deal gave it an 8.2% stake in LaLiga's new commercial holding company, alongside an agreement allowing it to participate in the league's future earnings for 50 years."
def stake_82(c, sh, t0, t1):
    bg(sh, "paper")
    ts = W(c, "8.2% stake", t0) - 0.3
    pie_slices(c, sh, 560, 540, 260, (0.082, 0.918), (PE, "#E9D9C9"), ts)
    c.item(sh, badge("cvc", 50, "CVC"), 700, 300, 1, ts + 0.3, "pop")
    label(c, sh, ts + 0.3, "8.2% STAKE", 560, 880, "tag", 44)
    th = W(c, "commercial holding company,", t0) - 0.4
    c.item(sh, f'<rect x="-260" y="-80" width="520" height="160" rx="18" fill="{CREAM}" {p.S}/>' + p._t("LALIGA’S NEW", 0, -8, 34, INK) + p._t("COMMERCIAL COMPANY", 0, 40, 32, INK),
           560, 160, 1, th, "pop")
    tf = W(c, "future earnings", t0) - 0.2
    X_ = timeline(c, sh, None, (2021, 2071), 1060, 1820, 700)
    c.item(sh, f'<rect x="0" y="-18" width="{X_(2071) - X_(2021):.0f}" height="36" rx="16" fill="{MUSTARD}" {p.S} stroke-width="4"/>', X_(2021), 700, 1, tf, "grow")
    label(c, sh, W(c, "for 50 years.", t0) - 0.3, "50 YEARS OF EARNINGS", 1440, 560, "pill", 34)


# 444.0 "CVC didn't buy any of the clubs. It bought into the commercial machinery that generates money for the competition. Real Madrid and Barcelona refused to take part."
def machinery(c, sh, t0, t1):
    bg(sh, "paper")
    # clubs that took part (Athletic and Osasuna refused CVC, like Madrid and Barça: not them here)
    for k, n in enumerate(("atletico", None, None)):
        c.item(sh, crest_card(n, 80) if n else shield(("#5C9A57", "#2F5D9E")[k - 1], 70), 240 + k * 180, 220, 1, t0 + 0.05 + k * 0.08, "pop")
    c.strike(sh, W(c, "any of the clubs.", t0) - 0.2, 420, 220, 520)
    mach = (f'<rect x="-300" y="-200" width="600" height="400" rx="30" fill="#9AA3A8" {p.S}/>'
            + "".join(f'<circle cx="{-180 + k * 120}" cy="-60" r="44" fill="{[MUSTARD, BRICK, SKY, MONEY][k]}" {p.S}/>' for k in range(4))
            + p._t("COMMERCIAL MACHINERY", 0, 120, 36, INK))
    tm = W(c, "commercial machinery", t0) - 0.3
    c.item(sh, mach, 960, 620, 0.9, tm, "pop")
    for k in range(4):
        i = c.item(sh, p.euro_coin(30), 1240, 620, 1, tm + 0.6 + k * 0.2, "pop")
        c.tween(i, tm + 0.7 + k * 0.2, 0.6, "translate(0 0) scale(1)", f"translate({200 + k * 40} {-60 + k * 30}) scale(1)", "power2.out")
    tr = W(c, "Real Madrid and Barcelona", t0) - 0.1
    for k, n in enumerate(("realmadrid", "barcelona")):
        c.item(sh, crest_card(n, 90), 1500 + k * 200, 220, 1, tr + k * 0.15, "pop")
    c.item(sh, Y.signboard("REFUSED", 300, BRICK, WHITE, 46), 1600, 380, 1, W(c, "refused to take part.", t0) - 0.3, "stamp", rot=-6, sfx="stamp")


# 455.6 "For an investor, that difference is huge. A club can be relegated, sack its manager or collapse after one bad transfer window. A league keeps going."
def club_vs_league(c, sh, t0, t1):
    bg(sh, "paper")
    risks = (("relegated,", "RELEGATED"), ("sack its manager", "MANAGER SACKED"), ("collapse after one", "BAD WINDOW"))
    c.item(sh, crest_card("generic", 120, "FC") if False else shield("#5C9A57", 160), 420, 360, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.1, "A CLUB", 420, 520, "tag", 40)
    for k, (w, txt) in enumerate(risks):
        c.item(sh, f'<rect x="-200" y="-36" width="400" height="72" rx="12" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 12, 30, BRICK), 420, 640 + k * 100, 1, W(c, w, t0) - 0.2, "pop")
    tl = W(c, "A league keeps going.", t0) - 0.3
    league_tower(c, sh, tl, 1400, 940, 0.9)
    label(c, sh, tl + 0.4, "THE LEAGUE KEEPS GOING", 1400, 180, "pill", 38)


# 467.0 "Its income can still fall, but it doesn't depend on whether one team wins on a Saturday."
def saturday(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, X.scoreboard(["SATURDAY", "2 — 1"], 560, 220), 560, 320, 1, W(c, "on a Saturday.", t0) - 0.5, "pop")
    base = 900
    sh.add(f'<line x1="1100" y1="{base}" x2="1700" y2="{base}" {p.S} stroke-width="6"/>')
    for k, h in enumerate((420, 440, 410, 450, 430)):
        c.item(sh, f'<rect x="-40" y="-{h}" width="80" height="{h}" fill="{PE}" {p.S} stroke-width="4"/>', 1160 + k * 120, base, 1, t0 + 0.1 + k * 0.08, "grow")
    label(c, sh, t0 + 0.3, "LEAGUE INCOME", 1400, 360, "tag", 36)


# 473.0 "Put simply, a football club is a business that can have a terrible Saturday. An entire league is a collection of businesses that will produce another Saturday next week."
def another_saturday(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, shield("#5C9A57", 150), 480, 420, 1, t0 + 0.05, "pop")
    c.item(sh, X.scoreboard(["0 — 4"], 380, 150), 480, 680, 1, W(c, "terrible Saturday.", t0) - 0.4, "pop")
    label(c, sh, W(c, "terrible Saturday.", t0), "A TERRIBLE SATURDAY", 480, 860, "red", 36)
    te = W(c, "An entire league", t0) - 0.1
    for k in range(9):
        c.item(sh, shield(["#5C9A57", BRICK, SKY, MUSTARD, PE, "#7FA6A0", ATL_R, INTER_B, "#E9D9C9"][k], 90), 1160 + (k % 3) * 160, 300 + (k // 3) * 150, 1, te + k * 0.06, "pop")
    for k, d in enumerate(("SAT", "SAT", "SAT")):
        c.item(sh, month_card(d, MONEY, 140, 120), 1160 + k * 160, 820, 1, W(c, "another Saturday", t0) - 0.2 + k * 0.15, "pop")


# 484.2 "So why did the clubs agree? Because they needed money, and the deal promised to help them grow."
def why_agree(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(4):
        ch = char(c, sh, 330 + k * 230, 1010, 1.0, [LEAGUE, FUND2, LEAGUE, FUND2][k] if False else dict(hair=["short", "side", "bald", "curly"][k], hair_color="#5A4632",
                  **C.executive(["navy", "grey", "charcoal", "navy"][k], tie=[ATL_R, MUSTARD, "#5C9A57", INTER_B][k])), face=1, pose="hold", t0=t0, t1=t1, seed=62 + k)
    c.item(sh, p.question(100), 660, 300, 1, t0 + 0.2, "pop")
    tn = W(c, "needed money,", t0) - 0.2
    c.item(sh, money_pile(5), 1460, 760, 0.9, tn, "drop")
    grow = f'<path d="M-160 120 C -60 80 40 0 160 -120" fill="none" stroke="{MONEY}" stroke-width="18" stroke-linecap="round"/><path d="M120 -130 L170 -130 L170 -80" fill="none" stroke="{MONEY}" stroke-width="18"/>'
    c.item(sh, grow, 1460, 360, 1, W(c, "help them grow.", t0) - 0.3, "pop")


# 491.0 "Clubs had to spend most of it on things like stadiums, training grounds, digital projects and international expansion."
def spend_on(c, sh, t0, t1):
    bg(sh, "paper")
    items = (("stadiums,", "STADIUMS", p.stadium(260)), ("training grounds,", "TRAINING GROUNDS", p.pitch_mini(260, 150)),
             ("digital projects", "DIGITAL", tv_screen(200, 120, f'<rect x="-100" y="-60" width="200" height="120" fill="{SKY}"/>')),
             ("international expansion.", "WORLDWIDE", f'<circle r="90" fill="#CFE0DC" {p.S} stroke-width="6"/><path d="M-60 -30 q 30 -40 70 -10 q 10 40 -30 50 Z M10 30 q 40 -10 50 30 q -40 20 -50 -30 Z" fill="#E4D8B8" {p.S} stroke-width="4"/>'))
    for k, (w, txt, icon) in enumerate(items):
        tk = W(c, w, t0) - 0.2
        x = 300 + k * 440
        c.item(sh, f'<rect x="-190" y="-190" width="380" height="380" rx="30" fill="{CREAM}" {p.S}/>', x, 540, 1, tk, "pop")
        c.item(sh, icon, x, 520, 1, tk + 0.1, "pop")
        label(c, sh, tk + 0.15, txt, x, 680, "plain", 30)
    label(c, sh, t0 + 0.1, "WHERE THE MONEY HAD TO GO", 960, 170, "tag", 40)


# 498.8 "By December 2026, LaLiga said around €1.57 billion had already been paid out to the clubs taking part."
def paid_157(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "BY DECEMBER", "2026", 260, 230, 0.6, tab="#E0533D")
    c.item(sh, badge("laliga", 70, "LALIGA"), 620, 230, 1, t0 + 0.2, "pop")
    tp = W(c, "around €1.57 billion", t0) - 0.3
    c.handwrite(sh, tp, "≈ €1.57bn paid out", 960, 520, 110, MONEY, anchor="middle")
    for k in range(6):
        c.item(sh, shield(["#5C9A57", BRICK, SKY, MUSTARD, ATL_R, INTER_B][k], 80), 560 + k * 160, 820, 1, W(c, "to the clubs", t0) - 0.2 + k * 0.08, "pop")


# 508.2 "The logic for both sides works like this. Imagine a league earns €1 billion a year, and gives an investor 10% of it."
def logic_10(c, sh, t0, t1):
    bg(sh, "paper")
    label(c, sh, t0 + 0.05, "THE LOGIC FOR BOTH SIDES", 960, 140, "tag", 44)
    base = 880
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    tb = W(c, "€1 billion a year,", t0) - 0.3
    c.item(sh, f'<rect x="-140" y="-400" width="280" height="400" fill="#7FA6A0" {p.S}/>', 700, base, 1, tb, "grow")
    label(c, sh, tb + 0.3, "€1bn A YEAR", 700, base + 60, "plain", 40)
    t10 = W(c, "10% of it.", t0) - 0.3
    c.item(sh, f'<rect x="-140" y="-40" width="280" height="40" fill="{PE}" {p.S} stroke-width="4"/>', 700, base - 360, 1, t10, "pop")
    c.item(sh, f'<path d="M0 0 L380 0" stroke="{INK}" stroke-width="8" stroke-dasharray="14 10"/>', 850, base - 380, 1, t10 + 0.2, "grow")
    c.item(sh, firm_card("Investor"), 1400, base - 380, 1, t10 + 0.3, "pop")
    label(c, sh, t10 + 0.4, "10% → €100m", 1400, base - 240, "pill", 36)


# 517.5 "If the investment helps the league grow to €1.3 billion, the league keeps €1.17 billion, more than it had before."
def grow_13(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    c.item(sh, f'<rect x="-140" y="-400" width="280" height="400" fill="#7FA6A0" {p.S}/>', 640, base, 1, None)
    label(c, sh, t0, "BEFORE €1bn", 640, base + 60, "plain", 36)
    tg = W(c, "grow to €1.3 billion,", t0) - 0.3
    c.item(sh, f'<rect x="-140" y="-520" width="280" height="520" fill="#7FA6A0" {p.S}/>', 1160, base, 1, tg, "grow")
    c.item(sh, f'<rect x="-140" y="-52" width="280" height="52" fill="{PE}" {p.S} stroke-width="4"/>', 1160, base - 468, 1, tg + 0.5, "pop")
    label(c, sh, tg + 0.3, "GROWS TO €1.3bn", 1160, base + 60, "plain", 36)
    c.handwrite(sh, W(c, "keeps €1.17 billion,", t0) - 0.3, "keeps €1.17bn", 1160, base - 600, 72, MONEY, anchor="middle")
    label(c, sh, W(c, "more than it had", t0), "MORE THAN BEFORE", 1560, 400, "pill", 32)


# 527.2 "But if the growth never arrives, the league keeps just €900 million, and the investor still takes its share."
def growth_never(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    c.item(sh, f'<rect x="-140" y="-400" width="280" height="400" fill="#7FA6A0" {p.S}/>', 640, base, 1, None)
    label(c, sh, t0, "BEFORE €1bn", 640, base + 60, "plain", 36)
    tn = W(c, "never arrives,", t0) - 0.2
    c.item(sh, f'<rect x="-140" y="-360" width="280" height="360" fill="#C75D4D" {p.S}/>', 1160, base, 1, tn, "grow")
    c.handwrite(sh, W(c, "just €900 million,", t0) - 0.3, "just €900m", 1160, base - 400, 72, BRICK, anchor="middle")
    ts = W(c, "still takes its share.", t0) - 0.4
    c.item(sh, firm_card("Investor"), 1500, 300, 1, ts, "pop")
    c.item(sh, p.cash_stack(2, 110), 1500, 470, 0.8, ts + 0.3, "pop")


# 536.5 "On paper, it sounds rather attractive. Until you look at what happened when the same firm tried something similar in France."
def until_france(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.ledger(9, 0, 420), 520, 640, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "ON PAPER: ATTRACTIVE", 520, 150, "pill", 36)
    c.item(sh, f'<path d="M-90 0 L-25 65 L110 -90" fill="none" stroke="{MONEY}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>',
           520, 600, 1, W(c, "rather attractive.", t0) - 0.3, "pop")       # a tick on the paper
    tf = W(c, "in France.", t0) - 0.4
    c.item(sh, Y.flag_fr(260, 174) if hasattr(Y, "flag_fr") else f'<rect x="-130" y="-87" width="87" height="174" fill="#1F4FA0"/><rect x="-43" y="-87" width="87" height="174" fill="{WHITE}"/><rect x="44" y="-87" width="87" height="174" fill="{BRICK}"/>',
           1400, 480, 1, tf, "drop")
    c.item(sh, badge("cvc", 60, "CVC"), 1400, 720, 1, W(c, "the same firm", t0) - 0.1, "pop")


# 544.4 "In 2022, CVC committed €1.5 billion for around 13% of French football's new commercial company. The deal implied that company was worth around €11.5 billion."
def france_13(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "", "2022", 250, 230, 0.6, tab="#1F4FA0")
    c.item(sh, badge("ligue1", 70, "LIGUE 1"), 620, 230, 1, W(c, "French football’s", t0) - 0.2, "pop")
    c.handwrite(sh, W(c, "€1.5 billion", t0) - 0.2, "€1.5bn", 520, 560, 110, INK, anchor="middle")
    tp = W(c, "around 13%", t0) - 0.3
    pie_slices(c, sh, 1060, 560, 200, (0.13, 0.87), (PE, "#E9D9C9"), tp)
    label(c, sh, tp + 0.3, "≈ 13%", 1060, 820, "tag", 44)
    c.handwrite(sh, W(c, "around €11.5 billion.", t0) - 0.3, "≈ €11.5bn", 1540, 560, 96, MONEY, anchor="middle")
    label(c, sh, W(c, "implied that company", t0), "IMPLIED VALUE", 1540, 680, "pill", 32)


# 559.5 "Then French football's broadcasting market fell apart."
def tv_collapse(c, sh, t0, t1):
    bg(sh, "wall")
    tv = tv_screen(560, 320, f'<rect x="-280" y="-160" width="560" height="320" fill="#5C9A57"/>' + p._t("LIGUE 1", 0, 14, 60, WHITE))
    i = c.item(sh, tv, 960, 480, 1, t0 + 0.05, "pop")
    tf = W(c, "fell apart.", t0) - 0.4
    crack = f'<path d="M-200 -140 L-60 -20 L-140 40 L40 160 M60 -150 L0 -40 L120 20" fill="none" stroke="{INK}" stroke-width="10"/>'
    c.item(sh, crack, 960, 480, 1, tf, "pop", sfx="thud")
    label(c, sh, tf + 0.2, "TV MARKET COLLAPSES", 960, 880, "red", 44)


# 563.2 "And in February 2026, L'Équipe reported that CVC had marked down the €750 million of equity it had put into the deal to around €200 million."
def markdown(c, sh, t0, t1):
    bg(sh, "paper")
    K.news(c, sh, t0 + 0.05, "L’Équipe", "CVC marks down its French football equity", 960, 200, 1100, date="FEBRUARY 2026")
    base = 900
    sh.add(f'<line x1="500" y1="{base}" x2="1420" y2="{base}" {p.S} stroke-width="6"/>')
    t7 = W(c, "€750 million", t0) - 0.3
    c.item(sh, f'<rect x="-140" y="-500" width="280" height="500" fill="{PE}" {p.S}/>', 760, base, 1, t7, "grow")
    label(c, sh, t7 + 0.3, "€750m PUT IN", 760, base + 60, "plain", 36)
    t2 = W(c, "around €200 million.", t0) - 0.3
    c.item(sh, f'<rect x="-140" y="-133" width="280" height="133" fill="{BRICK}" {p.S}/>', 1160, base, 1, t2, "grow")
    label(c, sh, t2 + 0.3, "≈ €200m NOW", 1160, base + 60, "plain", 36)


# 575.7 "That's a drop of around 73% in the reported value of its equity investment. CVC didn't cause France's TV crisis."
def drop_73(c, sh, t0, t1):
    bg(sh, "paper")
    td = W(c, "around 73%", t0) - 0.3
    c.text(sh, td, "−73%", 760, 480, 220, BRICK, style="plain", sfx="pop")
    label(c, sh, td + 0.3, "REPORTED VALUE OF ITS EQUITY", 760, 700, "tag", 36)
    tc = W(c, "didn’t cause", t0) - 0.1
    c.item(sh, Y.signboard("CAUSED THE TV CRISIS", 460, WHITE, INK, 36), 1480, 480, 1, tc, "pop", rot=3)
    c.strike(sh, tc + 0.5, 1480, 480, 460)


# 585.0 "But its preferential dividend rights mean the clubs still have to share income that has become considerably smaller than they expected."
def preferential(c, sh, t0, t1):
    bg(sh, "paper")
    tp = W(c, "preferential dividend rights", t0) - 0.3
    c.item(sh, f'<rect x="-280" y="-70" width="560" height="140" rx="18" fill="{PE}" {p.S}/>' + p._t("PAID FIRST", 0, 18, 52, WHITE), 520, 300, 1, tp, "pop")
    c.item(sh, badge("cvc", 50, "CVC"), 520, 160, 1, tp + 0.2, "pop")
    ts = W(c, "considerably smaller", t0) - 0.3
    pie_slices(c, sh, 1260, 560, 260, (0.13, 0.87), (PE, "#E9D9C9"), None)
    i = c.uid("shr")
    c.item(sh, f'<circle r="262" fill="none" stroke="{BRICK}" stroke-width="10" stroke-dasharray="20 14"/>', 1260, 560, 1, ts, "pop")
    label(c, sh, ts + 0.3, "A SMALLER PIE TO SHARE", 1260, 900, "red", 36)
    for k in range(4):
        c.item(sh, shield(["#1F4FA0", BRICK, "#5C9A57", MUSTARD][k], 70), 400 + k * 130, 700, 1, W(c, "the clubs", t0) + k * 0.08, "pop")


# 593.2 "Owning a club directly doesn't solve the problem either."
def own_directly(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 760, 1010, 1.3, FUND, face=1, pose="shrug", mouth="frown", t0=t0, t1=t1, seed=70)
    c.item(sh, crest_card("chelsea", 150, "CFC"), 1300, 480, 1, t0 + 0.2, "pop")
    c.item(sh, p.question(90), 1300, 230, 1, t0 + 0.5, "pop")


# 596.6 "Chelsea's owners bought the club in 2022 with big ambitions for both the team and the business."
def chelsea_2022(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "stamford", "Stamford Bridge, London", 560, 480, 640, rot=-2, person=False):
        c.item(sh, Y.new_stadium(620, CHE_B, "STAMFORD BRIDGE"), 560, 640, 1, t0 + 0.05, "up")
    cal(c, sh, W(c, "in 2022", t0) - 0.2, "", "2022", 1060, 230, 0.6, tab=CHE_B)
    for k, (w, txt) in enumerate((("the team", "THE TEAM"), ("the business.", "THE BUSINESS"))):
        c.item(sh, f'<rect x="-200" y="-50" width="400" height="100" rx="16" fill="{MUSTARD}" {p.S}/>' + p._t(txt, 0, 16, 40, INK), 1440, 520 + k * 150, 1, W(c, w, t0) - 0.2, "pop")
    label(c, sh, W(c, "big ambitions", t0) - 0.1, "BIG AMBITIONS", 1440, 380, "tag", 40)


# 603.1 "But in the twenty twenty-four to twenty-five season, Chelsea FC Holdings reported a pre-tax loss of £262.4 million, a Premier League record."
def chelsea_loss(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("CHELSEA FC HOLDINGS 2024–25", 3, 760, "#C9D6EA"), 760, 560, 1, t0 + 0.05, "up")
    c.handwrite(sh, W(c, "pre-tax loss", t0) - 0.1, "pre-tax loss −£262.4m", 760, 610, 64, BRICK, anchor="middle", surface="cream")
    tr = W(c, "a Premier League record.", t0) - 0.5
    c.item(sh, badge("premierleague", 70, "PREMIER LEAGUE"), 1500, 320, 1, tr, "pop")
    c.item(sh, f'<rect x="-150" y="-50" width="300" height="100" rx="12" fill="{CREAM}"/><rect x="-140" y="-40" width="280" height="80" rx="10" fill="none" stroke="{BRICK}" stroke-width="8"/>'
           + p._t("RECORD", 0, 16, 46, BRICK), 1500, 560, 1, tr + 0.3, "stamp", rot=-8, sfx="stamp")


# 615.2 "Then, in September 2026, the club announced that Clearlake would buy out its partners Todd Boehly and Mark Walter and take full control."
def clearlake(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "SEPTEMBER", "2026", 1700, 200, 0.55, tab=CHE_B)
    tb = W(c, "Todd Boehly", t0) - 0.3
    if not ph(c, sh, tb, "boehly", "Todd Boehly", 420, 440, 400, rot=-3):
        char(c, sh, 420, 900, 1.1, dict(hair="side", hair_color="#5A4632", **C.executive("navy", tie=CHE_B)), face=1, t0=t0, t1=t1, seed=72)
        label(c, sh, tb, "TODD BOEHLY", 420, 300, "tag", 32)
    tw = W(c, "Mark Walter", t0) - 0.3
    if not ph(c, sh, tw, "walter", "Mark Walter", 900, 440, 400, rot=2):
        mw = char(c, sh, 900, 900, 1.1, dict(hair="bald", hair_color="#B9B4A8", glasses=True, **C.executive("charcoal", tie=CHE_B)), face=1, t0=t0, t1=t1, seed=73)
        if tw > sh.t0:
            mw.enter(tw, "right", 0.6, dist=900)        # walks in when he is named
        label(c, sh, tw, "MARK WALTER", 900, 300, "tag", 32)
    tc = W(c, "Clearlake would buy", t0) - 0.3
    c.item(sh, firm_card("Clearlake", col="#1F4FA0"), 1450, 480, 1, tc, "pop")
    tf = W(c, "take full control.", t0) - 0.4
    pie_slices(c, sh, 1450, 780, 130, (1.0,), ("#1F4FA0",), tf)
    c.item(sh, crest_card("chelsea", 90, "CFC"), 1450, 780, 1, tf + 0.3, "pop")
    label(c, sh, tf + 0.4, "FULL CONTROL", 1450, 960, "pill", 34)


# 624.3 "Buying more of a club, or putting more money into it, doesn't itself produce a return. An investment gain on paper is one thing. Getting the money back into investors' hands is another."
def gain_on_paper(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.ledger(9, 0, 380), 460, 560, 1, t0 + 0.05, "pop")
    c.handwrite(sh, W(c, "gain on paper", t0) - 0.2, "+ gain", 460, 520, 80, MONEY, anchor="middle", surface="cream")
    label(c, sh, W(c, "gain on paper", t0), "ON PAPER", 460, 180, "tag", 36)
    tg = W(c, "Getting the money back", t0) - 0.1
    for k in range(3):
        pn = char(c, sh, 1100 + k * 230, 1010, 0.95, PENSION, face=-1, pose="holdup", mouth="o", t0=t0, t1=t1, seed=75 + k)
    c.item(sh, p.question(100), 1330, 300, 1, tg, "pop")
    label(c, sh, tg + 0.3, "CASH BACK IN INVESTORS’ HANDS?", 1330, 160, "red", 34)
