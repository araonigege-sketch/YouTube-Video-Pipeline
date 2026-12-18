"""Part 6–8 — levers that didn't work (Barça Vision, VIP seats), both stadium bets (Bernabéu, Espai Barça, Montjuïc),
LaLiga's squad-cost limits, Barcelona's title, Madrid's record revenue, the mid-video CTA."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import shopfront
from sc2 import ink_bar


def camp_nou_site(w=900, done=0.4):
    """Camp Nou under construction: a bowl with scaffolding and a crane; `done` share of the upper tier built."""
    out = Y.new_stadium(w, BAR_B, "SPOTIFY CAMP NOU")
    out += "".join(f'<line x1="{-w / 2 + 40 + k * 60}" y1="{-w * 0.32}" x2="{-w / 2 + 40 + k * 60}" y2="{-w * 0.08}" stroke="{WOOD}" stroke-width="6"/>'
                   for k in range(int((w - 80) / 60 * (1 - done)) + 1))
    return out


def lever_svg(col=BAR_R):
    return (f'<rect x="-14" y="-220" width="28" height="220" rx="12" fill="{INK}"/><circle cx="0" cy="-230" r="40" fill="{col}" {p.S} stroke-width="5"/>'
            f'<rect x="-60" y="-10" width="120" height="40" rx="10" fill="{INK}"/>')


# ================================================================ 676.4 "And the levers didn't always work as planned."
def levers_fail(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-360" y="-260" width="720" height="520" rx="24" fill="#9AA3A8" {p.S}/>', 960, 620, 1, None)
    i = c.item(sh, lever_svg(), 960, 760, 1.2, None)
    tl_ = W(c, "didn’t always work", t0) - 0.2
    c.tween(i, tl_, 0.25, "translate(0 0) rotate(-20) scale(1.2)", "translate(0 0) rotate(24) scale(1.2)", "back.out(2)")
    puff = f'<circle r="60" fill="#D9CBAA" {p.S} stroke-width="5"/><circle cx="60" cy="-30" r="44" fill="#D9CBAA" {p.S} stroke-width="5"/><circle cx="-60" cy="-20" r="40" fill="#D9CBAA" {p.S} stroke-width="5"/>'
    c.item(sh, puff, 1180, 360, 1, tl_ + 0.3, "pop")
    label(c, sh, tl_ + 0.4, "NOT AS PLANNED", 960, 160, "red", 50)


# 679.6 "In 2022, Barcelona also sold stakes in its digital and audiovisual business, which became known as Barça Vision."
def barca_vision(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "", "2022", 220, 200, 0.6, tab=BAR_R)
    box = (f'<rect x="-320" y="-220" width="640" height="440" rx="30" fill="#2E3E48" {p.S}/>'
           f'<path d="M-60 -80 L80 0 L-60 80 Z" fill="{BAR_R}" {p.S}/>')
    c.item(sh, box, 760, 560, 1, W(c, "digital and audiovisual", t0) - 0.3, "pop")
    label(c, sh, W(c, "Barça Vision.", t0) - 0.2, "BARÇA VISION", 760, 880, "pill", 50)
    ts = W(c, "sold stakes", t0) - 0.1
    pie_slices(c, sh, 1440, 560, 170, (0.49, 0.51), ("#2E3E48", BAR_R), ts)
    label(c, sh, ts + 0.3, "STAKES SOLD", 1440, 820, "tag", 38)


# 688.1 "But some of the investors didn't pay."
def didnt_pay(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(2):
        inv = char(c, sh, 1100 + k * 330, 1010, 1.1, SIXTH if k == 0 else BILLIONAIRE, face=-1, pose="shrug", mouth="o", t0=t0, t1=t1, seed=140 + k)
    lp = char(c, sh, 420, 1010, 1.2, LAPORTA, face=1, pose="hold", mouth="frown", t0=t0, t1=t1, seed=142)
    c.item(sh, f'<rect x="-120" y="-80" width="240" height="160" rx="14" fill="{CREAM}" {p.S}/>' + p._t("INVOICE", 0, -20, 36, INK) + p._t("€ ?", 0, 44, 50, BRICK), 700, 560, 1, t0 + 0.1, "pop")
    tp = W(c, "didn’t pay.", t0) - 0.3
    c.item(sh, f'<rect x="-150" y="-60" width="300" height="120" rx="14" fill="{CREAM}"/><rect x="-140" y="-50" width="280" height="100" rx="12" fill="none" stroke="{BRICK}" stroke-width="10"/>'
           + p._t("UNPAID", 0, 18, 54, BRICK), 700, 560, 1, tp, "stamp", rot=-10, sfx="stamp")


# 690.8 "So in the twenty twenty-three to twenty-four season, the club had to record around €141 million in extraordinary expenses, and it finished the year with a net loss of €91 million."
def vision_loss(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("SEASON 2023–24", 3, 700, "#E9D9C9"), 760, 560, 1, t0 + 0.05, "up")
    te = W(c, "around €141 million", t0) - 0.2
    c.handwrite(sh, te, "≈ −€141m extraordinary", 760, 560, 64, BRICK, anchor="middle", surface="cream")
    tl_ = W(c, "net loss of €91", t0) - 0.3
    c.handwrite(sh, tl_, "net loss −€91m", 760, 660, 68, BRICK, anchor="middle", surface="cream")
    c.item(sh, bar_crest(100), 1500, 360, 1, t0 + 0.2, "pop")


# 704.4 "That's the risk with this kind of deal. It can make the balance sheet look stronger before the cash actually arrives."
def look_stronger(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, ledger_card("BALANCE SHEET", 2, 520, "#E9D9C9"), 520, 560, 1, t0 + 0.05, "pop")
    ts = W(c, "look stronger", t0) - 0.1
    c.handwrite(sh, ts, "+ value booked", 520, 610, 60, MONEY, anchor="middle", surface="cream")
    up = f'<path d="M0 120 L0 -60" stroke="{MONEY}" stroke-width="28" stroke-linecap="round"/><path d="M-60 -40 L0 -120 L60 -40 Z" fill="{MONEY}"/>'
    c.item(sh, up, 520, 260, 1, ts + 0.3, "grow")
    tc = W(c, "before the cash", t0) - 0.1
    truck = (f'<rect x="-160" y="-100" width="240" height="120" rx="12" fill="{MONEY}" {p.S}/><rect x="80" y="-60" width="90" height="80" rx="10" fill="{MONEY}" {p.S}/>'
             f'<circle cx="-100" cy="30" r="30" fill="{INK}"/><circle cx="110" cy="30" r="30" fill="{INK}"/>' + p._t("CASH", -40, -24, 40, WHITE))
    c.item(sh, truck, 1500, 760, 1, tc, "right")
    c.item(sh, Y.stopwatch(80), 1500, 420, 1, tc + 0.4, "pop")
    label(c, sh, tc + 0.6, "STILL ON ITS WAY", 1500, 920, "tag", 36)


# 711.5 "And if the cash never arrives, the value recorded in the accounts may have to come down again."
def come_down(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="500" y1="{base}" x2="1420" y2="{base}" {p.S} stroke-width="6"/>')
    i = ink_bar(c, sh, 960, base, 520, MONEY, None, 300)
    label(c, sh, t0, "VALUE IN THE ACCOUNTS", 960, 200, "tag", 40)
    td = W(c, "come down again.", t0) - 0.5
    c.tween(i, td, 0.8, "translate(0 0) scale(1 1)", "translate(0 0) scale(1 0.3)", "power2.in")
    c.item(sh, f'<path d="M0 -60 L0 60 M-50 10 L0 60 L50 10" fill="none" stroke="{BRICK}" stroke-width="16" stroke-linecap="round"/>', 1260, 560, 1, td, "pop")
    label(c, sh, W(c, "cash never arrives,", t0) - 0.2, "NO CASH?", 1440, 420, "red", 40)


# 717.4 "Then, at the end of 2024, Barcelona agreed deals worth €100 million for long-term rights to 475 VIP seats in the unfinished Camp Nou."
def vip_seats(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "END OF", "2024", 220, 200, 0.6, tab=BAR_R)
    c.item(sh, bar_crest(110), 960, 200, 1, t0 + 0.2, "pop")
    tv = W(c, "475 VIP seats", t0) - 0.3
    for k in range(18):
        x, y = 360 + (k % 6) * 110, 500 + (k // 6) * 110
        seat = f'<rect x="-40" y="-40" width="80" height="60" rx="12" fill="{MUSTARD}" {p.S} stroke-width="4"/><rect x="-40" y="20" width="80" height="22" rx="8" fill="{MUSTARD}" {p.S} stroke-width="4"/>'
        c.item(sh, seat, x, y, 1, tv + k * 0.03, "pop")
    label(c, sh, tv + 0.4, "475 VIP SEATS", 640, 360, "tag", 44)
    tm = W(c, "worth €100 million", t0) - 0.2
    c.handwrite(sh, tm, "€100m", 1420, 330, 110, MONEY, anchor="middle")
    tu = W(c, "unfinished Camp Nou.", t0) - 0.4
    c.item(sh, camp_nou_site(600, 0.3), 1420, 820, 1, tu, "up")
    label(c, sh, tu + 0.2, "UNFINISHED", 1420, 990, "red", 34)


# 729.3 "Those deals were central to the club's efforts to register Dani Olmo and Pau Víctor."
def olmo_victor(c, sh, t0, t1):
    bg(sh, "paper")
    to = W(c, "Dani Olmo", t0) - 0.2
    if not ph(c, sh, to, "olmo", "Dani Olmo", 640, 470, 480, rot=-3):
        player(c, sh, "barcelona", 640, 900, 1.2, face=1, number="20", t0=t0, t1=t1, seed=143)
    tv = W(c, "Pau Víctor.", t0) - 0.2
    if not ph(c, sh, tv, "pauvictor", "Pau Víctor", 1300, 470, 480, rot=3):
        player(c, sh, "barcelona", 1300, 900, 1.2, face=-1, number="18", t0=t0, t1=t1, seed=144)
        label(c, sh, tv + 0.1, "PAU VÍCTOR", 1300, 960, "tag", 36)
    label(c, sh, W(c, "to register", t0) - 0.1, "TO REGISTER", 960, 80, "pill", 44)


# 734.6 "But they became part of a long dispute with the league over whether the income could be recognised before the seats were available."
def dispute(c, sh, t0, t1):
    bg(sh, "wall")
    lp = char(c, sh, 460, 1010, 1.2, BAR_EXEC, face=1, pose="point", mouth="frown", t0=t0, t1=t1, seed=145)
    lg = char(c, sh, 1460, 1010, 1.2, LEAGUE, face=-1, pose="cross", mouth="frown", t0=t0, t1=t1, seed=146)
    c.item(sh, badge("laliga", 60, "LALIGA"), 1460, 260, 1, W(c, "with the league", t0) - 0.1, "pop")
    for k in range(3):
        c.item(sh, f'<path d="M-30 -40 L30 -40 L30 40 L-30 40 Z" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t("!" if k % 2 else "?", 0, 22, 56, BRICK),
               780 + k * 180, 420 - (k % 2) * 60, 1, W(c, "long dispute", t0) + k * 0.2, "pop")
    tr = W(c, "recognised before", t0) - 0.2
    seat = f'<rect x="-60" y="-60" width="120" height="90" rx="16" fill="{MUSTARD}" {p.S}/><rect x="-60" y="30" width="120" height="30" rx="10" fill="{MUSTARD}" {p.S}/>'
    c.item(sh, seat, 960, 700, 1, tr, "pop")
    c.item(sh, p.question(70), 960, 560, 1, tr + 0.3, "pop")
    label(c, sh, tr + 0.2, "INCOME BEFORE THE SEATS EXIST?", 960, 150, "tag", 36)


# 742.5 "In the relevant accounts, the auditor accepted €70 million as revenue."
def auditor_70(c, sh, t0, t1):
    bg(sh, "wall")
    au = char(c, sh, 460, 1010, 1.25, AUDITOR, face=1, pose="hold", t0=t0, t1=t1, seed=147)
    c.item(sh, ledger_card("REVENUE", 2, 560, "#E9D9C9"), 1260, 560, 1, t0 + 0.1, "up")
    c.handwrite(sh, W(c, "€70 million", t0) - 0.2, "€70m accepted", 1260, 600, 70, MONEY, anchor="middle", surface="cream")
    label(c, sh, W(c, "auditor", t0), "THE AUDITOR", 460, 240, "tag", 40)


# 748.2 "Now, before we conclude that one club only thinks about tomorrow and the other only thinks about today, there's something important to consider."
def tomorrow_today(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 960, 1010, 1.2, HOST, face=0, pose="think", t0=t0, t1=t1, seed=148)
    c.item(sh, Y.signboard("TOMORROW", 380, SKY, INK, 50), 460, 300, 1, W(c, "about tomorrow", t0) - 0.2, "pop", rot=-3)
    c.item(sh, mad_crest(110), 460, 520, 1, t0 + 0.1, "pop")
    c.item(sh, Y.signboard("TODAY", 300, MUSTARD, INK, 50), 1460, 300, 1, W(c, "about today,", t0) - 0.2, "pop", rot=3)
    c.item(sh, bar_crest(110), 1460, 520, 1, t0 + 0.2, "pop")
    ti = W(c, "something important", t0) - 0.1
    c.item(sh, f'<circle r="70" fill="{BRICK}" {p.S} stroke-width="6"/>' + p._t("!", 0, 34, 100, WHITE), 960, 280, 1, ti, "pop")


# 757.2 "Both clubs have made an enormous bet on the future. And you can see those bets from miles away."
def enormous_bet(c, sh, t0, t1):
    bg(sh, "sky")
    tb = W(c, "enormous bet", t0) - 0.2
    c.item(sh, Y.new_stadium(640, MADP, "BERNABÉU"), 520, 880, 1, tb, "up")
    c.item(sh, camp_nou_site(640, 0.4), 1400, 880, 1, tb + 0.2, "up")
    c.item(sh, X.crane(560), 960, 880, 0.7, tb + 0.4, "up")
    tm = W(c, "from miles away.", t0) - 0.5
    bino = f'<circle cx="-50" r="44" fill="#22282C" {p.S}/><circle cx="50" r="44" fill="#22282C" {p.S}/><rect x="-20" y="-16" width="40" height="32" fill="#22282C"/>'
    c.item(sh, bino, 960, 300, 1.2, tm, "pop")
    label(c, sh, tb + 0.3, "AN ENORMOUS BET", 960, 140, "tag", 44)


# 764.1 "Madrid started rebuilding the Bernabéu in 2019, with a retractable pitch, a new roof and space for concerts, tours and events."
def bernabeu_rebuild(c, sh, t0, t1):
    bg(sh, "paper")
    if not (ph(c, sh, t0 + 0.05, "perez_bernabeu", "Florentino Pérez presents the new Bernabéu", 640, 480, 760, h=560, rot=-2)
            or ph(c, sh, t0 + 0.05, "bernabeu", "Santiago Bernabéu", 640, 460, 760, rot=-2, person=False)):
        c.item(sh, Y.new_stadium(760, MADP, "BERNABÉU"), 640, 600, 1, t0 + 0.05, "up")
    cal(c, sh, W(c, "in 2019,", t0) - 0.2, "WORK BEGAN", "2019", 1480, 230, 0.7, tab=MADP)
    for k, (w, txt) in enumerate((("retractable pitch,", "RETRACTABLE PITCH"), ("new roof", "NEW ROOF"), ("concerts, tours", "CONCERTS · TOURS · EVENTS"))):
        c.item(sh, f'<rect x="-280" y="-44" width="560" height="88" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 14, 34, INK),
               1440, 480 + k * 130, 1, W(c, w, t0) - 0.2, "right")


# 773.9 "Apart from a spell at its training ground during the pandemic, the team kept playing at home while the work went on."
def kept_playing(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.new_stadium(820, MADP, "BERNABÉU"), 1080, 900, 1, None)
    c.item(sh, X.crane(600), 1560, 900, 0.8, None)
    tt = W(c, "training ground", t0) - 0.2
    small = f'<rect x="-200" y="-120" width="400" height="120" fill="#5C9A57" {p.S}/><rect x="-200" y="-170" width="400" height="50" fill="{MAD}" {p.S}/>' + p._t("TRAINING GROUND", 0, -134, 26, INK)
    i = c.item(sh, small, 340, 900, 1, tt, "up")
    label(c, sh, tt + 0.2, "PANDEMIC · 2020–21", 340, 520, "red", 34)
    tk = W(c, "kept playing at home", t0) - 0.2
    pl = player(c, sh, "realmadrid_c", 340, 1010, 0.8, face=1, number="9", t0=t0, t1=t1, seed=150)
    pl.move(tk, 1.2, x=880)
    label(c, sh, tk + 0.3, "PLAYING AT HOME DURING THE WORK", 1100, 150, "tag", 36)


# 780.5 "By June 2026, the club had invested around €1.41 billion in the project."
def invested_141(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.new_stadium(700, MADP, "BERNABÉU"), 560, 760, 1, None)
    cal(c, sh, W(c, "By June 2026,", t0) - 0.1, "BY JUNE", "2026", 1460, 230, 0.7, tab=MADP)
    tm = W(c, "around €1.41 billion", t0) - 0.3
    c.item(sh, money_pile(10), 1300, 760, 1, tm - 0.3, "drop")
    c.handwrite(sh, tm, "≈ €1.41bn", 1320, 480, 110, INK, anchor="middle")
    label(c, sh, W(c, "in the project.", t0) - 0.3, "INVESTED", 1320, 960, "tag", 40)


# 787.7 "And it's already generating considerably more income."
def more_income(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.new_stadium(820, MADP, "BERNABÉU"), 960, 900, 1, None)
    for k in range(8):
        i = c.item(sh, p.euro_coin(36), 960 + (k - 3.5) * 110, 520, 1, t0 + 0.3 + k * 0.1, "pop")
        c.tween(i, t0 + 0.6 + k * 0.1, 0.8, "translate(0 0) scale(1)", f"translate(0 {-200 - (k % 3) * 40}) scale(1)", "power2.out")
    label(c, sh, W(c, "considerably more", t0) - 0.1, "CONSIDERABLY MORE INCOME", 960, 140, "pill", 44)


# 791.0 "In the twenty eighteen to nineteen season, stadium and membership activities brought in €175 million. In the twenty twenty-five to twenty-six season, they brought in €363 million."
def stadium_income(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    ta = W(c, "€175 million.", t0) - 0.3
    ink_bar(c, sh, 720, base, 175 * 1.4, MADG, ta, 260)
    c.handwrite(sh, ta + 0.5, "€175m", 720, base - 175 * 1.4 - 40, 76, INK, anchor="middle")
    label(c, sh, t0 + 0.1, "2018–19", 720, base + 60, "plain", 40)
    tb = W(c, "€363 million.", t0) - 0.3
    ink_bar(c, sh, 1200, base, 363 * 1.4, MADP, tb, 260)
    c.handwrite(sh, tb + 0.5, "€363m", 1200, base - 363 * 1.4 - 40, 76, INK, anchor="middle")
    label(c, sh, W(c, "twenty twenty-five", t0) - 0.1, "2025–26", 1200, base + 60, "plain", 40)
    label(c, sh, W(c, "stadium and membership", t0) - 0.1, "STADIUM & MEMBERSHIP INCOME", 960, 150, "tag", 40)
    c.item(sh, mad_crest(110), 1640, 360, 1, t0 + 0.1, "pop")


# 804.3 "But it's not a perfect story. That €363 million was still around €40 million short of the club's own budget."
def short_of_budget(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="500" y1="{base}" x2="1420" y2="{base}" {p.S} stroke-width="6"/>')
    ink_bar(c, sh, 960, base, 363 * 1.4, MADP, None, 300)
    label(c, sh, t0, "€363m", 960, base - 200, "plain", 56, color=WHITE)
    tb = W(c, "club’s own budget.", t0) - 0.6
    y = base - 403 * 1.4
    c.item(sh, f'<line x1="-260" y1="0" x2="260" y2="0" stroke="{BRICK}" stroke-width="8" stroke-dasharray="20 14"/>' + p._t("BUDGET", -360, 14, 40, BRICK), 960, y, 1, tb, "grow")
    tg = W(c, "around €40 million short", t0) - 0.2
    c.handwrite(sh, tg, "≈ €40m short", 1500, base - 383 * 1.4, 64, BRICK, anchor="middle")
    label(c, sh, t0 + 0.2, "NOT A PERFECT STORY", 560, 200, "red", 40)


# 813.7 "And after a run of concerts in 2024, complaints from neighbours about the noise led Madrid to suspend concerts in September of that year."
def concerts_noise(c, sh, t0, t1):
    bg(sh, "night")
    c.item(sh, Y.new_stadium(820, MADP, "BERNABÉU"), 760, 900, 1, None)
    tc = W(c, "run of concerts", t0) - 0.2
    for k in range(5):
        note = f'<circle r="20" fill="{MUSTARD}" {p.S} stroke-width="4"/><rect x="14" y="-80" width="10" height="80" fill="{INK}"/>'
        i = c.item(sh, note, 760 + (k - 2) * 120, 420, 1, tc + k * 0.1, "pop")
        c.tween(i, tc + 0.2 + k * 0.1, 0.8, "translate(0 0) scale(1)", f"translate({(k - 2) * 60} -160) scale(1)", "sine.out")
    tn = W(c, "complaints from neighbours", t0) - 0.2
    nb = char(c, sh, 1560, 1010, 1.1, NEIGHBOUR, face=-1, pose="angry", mouth="frown", t0=t0, t1=t1, seed=151)
    nb.enter(tn, "right", 0.5, dist=600)
    c.item(sh, f'<rect x="-150" y="-60" width="300" height="120" rx="20" fill="{WHITE}" {p.S}/>' + p._t("TOO LOUD!", 0, 16, 44, BRICK), 1560, 380, 1, tn + 0.3, "pop")
    ts = W(c, "suspend concerts", t0) - 0.1
    c.item(sh, f'<rect x="-230" y="-60" width="460" height="120" rx="14" fill="{CREAM}"/><rect x="-220" y="-50" width="440" height="100" rx="12" fill="none" stroke="{BRICK}" stroke-width="10"/>'
           + p._t("SUSPENDED", 0, 18, 54, BRICK), 760, 620, 1, ts, "stamp", rot=-8, sfx="stamp")
    label(c, sh, W(c, "in September", t0) - 0.1, "SEPT 2024", 760, 1000, "tag", 34)


# 823.0 "One of the biggest attractions of a stadium designed to make money all year round has proved considerably more complicated than Madrid expected."
def complicated(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.new_stadium(700, MADP, "BERNABÉU"), 560, 760, 1, None)
    for k, m in enumerate(("JAN", "APR", "JUL", "OCT")):
        c.item(sh, month_card(m, MONEY, 150, 140), 1210 + k * 170, 380, 1, t0 + 0.1 + k * 0.08, "pop")
    tc = W(c, "more complicated", t0) - 0.2
    knot = f'<path d="M-120 0 C -120 -120 120 120 120 0 C 120 -120 -120 120 -120 0 Z" fill="none" stroke="{BRICK}" stroke-width="16"/>'
    c.item(sh, knot, 1460, 700, 1.2, tc, "pop")
    label(c, sh, tc + 0.3, "MORE COMPLICATED", 1460, 900, "red", 40)


# 832.2 "There's one more detail worth knowing."
def one_more(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 700, 1010, 1.4, HOST, face=1, pose="holdup", t0=t0, t1=t1, seed=152)
    c.item(sh, p.magnifier(120), 1260, 480, 1, t0 + 0.2, "pop")


# 834.5 "Leaving out the stadium project, Madrid's net debt was just €8.7 million in June 2026."
def net_debt_87(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("NET DEBT · JUNE 2026", 2, 680, MAD), 760, 560, 1, t0 + 0.05, "up")
    tl_ = W(c, "Leaving out", t0) + 0.2
    c.item(sh, Y.new_stadium(300, MADP, None), 1500, 520, 1, tl_, "pop")
    c.item(sh, f'<rect x="-170" y="-130" width="340" height="230" fill="none" stroke="{BRICK}" stroke-width="10" stroke-dasharray="20 14" rx="20"/>', 1500, 480, 1, tl_ + 0.2, "pop")
    label(c, sh, tl_ + 0.3, "STADIUM LEFT OUT", 1500, 680, "red", 32)
    c.handwrite(sh, W(c, "just €8.7 million", t0) - 0.2, "just €8.7m", 760, 610, 90, MONEY, anchor="middle", surface="cream")


# 842.2 "But that doesn't mean Madrid is debt-free. The stadium loan still had around €1.11 billion outstanding."
def stadium_loan(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.signboard("DEBT-FREE?", 380, WHITE, INK, 54), 560, 300, 1, t0 + 0.1, "pop")
    c.strike(sh, W(c, "debt-free.", t0) + 0.1, 560, 300, 380)
    tl_ = W(c, "stadium loan", t0) - 0.2
    c.item(sh, Y.new_stadium(560, MADP, "BERNABÉU"), 560, 820, 1, tl_, "up")
    c.item(sh, Y.chain_ball("LOAN"), 1100, 820, 0.8, tl_ + 0.3, "drop", sfx="thud")
    c.handwrite(sh, W(c, "around €1.11 billion", t0) - 0.2, "≈ €1.11bn", 1440, 500, 100, BRICK, anchor="middle")
    label(c, sh, W(c, "outstanding.", t0) - 0.3, "STILL OUTSTANDING", 1440, 660, "tag", 36)


# 850.6 "Barcelona's bet came at a much harder time."
def harder_time(c, sh, t0, t1):
    bg(sh, "sky")
    if not ph(c, sh, t0 + 0.05, "campnou", "Camp Nou before the rebuild", 960, 560, 760, rot=-2, person=False):
        shopfront(c, sh, None, "bar", 960, 900, 1.0, crest_t=t0, product=False)
    cloud = (f'<path d="M-320 60 q -40 -100 80 -120 q 40 -90 160 -60 q 110 -70 190 30 q 100 -20 130 70 q 60 60 -20 110 Z" fill="#6E7A80" {p.S}/>')
    c.item(sh, cloud, 1500, 170, 0.8, t0 + 0.1, "drop")
    label(c, sh, W(c, "much harder time.", t0) - 0.4, "A MUCH HARDER TIME", 960, 990, "red", 40)


# 853.8 "In 2023, the club arranged €1.45 billion in financing for its Espai Barça redevelopment project and moved to the Olympic Stadium on Montjuïc while the work was done."
def espai_barca(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "", "2023", 220, 200, 0.6, tab=BAR_R)
    tf = W(c, "€1.45 billion", t0) - 0.2
    cheque_eur(c, sh, tf, "FC BARCELONA", "€1.45bn", 600, 420, s=0.75, header="STADIUM FINANCING", w=1000)
    label(c, sh, W(c, "Espai Barça", t0) - 0.1, "ESPAI BARÇA", 600, 700, "pill", 44)
    tm = W(c, "Olympic Stadium", t0) - 0.3
    if not ph(c, sh, tm, "montjuic", "Olympic Stadium, Montjuïc", 1380, 520, 640, rot=3, person=False):
        c.item(sh, p.stadium(620, crowd=True), 1380, 620, 1, tm, "up")
        label(c, sh, tm + 0.2, "MONTJUÏC", 1380, 860, "tag", 36)


# 867.2 "The club says playing there cut its ordinary revenue by more than €100 million a year."
def montjuic_cost(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.stadium(560, crowd=True), 520, 640, 1, None)
    label(c, sh, t0, "MONTJUÏC", 520, 880, "tag", 36)
    base = 300
    sh.add(f'<line x1="1000" y1="{base}" x2="1700" y2="{base}" {p.S} stroke-width="6"/>')
    tc = W(c, "more than €100 million", t0) - 0.3
    ink_bar(c, sh, 1350, base, -400, BRICK, tc, 260)
    c.handwrite(sh, tc + 0.4, "−€100m+ a year", 1350, base + 480, 70, BRICK, anchor="middle")
    label(c, sh, W(c, "The club says", t0), "THE CLUB SAYS", 1350, 200, "plain", 36)


# 873.5 "It only started its return to a partly finished Camp Nou in November 2025."
def return_campnou(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, camp_nou_site(760, 0.5), 1180, 860, 1, t0 + 0.05, "up")
    label(c, sh, t0 + 0.3, "PARTLY FINISHED", 1180, 980, "tag", 36)
    pl = player(c, sh, "barcelona", 260, 1010, 0.9, face=1, number="8", t0=t0, t1=t1, seed=153)
    pl.move(t0 + 0.4, 1.5, x=640)
    cal(c, sh, W(c, "November 2025.", t0) - 0.3, "NOVEMBER", "2025", 400, 300, 0.7, tab=BAR_R)


# 879.9 "The delays kept piling up."
def delays(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(6):
        c.item(sh, f'<rect x="-200" y="-40" width="400" height="80" rx="10" fill="{[CREAM, MUSTARD][k % 2]}" {p.S}/>' + p._t("DELAYED", 0, 14, 40, BRICK),
               960 + (k % 2) * 30, 880 - k * 90, 1, t0 + 0.05 + k * 0.18, "drop", rot=(k % 3 - 1) * 3)


# 882.1 "In September 2026, members approved another €510 million of financing. €300 million of it was to finish the stadium, and that money was raised in November 2026. The rest was to be raised against the club's future audiovisual income."
def financing_510(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "SEPTEMBER", "2026", 220, 200, 0.6, tab=BAR_R)
    tm = W(c, "members approved", t0) - 0.1
    for k in range(3):
        m = char(c, sh, 330 + k * 170, 960, 0.75, [SOCIO_B, SOCIO_B2, SOCIO_B][k], face=1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=158 + k)
        m.enter(tm + k * 0.1, "up", 0.45, dist=400)
    label(c, sh, tm + 0.3, "MEMBERS APPROVED", 500, 1010, "tag", 34)
    t5 = W(c, "€510 million", t0) - 0.2
    c.item(sh, f'<rect x="-300" y="-60" width="600" height="120" rx="16" fill="{MUSTARD}" {p.S}/>' + p._t("€510m", 0, 22, 70, INK), 1300, 260, 1, t5, "pop")
    t3 = W(c, "€300 million", t0) - 0.2
    c.item(sh, f'<rect x="-175" y="-60" width="350" height="120" fill="{BAR_B}" {p.S}/>' + p._t("€300m", 0, 20, 52, WHITE), 1125, 460, 1, t3, "drop")
    label(c, sh, t3 + 0.3, "FINISH THE STADIUM · RAISED NOV 2026", 1125, 580, "plain", 28)
    tr = W(c, "The rest", t0) - 0.1
    c.item(sh, f'<rect x="-125" y="-60" width="250" height="120" fill="#2E3E48" {p.S}/>' + p._t("THE REST", 0, 18, 40, WHITE), 1475, 460, 1, tr, "drop")
    c.item(sh, tv_screen(240, 140, f'<rect x="-120" y="-70" width="240" height="140" fill="#5C9A57"/>'), 1475, 790, 1, W(c, "future audiovisual", t0) - 0.2, "pop")
    label(c, sh, W(c, "future audiovisual", t0), "AGAINST FUTURE TV INCOME", 1475, 960, "tag", 30)


# 900.5 "Under the construction plans announced in 2026, Barcelona expected to return to Montjuïc while the stadium's roof was installed."
def back_to_montjuic(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, camp_nou_site(760, 0.8), 600, 900, 1, None)
    tr = W(c, "stadium’s roof", t0) - 0.2
    roof = f'<path d="M-400 0 Q 0 -120 400 0" fill="none" stroke="{INK}" stroke-width="18"/>'
    c.item(sh, roof, 600, 600, 1, tr, "drop")
    c.item(sh, X.crane(600), 1000, 900, 0.8, None)
    tm = W(c, "return to Montjuïc", t0) - 0.2
    c.item(sh, p.stadium(420, crowd=True), 1560, 860, 1, tm, "up")
    label(c, sh, tm + 0.2, "BACK TO MONTJUÏC", 1560, 980, "tag", 34)
    pl = player(c, sh, "barcelona", 900, 1010, 0.8, face=1, number="19", t0=t0, t1=t1, seed=154)
    pl.move(tm + 0.3, 1.4, x=1250)


# 909.3 "The club was targeting completion of the 105,000-seat stadium during the twenty twenty-eight to twenty-nine season."
def target_105k(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.new_stadium(820, BAR_B, "CAMP NOU"), 700, 760, 1, t0 + 0.05, "up")
    tc = W(c, "105,000-seat", t0) - 0.2
    c.handwrite(sh, tc, "105,000 seats", 700, 360, 96, INK, anchor="middle")
    cal(c, sh, W(c, "twenty twenty-eight", t0) - 0.2, "TARGET", "2028–29", 1500, 520, 0.9, tab=BAR_R)


# 917.1 "And it already has a date to aim for. In September 2026, UEFA chose the Camp Nou to host the 2029 Champions League final."
def ucl_2029(c, sh, t0, t1):
    bg(sh, "night")
    c.item(sh, Y.new_stadium(820, BAR_B, "CAMP NOU"), 760, 900, 1, None)
    c.item(sh, badge("ucl", 90, "UCL"), 1500, 300, 1, W(c, "UEFA chose", t0) - 0.2, "pop")
    tf = W(c, "2029 Champions League", t0) - 0.3
    c.item(sh, Y.trophy("big"), 1500, 680, 0.8, tf, "drop")
    label(c, sh, tf + 0.3, "2029 FINAL", 1500, 940, "pill", 44)
    cal(c, sh, W(c, "a date to aim for.", t0) - 0.5, "", "2029", 300, 260, 0.7, tab=BAR_R)


# 927.7 "So both clubs have invested heavily in the future. Madrid is already collecting substantial additional income. Barcelona has spent years losing revenue while paying to transform its home."
def both_invested(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.new_stadium(600, MADP, "BERNABÉU"), 520, 760, 1, None)
    c.item(sh, camp_nou_site(600, 0.6), 1400, 760, 1, None)
    tm = W(c, "Madrid is already", t0) - 0.1
    for k in range(5):
        i = c.item(sh, p.euro_coin(30), 520 + (k - 2) * 90, 430, 1, tm + k * 0.1, "pop")
        c.tween(i, tm + 0.3 + k * 0.1, 0.6, "translate(0 0) scale(1)", "translate(0 -120) scale(1)", "power2.out")
    label(c, sh, tm + 0.2, "COLLECTING MORE", 520, 960, "pill", 36)
    tb = W(c, "Barcelona has spent", t0) - 0.1
    for k in range(5):
        i = c.item(sh, p.euro_coin(30), 1400 + (k - 2) * 90, 380, 1, tb + k * 0.1, "pop")
        c.tween(i, tb + 0.3 + k * 0.1, 0.7, "translate(0 0) scale(1)", "translate(0 220) scale(0.001)", "power2.in")
    label(c, sh, tb + 0.2, "LOSING REVENUE", 1400, 960, "red", 36)
    label(c, sh, t0 + 0.1, "BOTH INVESTED HEAVILY", 960, 140, "tag", 40)


# 941.1 "And for both, the real test is the same. Does the extra money the stadium generates justify the cost of building and financing it?"
def real_test(c, sh, t0, t1):
    bg(sh, "paper")
    ts = W(c, "Does the extra", t0) - 0.2
    c.item(sh, Y.scale(f'<g transform="translate(0 -30)">{p.cash_stack(3, 140)}</g>', f'<g transform="translate(0 -30)">{p.cash_stack(3, 140)}</g>', 0), 960, 880, 1.1, ts, "pop")
    label(c, sh, ts + 0.3, "EXTRA STADIUM MONEY", 630, 690, "pill", 32)
    label(c, sh, ts + 0.5, "COST OF BUILDING & FINANCING", 1290, 690, "red", 30)
    c.item(sh, p.question(110), 960, 300, 1, W(c, "justify", t0) - 0.1, "pop")
    label(c, sh, t0 + 0.1, "THE REAL TEST", 960, 130, "tag", 44)


# 950.5 "These decisions don't just stay inside the accounts. In Spain, they decide something much more visible. How much each club is actually allowed to spend on its team."
def visible(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.ledger(9, 0, 460), 460, 560, 1, t0 + 0.05, "pop")
    tv = W(c, "much more visible.", t0) - 0.4
    c.item(sh, p.pitch_mini(700, 420), 1300, 560, 1, tv, "pop")
    th = W(c, "allowed to spend", t0) - 0.1
    for k in range(5):
        c.item(sh, f'<circle r="26" fill="{[MAD, BAR_R][k % 2]}" {p.S} stroke-width="4"/>', 1080 + (k % 3) * 200, 460 + (k // 3) * 200, 1, th + k * 0.08, "pop")
    label(c, sh, th + 0.3, "HOW MUCH YOU CAN SPEND ON THE TEAM", 1300, 860, "tag", 32)


# 961.5 "LaLiga doesn't use one salary cap for everybody. Instead, it sets a separate squad-cost limit for each club, based on its finances."
def squad_limit(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("laliga", 90, "LALIGA"), 960, 170, 1, t0 + 0.05, "pop")
    c.item(sh, Y.signboard("ONE CAP FOR ALL", 520, WHITE, INK, 50), 960, 380, 1, t0 + 0.2, "pop")
    c.strike(sh, W(c, "for everybody.", t0) + 0.1, 960, 380, 520)
    ts = W(c, "separate squad-cost", t0) - 0.2
    cols = [MAD, BAR_R, "#C8202F", "#2F7D4A", MUSTARD]
    hs = [300, 160, 210, 120, 90]
    for k in range(5):
        x = 420 + k * 270
        ink_bar(c, sh, x, 900, hs[k], cols[k], ts + k * 0.15, 160)
        c.item(sh, f'<line x1="-110" y1="0" x2="110" y2="0" stroke="{BRICK}" stroke-width="8" stroke-dasharray="14 10"/>', x, 900 - hs[k] - 40, 1, ts + 0.4 + k * 0.15, "grow")
    label(c, sh, W(c, "based on its finances.", t0) - 0.4, "A LIMIT PER CLUB, FROM ITS FINANCES", 960, 990, "tag", 32)


# 971.1 "And that limit covers more than wages. It also includes transfer amortisation, agent fees and other sporting costs."
def limit_covers(c, sh, t0, t1):
    bg(sh, "paper")
    items = (("more than wages.", "WAGES", "#C75D4D"), ("transfer amortisation,", "TRANSFER AMORTISATION", MUSTARD), ("agent fees", "AGENT FEES", "#7FA6A0"), ("other sporting", "OTHER SPORTING COSTS", "#9AA3A8"))
    for k, (w, txt, col) in enumerate(items):
        c.item(sh, f'<rect x="-360" y="-56" width="720" height="112" fill="{col}" {p.S}/>' + p._t(txt, 0, 16, 40, INK if col != "#C75D4D" else WHITE),
               960, 840 - k * 128, 1, W(c, w, t0) - 0.2, "drop")
    sh.add(f'<line x1="520" y1="250" x2="1400" y2="250" stroke="{BRICK}" stroke-width="10" stroke-dasharray="24 16"/>' + p._t("SQUAD-COST LIMIT", 960, 220, 40, BRICK))


# 979.4 "In September 2025, Real Madrid's squad-cost limit was around €761 million. Barcelona's was just €351 million."
def limits_2025(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    cal(c, sh, t0 + 0.05, "SEPTEMBER", "2025", 220, 200, 0.6, tab=INK2)
    tm = W(c, "around €761 million.", t0) - 0.3
    ink_bar(c, sh, 720, base, 761 * 0.8, MAD, tm, 260)
    c.item(sh, mad_crest(70), 720, base - 761 * 0.8 + 60, 1, tm + 0.4, "pop")
    c.handwrite(sh, tm + 0.4, "≈ €761m", 720, base - 761 * 0.8 - 40, 72, INK, anchor="middle")
    tb = W(c, "just €351 million.", t0) - 0.3
    ink_bar(c, sh, 1200, base, 351 * 0.8, BAR_R, tb, 260)
    c.item(sh, bar_crest(70), 1200, base - 351 * 0.8 + 60, 1, tb + 0.4, "pop")
    c.handwrite(sh, tb + 0.4, "€351m", 1200, base - 351 * 0.8 - 40, 72, INK, anchor="middle")
    label(c, sh, t0 + 0.2, "SQUAD-COST LIMIT", 1300, 140, "tag", 40)


# 990.7 "That's a difference of €410 million. It isn't a transfer budget, and it isn't what the clubs actually spend. But it shows how years of financial decisions can translate into very different possibilities on the pitch."
def diff_410(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    ink_bar(c, sh, 720, base, 761 * 0.8, MAD, None, 260)
    ink_bar(c, sh, 1200, base, 351 * 0.8, BAR_R, None, 260)
    td = W(c, "€410 million.", t0) - 0.3
    arrow = (f'<line x1="0" y1="0" x2="0" y2="{410 * 0.8:.0f}" stroke="{INK}" stroke-width="8" stroke-dasharray="16 12"/>'
             f'<path d="M-22 26 L0 -6 L22 26 Z M-22 {410 * 0.8 - 26:.0f} L0 {410 * 0.8 + 6:.0f} L22 {410 * 0.8 - 26:.0f} Z" fill="{INK}"/>')
    c.item(sh, arrow, 1380, base - 761 * 0.8, 1, td, "grow")
    c.handwrite(sh, td + 0.3, "€410m", 1560, base - 560, 84, INK, anchor="middle")
    tn = W(c, "It isn’t a transfer budget,", t0)
    c.item(sh, Y.signboard("NOT A BUDGET", 360, WHITE, BRICK, 40), 560, 160, 1, tn, "pop", rot=-3)
    c.item(sh, Y.signboard("NOT ACTUAL SPEND", 420, WHITE, BRICK, 40), 1360, 160, 1, W(c, "isn’t what the clubs", t0), "pop", rot=3)
    tp = W(c, "different possibilities", t0) - 0.4
    c.item(sh, f'<rect x="-230" y="-150" width="460" height="300" rx="20" fill="{CREAM}" {p.S}/>' + p.pitch_mini(380, 220), 960, 420, 1, tp, "pop")
    label(c, sh, tp + 0.3, "DIFFERENT POSSIBILITIES", 960, 620, "pill", 36)


# 1005.8 "And yet, on the 10th of May 2026, Barcelona beat Real Madrid 2-0 at the Camp Nou to win its second Spanish title in a row."
def clasico_title(c, sh, t0, t1):
    bg(sh, "night")
    c.item(sh, X.scoreboard(["BARCELONA 2", "REAL MADRID 0"], 760, 260), 960, 200, 0.85, W(c, "beat Real Madrid", t0) - 0.1, "pop")
    cal(c, sh, t0 + 0.1, "10 MAY", "2026", 260, 260, 0.6, tab=BAR_R)
    tw = W(c, "second Spanish title", t0) - 0.2
    for k in range(4):
        pl = player(c, sh, "barcelona", 520 + k * 300, 1030, 0.85, face=[1, -1][k % 2], pose="celebrate", mouth="grin", number=str([8, 19, 2, 21][k]), t0=t0, t1=t1, seed=160 + k)
        pl.jump(tw + 0.2 + k * 0.1, 50)
    c.item(sh, Y.trophy("big"), 960, 640, 0.7, tw, "drop")
    label(c, sh, tw + 0.4, "CHAMPIONS · AGAIN", 1600, 230, "pill", 40)


# 1015.8 "The club that began the season with less than half its rival's permitted squad costs ended it as champion."
def less_than_half(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="400" y1="{base}" x2="1300" y2="{base}" {p.S} stroke-width="6"/>')
    ink_bar(c, sh, 620, base, 761 * 0.8, MAD, None, 240)
    ink_bar(c, sh, 1060, base, 351 * 0.8, BAR_R, None, 240)
    label(c, sh, W(c, "less than half", t0), "LESS THAN HALF", 1060, base - 351 * 0.8 - 60, "red", 36)
    tc = W(c, "ended it as champion.", t0) - 0.5
    c.item(sh, Y.trophy("big"), 1060, base - 351 * 0.8 - 260, 0.6, tc, "drop")
    c.item(sh, bar_crest(110), 1580, 540, 1, tc + 0.2, "pop")


# 1023.0 "Madrid had gone two consecutive seasons without winning La Liga or the Champions League."
def madrid_two_seasons(c, sh, t0, t1):
    bg(sh, "paper")
    for k, yr in enumerate(("2024–25", "2025–26")):
        x = 640 + k * 640
        c.item(sh, f'<rect x="-240" y="-200" width="480" height="400" rx="20" fill="{CREAM}" {p.S}/>' + p._t(yr, 0, -130, 48, INK), x, 560, 1, t0 + 0.05 + k * 0.2, "pop")
        c.item(sh, badge("laliga", 50, "LALIGA"), x - 110, 580, 1, t0 + 0.3 + k * 0.2, "pop")
        c.item(sh, badge("ucl", 50, "UCL"), x + 110, 580, 1, t0 + 0.4 + k * 0.2, "pop")
        c.item(sh, p.stamp_x(120), x, 600, 1, W(c, "without winning", t0) + k * 0.25, "stamp")
    c.item(sh, mad_crest(90), 960, 200, 1, t0 + 0.1, "pop")


# 1028.3 "And a couple of months later, it announced record revenue of more than €1.2 billion and its 26th consecutive profitable financial year."
def record_revenue(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("RESULTS 2025–26", 3, 680, MAD), 760, 560, 1, t0 + 0.05, "up")
    tr = W(c, "record revenue", t0) - 0.1
    c.handwrite(sh, W(c, "more than €1.2 billion", t0) - 0.2, "€1.2bn+ revenue", 760, 560, 72, MONEY, anchor="middle", surface="cream")
    label(c, sh, tr, "RECORD", 760, 260, "pill", 40)
    t26 = W(c, "26th consecutive", t0) - 0.2
    c.item(sh, f'<circle r="130" fill="{MADG}" {p.S} stroke-width="8"/>' + p._t("26", 0, 30, 110, INK), 1460, 480, 1, t26, "pop")
    label(c, sh, t26 + 0.3, "PROFITABLE YEARS IN A ROW", 1460, 700, "tag", 32)


# 1038.6 "Barcelona's financial position continued to improve, too. By September 2026, its squad-cost limit had risen to around €583 million. Madrid's had reached €833 million."
def limits_2026(c, sh, t0, t1):
    bg(sh, "paper")
    base = 900
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    cal(c, sh, W(c, "By September 2026,", t0) - 0.1, "SEPTEMBER", "2026", 220, 200, 0.6, tab=INK2)
    tb = W(c, "around €583 million.", t0) - 0.3
    i = ink_bar(c, sh, 1200, base, 583 * 0.75, BAR_R, tb, 260)
    c.handwrite(sh, tb + 0.4, "≈ €583m", 1200, base - 583 * 0.75 - 40, 72, INK, anchor="middle")
    c.item(sh, bar_crest(70), 1200, base - 583 * 0.75 + 60, 1, tb + 0.4, "pop")
    tm = W(c, "€833 million.", t0) - 0.3
    ink_bar(c, sh, 720, base, 833 * 0.75, MAD, tm, 260)
    c.handwrite(sh, tm + 0.4, "€833m", 720, base - 833 * 0.75 - 40, 72, INK, anchor="middle")
    c.item(sh, mad_crest(70), 720, base - 833 * 0.75 + 60, 1, tm + 0.4, "pop")
    label(c, sh, W(c, "continued to improve,", t0) - 0.2, "IMPROVING", 1560, 300, "pill", 40)


# 1052.6 "The financial gap had narrowed considerably. But the sporting results had already told us something rather interesting."
def gap_narrowed(c, sh, t0, t1):
    bg(sh, "paper")
    base = 900
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    ink_bar(c, sh, 720, base, 833 * 0.75, MAD, None, 260)
    ink_bar(c, sh, 1200, base, 583 * 0.75, BAR_R, None, 260)
    tn = W(c, "narrowed considerably.", t0) - 0.5
    c.item(sh, f'<path d="M-60 0 L60 0 M-40 -30 L-70 0 L-40 30 M40 -30 L70 0 L40 30" fill="none" stroke="{INK}" stroke-width="10"/>', 960, base - 583 * 0.75 - 120, 1, tn, "pop")
    label(c, sh, tn + 0.2, "GAP NARROWED", 960, 160, "tag", 44)
    tr = W(c, "sporting results", t0) - 0.1
    c.item(sh, Y.trophy("big"), 1620, 560, 0.55, tr, "drop")


# 1060.0 "Funny how much of a football rivalry happens in places where there isn't a football in sight."
def no_football(c, sh, t0, t1):
    bg(sh, "wall")
    back, front = X.boardroom()
    sh.add(back if isinstance(back, str) else "".join(back))
    sh.add(front if isinstance(front, str) else "".join(front))
    c.item(sh, mad_crest(110), 1220, 330, 1, t0 + 0.1, "pop")
    c.item(sh, bar_crest(110), 1420, 330, 1, t0 + 0.2, "pop")
    tn = W(c, "isn’t a football", t0) - 0.2
    c.item(sh, p.football(50), 1500, 860, 1, tn, "pop")
    c.item(sh, p.stamp_x(110), 1500, 860, 1, tn + 0.4, "stamp")
    label(c, sh, t0 + 0.2, "WHERE THE RIVALRY HAPPENS", 960, 150, "tag", 40)


# 1065.6 "And by the way, if you enjoy exploring this side of the game, consider subscribing to Football Telly. There's a fascinating business behind almost everything we see on the pitch."
def mid_cta(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.4, HOST, face=1, t0=t0, t1=t1, seed=170)
    host.pose(t0 + 0.2, "wave").wave(t0 + 0.5, 3)
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 1650, 560, 0.85, W(c, "if you enjoy", t0) - 0.1, "pop")
    c.item(sh, p.football(60), 1650, 340, 1, W(c, "this side of the game,", t0) - 0.2, "pop")
    ts = W(c, "consider subscribing", t0)
    sub = (f'<rect x="-280" y="-80" width="560" height="160" rx="80" fill="{BRICK}" {p.S} stroke-width="8"/>' + p._t("SUBSCRIBE", 0, 30, 70, CREAM))
    si = c.item(sh, sub, 1300, 860, 1, ts - 0.2, "pop")
    c.tween(si, ts + 0.5, 0.16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + 0.5, "click")
    label(c, sh, W(c, "Football Telly.", t0) - 0.2, "FOOTBALL TELLY", 1300, 300, "pill", 54)
    tf = W(c, "fascinating business", t0) - 0.1
    c.item(sh, money_pile(3), 1720, 760, 0.6, tf, "pop")
