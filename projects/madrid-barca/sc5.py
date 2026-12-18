"""Part 9–10 — how Barcelona won anyway (La Masia, Flick), the commercial business and the 2025–26 numbers; the ending:
freedom, outside money, Pérez's proposal, and the clean slate."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import shopfront
from sc2 import ink_bar
from sc4 import camp_nou_site


# ================================================================ 1076.6 "But back to that championship. How did Barcelona begin the season with less than half Madrid's spending allowance and still finish above them?"
def back_to_title(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.trophy("big"), 960, 520, 0.9, t0 + 0.05, "drop")
    c.item(sh, bar_crest(90), 960, 780, 1, t0 + 0.3, "pop")
    th = W(c, "How did Barcelona", t0) - 0.1
    table = p.table([("1", "BARCELONA", "", BAR_R), ("2", "REAL MADRID", "", MADP)], hl=(0,), w=560)
    c.item(sh, table, 1480, 520, 1, th, "pop")
    c.item(sh, p.question(90), 440, 400, 1, th + 0.3, "pop")
    label(c, sh, W(c, "less than half", t0) - 0.1, "LESS THAN HALF THE ALLOWANCE", 600, 860, "red", 34)


# 1085.4 "Part of the answer lies in something Barcelona has been building for decades. La Masia."
def la_masia(c, sh, t0, t1):
    bg(sh, "sky")
    tm = W(c, "La Masia.", t0) - 0.3
    if not ph(c, sh, tm, "lamasia", "La Masia", 960, 500, 760, rot=-2, person=False):
        farm = (f'<rect x="-340" y="-300" width="680" height="300" fill="#E9D9C9" {p.S}/><path d="M-380 -300 L0 -460 L380 -300 Z" fill="{BRICK}" {p.S}/>'
                + "".join(f'<rect x="{x - 50}" y="-240" width="100" height="90" fill="#BFD8E0" {p.S} stroke-width="5"/>' for x in (-220, 0, 220)))
        c.item(sh, farm, 960, 900, 1, tm, "up")
    X_ = None
    label(c, sh, W(c, "for decades.", t0) - 0.3, "BUILT OVER DECADES", 960, 1000, "tag", 36)


# 1091.2 "Players like Lamine Yamal, Gavi and Pau Cubarsí came through the club's own system."
def masia_players(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (key, name, word, num) in enumerate((("yamal", "Lamine Yamal", "Lamine Yamal,", "19"), ("gavi", "Gavi", "Gavi", "6"), ("cubarsi", "Pau Cubarsí", "Pau Cubarsí", "5"))):
        x = 400 + k * 560
        tk = W(c, word, t0) - 0.2
        if not ph(c, sh, tk, key, name, x, 460, 440, rot=[-3, 2, -2][k], how="pop"):
            player(c, sh, "barcelona", x, 860, 1.1, face=0, number=num, t0=t0, t1=t1, seed=180 + k)
            label(c, sh, tk + 0.1, name.upper(), x, 960, "tag", 34)
    label(c, sh, W(c, "came through", t0) - 0.1, "THROUGH THE CLUB’S OWN SYSTEM", 960, 990, "pill", 36)


# 1097.4 "Homegrown players still cost money. They earn wages, and developing them isn't cheap."
def homegrown_cost(c, sh, t0, t1):
    bg(sh, "wall")
    pl = player(c, sh, "barcelona", 520, 1010, 1.2, face=1, number="19", mouth="grin", t0=t0, t1=t1, seed=183)
    c.item(sh, price_tag("WAGES", None, "#C75D4D", WHITE), 1200, 360, 1, W(c, "They earn wages,", t0) - 0.1, "pop", rot=-5)
    td = W(c, "developing them", t0) - 0.1
    for k, txt in enumerate(("COACHES", "PITCHES", "SCHOOLING")):
        c.item(sh, f'<rect x="-200" y="-50" width="400" height="100" rx="14" fill="{CREAM}" {p.S}/>' + p._t(txt, 0, 16, 40, INK), 1260, 540 + k * 130, 1, td + k * 0.15, "right")
    label(c, sh, t0 + 0.1, "STILL COST MONEY", 520, 260, "tag", 40)


# 1103.1 "But unlike a big signing, they don't usually come with a huge transfer fee that has to be amortised for years."
def no_big_fee(c, sh, t0, t1):
    bg(sh, "paper")
    pl = player(c, sh, "generic_a", 560, 1000, 1.1, face=1, number="9", t0=t0, t1=t1, seed=184, crest=None)
    c.item(sh, price_tag("€100m", 240, MUSTARD, INK), 560, 400, 1, W(c, "big signing,", t0) - 0.2, "pop", rot=-5)
    c.item(sh, Y.chain_ball("YEARS"), 900, 820, 0.7, W(c, "amortised for years.", t0) - 0.6, "drop")
    py = player(c, sh, "barcelona", 1400, 1000, 1.1, face=-1, number="19", mouth="grin", t0=t0, t1=t1, seed=185)
    c.item(sh, price_tag("NO BIG FEE", 280, MONEY, WHITE), 1400, 400, 1, W(c, "huge transfer fee", t0), "pop", rot=5)


# 1109.7 "That allowed Barcelona to build a title-winning team under Hansi Flick without buying equivalent stars on the open market."
def flick(c, sh, t0, t1):
    bg(sh, "paper")
    tf = W(c, "Hansi Flick", t0) - 0.2
    if not ph(c, sh, tf, "flick", "Hansi Flick", 560, 470, 500, rot=-3):
        char(c, sh, 560, 1000, 1.3, dict(hair="bald", hair_color="#B9B4A8", **C.casual("#22282C", "#22282C")), face=1, t0=t0, t1=t1, seed=186)
        label(c, sh, tf + 0.1, "HANSI FLICK", 560, 960, "tag", 36)
    c.item(sh, Y.trophy("big"), 1300, 420, 0.6, W(c, "title-winning team", t0) - 0.2, "drop")
    tm = W(c, "open market.", t0) - 0.5
    c.item(sh, Y.shopwindow(f'<g transform="translate(0 40)">{p.sparkle_star(50, MADG)}</g>', "OPEN MARKET"), 1360, 760, 0.6, tm - 0.3, "pop")
    c.item(sh, p.stamp_x(120), 1360, 740, 1, tm + 0.1, "stamp")


# 1117.3 "And that matters financially too. Winning can bring in more prize money, makes sponsors happier and gives a club breathing space while it repairs its finances."
def winning_pays(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.trophy("big"), 400, 600, 0.8, t0 + 0.05, "pop")
    items = (("more prize money,", "PRIZE MONEY", MONEY), ("sponsors happier", "HAPPIER SPONSORS", MUSTARD), ("breathing space", "BREATHING SPACE", SKY))
    for k, (w, txt, col) in enumerate(items):
        c.item(sh, f'<rect x="-320" y="-70" width="640" height="140" rx="22" fill="{col}" {p.S}/>' + p._t(txt, 0, 18, 46, INK if col != MONEY else WHITE),
               1200, 300 + k * 200, 1, W(c, w, t0) - 0.2, "right")
    label(c, sh, t0 + 0.2, "WINNING PAYS", 400, 900, "tag", 40)


# 1127.2 "But it doesn't fix a balance sheet by itself."
def not_fix(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.trophy("big"), 600, 560, 0.8, None)
    c.item(sh, ledger_card("BALANCE SHEET", 2, 480, "#E9D9C9"), 1320, 560, 1, t0 + 0.05, "pop")
    c.handwrite(sh, t0 + 0.6, "still negative", 1320, 600, 60, BRICK, anchor="middle", surface="cream")
    c.item(sh, f'<path d="M-50 0 L50 0 M0 -50" stroke="{INK}" stroke-width="14"/><path d="M-60 -20 L60 20 M-60 20 L60 -20" stroke="{BRICK}" stroke-width="14"/>', 960, 560, 1, t0 + 0.4, "pop")


# 1130.4 "Barcelona also remains an extraordinarily powerful commercial business."
def commercial(c, sh, t0, t1):
    bg(sh, "sky")
    shopfront(c, sh, None, "bar", 960, 900, 1.1, crest_t=t0, product=False)
    for k in range(6):
        sh_ = f'<path d="M-60 -70 L-20 -90 L20 -90 L60 -70 L80 -20 L50 -10 L50 70 L-50 70 L-50 -10 L-80 -20 Z" fill="{BAR_R}" {p.S} stroke-width="5"/>' + \
              "".join(f'<rect x="{x}" y="-88" width="14" height="158" fill="{BAR_B}"/>' for x in (-34, 0, 30))
        c.item(sh, sh_, 300 + (k % 3) * 150 + (k // 3) * 1000, 420 + (k % 2) * 160, 0.9, t0 + 0.1 + k * 0.08, "pop")
    label(c, sh, W(c, "extraordinarily powerful", t0) - 0.1, "A POWERFUL COMMERCIAL BUSINESS", 960, 130, "pill", 40)


# 1135.0 "It signed a new long-term kit deal with Nike, and it now runs much more of its own retail, online sales and licensing through a subsidiary called Barça Licensing & Merchandising."
def nike_blm(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("nike", 80, "NIKE"), 420, 300, 1, W(c, "with Nike,", t0) - 0.2, "pop")
    label(c, sh, W(c, "long-term kit deal", t0) - 0.1, "LONG-TERM KIT DEAL", 420, 470, "tag", 34)
    for k, (w, txt) in enumerate((("own retail,", "RETAIL"), ("online sales", "ONLINE SALES"), ("and licensing", "LICENSING"))):
        c.item(sh, f'<rect x="-170" y="-50" width="340" height="100" rx="14" fill="{CREAM}" {p.S}/>' + p._t(txt, 0, 16, 38, INK), 900 + k * 360, 420, 0.95, W(c, w, t0) - 0.2, "pop")
    tb = W(c, "Barça Licensing", t0) - 0.3
    c.item(sh, f'<rect x="-420" y="-90" width="840" height="180" rx="20" fill="{BAR_R}" {p.S}/>' + p._t("BARÇA LICENSING", 0, -12, 52, WHITE) + p._t("& MERCHANDISING", 0, 52, 44, WHITE),
           1300, 780, 1, tb, "up")
    c.item(sh, bar_crest(110), 560, 780, 1, tb + 0.2, "pop")


# 1147.4 "In fact, in one category, Barcelona is already ahead. According to UEFA's figures for 2025, Barcelona generated €277 million from its kit deal and merchandise. Madrid generated €231 million."
def kit_merch(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="400" y1="{base}" x2="1520" y2="{base}" {p.S} stroke-width="6"/>')
    c.item(sh, badge("uefa", 60, "UEFA"), 1600, 200, 1, W(c, "UEFA’s figures", t0) - 0.1, "pop")
    label(c, sh, W(c, "for 2025,", t0) - 0.1, "2025 · KIT & MERCHANDISE", 860, 160, "tag", 40)
    tb = W(c, "€277 million", t0) - 0.3
    ink_bar(c, sh, 720, base, 277 * 1.6, BAR_R, tb, 260)
    c.item(sh, bar_crest(70), 720, base - 277 * 1.6 + 60, 1, tb + 0.4, "pop")
    c.handwrite(sh, tb + 0.4, "€277m", 720, base - 277 * 1.6 - 40, 72, INK, anchor="middle")
    tm = W(c, "Madrid generated €231", t0) - 0.1
    ink_bar(c, sh, 1200, base, 231 * 1.6, MAD, tm, 260)
    c.item(sh, mad_crest(70), 1200, base - 231 * 1.6 + 60, 1, tm + 0.4, "pop")
    c.handwrite(sh, tm + 0.4, "€231m", 1200, base - 231 * 1.6 - 40, 72, INK, anchor="middle")
    label(c, sh, W(c, "already ahead.", t0) - 0.3, "BARÇA AHEAD", 1620, 520, "pill", 40)


# 1164.0 "In the twenty twenty-five to twenty-six season, Barcelona's ordinary revenue passed €1 billion for the first time, reaching €1.06 billion."
def barca_billion(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("SEASON 2025–26", 3, 700, "#E9D9C9"), 760, 560, 1, t0 + 0.05, "up")
    c.item(sh, bar_crest(90), 760, 250, 1, t0 + 0.2, "pop")
    tf = W(c, "for the first time,", t0) - 0.3
    c.item(sh, f'<circle r="120" fill="{MUSTARD}" {p.S} stroke-width="7"/>' + p._t("1ST", 0, 0, 70, INK) + p._t("TIME", 0, 56, 36, INK), 1460, 420, 1, tf, "pop")
    c.handwrite(sh, W(c, "€1.06 billion.", t0) - 0.2, "€1.06bn revenue", 760, 600, 76, MONEY, anchor="middle", surface="cream")
    label(c, sh, W(c, "passed €1 billion", t0), "PASSED €1BN", 1460, 680, "tag", 40)


# 1174.8 "Its EBITDA, a measure of earnings before interest, tax, depreciation and amortisation, was €140 million."
def ebitda(c, sh, t0, t1):
    bg(sh, "paper")
    c.text(sh, t0 + 0.05, "EBITDA", 960, 230, 110, INK, style="card")
    for k, (w, txt) in enumerate((("interest,", "INTEREST"), ("tax,", "TAX"), ("depreciation", "DEPRECIATION"), ("and amortisation,", "AMORTISATION"))):
        c.item(sh, f'<rect x="-190" y="-44" width="380" height="88" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t("− " + txt, 0, 14, 32, INK2), 300 + k * 440, 500, 1, W(c, w, t0) - 0.2, "pop")
    label(c, sh, W(c, "earnings before", t0) - 0.1, "EARNINGS BEFORE…", 960, 380, "plain", 40)
    c.handwrite(sh, W(c, "€140 million.", t0) - 0.2, "€140m", 960, 760, 120, MONEY, anchor="middle")


# 1183.6 "Its ordinary operations produced a profit of just €200,000. After accounting for extraordinary items and tax, the club recorded a net loss of €18 million."
def tiny_then_loss(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("SEASON 2025–26", 3, 760, "#E9D9C9"), 820, 560, 1, None)
    c.handwrite(sh, W(c, "just €200,000.", t0) - 0.3, "ordinary profit +€200,000", 820, 560, 60, MONEY, anchor="middle", surface="cream")
    te = W(c, "extraordinary items", t0) - 0.1
    for k, txt in enumerate(("EXTRAORDINARY ITEMS", "TAX")):
        c.item(sh, f'<rect x="-200" y="-44" width="400" height="88" rx="12" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 14, 30, BRICK), 1580, 420 + k * 120, 1, te + k * 0.2, "right")
    c.handwrite(sh, W(c, "net loss of €18", t0) - 0.2, "net loss −€18m", 820, 655, 64, BRICK, anchor="middle", surface="cream")


# 1196.2 "And back in the twenty twenty to twenty-one season, wages and transfer costs swallowed 98% of the club's revenue. Five years later, the reported sporting-cost ratio was just over half."
def ratio_98(c, sh, t0, t1):
    bg(sh, "paper")
    ta = W(c, "98%", t0) - 0.3
    c.item(sh, bar_crest(110), 960, 540, 1, t0 + 0.1, "pop")
    pie_slices(c, sh, 560, 540, 260, (0.98, 0.02), (BRICK, "#E9D9C9"), ta)
    label(c, sh, t0 + 0.1, "2020–21", 560, 200, "tag", 40)
    label(c, sh, ta + 0.4, "98% ON WAGES & TRANSFERS", 560, 880, "red", 34)
    tb = W(c, "just over half.", t0) - 0.4
    pie_slices(c, sh, 1360, 540, 260, (0.53, 0.47), ("#C75D4D", "#E9D9C9"), tb)
    label(c, sh, W(c, "Five years later,", t0), "FIVE YEARS LATER", 1360, 200, "tag", 40)
    label(c, sh, tb + 0.4, "JUST OVER HALF", 1360, 880, "pill", 36)


# 1209.1 "So the recovery is real. But it isn't finished. The club still has negative equity, large debts to repay, and a stadium to complete."
def recovery(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    curve = f'<path d="M300 {base - 60} C 600 {base - 20} 700 {base - 300} 1000 {base - 260} S 1300 {base - 500} 1500 {base - 520}" fill="none" stroke="{MONEY}" stroke-width="16" stroke-linecap="round" stroke-dasharray="1600" stroke-dashoffset="1600" id="rc{sh.i}"/>'
    sh.add(curve)
    c.draw_on(f"#rc{sh.i}", t0 + 0.1, 1.2, 1600)
    label(c, sh, t0 + 0.2, "RECOVERY: REAL", 600, 200, "pill", 44)
    tn = W(c, "it isn’t finished.", t0) - 0.3
    label(c, sh, tn, "NOT FINISHED", 1500, 200, "red", 44)
    for k, (w, txt) in enumerate((("negative equity,", "NEGATIVE EQUITY"), ("large debts", "DEBTS TO REPAY"), ("stadium to complete.", "A STADIUM TO FINISH"))):
        c.item(sh, f'<rect x="-230" y="-44" width="460" height="88" rx="12" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 14, 34, BRICK), 1560, 420 + k * 120, 1, W(c, w, t0) - 0.2, "right")


# 1218.6 "The question is whether Barcelona can turn its sporting and commercial strength into lasting freedom without selling off more of its future income."
def question_freedom(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.trophy("big"), 360, 560, 0.6, t0 + 0.05, "pop")
    c.item(sh, bar_crest(90), 560, 560, 1, t0 + 0.2, "pop")
    tf = W(c, "lasting freedom", t0) - 0.2
    c.item(sh, f'<path d="M0 0 L240 0" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M220 -30 L270 0 L220 30 Z" fill="{INK}"/>', 700, 560, 1, tf - 0.3, "grow")
    bird = f'<path d="M-120 0 Q -60 -80 0 -10 Q 60 -80 120 0 Q 60 -30 0 20 Q -60 -30 -120 0 Z" fill="{SKY}" {p.S}/>'
    c.item(sh, bird, 1160, 560, 1.2, tf, "pop")
    label(c, sh, tf + 0.2, "LASTING FREEDOM?", 1160, 740, "pill", 40)
    ts = W(c, "without selling off", t0) - 0.1
    c.item(sh, tv_screen(240, 140, f'<rect x="-120" y="-70" width="240" height="140" fill="#5C9A57"/>'), 1600, 400, 1, ts, "pop")
    c.item(sh, p.stamp_x(110), 1600, 400, 1, ts + 0.5, "stamp")
    label(c, sh, ts + 0.3, "NO MORE FUTURE INCOME SOLD", 1600, 940, "tag", 30)


# 1228.3 "Madrid has shown that a football club can break financial records even when it fails to win its two biggest trophies."
def madrid_shown(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mad_crest(110), 960, 200, 1, t0 + 0.05, "pop")
    base = 860
    ink_bar(c, sh, 560, base, 520, MAD, W(c, "break financial records", t0) - 0.3, 260)
    label(c, sh, W(c, "break financial records", t0), "RECORD REVENUE", 560, base + 60, "plain", 36)
    for k in range(2):
        c.item(sh, Y.trophy("big"), 1220 + k * 320, 600, 0.5, t0 + 0.4 + k * 0.1, "pop")
        c.item(sh, p.stamp_x(110), 1220 + k * 320, 600, 1, W(c, "fails to win", t0) + k * 0.2, "stamp")


# 1235.9 "Barcelona has shown that a football club can win trophies while still repairing its finances."
def barca_shown(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, bar_crest(110), 960, 200, 1, t0 + 0.05, "pop")
    for k in range(2):
        c.item(sh, Y.trophy("big"), 520 + k * 300, 600, 0.55, W(c, "win trophies", t0) - 0.2 + k * 0.15, "drop")
    c.item(sh, X.crane(480), 1400, 900, 0.8, W(c, "repairing its finances.", t0) - 0.5, "up")
    label(c, sh, W(c, "repairing", t0), "STILL REPAIRING", 1400, 990, "tag", 36)


# 1241.9 "Neither of those, on its own, tells you which club will be better placed ten years from now."
def ten_years(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mad_crest(110), 600, 440, 1, t0 + 0.05, "pop")
    c.item(sh, bar_crest(110), 1320, 440, 1, t0 + 0.15, "pop")
    c.item(sh, p.question(120), 960, 440, 1, t0 + 0.4, "pop")
    cal(c, sh, W(c, "ten years from now.", t0) - 0.5, "IN TEN YEARS", "2036", 960, 790, 0.8, tab=INK2)


# 1247.3 "Because both clubs face the same problem. Their rivals are richer than ever, stadiums cost billions, and the pressure to spend never goes away."
def same_problem(c, sh, t0, t1):
    bg(sh, "paper")
    items = (("rivals are richer", "RICHER RIVALS", BILLIONAIRE), ("stadiums cost billions,", "STADIUMS COST BILLIONS", None), ("pressure to spend", "PRESSURE TO SPEND", None))
    for k, (w, txt, look) in enumerate(items):
        tk = W(c, w, t0) - 0.2
        x = 360 + k * 600
        if k == 0:
            char(c, sh, x, 900, 0.95, BILLIONAIRE, face=1, pose="cross", mouth="grin", t0=t0, t1=t1, seed=190).enter(tk, "up", 0.5, dist=500)
        elif k == 1:
            c.item(sh, Y.new_stadium(460, "#2E4766", None), x, 860, 1, tk, "up")
        else:
            c.item(sh, money_pile(5), x, 860, 0.9, tk, "drop")
        label(c, sh, tk + 0.2, txt, x, 980, "tag", 30)
    label(c, sh, t0 + 0.1, "THE SAME PROBLEM", 960, 160, "red", 46)


# 1257.1 "In November 2025, Pérez proposed a new structure for Madrid, which could allow an outside investor to buy a small minority stake in a corporate entity associated with the club, with the members keeping control and having the final say in a referendum."
def perez_proposal(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "perez_bernabeu", "Florentino Pérez", 400, 440, 440, rot=-3, pick=1, frac=0.22):
        char(c, sh, 400, 1000, 1.2, PEREZ, face=1, t0=t0, t1=t1, seed=191)
    cal(c, sh, t0 + 0.2, "NOVEMBER", "2025", 400, 900, 0.6, tab=MADP)
    tn = W(c, "a new structure", t0) - 0.2
    club = f'<rect x="-200" y="-90" width="400" height="180" rx="16" fill="{MAD}" {p.S}/>' + p._t("MEMBERS", 0, 16, 44, INK)
    c.item(sh, club, 1260, 260, 1, tn, "pop")
    ent = f'<rect x="-220" y="-90" width="440" height="180" rx="16" fill="{CREAM}" {p.S}/>' + p._t("CORPORATE ENTITY", 0, 14, 36, INK)
    c.item(sh, f'<line x1="0" y1="0" x2="0" y2="110" {p.S} stroke-width="8"/>', 1260, 350, 1, tn + 0.3, "grow")
    c.item(sh, ent, 1260, 560, 1, tn + 0.4, "pop")
    ti = W(c, "outside investor", t0) - 0.2
    inv = char(c, sh, 1760, 1010, 0.9, INVESTOR, face=-1, pose="hold", t0=t0, t1=t1, seed=192)
    inv.enter(ti, "right", 0.5, dist=500)
    c.item(sh, f'<rect x="-90" y="-40" width="180" height="80" rx="10" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p._t("SMALL STAKE", 0, 12, 24, INK), 1580, 780, 1, W(c, "small minority stake", t0) - 0.2, "pop")
    tr = W(c, "in a referendum.", t0) - 0.5
    box = f'<rect x="-110" y="-80" width="220" height="160" rx="12" fill="{WHITE}" {p.S}/><rect x="-60" y="-90" width="120" height="14" rx="6" fill="{INK}"/>' + p._t("VOTE", 0, 20, 44, INK)
    c.item(sh, box, 1000, 850, 1, tr, "pop")
    label(c, sh, W(c, "members keeping control", t0) - 0.1, "MEMBERS KEEP CONTROL", 1260, 120, "tag", 34)


# 1274.0 "A year later, he told members that Real Madrid is not for sale and never will be, and that any reform would reinforce the members' ownership of the club."
def not_for_sale(c, sh, t0, t1):
    bg(sh, "wall")
    pz = char(c, sh, 520, 1010, 1.35, PEREZ, face=1, pose="point", mouth="o", t0=t0, t1=t1, seed=193)
    c.item(sh, Y.signboard("NOT FOR SALE", 520, BRICK, WHITE, 60), 1260, 380, 1, W(c, "not for sale", t0) - 0.2, "stamp", rot=-4, sfx="stamp")
    label(c, sh, W(c, "never will be,", t0) - 0.2, "“AND NEVER WILL BE”", 1260, 560, "plain", 46)
    tr = W(c, "reinforce the members’", t0) - 0.2
    for k in range(4):
        m = char(c, sh, 1060 + k * 150, 1010, 0.75, [SOCIO_M, SOCIO_M2][k % 2], face=-1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=194 + k)
        m.enter(tr + k * 0.1, "up", 0.45, dist=400)
    cal(c, sh, t0 + 0.1, "A YEAR LATER", "2026", 1700, 180, 0.55, tab=MADP)


# 1284.1 "That's the real question for both clubs. How do you raise enough outside money to compete, without giving away what makes you different?"
def real_question(c, sh, t0, t1):
    bg(sh, "paper")
    tq = W(c, "How do you raise", t0) - 0.2
    c.item(sh, Y.scale(f'<g transform="translate(0 -30)">{money_pile(2)}</g>',
                       f'<g transform="translate(-40 -50)">{mad_crest(70)}<g transform="translate(80 0)">{bar_crest(70)}</g></g>', -4),
           960, 900, 1.1, tq, "pop")
    label(c, sh, tq + 0.3, "OUTSIDE MONEY", 630, 700, "pill", 34)
    label(c, sh, W(c, "without giving away", t0) - 0.1, "WHAT MAKES YOU DIFFERENT", 1290, 700, "tag", 30)
    label(c, sh, t0 + 0.1, "THE REAL QUESTION", 960, 140, "tag", 44)


# 1292.6 "Real Madrid and Barcelona will always be measured against each other in goals, trophies and the scoreline of El Clásico."
def measured(c, sh, t0, t1):
    bg(sh, "night")
    c.item(sh, X.scoreboard(["EL CLÁSICO", "REAL MADRID — BARCELONA"], 900, 260), 960, 260, 1, W(c, "El Clásico.", t0) - 0.6, "pop")
    for k, (w, txt) in enumerate((("in goals,", "GOALS"), ("trophies", "TROPHIES"))):
        c.item(sh, f'<rect x="-170" y="-50" width="340" height="100" rx="16" fill="{CREAM}" {p.S}/>' + p._t(txt, 0, 16, 44, INK), 560 + k * 800, 640, 1, W(c, w, t0) - 0.2, "pop")
    player(c, sh, "realmadrid_c", 760, 1010, 0.9, face=1, pose="point", number="9", t0=t0, t1=t1, seed=200)
    player(c, sh, "barcelona", 1160, 1010, 0.9, face=-1, pose="point", number="19", t0=t0, t1=t1, seed=201)


# 1300.5 "But behind all of that is another competition. One that takes place in boardrooms, financial reports, commercial negotiations and decisions that might not reveal their consequences for another ten years."
def another_competition(c, sh, t0, t1):
    back, front = X.boardroom()
    sh.surface = "wall"
    sh.add(back)
    a = char(c, sh, 620, 1010, 1.1, PEREZ, face=1, pose="present", t0=t0, t1=t1, seed=202)
    b = char(c, sh, 1300, 1010, 1.1, LAPORTA, face=-1, pose="present", t0=t0, t1=t1, seed=203)
    sh.add(front)
    items = (("financial reports,", "REPORTS"), ("commercial negotiations", "NEGOTIATIONS"), ("decisions that might", "DECISIONS"))
    for k, (w, txt) in enumerate(items):
        c.item(sh, f'<rect x="-170" y="-44" width="340" height="88" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(txt, 0, 14, 34, INK), 480 + k * 480, 200, 1, W(c, w, t0) - 0.2, "drop")
    label(c, sh, W(c, "another competition.", t0) - 0.4, "ANOTHER COMPETITION", 960, 360, "pill", 44)


# 1313.6 "Madrid's greatest business achievement isn't simply that it makes more money than Barcelona. It's that years of financial decisions have given it more freedom over what to do with that money."
def madrid_freedom(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mad_crest(110), 400, 300, 1, t0 + 0.05, "pop")
    c.item(sh, money_pile(6), 400, 720, 1, t0 + 0.2, "pop")
    c.strike(sh, W(c, "isn’t simply", t0) + 0.5, 400, 720, 320)
    tf = W(c, "more freedom", t0) - 0.2
    for k, txt in enumerate(("SPEND", "BUILD", "WAIT", "SAY NO")):
        c.item(sh, f'<rect x="-170" y="-50" width="340" height="100" rx="16" fill="{[MONEY, SKY, MUSTARD, MADG][k]}" {p.S}/>' + p._t(txt, 0, 16, 44, INK if k else WHITE),
               1080 + (k % 2) * 420, 420 + (k // 2) * 180, 1, tf + k * 0.15, "pop")
    label(c, sh, tf + 0.2, "MORE FREEDOM", 1290, 780, "tag", 46)


# 1324.6 "Barcelona, meanwhile, is discovering how expensive that freedom can be to recover once you've lost it."
def barca_recover(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, bar_crest(110), 400, 300, 1, t0 + 0.05, "pop")
    bird = f'<path d="M-120 0 Q -60 -80 0 -10 Q 60 -80 120 0 Q 60 -30 0 20 Q -60 -30 -120 0 Z" fill="{SKY}" {p.S}/>'
    cage = f'<rect x="-200" y="-260" width="400" height="400" rx="30" fill="none" {p.S} stroke-width="8"/>' + "".join(
        f'<line x1="{x}" y1="-260" x2="{x}" y2="140" {p.S} stroke-width="6"/>' for x in range(-150, 200, 75))
    c.item(sh, bird, 1100, 520, 1, t0 + 0.1, "pop")
    c.item(sh, cage, 1100, 560, 1, t0 + 0.2, "drop")
    te = W(c, "how expensive", t0) - 0.1
    c.item(sh, price_tag("€€€€", 220, BRICK, WHITE), 1500, 300, 1, te, "pop", rot=8)
    label(c, sh, W(c, "once you’ve lost it.", t0) - 0.4, "EXPENSIVE TO RECOVER", 1100, 900, "red", 40)


# 1331.5 "And perhaps that's the most interesting difference between these two clubs."
def most_interesting(c, sh, t0, t1):
    bg(sh, "sky")
    shopfront(c, sh, None, "mad", 560, 900, 0.95, crest_t=t0, product=False)
    shopfront(c, sh, None, "bar", 1360, 900, 0.95, crest_t=t0, product=False)
    c.item(sh, p.vs_badge(80), 960, 600, 1, t0 + 0.3, "pop")


# 1335.8 "On the football pitch, every season begins with a clean slate. In business, it never does."
def clean_slate(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.pitch_mini(700, 420), 560, 520, 1, t0 + 0.05, "pop")
    c.item(sh, X.scoreboard(["0 — 0"], 420, 160), 560, 200, 1, W(c, "clean slate.", t0) - 0.4, "pop")
    label(c, sh, W(c, "clean slate.", t0) - 0.2, "CLEAN SLATE", 560, 860, "pill", 44)
    tb = W(c, "In business,", t0) - 0.1
    c.item(sh, Y.ledger(9, 0, 460), 1380, 540, 1, tb, "up")
    c.handwrite(sh, W(c, "never does.", t0) - 0.2, "carried forward", 1420, 880, 56, BRICK, anchor="middle")
