"""Part 5 — the licence, the KirchMedia lesson, the finances, the squad-cost rule and how the TV money is shared."""
import math
import random

from common import (AUDITOR, BANKER, BVB_FAN, BVB_FAN2, CHILD, CLUB_PRES, DFL_EXEC, DFL_EXEC2, FACE, HOST, INVESTOR, MEMBER, MEMBER2,
                    MEMBER3, NAVY, PE_INVESTOR, C, Char, K, L, PH, W, X, Y, badge, bg, cal, char, crest, de_map, door, label, logo,
                    money_pile, p, pie_slices, player, price_tag, shield, terrace, ticket, tv_screen,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from sc1 import BAY, BVB, clubhouse, office
from sc2 import levels2, stands_bg

SPEND = "#C75D4D"


def folder(txt, col=MUSTARD):
    return (f'<path d="M-130 -90 L-40 -90 L-20 -70 L130 -70 L130 90 L-130 90 Z" fill="{col}" {p.S}/>'
            f'<rect x="-110" y="-50" width="220" height="120" rx="6" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t(txt, 0, 18, 28, INK))


def licence(ok=True):
    return (f'<rect x="-330" y="-210" width="660" height="420" rx="24" fill="{CREAM}" {p.S}/>'
            f'<rect x="-330" y="-210" width="660" height="90" rx="24" fill="{NAVY}" {p.S}/>' + p._t("LICENCE", 0, -150, 52, WHITE)
            + "".join(f'<line x1="-260" y1="{-60 + k * 56}" x2="{120 - (k % 2) * 60}" y2="{-60 + k * 56}" stroke="{INK2}" stroke-width="5" opacity=".45"/>' for k in range(4)))


def bar(c, sh, x, base, h, col, t, w=220, label_txt=None, lab_size=34):
    i = c.uid("bar")
    sh.add(f'<g transform="translate({x} {base})"><g id="{i}" transform="translate(0 0) scale(1 0.001)"><rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{col}" {p.S}/></g></g>')
    if t is None or t <= sh.t0 + 0.02:
        c.tw(f'tl.set("#{i}",{{attr:{{transform:"translate(0 0) scale(1 1)"}}}},{sh.t0:.3f});')
    else:
        c.tween(i, t, 0.6, "translate(0 0) scale(1 0.001)", "translate(0 0) scale(1 1)", "power2.out")
    if label_txt:
        label(c, sh, sh.t0 if t is None else t, label_txt, x, base + 50, "plain", lab_size)


# ================================================================ 393.4 "But full stadiums don't automatically produce healthy businesses."
def not_healthy(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.stadium(620), 620, 640, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "FULL STADIUM", 620, 760, "tag", 40)
    th = W(c, "healthy businesses.", t0) - 0.5
    thermo = (f'<rect x="-40" y="-260" width="80" height="320" rx="40" fill="{WHITE}" {p.S}/><circle cx="0" cy="80" r="70" fill="{BRICK}" {p.S}/>'
              f'<rect x="-22" y="-120" width="44" height="200" fill="{BRICK}"/>')
    c.item(sh, thermo, 1400, 560, 1, th, "pop")
    c.item(sh, p.question(110), 1560, 360, 1, th + 0.4, "pop")
    label(c, sh, th + 0.2, "HEALTHY?", 1400, 860, "red", 44)


# 397.8 "Plenty of football clubs sell out their grounds every weekend and still lose millions."
def sell_out_lose(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.signboard("SOLD OUT", 360, BRICK, WHITE, 54), 560, 300, 1, W(c, "sell out", t0) - 0.1, "stamp", rot=-5)
    c.item(sh, Y.ledger(9, 0, 520), 560, 680, 0.9, t0 + 0.05, "up")
    tl_ = W(c, "lose millions.", t0) - 0.4
    for k in range(6):
        i = c.item(sh, money_pile(1), 1100, 620, 0.6, tl_ - 0.1 + k * 0.05, "pop")
        c.tween(i, tl_ + k * 0.1, 0.9, "translate(0 0) scale(0.6)", f"translate({500 + k * 40} {-400 + k * 90}) scale(0.6)", "power2.in")
    label(c, sh, tl_ + 0.4, "LOSING MILLIONS", 1420, 900, "red", 44)


# 403.5 "Germany's next line of defence is something most supporters never actually see."
def line_of_defence(c, sh, t0, t1):
    bg(sh, "wall")
    curtain = (f'<rect x="-420" y="-320" width="840" height="560" fill="{BRICK}" {p.S}/>'
               + "".join(f'<path d="M{x} -320 q 14 280 0 560" fill="none" stroke="#A94D44" stroke-width="6"/>' for x in range(-360, 420, 90)))
    c.item(sh, licence(), 1180, 520, 0.9, None)
    cv = c.item(sh, curtain, 1180, 520, 1, None)
    tn = W(c, "never actually see.", t0) - 0.6
    c.tween(cv, tn, 0.7, "translate(0 0) scale(1)", "translate(0 -900) scale(1)", "power2.in")
    f = char(c, sh, 420, 1010, 1.25, BVB_FAN, face=1, t0=t0, t1=t1, seed=1)
    f.mouth(tn + 0.6, "o")
    label(c, sh, W(c, "line of defence", t0), "THE NEXT LINE OF DEFENCE", 960, 120, "tag", 44)


# 408.9 "Before a club can play in either of Germany's top two divisions, it needs a licence."
def needs_licence(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, licence(), 960, 540, 1.1, W(c, "licence.", t0) - 0.6, "drop")
    c.item(sh, badge("bundesliga", 70, "BUNDESLIGA"), 360, 200, 1, W(c, "top two", t0) - 0.2, "pop")
    c.item(sh, badge("bundesliga2", 70, "2. BUNDESLIGA"), 360, 360, 1, W(c, "top two", t0), "pop")


# 414.9 "And to get one, it has to prove it can afford the season ahead."
def prove_afford(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 520, 1010, 1.25, CLUB_PRES, face=1, pose="hold", t0=t0, t1=t1, seed=2)
    c.item(sh, folder("BUDGET"), 760, 660, 0.9, t0 + 0.1, "pop")
    cal(c, sh, W(c, "season ahead.", t0) - 0.5, "NEXT SEASON", "", 1400, 420, 1.0, tab=MONEY)
    c.item(sh, p.question(90), 1400, 470, 1, W(c, "season ahead.", t0) - 0.2, "pop")
    label(c, sh, W(c, "prove", t0), "PROVE YOU CAN AFFORD IT", 1300, 820, "pill", 40)


# 419.4 "Imagine a club planning to spend heavily on wages and transfers."
def spend_heavily(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 420, 1010, 1.25, CLUB_PRES, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=3)
    tw = W(c, "wages", t0)
    for k in range(3):
        pl = player(c, sh, ["generic_a", "generic_b", "schalke"][k], 1000 + k * 280, 1010, 0.95, face=-1, number=str(9 + k), t0=t0, t1=t1, seed=4 + k, crest=None)
        pl.enter(tw - 0.2 + k * 0.15, "right", 0.5, dist=900)
        c.item(sh, price_tag("€€€", 180, SPEND, WHITE), 1000 + k * 280, 420, 0.8, tw + 0.3 + k * 0.15, "pop", rot=-8)
    label(c, sh, W(c, "transfers.", t0) - 0.2, "WAGES & TRANSFERS", 960, 150, "red", 44)


# 423.7 "Before it's allowed to kick a ball, it has to show the league its accounts, its cash forecasts and how it will actually pay its bills."
def show_accounts(c, sh, t0, t1):
    bg(sh, "wall")
    au = char(c, sh, 1360, 960, 1.0, AUDITOR, face=-1, t0=t0, t1=t1, seed=7)
    c.item(sh, f'<rect x="-300" y="0" width="600" height="40" fill="{WOOD}" {p.S}/><rect x="-280" y="40" width="560" height="200" fill="#8E6A48" {p.S}/>', 1360, 800, 1, None)
    c.item(sh, badge("bundesliga", 60, "DFL"), 1360, 180, 1, t0 + 0.05, "pop")
    ex = char(c, sh, 420, 1010, 1.2, CLUB_PRES, face=1, pose="hold", t0=t0, t1=t1, seed=8)
    for k, (w, txt) in enumerate((("accounts,", "ACCOUNTS"), ("cash forecasts", "CASH FORECAST"), ("pay its bills.", "BILLS"))):
        tw = W(c, w, t0) - 0.2
        i = c.item(sh, folder(txt, [MUSTARD, SKY, MONEY][k]), 620, 620, 0.8, tw, "pop")
        c.tween(i, tw + 0.3, 0.6, "translate(0 0) scale(0.8)", f"translate({560 + k * 50} {120 - k * 60}) scale(0.7)", "power2.inOut")
    label(c, sh, W(c, "kick a ball,", t0) - 0.2, "BEFORE A BALL IS KICKED", 760, 160, "tag", 40)


# 431.7 "The league can attach conditions, demand guarantees or refuse the licence altogether."
def conditions(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, licence(), 960, 560, 1.0, None)
    for k, (w, txt, col) in enumerate((("conditions,", "CONDITIONS", MUSTARD), ("guarantees", "GUARANTEE", "#2F5D9E"), ("refuse", "REFUSED", BRICK))):
        tw = W(c, w, t0) - 0.1
        st = f'<rect x="-190" y="-56" width="380" height="112" rx="14" fill="none" stroke="{col}" stroke-width="12"/>' + p._t(txt, 0, 18, 50, col)
        c.item(sh, f'<rect x="-200" y="-62" width="400" height="124" rx="14" fill="{CREAM}"/>' + st, [520, 1400, 960][k], [300, 300, 620][k], 1, tw, "stamp",
               rot=[-8, 6, -4][k], sfx="stamp" if k == 2 else None)


# 438.1 "And it keeps watching during the season."
def keeps_watching(c, sh, t0, t1):
    bg(sh, "wall")
    au = char(c, sh, 520, 1010, 1.25, AUDITOR, face=1, pose="hold", t0=t0, t1=t1, seed=9)
    c.item(sh, f'<rect x="-50" y="-30" width="44" height="60" rx="14" fill="#22282C" {p.S} stroke-width="4"/><rect x="6" y="-30" width="44" height="60" rx="14" fill="#22282C" {p.S} stroke-width="4"/>',
           560, 450, 1, t0 + 0.1, "pop")
    for k, m in enumerate(("AUG", "OCT", "DEC", "FEB", "APR")):
        c.item(sh, p.calendar(m, "", 160, 150, MONEY), 1000 + k * 180, 480, 1, t0 + 0.2 + k * 0.1, "pop")
    label(c, sh, t0 + 0.6, "ALL SEASON", 1360, 700, "tag", 44)


# 441.0 "German football learned why that matters the hard way."
def hard_way(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=10)
    host.pose(t0 + 0.1, "think").mouth(t0 + 0.1, "flat")
    label(c, sh, t0 + 0.3, "THE HARD WAY", 1360, 360, "red", 48)


# 444.6 "In 2002, KirchMedia, the company that owned the Bundesliga's TV rights, collapsed, putting more than €300 million a year in doubt almost overnight."
def kirch_collapse(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    cal(c, sh, t0 + 0.05, "YEAR", "2002", 260, 220, 0.75)
    lay = [(-160, 0), (0, 0), (160, 0), (-80, -130), (80, -130), (0, -260)]
    ids = []
    for k, (x, y) in enumerate(lay):
        b = f'<rect x="-75" y="-60" width="150" height="120" rx="8" fill="{[WHITE, SKY, "#9AA3A8"][k % 3]}" {p.S} stroke-width="5"/>'
        ids.append(c.item(sh, b, 760 + x, 900 + y, 1, None))
    c.item(sh, f'<rect x="-200" y="-40" width="400" height="80" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t("KirchMedia", 0, 14, 40, INK), 760, 540, 1, W(c, "KirchMedia,", t0) - 0.2, "pop")
    c.item(sh, tv_screen(220, 130, p._t("TV RIGHTS", 0, 12, 30, INK)), 1400, 400, 1, W(c, "TV rights,", t0) - 0.3, "pop")
    tc = W(c, "collapsed,", t0) - 0.2
    r = random.Random(5)
    for k, i in enumerate(reversed(ids)):
        y = lay[len(lay) - 1 - k][1]
        c.tw(f'tl.to("#{i}",{{attr:{{transform:"translate({r.uniform(-260, 260):.0f} {-y + r.uniform(0, 30):.0f}) rotate({r.uniform(-80, 80):.0f}) scale(1)"}},duration:0.55,ease:"bounce.out"}},{tc + k * 0.05:.3f});')
    c.mark(tc)
    c.sfx_at(tc + 0.3, "thud")
    tm = W(c, "€300", t0)
    c.handwrite(sh, tm - 0.1, "€300 million+ a year?", 1060, 740, 74, BRICK, d=0.9)
    label(c, sh, W(c, "overnight.", t0) - 0.2, "IN DOUBT OVERNIGHT", 1400, 900, "tag", 40)


# 456.5 "The licence doesn't make German clubs bulletproof."
def not_bulletproof(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, licence(), 960, 540, 1.0, None)
    i = c.uid("crk")
    sh.add(f'<path id="{i}" d="M1000 340 L1050 460 L1000 560 L1070 660 L1040 750" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="600" stroke-dashoffset="600"/>')
    c.draw_on(f"#{i}", t0 + 0.4, 0.5, 600)
    label(c, sh, W(c, "bulletproof.", t0) - 0.2, "NOT BULLETPROOF", 960, 900, "red", 48)


# 459.7 "Insolvencies still happen, especially further down the pyramid."
def insolvencies(c, sh, t0, t1):
    bg(sh, "paper")
    lv = ["BUNDESLIGA", "2. BUNDESLIGA", "3. LIGA", "REGIONAL LEAGUES"]
    for k, nm in enumerate(lv):
        w = 520 + k * 300
        y = 240 + k * 200
        c.item(sh, f'<path d="M{-w / 2} 80 L{w / 2} 80 L{w / 2 - 80} -80 L{-w / 2 + 80} -80 Z" fill="{[SKY, "#E6DBBE", "#D8CBA8", "#CFC3A4"][k]}" {p.S}/>' + p._t(nm, 0, 14, 40, INK), 960, y, 1, None)
    tf = W(c, "further down", t0)
    for k, (x, y) in enumerate(((1340, 640), (600, 840), (1380, 860))):
        c.item(sh, f'<rect x="-150" y="-40" width="300" height="80" rx="10" fill="{CREAM}" stroke="{BRICK}" stroke-width="8"/>' + p._t("INSOLVENT", 0, 14, 36, BRICK),
               x, y, 1, tf - 0.4 + k * 0.2, "stamp", rot=-8 + k * 6)


# 463.9 "But it makes it much harder for a club to gamble its way into trouble in the middle of a season."
def no_gamble(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 420, 1010, 1.2, CLUB_PRES, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=11)
    die = (f'<rect x="-60" y="-60" width="120" height="120" rx="18" fill="{WHITE}" {p.S}/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{INK}"/>' for x, y in ((-30, -30), (30, 30), (0, 0))))
    d = c.item(sh, die, 640, 620, 1, t0 + 0.1, "pop")
    tg = W(c, "gamble", t0)
    c.tween(d, tg, 0.6, "translate(0 0) scale(1) rotate(0)", "translate(500 0) scale(1) rotate(0)", "power2.out")
    c.item(sh, licence(), 1340, 620, 0.55, tg + 0.3, "up")
    c.item(sh, Y.signboard("BLOCKED", 300, BRICK, WHITE, 48), 1340, 360, 1, tg + 0.6, "stamp", rot=-6)
    label(c, sh, W(c, "middle of a season.", t0) - 0.3, "NOT IN MID-SEASON", 960, 140, "tag", 44)


# 469.4 "And the results are hard to ignore."
def results(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.35, HOST, face=1, t0=t0, t1=t1, seed=12)
    host.pose(t0 + 0.1, "present").mouth(t0 + 0.1, "grin")
    i = c.uid("ln")
    sh.add(f'<path id="{i}" d="M900 820 L1080 760 L1260 640 L1440 470 L1620 280" fill="none" stroke="{MONEY}" stroke-width="14" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>')
    c.draw_on(f"#{i}", t0 + 0.3, 1.0, 1400)


# 472.2 "According to Deloitte, Bundesliga clubs made around €4.3 billion in the 2024–25 season, not counting player sales, and a record operating profit of €400 million."
def deloitte_43(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("deloitte", 60, "DELOITTE"), 300, 160, 1, t0 + 0.05, "pop")
    c.item(sh, badge("bundesliga", 70, "BUNDESLIGA"), 1640, 160, 1, W(c, "Bundesliga clubs", t0), "pop")
    tb = W(c, "€4.3", t0)
    c.item(sh, money_pile(12), 560, 820, 1.3, tb - 0.6, "up")
    c.handwrite(sh, tb - 0.1, "~€4.3 billion", 840, 420, 100, INK, d=0.7)
    label(c, sh, W(c, "season,", t0) - 0.4, "REVENUE 2024–25", 1100, 560, "tag", 40)
    tn = W(c, "not counting", t0)
    c.item(sh, f'<rect x="-220" y="-44" width="440" height="88" rx="12" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t("PLAYER SALES", 0, 14, 36, INK2), 1460, 720, 1, tn - 0.2, "pop")
    c.strike(sh, tn + 0.3, 1460, 720, 400)
    tp = W(c, "€400", t0)
    c.handwrite(sh, tp - 0.1, "profit €400m", 1080, 960, 80, MONEY, d=0.7, sfx=None)
    label(c, sh, W(c, "record operating", t0), "RECORD", 1640, 820, "red", 40)


# 486.2 "Their wages took up 54% of revenue, the lowest of Europe's big five leagues."
def wages_54(c, sh, t0, t1):
    bg(sh, "paper")
    base = 900
    bar(c, sh, 760, base, 540 * 0.54 / 0.8 * 0.95 + 0, "#22282C", W(c, "54%", t0) - 0.4, 260, "GERMANY")
    c.item(sh, Y.flag_de(120, 80), 760, 300, 1, W(c, "54%", t0) - 0.3, "pop")
    c.handwrite(sh, W(c, "54%", t0), "54%", 700, 540, 100, INK, d=0.4, sfx=None)
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    label(c, sh, W(c, "lowest", t0), "LOWEST OF THE BIG FIVE", 1340, 420, "pill", 40)
    label(c, sh, t0 + 0.05, "WAGES AS A SHARE OF REVENUE", 960, 140, "tag", 40)


# 492.1 "In France, it was 80%."
def france_80(c, sh, t0, t1):
    bg(sh, "paper")
    base = 900
    h54 = 540 * 0.54 / 0.8 * 0.95
    bar(c, sh, 760, base, h54, "#22282C", None, 260, "GERMANY")
    c.item(sh, Y.flag_de(120, 80), 760, 300, 1, None)
    label(c, sh, t0, "54%", 760, base - h54 - 50, "plain", 60)
    h80 = 540 * 0.95
    bar(c, sh, 1180, base, h80, "#22385E", t0 + 0.1, 260, "FRANCE")
    c.item(sh, Y.flag_fr(120, 80), 1180, base - h80 - 140, 1, t0 + 0.4, "pop")
    c.handwrite(sh, t0 + 0.5, "80%", 1340, 500, 100, BRICK, d=0.4, sfx=None)
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    label(c, sh, t0, "WAGES AS A SHARE OF REVENUE", 960, 140, "tag", 40)


# 494.7 "And when Germany's own league accounts include transfer income and the second division, the scale becomes even more impressive."
def dfl_report(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    rep = (f'<rect x="-320" y="-400" width="640" height="800" rx="12" fill="{WHITE}" {p.S}/>' + p._t("LEAGUE REPORT", 0, -320, 48, INK)
           + "".join(f'<line x1="-240" y1="{-200 + k * 60}" x2="{240 - (k % 3) * 60}" y2="{-200 + k * 60}" stroke="{INK2}" stroke-width="5" opacity=".45"/>' for k in range(8)))
    c.item(sh, rep, 760, 560, 1, t0 + 0.05, "up")
    c.item(sh, badge("bundesliga", 60, "DFL"), 760, 290, 1, t0 + 0.2, "pop")
    for k, (w, txt) in enumerate((("transfer income", "+ TRANSFER INCOME"), ("second division,", "+ 2. BUNDESLIGA"))):
        tw = W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-280" y="-50" width="560" height="100" rx="14" fill="{MUSTARD}" {p.S}/>' + p._t(txt, 0, 16, 40, INK), 1440, 420 + k * 160, 1, tw, "pop")
    label(c, sh, W(c, "impressive.", t0) - 0.3, "EVEN BIGGER", 1440, 820, "pill", 44)


# 502.7 "Together, those 36 clubs generated a record €6.33 billion in revenue."
def record_633(c, sh, t0, t1):
    bg(sh, "paper")
    t36 = W(c, "36 clubs", t0) - 0.3
    for k in range(36):
        x, y = 330 + (k % 12) * 115, 230 + (k // 12) * 130
        c.item(sh, shield([BAY, BVB, SKY, MONEY, NAVY, MUSTARD][k % 6], 80), x, y, 1, t36 + k * 0.02, "pop")
    c.handwrite(sh, W(c, "€6.33", t0) - 0.1, "€6.33 billion", 560, 800, 120, INK, d=0.8)
    label(c, sh, W(c, "record", t0), "RECORD REVENUE", 1500, 760, "red", 44)


# 509.6 "That was one season, helped by bigger European competitions and the Club World Cup, so it isn't proof of anything permanent."
def one_season(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "SEASON", "24–25", 300, 400, 1.0, tab=INK2)
    label(c, sh, t0 + 0.2, "ONE SEASON", 300, 600, "tag", 40)
    lg = logo("ucl", 0, 0, 200)
    c.item(sh, f'<circle r="150" fill="{WHITE}" {p.S}/>' + (lg or p._t("EUROPE", 0, 14, 40, INK)), 820, 420, 1, W(c, "European", t0) - 0.2, "pop")
    lg2 = logo("clubwc", 0, 0, 220)
    c.item(sh, f'<circle r="150" fill="{WHITE}" {p.S}/>' + (lg2 or f'<g transform="translate(0 110) scale(0.7)">{Y.trophy("slim")}</g>'), 1300, 420, 1, W(c, "Club World Cup,", t0) - 0.3, "pop")
    label(c, sh, W(c, "Club World Cup,", t0), "CLUB WORLD CUP", 1300, 640, "plain", 36)
    label(c, sh, W(c, "permanent.", t0) - 0.4, "NOT PERMANENT", 960, 860, "red", 50)


# 518.2 "But Germany is still tightening the rules."
def tightening(c, sh, t0, t1):
    bg(sh, "wall")
    book = f'<rect x="-220" y="-280" width="440" height="560" rx="14" fill="{NAVY}" {p.S}/>' + p._t("RULES", 0, -170, 54, WHITE)
    c.item(sh, book, 960, 520, 1, t0 + 0.05, "pop")
    belt = f'<rect x="-280" y="-30" width="560" height="60" rx="10" fill="#7A4A2E" {p.S}/><rect x="-50" y="-44" width="100" height="88" rx="10" fill="none" stroke="{MUSTARD}" stroke-width="12"/>'
    b = c.item(sh, belt, 960, 560, 1, t0 + 0.4, "pop")
    c.tween(b, t0 + 0.9, 0.5, "translate(0 0) scale(1)", "translate(0 0) scale(0.85 1)", "power2.inOut")
    label(c, sh, t0 + 0.6, "TIGHTER RULES", 960, 900, "tag", 48)


# 521.3 "On the 3rd of March 2026, the clubs unanimously agreed a new squad-cost rule."
def squad_rule_vote(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "3 MARCH", "2026", 300, 260, 0.85)
    tu = W(c, "unanimously", t0) - 0.2
    for r in range(2):
        for k in range(6):
            m = char(c, sh, 620 + k * 190 + r * 95, 800 + r * 220, 0.7, [CLUB_PRES, DFL_EXEC2, AUDITOR, BANKER][(k + r) % 4], face=0, t0=t0, t1=t1, seed=13 + k + r * 6)
            m.pose(tu + k * 0.05, "fistup")
    label(c, sh, tu + 0.3, "UNANIMOUS", 1300, 240, "pill", 50)
    label(c, sh, W(c, "squad-cost rule.", t0) - 0.3, "SQUAD-COST RULE", 1300, 380, "tag", 44)


# 527.7 "From the 2028–29 season, clubs will generally be able to spend no more than 70% of their relevant revenue on their squads."
def cap_70(c, sh, t0, t1):
    bg(sh, "paper")
    base, H = 920, 600
    bar(c, sh, 620, base, H, MONEY, t0 + 0.1, 280, "RELEVANT REVENUE")
    label(c, sh, t0 + 0.05, "FROM 2028–29", 300, 160, "tag", 40)
    label(c, sh, W(c, "generally", t0), "GENERALLY", 300, 300, "card", 36)
    label(c, sh, W(c, "spend", t0), "SPENDING", 300, 420, "red", 36)
    t7 = W(c, "70%", t0)
    c.item(sh, f'<line x1="-500" y1="0" x2="500" y2="0" stroke="{BRICK}" stroke-width="8" stroke-dasharray="24 14"/>', 1000, base - H * 0.7, 1, t7 - 0.3, "left")
    label(c, sh, t7, "70% CAP", 1420, base - H * 0.7 - 60, "red", 44)
    bar(c, sh, 1180, base, H * 0.7, SPEND, t7 + 0.4, 280, "SQUAD COSTS")
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)


# 537.3 "In other words, what you spend on players has to be tied to what you actually earn."
def tied(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.money_bag("€"), 560, 600, 1.5, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "EARNED", 560, 860, "tag", 44)
    c.item(sh, p.money_bag("€"), 1360, 600, 1.2, W(c, "spend", t0), "pop")
    label(c, sh, W(c, "players", t0), "SPENT ON PLAYERS", 1360, 860, "red", 40)
    i = c.uid("rope")
    sh.add(f'<path id="{i}" d="M640 500 Q960 360 1290 520" fill="none" stroke="{WOOD}" stroke-width="12" stroke-dasharray="900" stroke-dashoffset="900"/>')
    c.draw_on(f"#{i}", W(c, "tied", t0) - 0.1, 0.6, 900)


# 543.4 "Then there's how the TV money is shared."
def tv_money(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv_screen(520, 300, ""), 960, 440, 1, t0 + 0.05, "pop")
    c.item(sh, money_pile(4), 960, 460, 0.7, t0 + 0.3, "pop")
    label(c, sh, t0 + 0.5, "SHARING THE TV MONEY", 960, 860, "pill", 48)


# 546.2 "The league sells its domestic rights collectively, and the current deal is worth €1.121 billion a year across both divisions."
def collective(c, sh, t0, t1):
    bg(sh, "paper")
    tc = W(c, "collectively,", t0) - 0.6
    for k in range(12):
        x, y = 230 + (k % 3) * 150, 300 + (k // 3) * 150
        i = c.item(sh, shield([BAY, BVB, SKY, MONEY][k % 4], 90), x, y, 1, t0 + 0.05 + k * 0.03, "pop")
        c.tween(i, tc + k * 0.03, 0.6, "translate(0 0) scale(1)", f"translate({760 - x} {540 - y}) scale(0.3)", "power2.in")
    c.item(sh, badge("bundesliga", 90, "DFL"), 760, 540, 1, tc + 0.5, "pop")
    c.item(sh, tv_screen(300, 180, ""), 1400, 380, 1, tc + 0.7, "pop")
    tb = W(c, "€1.121", t0)
    c.handwrite(sh, tb - 0.1, "€1.121 billion a year", 980, 760, 84, INK, d=0.9)
    label(c, sh, W(c, "both divisions.", t0) - 0.3, "BOTH DIVISIONS", 1360, 920, "tag", 40)


# 555.9 "Half of that money is distributed equally within the distribution framework."
def half_equal(c, sh, t0, t1):
    bg(sh, "paper")
    th = W(c, "Half", t0) - 0.1
    pie_slices(c, sh, 760, 560, 320, [0.5, 0.5], [MONEY, "#E6DBBE"], th, 0.2)
    te = W(c, "equally", t0) - 0.2
    for k in range(9):
        c.item(sh, shield(MONEY, 64), 1240 + (k % 3) * 110, 380 + (k // 3) * 120, 1, te + k * 0.04, "pop")
        c.item(sh, p.euro_coin(26), 1290 + (k % 3) * 110, 360 + (k // 3) * 120, 1, te + 0.3 + k * 0.04, "pop")
    label(c, sh, te, "SHARED EQUALLY", 1350, 800, "pill", 44)


# 560.6 "Most of the rest rewards results over several seasons, so one bad year doesn't wreck a club's finances."
def results_seasons(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    hs = [300, 340, 280, 360, 120]
    for k, h in enumerate(hs):
        bar(c, sh, 520 + k * 220, base, h, [NAVY, NAVY, NAVY, NAVY, BRICK][k], W(c, "several seasons,", t0) - 0.6 + k * 0.1, 160, f"YEAR {k + 1}", 28)
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    tb = W(c, "one bad year", t0)
    label(c, sh, tb, "ONE BAD YEAR", 1400, 560, "red", 40)
    c.item(sh, f'<line x1="-520" y1="0" x2="520" y2="0" stroke="{MONEY}" stroke-width="10" stroke-dasharray="20 12"/>', 960, base - 270, 1, tb + 0.4, "left")
    label(c, sh, tb + 0.6, "AVERAGED OUT", 960, base - 330, "tag", 40)


# 568.2 "A smaller slice rewards clubs for giving minutes to young players, and another rewards how many people actually follow them."
def young_and_followers(c, sh, t0, t1):
    bg(sh, "paper")
    ty = W(c, "young players,", t0) - 0.3
    pl = player(c, sh, "generic_a", 520, 960, 0.9, face=1, number="19", t0=t0, t1=t1, seed=20, crest=None)
    pl.enter(ty, "up", 0.4, dist=400)
    c.item(sh, p.clock(70), 520, 360, 1, ty + 0.2, "pop")
    label(c, sh, ty + 0.3, "MINUTES FOR YOUNG PLAYERS", 520, 220, "tag", 36)
    tf = W(c, "follow them.", t0) - 0.6
    for k in range(9):
        c.item(sh, f'<circle cx="0" cy="-28" r="22" fill="{FACE}" {p.S} stroke-width="4"/><path d="M-34 30 Q-34 -4 0 -4 Q34 -4 34 30 Z" fill="{[BAY, BVB, SKY][k % 3]}" {p.S} stroke-width="4"/>',
               1200 + (k % 3) * 120, 520 + (k // 3) * 120, 1, tf + k * 0.04, "pop")
    label(c, sh, tf + 0.3, "FOLLOWERS", 1320, 220, "tag", 36)


# 576.3 "And the second division keeps a fifth of the central distributions."
def fifth(c, sh, t0, t1):
    bg(sh, "paper")
    tf = W(c, "a fifth", t0) - 0.3
    pie_slices(c, sh, 760, 560, 320, [0.8, 0.2], [SKY, "#B8AE98"], t0 + 0.1, 0.0)
    c.item(sh, badge("bundesliga2", 90, "2. BUNDESLIGA"), 1340, 420, 1, tf, "pop")
    c.handwrite(sh, tf + 0.2, "1/5", 1300, 700, 120, INK, d=0.4)


# 580.7 "The idea behind it is simple. Most businesses benefit when their competitors disappear."
def competitors_gone(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, office(420, 420, "SHOP A"), 520, 960, 1, None)
    b = c.item(sh, office(420, 420, "SHOP B"), 1400, 960, 1, None)
    td = W(c, "disappear.", t0)
    c.tw(f'tl.to("#{b}",{{opacity:0,attr:{{transform:"translate(0 300) scale(1 0.2)"}},duration:0.5}},{td - 0.3:.3f});')
    c.mark(td - 0.3)
    c.item(sh, p.money_bag("€"), 760, 460, 1, td + 0.2, "pop")
    label(c, sh, W(c, "Most businesses", t0), "MOST BUSINESSES", 960, 160, "tag", 44)


# 586.6 "A football club belongs to one of the few industries where its competitors need to survive for its own product to remain valuable."
def need_rivals(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    a = player(c, sh, "bayern", 700, 1010, 1.15, face=1, number="9", t0=t0, t1=t1, seed=21)
    b = player(c, sh, "dortmund", 1220, 1010, 1.15, face=-1, number="10", t0=t0, t1=t1, seed=22)
    a.pose(W(c, "need to survive", t0), "shake")
    label(c, sh, W(c, "product", t0), "THE PRODUCT: A MATCH", 960, 330, "tag", 40)
    b.pose(W(c, "need to survive", t0), "shakeL")
    label(c, sh, W(c, "competitors", t0), "RIVALS NEED EACH OTHER", 960, 180, "pill", 48)


# 595.1 "Bayern can't sell a great match without someone to play."
def no_one_to_play(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    a = player(c, sh, "bayern", 700, 1010, 1.15, face=1, number="9", pose="shrug", mouth="frown", t0=t0, t1=t1, seed=23)
    c.item(sh, p.football(30), 860, 990, 1, None)
    c.item(sh, p.question(140), 1300, 640, 1, W(c, "someone to play.", t0) - 0.4, "pop")
    c.item(sh, f'<circle r="70" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 110), 340, 260, 1, t0 + 0.05, "pop")
