"""Parts 3–4 — Covid: only Ligue 1 abandons its season, the €225m loan, Mediapro asks for a discount, misses its
payments and leaves; then Amazon's €250m for eight matches, the studio-flat comparison, Canal's anger, the Senate."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import match_card, KITCOLS


def virus(r=70, col="#7FA6A0"):
    spikes = "".join(f'<g transform="rotate({a})"><line x1="0" y1="{-r}" x2="0" y2="{-r - 26}" {p.S} stroke-width="6"/>'
                     f'<circle cy="{-r - 30}" r="11" fill="{BRICK}" {p.S} stroke-width="4"/></g>' for a in range(0, 360, 40))
    return spikes + f'<circle r="{r}" fill="{col}" {p.S} stroke-width="6"/><circle cx="-20" cy="-18" r="12" fill="{CREAM}" opacity=".6"/>'


def contract(title="CONTRACT", w=320, h=420, col=WHITE):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="{col}" {p.S}/>' + p._t(title, 0, -h / 2 + 60, 34, INK)
            + "".join(f'<line x1="{-w / 2 + 34}" y1="{-h / 2 + 110 + k * 46}" x2="{w / 2 - 34 - (k % 3) * 30}" y2="{-h / 2 + 110 + k * 46}" stroke="{INK2}" stroke-width="5" opacity=".35"/>' for k in range(6))
            + f'<path d="M{w / 2 - 130} {h / 2 - 50} q20 -30 40 0 t40 0 t40 0" fill="none" stroke="{INK}" stroke-width="4"/>')


def gov_building(w=760):
    cols = "".join(f'<rect x="{-w / 2 + 70 + k * (w - 140) / 5:.0f}" y="-300" width="44" height="300" fill="{WHITE}" {p.S} stroke-width="5"/>' for k in range(6))
    return (f'<rect x="{-w / 2}" y="-30" width="{w}" height="30" fill="#D9CBAA" {p.S}/>{cols}'
            f'<rect x="{-w / 2}" y="-340" width="{w}" height="44" fill="#D9CBAA" {p.S}/>'
            f'<path d="M{-w / 2 - 20} -340 L0 -470 L{w / 2 + 20} -340 Z" fill="#E9DFC4" {p.S}/>')


def xmas_tree(h=260):
    return (f'<rect x="-20" y="-40" width="40" height="40" fill="{WOOD}" {p.S} stroke-width="4"/>'
            f'<path d="M0 {-h} L{h * .32} {-h * .55} L{h * .18} {-h * .55} L{h * .4} -40 L{-h * .4} -40 L{-h * .18} {-h * .55} L{-h * .32} {-h * .55} Z" fill="{MONEY}" {p.S}/>'
            f'<circle cy="{-h}" r="14" fill="{MUSTARD}" {p.S} stroke-width="4"/>')


def stadium_empty(c, sh, x, y, s=1.0):
    return c.item(sh, p.stadium(900, crowd=False), x, y, s, None)


# ================================================================ PART 3
# "Unfortunately, things were about to get considerably worse."
def worse(c, sh, t0, t1):
    bg(sh, "sky", sky="#AEBFC0")
    c.item(sh, p.stadium(900), 960, 880, 1, None)
    cloud = (f'<ellipse cx="0" cy="0" rx="260" ry="110" fill="#6E7F86" {p.S}/><ellipse cx="-180" cy="30" rx="160" ry="90" fill="#6E7F86" {p.S}/>'
             f'<ellipse cx="190" cy="30" rx="170" ry="90" fill="#6E7F86" {p.S}/>')
    i = c.item(sh, cloud, 960, 260, 1, t0 + 0.15, "left")
    c.item(sh, p.bolt(MUSTARD, 1.3), 1080, 470, 1, W(c, "considerably worse.", t0) - 0.2, "pop", sfx="thud")


# "When Covid brought European football to a halt in 2020, the Premier League, La Liga, Serie A and the Bundesliga eventually found ways to finish their seasons behind closed doors."
def covid_halt(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, virus(80), 300, 300, 1, t0 + 0.1, "pop")
    cal(c, sh, W(c, "in 2020,", t0) - 0.2, "SEASON", "2019–20", 300, 640, 0.75, tab=BRICK)
    c.item(sh, Y.signboard("HALTED", 300, WHITE, BRICK, 50), 300, 880, 1, W(c, "to a halt", t0) - 0.2, "stamp")
    for k, (n, w) in enumerate((("premierleague", "the Premier League,"), ("laliga", "La Liga,"), ("seriea", "Serie A"), ("bundesliga", "the Bundesliga"))):
        tk = W(c, w, t0) - 0.2
        c.item(sh, badge(n, 70, n.upper()), 820 + k * 300, 260, 1, tk, "pop")
    tf = W(c, "found ways to finish", t0) - 0.2
    for k in range(4):
        c.item(sh, p.tick(80), 820 + k * 300, 420, 1, tf + k * 0.12, "pop")
    tc = W(c, "behind closed doors.", t0) - 0.4
    c.item(sh, p.stadium(760, crowd=False), 1270, 900, 0.8, tc, "up")
    label(c, sh, tc + 0.4, "BEHIND CLOSED DOORS", 1270, 620, "tag", 36)


# "Of Europe's five biggest leagues, only Ligue 1 abandoned its campaign altogether."
def abandoned(c, sh, t0, t1):
    bg(sh, "paper")
    for k, n in enumerate(FIVE):
        c.item(sh, badge(n, 80, n.upper()), 260 + k * 350, 420, 1, t0 + 0.05 + k * 0.08, "pop")
        if n != "ligue1":
            c.item(sh, p.tick(80), 260 + k * 350, 600, 1, t0 + 0.6 + k * 0.08, "pop")
    ta = W(c, "abandoned its campaign", t0) - 0.2
    c.item(sh, Y.signboard("ABANDONED", 360, WHITE, BRICK, 50), 260 + 4 * 350 - 40, 620, 1, ta, "stamp", rot=-8, sfx="thud")
    label(c, sh, t0 + 0.3, "ONLY ONE STOPPED", 960, 160, "red", 44)


# "That decision was shaped by restrictions imposed by the French government, so it would be unfair to blame the league alone."
def gov_rules(c, sh, t0, t1):
    bg(sh, "sky")
    tg = W(c, "the French government,", t0) - 0.3
    c.item(sh, gov_building(760), 600, 900, 1, tg, "up")
    c.item(sh, Y.flag_fr(160, 104), 600, 330, 1, tg + 0.3, "pop")
    c.item(sh, dossier("RESTRICTIONS", BRICK, 380, 260), 600, 720, 0.8, W(c, "restrictions imposed", t0) - 0.2, "drop")
    lg = char(c, sh, 1440, 1010, 1.2, LEAGUE_EXEC, face=-1, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=100)
    c.item(sh, plate("lfp", 56), 1440, 330, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "unfair to blame", t0) - 0.2, "NOT THE LEAGUE ALONE", 1440, 200, "tag", 36)


# "But the financial consequences were enormous."
def consequences(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.crack_coins(), 960, 560, 2.5, t0 + 0.1, "drop", sfx="thud")
    label(c, sh, W(c, "enormous.", t0) - 0.3, "ENORMOUS", 960, 200, "red", 54)


# "Canal Plus and beIN terminated their existing broadcasting contracts, and the league had to take out a government-backed loan worth around €225 million to cover the missing television money."
def loan_225(c, sh, t0, t1):
    bg(sh, "wall")
    for k, key in enumerate(("canal", "bein")):
        x = 330 + k * 380
        c.item(sh, contract("CONTRACT", 280, 360), x, 520, 1, t0 + 0.05 + k * 0.1, "pop")
        c.item(sh, plate(key, 50), x, 290, 1, t0 + 0.15 + k * 0.1, "pop")
        c.item(sh, p.stamp_x(170), x, 540, 1, W(c, "terminated their", t0) + k * 0.2, "stamp")
    tl = W(c, "government-backed loan", t0) - 0.3
    cheque_eur(c, sh, tl, "THE LEAGUE (LFP)", "€225m", 1400, 480, memo="LOAN · GOVERNMENT-BACKED", header="LOAN",
               s=0.62, write_t=W(c, "around €225 million", t0) - 0.2, w=1100)
    tm = W(c, "missing television money.", t0) - 0.4
    c.item(sh, tvset("", 260, 160), 1400, 850, 0.9, tm, "pop")
    c.item(sh, p.question(80), 1400, 840, 1, tm + 0.3, "pop")


# "The clubs received their money, but French football had effectively replaced broadcasting income with debt."
def income_to_debt(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(4):
        char(c, sh, 300 + k * 200, 1010, 0.85, [CLUB_PRES, CLUB_PRES2][k % 2], face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=110 + k)
    c.item(sh, money_pile(5), 1060, 960, 0.7, W(c, "received their money,", t0) - 0.3, "drop")
    tr = W(c, "replaced broadcasting income", t0) - 0.2
    i = c.item(sh, Y.signboard("TV INCOME", 420, MONEY, WHITE, 48), 1500, 420, 1, tr, "pop")
    c.hide(i, W(c, "with debt.", t0) - 0.3)
    c.item(sh, Y.chain_ball("DEBT"), 1500, 640, 1, W(c, "with debt.", t0) - 0.2, "drop", sfx="thud")


# "Meanwhile, its new broadcasting partner was already asking for a discount."
def discount(c, sh, t0, t1):
    bg(sh, "wall")
    m = char(c, sh, 760, 1010, 1.3, MEDIAPRO_EXEC, face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=120)
    c.item(sh, plate("mediapro", 56), 760, 330, 1, t0 + 0.05, "pop")
    td = W(c, "asking for a discount.", t0) - 0.4
    c.item(sh, price_tag("DISCOUNT?", None, BRICK, WHITE), 1400, 520, 1.1, td, "pop", rot=-6)


# "Mediapro wanted the league to renegotiate the first year of its contract, arguing that the pandemic had substantially changed the commercial circumstances."
def renegotiate(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, contract("YEAR 1", 360, 460), 760, 560, 1, t0 + 0.05, "pop")
    tr = W(c, "renegotiate the first", t0) - 0.2
    c.item(sh, Y.signboard("RENEGOTIATE", 360, WHITE, MEDIAPRO_R, 44), 760, 260, 1, tr, "pop")
    tp = W(c, "the pandemic had", t0) - 0.2
    c.item(sh, virus(70), 1350, 420, 1, tp, "pop")
    tc = W(c, "changed the commercial", t0) - 0.2
    c.item(sh, arrow(1250, 640, 1500, 860, BRICK, 14), 0, 0, 1, tc, "fade")
    label(c, sh, tc + 0.2, "EVERYTHING CHANGED", 1400, 940, "tag", 36)


# "The league refused."
def refused(c, sh, t0, t1):
    bg(sh, "wall")
    lg = char(c, sh, 960, 1010, 1.4, LEAGUE_EXEC, face=0, pose="cross", mouth="flat", t0=t0, t1=t1, seed=130)
    c.item(sh, plate("lfp", 56), 960, 290, 1, None)
    c.item(sh, Y.signboard("NO", 220, WHITE, BRICK, 80), 1480, 520, 1, t0 + 0.25, "stamp", sfx="thud")
    lg.shake_head(t0 + 0.3, 2)


# "To be fair, accepting a substantial reduction would have created problems with its other broadcasting agreements. But insisting on the original price carried a risk of its own, particularly when the buyer was already struggling."
def both_risks(c, sh, t0, t1):
    bg(sh, "paper")
    ta = W(c, "accepting a substantial", t0) - 0.2
    c.item(sh, price_tag("−%", 200, BRICK, WHITE), 420, 260, 1, ta, "pop", rot=-6)
    to = W(c, "other broadcasting agreements.", t0) - 0.5
    for k, key in enumerate(("bein", "canal")):
        c.item(sh, contract("", 200, 260), 300 + k * 260, 620, 1, to + k * 0.15, "pop", rot=(k * 2 - 1) * 6)
        c.item(sh, plate(key, 36), 300 + k * 260, 520, 1, to + k * 0.15, "pop")
    c.item(sh, p.question(80), 430, 840, 1, to + 0.5, "pop")
    ti = W(c, "insisting on the original", t0) - 0.2
    c.item(sh, price_tag("FULL PRICE", None, MONEY, WHITE), 1400, 260, 1, ti, "pop", rot=5)
    m = char(c, sh, 1400, 1010, 1.1, MEDIAPRO_EXEC, face=-1, pose="facepalm", mouth="frown", t0=t0, t1=t1, seed=140)
    m.enter(W(c, "the buyer was", t0) - 0.4, "pop")
    label(c, sh, W(c, "already struggling.", t0) - 0.3, "STRUGGLING", 1400, 440, "red", 40)


# "Mediapro made its first payment in August 2020, missed subsequent instalments and reached an agreement to exit the contract before Christmas."
def missed_payments(c, sh, t0, t1):
    bg(sh, "paper")
    ta = W(c, "first payment", t0) - 0.2
    c.item(sh, month_card("AUG", MONEY), 360, 300, 1, ta, "pop")
    c.item(sh, p.tick(70), 360, 460, 1, ta + 0.3, "pop")
    tm = W(c, "missed subsequent", t0) - 0.2
    for k, m in enumerate(("NEXT", "NEXT")):
        c.item(sh, month_card(m, INK2), 640 + k * 280, 300, 1, tm + k * 0.15, "pop")
        c.item(sh, p.stamp_x(90), 640 + k * 280, 310, 1, tm + 0.3 + k * 0.15, "stamp")
    te = W(c, "exit the contract", t0) - 0.2
    c.item(sh, door(260, 460, MEDIAPRO_R, "EXIT"), 1500, 960, 1, te, "up")
    m = char(c, sh, 1150, 1010, 0.95, MEDIAPRO_EXEC, face=1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=150)
    m.walk(te + 0.2, te + 1.4, 1500)
    c.item(sh, xmas_tree(260), 380, 1000, 1, W(c, "before Christmas.", t0) - 0.4, "pop")
    label(c, sh, t0 + 0.05, "2020", 960, 120, "tag", 40)


# "A billion-euro television revolution had lasted less than half a season."
def half_season(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, tvset(plate("telefoot", 56), 420, 260), 520, 520, 1, None)
    i = c.item(sh, '<rect x="-210" y="-130" width="420" height="260" rx="8" fill="#22282C"/>', 520, 520, 1, W(c, "had lasted", t0) - 0.1, "fade")
    sh.add(f'<rect x="1000" y="500" width="760" height="70" rx="30" fill="{CREAM}" {p.S} stroke-width="6"/>')
    tl = W(c, "less than half", t0) - 0.3
    bar = c.item(sh, f'<rect x="0" y="-35" width="340" height="70" rx="30" fill="{MEDIAPRO_R}" {p.S} stroke-width="6"/>', 1000, 535, 1, None)
    c.tween(bar, tl, 0.9, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power2.out")
    label(c, sh, tl + 0.4, "ONE SEASON", 1380, 420, "tag", 36)
    c.handwrite(sh, tl + 0.8, "< half", 1170, 690, 72, BRICK, anchor="middle")


# ================================================================ PART 4
# "Now, with Mediapro gone, the league had eight matches a week to sell again. And this is where things got personal."
def eight_again(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("mediapro", 50), 300, 150, 1, None)
    c.item(sh, p.stamp_x(110), 300, 150, 1, t0 + 0.1, "stamp")
    te = W(c, "eight matches a week", t0) - 0.3
    r = random.Random(8)
    for k in range(8):
        c.item(sh, match_card(KITCOLS[r.randrange(10)], KITCOLS[r.randrange(10)], 200, 120), 420 + (k % 4) * 360, 380 + (k // 4) * 200, 1, te + k * 0.07, "pop")
    c.item(sh, price_tag("FOR SALE", None, MUSTARD, INK), 960, 800, 1, W(c, "to sell again.", t0) - 0.3, "pop", rot=-4)
    label(c, sh, W(c, "got personal.", t0) - 0.4, "THIS GOT PERSONAL", 960, 960, "red", 44)


# "Remember that €332 million package beIN had acquired? It had subsequently licensed those two weekly matches to Canal Plus, which was still responsible for paying the original price."
def sublicense(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 420, 1010, 1.1, BEIN_EXEC, face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=160)
    c.item(sh, plate("bein", 50), 420, 370, 1, None)
    pk = (f'<rect x="-150" y="-110" width="300" height="220" rx="16" fill="{BEIN_P}" {p.S}/>' + p._t("2 MATCHES", 0, -20, 40, WHITE)
          + p._t("€332m", 0, 52, 52, MUSTARD))
    i = c.item(sh, pk, 560, 700, 0.9, W(c, "€332 million package", t0) - 0.3, "pop")
    tl = W(c, "licensed those two", t0) - 0.2
    c.tween(i, tl, 1.0, "translate(0 0) scale(0.9)", "translate(640 -60) scale(0.9)", "power2.inOut")
    cx = char(c, sh, 1640, 1010, 1.1, CANAL_EXEC, face=-1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=161)
    c.item(sh, plate("canal", 50), 1640, 370, 1, tl - 0.2, "pop")
    tp = W(c, "paying the original price.", t0) - 0.4
    c.item(sh, price_tag("CANAL PAYS €332m", None, MUSTARD, INK), 1300, 220, 0.9, tp, "pop", rot=-4)


# "Yet in June 2021, the league awarded Amazon the rights to eight matches a week for just €250 million a season."
def amazon_250(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "JUNE", "2021", 280, 230, 0.75, tab=PRIME_B)
    ta = W(c, "awarded Amazon", t0) - 0.2
    c.item(sh, plate("amazon", 70), 960, 200, 1, ta, "pop")
    r = random.Random(9)
    te = W(c, "eight matches a week", t0) - 0.3
    for k in range(8):
        c.item(sh, match_card(KITCOLS[r.randrange(10)], KITCOLS[r.randrange(10)], 170, 104), 420 + (k % 4) * 300, 420 + (k // 4) * 150, 1, te + k * 0.06, "pop")
    tj = W(c, "just €250 million", t0) - 0.3
    c.handwrite(sh, tj, "€250m a season", 840, 840, 92, INK, anchor="middle")
    c.item(sh, f'<rect x="-150" y="-90" width="300" height="180" rx="16" fill="{BEIN_P}" {p.S}/>' + p._t("2 MATCHES", 0, -14, 34, WHITE)
           + p._t("€332m", 0, 50, 46, MUSTARD), 1640, 560, 1, tj + 0.6, "pop")
    label(c, sh, tj + 0.9, "CANAL’S PRICE", 1640, 720, "tag", 32)


# "Think about what that feels like. You're paying €3,000 a month for a studio flat."
def studio_flat(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, flat_window(380, 460), 620, 900, 1, t0 + 0.05, "up")
    tn = char(c, sh, 960, 1010, 1.1, TENANT, face=-1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=170)
    label(c, sh, W(c, "a studio flat.", t0) - 0.3, "STUDIO FLAT", 620, 360, "tag", 38)
    tp = W(c, "€3,000 a month", t0) - 0.3
    c.handwrite(sh, tp, "€3,000/month", 1400, 420, 84, BRICK, anchor="middle")
    c.item(sh, p.cash_stack(5, 220), 1400, 640, 1, tp + 0.4, "pop")


# "Then you find out your landlord has just rented the penthouse next door to a stranger for €1,000."
def penthouse(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, flat_window(380, 460), 380, 900, 0.8, None)
    tp = W(c, "the penthouse next door", t0) - 0.3
    c.item(sh, flat_window(560, 640, big=True), 1080, 900, 1, tp, "up")
    label(c, sh, tp + 0.3, "PENTHOUSE", 1080, 200, "tag", 38)
    ll = char(c, sh, 1560, 1010, 1.0, LANDLORD, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=171)
    ts = W(c, "to a stranger", t0) - 0.2
    st = char(c, sh, 1300, 1010, 1.0, STRANGER, face=1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=172)
    st.enter(ts, "right", 0.5, dist=700)
    tn = char(c, sh, 380, 1010, 0.9, TENANT, face=1, pose="angry", mouth="frown", t0=t0, t1=t1, seed=173)
    c.handwrite(sh, W(c, "for €1,000.", t0) - 0.2, "€1,000", 1620, 330, 84, MONEY, anchor="middle")


# "Canal Plus was furious."
def furious(c, sh, t0, t1):
    bg(sh, "wall")
    cx = char(c, sh, 960, 1010, 1.5, CANAL_EXEC, face=0, pose="angry", mouth="frown", t0=t0, t1=t1, seed=180)
    c.item(sh, plate("canal", 60), 960, 240, 1, None)
    c.item(sh, '<path d="M-40 0 L-10 -30 L10 10 L40 -20" fill="none" stroke="#A9433A" stroke-width="10" stroke-linecap="round"/>', 1200, 420, 1.4, t0 + 0.25, "pop", sfx="thud")
    cx.jump(t0 + 0.3, 30)


# "Both Canal Plus and beIN challenged the arrangement through legal and competition proceedings, although France's competition authority rejected their complaint for insufficient evidence."
def complaint(c, sh, t0, t1):
    bg(sh, "wall")
    for k, key in enumerate(("canal", "bein")):
        c.item(sh, plate(key, 56), 360, 260 + k * 160, 1, t0 + 0.05 + k * 0.12, "pop")
    tl = W(c, "legal and competition", t0) - 0.2
    c.item(sh, dossier("COMPLAINT", "#7FA6A0", 440, 300), 900, 460, 1, tl, "drop")
    ta = W(c, "competition authority", t0) - 0.2
    gavel = (f'<rect x="-120" y="-40" width="240" height="80" rx="14" fill="{WOOD}" {p.S}/><rect x="-14" y="40" width="28" height="200" fill="{WOOD}" {p.S}/>')
    i = c.item(sh, gavel, 1500, 420, 1, ta, "pop")
    c.tween(i, ta + 0.5, 0.25, "translate(0 0) rotate(0) scale(1)", "translate(0 0) rotate(-24) scale(1)", "power2.in", repeat=1, yoyo=True)
    label(c, sh, ta + 0.2, "COMPETITION AUTHORITY", 1500, 200, "tag", 32)
    tr = W(c, "rejected their complaint", t0) - 0.2
    c.item(sh, Y.signboard("REJECTED", 340, WHITE, BRICK, 48), 900, 520, 1, tr, "stamp", rot=-8, sfx="thud")
    label(c, sh, W(c, "insufficient evidence.", t0) - 0.3, "INSUFFICIENT EVIDENCE", 900, 820, "red", 38)


# "Even the league's president, Vincent Labrune, later acknowledged to French senators that Canal Plus felt betrayed."
def labrune_senate(c, sh, t0, t1):
    bg(sh, "paper")
    sh.add(senate_hall())
    lb = char(c, sh, 960, 1010, 1.1, LEAGUE_PRES, face=0, pose="present", mouth="smile", t0=t0, t1=t1, seed=190)
    label(c, sh, W(c, "Vincent Labrune,", t0) - 0.3, "VINCENT LABRUNE · LFP PRESIDENT", 960, 380, "tag", 36)
    label(c, sh, W(c, "French senators", t0) - 0.3, "FRENCH SENATE", 960, 120, "pill", 40)
    tb = W(c, "felt betrayed.", t0) - 0.4
    bub = (f'<rect x="-220" y="-80" width="440" height="150" rx="40" fill="{WHITE}" {p.S} stroke-width="6"/>'
           f'<path d="M-40 68 L-90 130 L20 70 Z" fill="{WHITE}" {p.S} stroke-width="6"/>' + p._t("“BETRAYED”", 0, 20, 52, BRICK))
    c.item(sh, bub, 1400, 540, 1, tb, "pop")
    c.item(sh, plate("canal", 46), 1400, 720, 1, tb + 0.2, "pop")


# "And here's why that matters. The best way to drive up the price of television rights is to have several serious broadcasters competing for them."
def competition(c, sh, t0, t1):
    bg(sh, "wall")
    label(c, sh, t0 + 0.1, "WHY IT MATTERS", 960, 120, "pill", 44)
    tp = W(c, "drive up the price", t0) - 0.2
    c.item(sh, price_tag("TV RIGHTS", None, MUSTARD, INK), 960, 840, 1, t0 + 0.3, "pop")
    c.item(sh, arrow(960, 760, 960, 300, MONEY, 22), 0, 0, 1, tp, "fade")
    ts = W(c, "several serious broadcasters", t0) - 0.2
    for k, (look, key) in enumerate(((CANAL_EXEC, "canal"), (BEIN_EXEC, "bein"), (AMAZON_EXEC, "amazon"), (DAZN_EXEC, "dazn"))):
        x = [300, 580, 1340, 1620][k]
        ch = char(c, sh, x, 1010, 0.9, look, face=1 if k < 2 else -1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=200 + k)
        ch.enter(ts + k * 0.12, "pop")
        c.item(sh, plate(key, 40), x, 560, 1, ts + 0.2 + k * 0.12, "pop")


# "French football had managed to alienate the broadcaster that had supported it for decades."
def alienate(c, sh, t0, t1):
    bg(sh, "wall")
    lg = char(c, sh, 520, 1010, 1.2, LEAGUE_EXEC, face=1, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=210)
    c.item(sh, plate("lfp", 50), 520, 340, 1, None)
    cx = char(c, sh, 1100, 1010, 1.2, CANAL_EXEC, face=1, pose="cross", mouth="frown", t0=t0, t1=t1, seed=211)
    c.item(sh, plate("canal", 50), 1100, 340, 1, None)
    ta = W(c, "to alienate", t0) - 0.2
    cx.walk(ta, ta + 1.6, 1700)
    label(c, sh, W(c, "for decades.", t0) - 0.3, "DECADES OF SUPPORT", 960, 150, "tag", 40)


# "Mistaking your best customer for a hostage is rarely a good business strategy."
def hostage(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.signboard("YOUR BEST CUSTOMER", 520, WHITE, INK, 40), 560, 260, 1, t0 + 0.05, "pop")
    cx = char(c, sh, 560, 1010, 1.2, CANAL_EXEC, face=1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=220)
    th = W(c, "for a hostage", t0) - 0.2
    bars_ = "".join(f'<rect x="{-220 + k * 62}" y="-560" width="16" height="560" fill="{INK2}"/>' for k in range(8))
    c.item(sh, f'<rect x="-240" y="-580" width="480" height="24" fill="{INK2}"/>' + bars_, 560, 1010, 1, th, "down")
    tr = W(c, "rarely a good", t0) - 0.2
    c.item(sh, Y.signboard("GOOD STRATEGY?", 440, WHITE, INK, 44), 1380, 520, 1, tr, "pop")
    c.strike(sh, tr + 0.6, 1380, 520, 440)
