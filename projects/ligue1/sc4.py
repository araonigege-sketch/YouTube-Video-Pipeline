"""Parts 8–10 — running your own channel, the summer gap and the World Cup rights, de Tavernost at the Senate, Deloitte's
−15%; the 2026 auction (Disney v beIN, €1.5bn over five seasons), the overlapping interests; Spain's CVC deal, and
the ending: a 99-year company, and 13% that doesn't expire."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import match_card, KITCOLS
from sc2 import contract, virus
from sc3 import person_icon, hq_box


def board_table(w=900, seats=5, col=WOOD):
    return (f'<rect x="{-w / 2}" y="-20" width="{w}" height="40" rx="8" fill="{col}" {p.S}/>'
            f'<rect x="{-w / 2 + 30}" y="20" width="{w - 60}" height="130" fill="#8E6A48" {p.S}/>')


def circle_label(r, col, txt, op=".55"):
    return f'<circle r="{r}" fill="{col}" fill-opacity="{op}" {p.S} stroke-width="6"/>' + p._t(txt, 0, 14, 40, INK)


def cloud(w=520, col=WHITE):
    return (f'<ellipse cx="0" cy="0" rx="{w * .5}" ry="{w * .2}" fill="{col}" {p.S}/><ellipse cx="{-w * .28}" cy="{-w * .08}" rx="{w * .22}" ry="{w * .18}" fill="{col}" {p.S}/>'
            f'<ellipse cx="{w * .18}" cy="{-w * .12}" rx="{w * .26}" ry="{w * .2}" fill="{col}" {p.S}/>')


# ================================================================ PART 8
# "Now, those French forecasts improved as Ligue 1 Plus attracted more subscribers."
def forecasts_improved(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, dossier("FORECAST", MUSTARD, 380, 260), 420, 360, 1, t0 + 0.05, "drop")
    c.item(sh, arrow(420, 760, 420, 540, MONEY, 18), 0, 0, 1, W(c, "forecasts improved", t0) - 0.1, "fade")
    c.item(sh, plate("l1plus", 60), 1300, 240, 1, t0 + 0.2, "pop")
    ts = W(c, "more subscribers.", t0) - 0.5
    for k in range(12):
        c.item(sh, person_icon([SKY, MUSTARD, "#7FA6A0"][k % 3]), 1060 + (k % 6) * 100, 520 + (k // 6) * 130, 1.1, ts + k * 0.05, "pop")


# "But running your own broadcasting service also means paying for production, technology, marketing and everything else that a television network needs."
def own_costs(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tvset(plate("l1plus", 60), 460, 280), 960, 520, 1, t0 + 0.05, "pop")
    for k, (w, txt) in enumerate((("for production,", "PRODUCTION"), ("technology,", "TECHNOLOGY"), ("marketing", "MARKETING"), ("and everything else", "EVERYTHING ELSE"))):
        x, y = [(380, 260), (1540, 260), (380, 820), (1540, 820)][k]
        c.item(sh, price_tag(txt, None, [MUSTARD, SKY, "#7FA6A0", BRICK][k], INK if k < 3 else WHITE), x, y, 0.9, W(c, w, t0) - 0.2, "pop", rot=(k % 2 * 2 - 1) * 4)
    c.item(sh, money_pile(4), 960, 900, 0.6, W(c, "network needs.", t0) - 0.3, "pop")


# "And unlike an established broadcaster, a dedicated football service faces another interesting problem."
def another_problem(c, sh, t0, t1):
    bg(sh, "wall")
    inner = "".join(f'<rect x="{-190 + (k % 3) * 130}" y="{-100 + (k // 3) * 110}" width="110" height="90" rx="8" fill="{col}" {p.S} stroke-width="3"/>'
                    for k, col in enumerate((SKY, MUSTARD, "#7FA6A0", BRICK, "#6FA36A", "#D9CBAA")))
    c.item(sh, tvset(inner, 440, 260), 500, 520, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "FILMS · NEWS · SHOWS · SPORT", 500, 820, "tag", 32)
    tf = W(c, "a dedicated football", t0) - 0.2
    c.item(sh, tvset(pitch_tv(440, 260), 440, 260), 1420, 520, 1, tf, "pop")
    label(c, sh, tf + 0.2, "FOOTBALL ONLY", 1420, 820, "tag", 32)
    c.item(sh, p.question(90), 1420, 220, 1, W(c, "interesting problem.", t0) - 0.4, "pop")


# "What happens when the football stops?"
def football_stops(c, sh, t0, t1):
    bg(sh, "sky", sky="#F2E3B3")
    c.item(sh, f'<circle r="110" fill="{MUSTARD}" {p.S} stroke-width="6"/>', 1600, 220, 1, None)
    c.item(sh, tvset(p._t("NO MATCHES", 0, 14, 44, INK2), 460, 280), 760, 520, 1, None)
    i = c.item(sh, p.football(60), 1180, 960, 1, t0 + 0.05, "pop")
    c.tween(i, t0 + 0.1, 1.2, "translate(0 0) scale(1)", "translate(-180 0) scale(1)", "power3.out")
    label(c, sh, t0 + 0.3, "SUMMER", 1600, 420, "pill", 40)


# "To give supporters a reason to remain subscribed over the summer, Ligue 1 Plus began negotiating with FIFA for the rights to the 2026 World Cup."
def wc_talks(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, couch(520), 420, 960, 0.8, None)
    char(c, sh, 420, 1010, 0.85, FR_FAN, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=500)
    label(c, sh, W(c, "remain subscribed", t0) - 0.2, "STAY SUBSCRIBED", 420, 520, "tag", 34)
    tn = W(c, "began negotiating with", t0) - 0.2
    c.item(sh, plate("l1plus", 54), 960, 250, 1, tn, "pop")
    c.item(sh, p.handshake_burst(), 1200, 250, 1, tn + 0.4, "pop")
    c.item(sh, badge("fifa", 70, "FIFA"), 1460, 250, 1, W(c, "with FIFA", t0) - 0.1, "pop")
    tw = W(c, "the 2026 World Cup.", t0) - 0.4
    c.item(sh, Y.trophy("big", MUSTARD), 1200, 860, 0.8, tw, "drop")
    cal(c, sh, tw + 0.2, "WORLD CUP", "2026", 1620, 640, 0.65, tab=INK2)


# "By January, the two sides had developed a proposed agreement covering every match of the tournament, with the most prominent matches also available on free television."
def proposed(c, sh, t0, t1):
    bg(sh, "desk")
    cal(c, sh, t0 + 0.05, "BY", "JANUARY", 260, 230, 0.65, tab=INK2)
    tp = W(c, "a proposed agreement", t0) - 0.3
    c.item(sh, contract("PROPOSED DEAL", 420, 520), 760, 560, 1, tp, "pop")
    label(c, sh, W(c, "every match", t0) - 0.2, "EVERY MATCH", 760, 860, "pill", 40)
    tf = W(c, "free television.", t0) - 0.4
    c.item(sh, tvset(pitch_tv(300, 180), 300, 180), 1460, 520, 1, tf, "pop")
    label(c, sh, tf + 0.2, "BIG MATCHES FREE-TO-AIR", 1460, 800, "tag", 32)


# "But FIFA's board never approved the agreement. Instead, the pay-TV rights went to beIN."
def fifa_board(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("fifa", 60, "FIFA"), 600, 180, 1, None)
    for k in range(4):
        char(c, sh, 360 + k * 160, 900, 0.7, [SENATOR, CLUB_PRES, CLUB_PRES2, SENATOR][k], face=0, pose="cross", mouth="flat", t0=t0, t1=t1, seed=510 + k)
    c.item(sh, f'<rect x="-400" y="0" width="800" height="200" fill="{WOOD}" {p.S}/>', 600, 760, 1, None)
    c.item(sh, contract("THE DEAL", 220, 260), 600, 430, 1, None)
    c.item(sh, Y.signboard("NOT APPROVED", 380, WHITE, BRICK, 42), 600, 430, 1, W(c, "never approved", t0) - 0.2, "stamp", sfx="thud")
    ti = W(c, "the pay-TV rights", t0) - 0.3
    c.item(sh, Y.trophy("big", MUSTARD), 1420, 560, 0.6, ti, "pop")
    c.item(sh, plate("bein", 70), 1420, 860, 1, W(c, "went to beIN.", t0) - 0.3, "pop")


# "Nicolas de Tavernost, the executive who had overseen the launch of Ligue 1 Plus, subsequently announced his departure."
def tavernost_leaves(c, sh, t0, t1):
    bg(sh, "wall")
    tn = t0 + 0.05
    got = ph(c, sh, tn, "tavernost", "NICOLAS DE TAVERNOST", 600, 520, 440, rot=-2)
    if got is None:
        tv = char(c, sh, 600, 1010, 1.2, TAVERNOST, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=520)
        label(c, sh, tn, "NICOLAS DE TAVERNOST", 600, 330, "tag", 36)
    c.item(sh, plate("l1plus", 54), 1300, 260, 1, W(c, "the launch of", t0) - 0.2, "pop")
    label(c, sh, W(c, "the launch of", t0), "RAN THE LAUNCH", 1300, 380, "pill", 34)
    td = W(c, "announced his departure.", t0) - 0.4
    c.item(sh, door(260, 460, INK2, "EXIT"), 1400, 1010, 1, td, "up")


# "In testimony before the French Senate, he questioned the way the negotiations had ended and raised concerns about the competing interests involved."
def tavernost_senate(c, sh, t0, t1):
    bg(sh, "paper")
    sh.add(senate_hall())
    look = TAVERNOST
    tv = char(c, sh, 960, 1010, 1.1, look, face=0, pose="present", mouth="flat", t0=t0, t1=t1, seed=521)
    label(c, sh, t0 + 0.1, "DE TAVERNOST · FRENCH SENATE", 960, 140, "pill", 38)
    tq = W(c, "questioned the way", t0) - 0.2
    c.item(sh, p.question(90), 1360, 440, 1, tq, "pop")
    tc = W(c, "competing interests", t0) - 0.3
    c.item(sh, circle_label(110, BEIN_P, "", ".35"), 1420, 640, 1, tc, "pop")
    c.item(sh, circle_label(110, "#1E2F5C", "", ".35"), 1560, 640, 1, tc + 0.15, "pop")
    label(c, sh, tc + 0.4, "COMPETING INTERESTS", 1490, 820, "red", 34)


# "That doesn't establish that beIN acted improperly. Broadcasters competing for valuable television rights is, after all, perfectly normal."
def not_improper(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("bein", 70), 480, 220, 1, t0 + 0.05, "pop")
    c.item(sh, Y.signboard("IMPROPER?", 360, WHITE, BRICK, 50), 480, 470, 1, W(c, "acted improperly.", t0) - 0.3, "pop")
    c.item(sh, Y.signboard("NOT ESTABLISHED", 420, WHITE, INK, 40), 480, 650, 1, W(c, "doesn’t establish", t0) + 0.1, "pop")
    tb = W(c, "Broadcasters competing", t0) - 0.2
    for k, look in enumerate((BEIN_EXEC, DISNEY_EXEC, CANAL_EXEC)):
        char(c, sh, 1180 + k * 230, 1010, 0.85, look, face=-1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=530 + k).enter(tb + k * 0.12, "pop")
    tn = W(c, "perfectly normal.", t0) - 0.4
    c.item(sh, p.tick(120), 1410, 320, 1, tn, "pop")
    label(c, sh, tn + 0.2, "NORMAL", 1410, 160, "tag", 40)


# "But it does illustrate the peculiar position French football finds itself in when one of its most important commercial partners is led by the president of its wealthiest club."
def peculiar(c, sh, t0, t1):
    bg(sh, "wall")
    label(c, sh, W(c, "the peculiar position", t0) - 0.2, "A PECULIAR POSITION", 960, 120, "pill", 44)
    char(c, sh, 1700, 1010, 0.9, LEAGUE_EXEC, face=-1, pose="think", mouth="flat", t0=t0, t1=t1, seed=560)
    c.item(sh, badge("ligue1", 60, "LIGUE 1"), 1700, 560, 1, t0 + 0.2, "pop")
    tc = W(c, "most important commercial", t0) - 0.3
    c.item(sh, circle_label(230, BEIN_P, "", ".25"), 760, 560, 1, tc, "pop")
    c.item(sh, plate("bein", 56), 640, 380, 1, tc + 0.2, "pop")
    tw = W(c, "its wealthiest club.", t0) - 0.5
    c.item(sh, circle_label(230, "#1E2F5C", "", ".25"), 1160, 560, 1, tw, "pop")
    c.item(sh, f'<rect x="-70" y="-70" width="140" height="140" rx="16" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 110, "PSG"), 1300, 380, 1, tw + 0.2, "pop")
    ph(c, sh, W(c, "is led by", t0) - 0.2, "khelaifi", "AL-KHELAÏFI", 960, 640, 340, rot=-2)


# "And all this uncertainty was having a measurable effect on the clubs themselves."
def uncertainty(c, sh, t0, t1):
    bg(sh, "sky", sky="#C9D3D2")
    for k in range(4):
        char(c, sh, 420 + k * 360, 1010, 0.95, [CLUB_PRES, CLUB_PRES2][k % 2], face=0, pose="think", mouth="frown", t0=t0, t1=t1, seed=540 + k)
    for k in range(5):
        c.item(sh, p.question(70), 300 + k * 330, 240 + (k % 2) * 80, 1, t0 + 0.2 + k * 0.1, "pop")
    label(c, sh, W(c, "measurable effect", t0) - 0.2, "A MEASURABLE EFFECT", 960, 440, "tag", 40)


# "According to Deloitte, Ligue 1 club revenues fell by 15% in the twenty twenty-four to twenty-five season, from around €2.6 billion to €2.2 billion."
def deloitte_15(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("deloitte", 50, "DELOITTE"), 300, 160, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.3, "LIGUE 1 CLUB REVENUES", 1000, 120, "pill", 42)
    base = 880
    sh.add(f'<line x1="560" y1="{base}" x2="1500" y2="{base}" {p.S} stroke-width="6"/>')
    ta = W(c, "around €2.6 billion", t0) - 0.3
    bar_grow(c, sh, 780, base, 240, 600, "#7FA6A0", ta)
    c.handwrite(sh, ta + 0.5, "€2.6bn", 780, base - 640, 72, INK, anchor="middle")
    label(c, sh, ta, "2023–24", 780, base + 60, "plain", 34)
    tb = W(c, "to €2.2 billion.", t0) - 0.3
    bar_grow(c, sh, 1220, base, 240, 508, BRICK, tb)
    c.handwrite(sh, tb + 0.5, "€2.2bn", 1220, base - 548, 72, BRICK, anchor="middle")
    label(c, sh, tb, "2024–25", 1220, base + 60, "plain", 34)
    c.item(sh, price_tag("−15%", 200, BRICK, WHITE), 1660, 400, 1, W(c, "fell by 15%", t0) - 0.1, "pop", rot=-8)
    c.item(sh, badge("ligue1", 70, "LIGUE 1"), 300, 340, 1, t0 + 0.2, "pop")


# "It was the only one of Europe's five biggest leagues to record a decline."
def only_decline(c, sh, t0, t1):
    bg(sh, "paper")
    for k, n in enumerate(FIVE):
        x = 260 + k * 350
        c.item(sh, badge(n, 80, n.upper()), x, 380, 1, t0 + 0.05 + k * 0.08, "pop")
        up = n != "ligue1"
        c.item(sh, arrow(x, 720 if up else 560, x, 560 if up else 760, MONEY if up else BRICK, 18), 0, 0, 1, t0 + 0.5 + k * 0.1, "fade")
    label(c, sh, W(c, "record a decline.", t0) - 0.3, "THE ONLY DECLINE", 1660, 880, "red", 40)


# "And when clubs lose that much income, keeping their best players becomes considerably more difficult. Selling them can become a financial necessity."
def sell_players(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.shopwindow("", "TRANSFER MARKET"), 960, 900, 1, None)
    tk = W(c, "keeping their best", t0) - 0.2
    for k in range(3):
        pl = char(c, sh, 720 + k * 240, 900, 0.75, C.player(["generic_a", "generic_b", "france"][k], str([9, 10, 7][k])), face=0, pose="rest",
                  mouth="smile", t0=t0, t1=t1, seed=550 + k)
    ts = W(c, "Selling them", t0) - 0.2
    for k in range(3):
        c.item(sh, price_tag("FOR SALE", None, MUSTARD, INK), 720 + k * 240, 380, 0.6, ts + k * 0.12, "pop", rot=-8)
    label(c, sh, W(c, "financial necessity.", t0) - 0.4, "A FINANCIAL NECESSITY", 960, 150, "red", 42)


# ================================================================ PART 9
# "So, in November 2026, French football went back to the market, offering the broadcasting rights for another five seasons, beginning in 2027."
def market_2026(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "NOVEMBER", "2026", 280, 230, 0.75, tab=LFP_B)
    a = char(c, sh, 760, 1010, 1.1, LEAGUE_EXEC, face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=600)
    label(c, sh, W(c, "back to the market,", t0) - 0.3, "BACK TO THE MARKET", 960, 120, "pill", 44)
    tf = W(c, "another five seasons,", t0) - 0.3
    for k in range(5):
        c.item(sh, year_card(f"{27 + k}–{28 + k}", 200, 150, LFP_B).replace(">YEAR<", ">SEASON<"), 1100 + (k % 3) * 250, 360 + (k // 3) * 200, 1, tf + k * 0.12, "pop")
    label(c, sh, W(c, "beginning in 2027.", t0) - 0.3, "FROM 2027", 1350, 820, "tag", 38)


# "Two serious bidders emerged: Disney Plus and beIN Sports."
def two_bidders(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "Disney Plus", t0) - 0.3
    d = char(c, sh, 620, 1010, 1.2, DISNEY_EXEC, face=1, pose="holdup", mouth="smile", t0=t0, t1=t1, seed=610)
    d.enter(td, "left", 0.5, dist=700)
    c.item(sh, plate("disney", 64), 620, 320, 1, td + 0.2, "pop")
    tb = W(c, "and beIN Sports.", t0) - 0.3
    b = char(c, sh, 1300, 1010, 1.2, BEIN_EXEC, face=-1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=611)
    b.enter(tb, "right", 0.5, dist=700)
    c.item(sh, plate("bein", 64), 1300, 320, 1, tb + 0.2, "pop")
    label(c, sh, t0 + 0.1, "TWO SERIOUS BIDDERS", 960, 120, "pill", 44)


# "Neither initially offered what the league was reportedly hoping to receive, and negotiations continued into December."
def not_enough(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="400" y1="{base}" x2="1300" y2="{base}" {p.S} stroke-width="6"/>')
    sh.add(f'<line x1="400" y1="{base - 560}" x2="1300" y2="{base - 560}" stroke="{BRICK}" stroke-width="8" stroke-dasharray="20 14"/>')
    label(c, sh, W(c, "hoping to receive,", t0) - 0.3, "WHAT THE LEAGUE HOPED FOR", 850, base - 620, "red", 34)
    for k, (key, h) in enumerate((("disney", 300), ("bein", 380))):
        bar_grow(c, sh, 640 + k * 420, base, 220, h, [DISNEY_N, BEIN_P][k], t0 + 0.2 + k * 0.3)
        c.item(sh, plate(key, 40), 640 + k * 420, base + 70, 1, t0 + 0.2 + k * 0.3, "pop")
    tdc = W(c, "continued into December.", t0) - 0.4
    cal(c, sh, tdc, "INTO", "DECEMBER", 1620, 520, 0.75, tab=INK2)


# "Eventually, beIN won with a guaranteed minimum of €1.5 billion over five seasons. An average of €300 million a year."
def bein_wins(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("bein", 80), 960, 160, 1, t0 + 0.05, "pop")
    c.item(sh, Y.trophy("big", MUSTARD), 300, 760, 0.7, W(c, "beIN won", t0) - 0.1, "drop")
    tg = W(c, "a guaranteed minimum", t0) - 0.2
    c.handwrite(sh, W(c, "of €1.5 billion", t0) - 0.2, "€1.5bn", 760, 460, 110, MONEY, anchor="middle")
    label(c, sh, tg, "GUARANTEED MINIMUM", 760, 300, "tag", 36)
    tf = W(c, "over five seasons.", t0) - 0.3
    c.handwrite(sh, tf, "÷ 5 seasons", 760, 620, 72, INK, anchor="middle")
    ta = W(c, "An average of", t0) - 0.1
    c.handwrite(sh, ta + 0.2, "= €300m a year", 1300, 840, 92, INK, anchor="middle")


# "Remember that billion-euro broadcasting ambition? French football had just accepted a deal worth less than a third of it."
def third_of_it(c, sh, t0, t1):
    bg(sh, "paper")
    base = 880
    sh.add(f'<line x1="420" y1="{base}" x2="1500" y2="{base}" {p.S} stroke-width="6"/>')
    tb = W(c, "billion-euro broadcasting", t0) - 0.3
    bar_grow(c, sh, 700, base, 260, 660, MONEY, tb)
    c.handwrite(sh, tb + 0.5, "€1bn", 700, base - 700, 80, INK, anchor="middle")
    label(c, sh, tb + 0.2, "THE AMBITION", 700, base + 60, "plain", 34)
    ta = W(c, "just accepted", t0) - 0.2
    bar_grow(c, sh, 1220, base, 260, 198, BRICK, ta)
    c.handwrite(sh, ta + 0.5, "€300m", 1220, base - 240, 80, BRICK, anchor="middle")
    for k in (1, 2):
        sh.add(f'<line x1="1060" y1="{base - 220 * k:.0f}" x2="1380" y2="{base - 220 * k:.0f}" stroke="{INK2}" stroke-width="5" stroke-dasharray="14 10"/>')
    label(c, sh, W(c, "less than a third", t0) - 0.2, "< ⅓", 1520, base - 420, "red", 54)


# "Now, there are perfectly good reasons for accepting the offer. BeIN is an experienced broadcaster, it has an established distribution network, and a guaranteed income is considerably more useful to clubs trying to plan their budgets than another year of uncertainty. It also made the stronger financial offer."
def good_reasons(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("bein", 70), 1500, 200, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "GOOD REASONS", 600, 140, "pill", 46)
    items = (("an experienced broadcaster,", "EXPERIENCED BROADCASTER"), ("established distribution network,", "DISTRIBUTION NETWORK"),
             ("a guaranteed income", "GUARANTEED INCOME"), ("the stronger financial", "THE STRONGER OFFER"))
    for k, (w, txt) in enumerate(items):
        tk = W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-420" y="-56" width="840" height="112" rx="18" fill="{CREAM}" {p.S}/>' + p._t(txt, 30, 16, 40, INK), 760, 320 + k * 170, 1, tk, "left")
        c.item(sh, p.tick(70), 400, 320 + k * 170, 1, tk + 0.3, "pop")
    tp = W(c, "plan their budgets", t0) - 0.2
    c.item(sh, ledger_card("BUDGET", 3, 360), 1550, 640, 0.9, tp, "pop")


# "But consider how much the league's bargaining position had changed."
def bargaining(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1010, 1.3, LEAGUE_EXEC, face=0, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=620)
    c.item(sh, plate("lfp", 56), 960, 320, 1, None)
    c.item(sh, Y.scale(p._t("2018", 0, -20, 44, INK), p._t("2026", 0, -20, 44, INK), -10), 1540, 1000, 0.7, t0 + 0.2, "up")
    label(c, sh, W(c, "bargaining position", t0) - 0.2, "BARGAINING POWER", 960, 140, "pill", 44)


# "Mediapro was gone. Amazon had walked away. DAZN had terminated its agreement, and Canal Plus hadn't returned to the bidding."
def gone_list(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (key, w) in enumerate((("mediapro", "Mediapro was gone."), ("amazon", "Amazon had walked"), ("dazn", "DAZN had terminated"), ("canal", "Canal Plus hadn’t"))):
        tk = W(c, w, t0) - 0.2
        x = 300 + k * 440
        c.item(sh, plate(key, 70), x, 500, 1, tk, "pop")
        c.item(sh, p.stamp_x(70), x + 120, 590, 1, tk + 0.4, "stamp")
    label(c, sh, t0 + 0.1, "WHO WAS LEFT?", 960, 200, "red", 44)


# "There was still competition from Disney, but it was a considerably smaller and less valuable auction than French football had once been able to command."
def smaller_auction(c, sh, t0, t1):
    bg(sh, "paper")
    label(c, sh, t0 + 0.1, "2018", 480, 200, "tag", 40)
    for k in range(6):
        c.item(sh, person_icon([MEDIAPRO_R, BEIN_P, CANAL, MUSTARD, SKY, MONEY][k]), 260 + (k % 3) * 220, 520 + (k // 3) * 170, 1.6, t0 + 0.2 + k * 0.06, "pop")
    td = W(c, "still competition from Disney,", t0) - 0.2
    label(c, sh, td, "2026", 1440, 200, "tag", 40)
    for k, col in enumerate((DISNEY_N, BEIN_P)):
        c.item(sh, person_icon(col), 1320 + k * 240, 600, 1.6, td + k * 0.2, "pop")
    c.item(sh, price_tag("SMALLER · LESS VALUABLE", None, BRICK, WHITE), 1440, 860, 0.85, W(c, "considerably smaller", t0) - 0.2, "pop", rot=-4)


# "And the winning broadcaster was led by the president of PSG, who had himself served on the league's board until August 2026."
def board_seat(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, plate("bein", 56), 420, 200, 1, t0 + 0.05, "pop")
    ph(c, sh, W(c, "the president of PSG,", t0) - 0.3, "khelaifi", "NASSER AL-KHELAÏFI", 420, 600, 400, rot=-3)
    tb = W(c, "the league’s board", t0) - 0.3
    for k in range(3):
        char(c, sh, 1040 + k * 220, 900, 0.75, [LEAGUE_EXEC, CLUB_PRES, CLUB_PRES2][k], face=0, pose="rest", mouth="flat", t0=t0, t1=t1, seed=630 + k)
    c.item(sh, board_table(860), 1260, 880, 1, tb, "up")
    c.item(sh, plate("lfp", 46), 1260, 360, 1, tb + 0.1, "pop")
    label(c, sh, tb + 0.3, "LEAGUE BOARD", 1260, 470, "tag", 34)
    tu = W(c, "until August 2026.", t0) - 0.4
    cal(c, sh, tu, "UNTIL AUGUST", "2026", 1720, 680, 0.6, tab=LFP_B)


# "Even if everyone involved behaves impeccably, those overlapping commercial interests deserve scrutiny."
def scrutiny(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (col, x, y, lab) in enumerate(((BEIN_P, 820, 460, "bein"), ("#1E2F5C", 1100, 460, None), (LFP_B, 960, 680, "lfp"))):
        c.item(sh, circle_label(200, col, "", ".22"), x, y, 1, t0 + 0.05 + k * 0.12, "pop")
    c.item(sh, plate("bein", 46), 700, 360, 1, t0 + 0.2, "pop")
    c.item(sh, f'<rect x="-60" y="-60" width="120" height="120" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 96, "PSG"), 1220, 360, 1, t0 + 0.3, "pop")
    c.item(sh, plate("lfp", 46), 960, 800, 1, t0 + 0.4, "pop")
    ts = W(c, "deserve scrutiny.", t0) - 0.4
    i = c.item(sh, p.magnifier(120), 700, 700, 1.1, ts, "pop")
    c.tween(i, ts + 0.3, 1.2, "translate(0 0) scale(1.1)", "translate(260 -160) scale(1.1)", "sine.inOut")
    label(c, sh, W(c, "behaves impeccably,", t0) - 0.2, "EVEN IF ALL BEHAVE IMPECCABLY", 960, 140, "tag", 36)


# "Because the real problem for French football isn't simply that €300 million is a disappointing number. Smaller leagues manage perfectly well with smaller broadcasting deals."
def smaller_leagues(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, price_tag("€300m", 240, BRICK, WHITE), 480, 300, 1.1, W(c, "€300 million is", t0) - 0.3, "pop", rot=-5)
    label(c, sh, W(c, "disappointing number.", t0) - 0.3, "DISAPPOINTING?", 480, 470, "tag", 38)
    ts = W(c, "Smaller leagues", t0) - 0.2
    for k in range(3):
        c.item(sh, p.stadium(380), 1060 + k * 330, 900, 0.8, ts + k * 0.12, "up")
        c.item(sh, p.tick(70), 1060 + k * 330, 560, 1, ts + 0.5 + k * 0.12, "pop")
    label(c, sh, W(c, "manage perfectly well", t0) - 0.2, "THEY MANAGE FINE", 1390, 300, "pill", 40)


# "The problem is that French clubs built their financial expectations around money that the broadcasting market was no longer prepared to provide."
def expectations(c, sh, t0, t1):
    bg(sh, "sky")
    cl = c.item(sh, cloud(680) + p._t("€1bn TV MONEY", 0, 20, 50, INK2), 960, 560, 1, t0 + 0.05, "pop")
    tb = W(c, "built their financial", t0) - 0.2
    hs = []
    for k in range(3):
        hs.append(c.item(sh, f'<rect x="-90" y="-180" width="180" height="180" fill="#E9DFC4" {p.S}/><path d="M-110 -180 L0 -260 L110 -180 Z" fill="{BRICK}" {p.S}/>',
                         760 + k * 200, 470, 0.8, tb + k * 0.15, "drop"))
    tn = W(c, "no longer prepared", t0) - 0.2
    c.hide(cl, tn + 0.3, 0.5)
    for k, i in enumerate(hs):
        c.tween(i, tn + 0.4 + k * 0.08, 0.6, "translate(0 0) rotate(0) scale(0.8)", f"translate(0 420) rotate({(k - 1) * 12}) scale(0.8)", "power2.in")
    label(c, sh, tn + 0.5, "NO LONGER THERE", 960, 900, "red", 44)


# ================================================================ PART 10
# "And before supporters in Spain laugh too loudly, there's a rather familiar name in their own league's finances."
def spain_laugh(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(3):
        ch = char(c, sh, 380 + k * 260, 1010, 1.0, dict(hair=["short", "curly", "long"][k], **C.casual(["#C8202F", "#F2C511", "#C8202F"][k], "#22385E")),
                  face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=700 + k)
        ch.mouth(W(c, "a rather familiar", t0), "o")
    c.item(sh, Y.flag_es(170, 110), 640, 300, 1, t0 + 0.1, "pop")
    tf = W(c, "a rather familiar name", t0) - 0.2
    c.item(sh, plate("cvc", 80), 1460, 520, 1, tf + 0.3, "pop", sfx="pop")
    c.item(sh, badge("laliga", 60, "LALIGA"), 1460, 760, 1, W(c, "their own league’s", t0) - 0.2, "pop")


# "In 2021, La Liga agreed to a partnership with CVC that gave the investor a share of commercial earnings over a 50-year period. Real Madrid and Barcelona were among the clubs that opposed the arrangement."
def laliga_cvc(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("laliga", 64, "LALIGA"), 420, 180, 1, t0 + 0.05, "pop")
    c.item(sh, p.handshake_burst(), 640, 180, 1, W(c, "a partnership with", t0) - 0.1, "pop")
    c.item(sh, plate("cvc", 56), 860, 180, 1, W(c, "with CVC", t0) - 0.1, "pop")
    X_ = timeline(c, sh, None, (2020, 2075), 260, 1660, 560)
    ty = W(c, "a 50-year period.", t0) - 0.4
    i = c.item(sh, f'<rect x="0" y="-22" width="{X_(2071) - X_(2021):.0f}" height="44" rx="18" fill="{CVC_G}" {p.S} stroke-width="5"/>', X_(2021), 560, 1, None)
    c.tween(i, ty, 1.2, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power1.inOut")
    label(c, sh, ty + 0.4, "50 YEARS", (X_(2021) + X_(2071)) / 2, 440, "tag", 44)
    tr = W(c, "Real Madrid and Barcelona", t0) - 0.3
    for k, n in enumerate(("realmadrid", "barcelona")):
        c.item(sh, f'<rect x="-80" y="-80" width="160" height="160" rx="18" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest(n, 120, n[:3].upper()),
               760 + k * 400, 850, 1, tr + k * 0.2, "pop")
    label(c, sh, W(c, "opposed the arrangement.", t0) - 0.3, "OPPOSED IT", 960, 1000, "red", 40)


# "Spain's deal has different terms, and its financial circumstances are different. But it raises the same fundamental question."
def different_terms(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, contract("FRANCE", 340, 440), 600, 520, 1, t0 + 0.05, "pop")
    c.item(sh, contract("SPAIN", 340, 440), 1320, 520, 1, t0 + 0.2, "pop")
    c.item(sh, p._t("≠", 0, 40, 160, BRICK), 960, 520, 1, W(c, "different terms,", t0) - 0.2, "pop")
    c.item(sh, p.question(120), 960, 900, 1, W(c, "the same fundamental", t0) - 0.2, "pop")


# "How much of tomorrow's income should a football league give away to finance its ambitions today?"
def tomorrow_today(c, sh, t0, t1):
    bg(sh, "paper")
    left = p.money_bag("€") + p._t("TODAY", 0, 70, 30, INK)
    right = "".join(f'<g transform="translate({(k - 1) * 60} -30)">{p.cash_stack(1, 60)}</g>' for k in range(3)) + p._t("TOMORROW", 0, 70, 30, INK)
    c.item(sh, Y.scale(left, right, 8), 960, 980, 1, t0 + 0.05, "up")
    label(c, sh, W(c, "tomorrow’s income", t0) - 0.2, "TOMORROW’S INCOME", 1300, 240, "tag", 38)
    label(c, sh, W(c, "its ambitions today?", t0) - 0.4, "TODAY’S AMBITIONS", 620, 240, "pill", 38)


# "France still produces some of the finest footballers on earth. What it can no longer produce, at least not on the same terms, is competition for its television rights."
def finest_players(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.flag_fr(170, 110), 420, 220, 1, t0 + 0.05, "pop")
    for k in range(3):
        char(c, sh, 300 + k * 230, 1010, 0.95, C.player("france", str([10, 7, 9][k])), face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=710 + k)
    label(c, sh, W(c, "the finest footballers", t0) - 0.2, "FINEST FOOTBALLERS", 530, 400, "tag", 36)
    tc = W(c, "competition for its", t0) - 0.3
    c.item(sh, f'<rect x="-180" y="-120" width="360" height="120" fill="{WOOD}" {p.S}/>' + p._t("TV RIGHTS", 0, -40, 44, WHITE), 1400, 1010, 1, tc - 0.3, "up")
    for k in range(3):
        c.item(sh, f'<rect x="-60" y="-200" width="120" height="200" rx="14" fill="none" stroke="{INK2}" stroke-width="5" stroke-dasharray="14 10"/>',
               1180 + k * 220, 860, 1, tc + k * 0.12, "pop")
    label(c, sh, tc + 0.5, "EMPTY SEATS", 1400, 560, "red", 38)


# "And while the new beIN agreement lasts five years, CVC's ownership stake has no scheduled expiry date. The company itself was established with a statutory lifespan of 99 years."
def five_vs_99(c, sh, t0, t1):
    bg(sh, "paper")
    X_ = timeline(c, sh, None, (2027, 2121), 200, 1720, 760)
    tb = W(c, "lasts five years,", t0) - 0.3
    c.item(sh, plate("bein", 46), 260, 420, 1, tb - 0.2, "pop")
    i = c.item(sh, f'<rect x="0" y="-22" width="{X_(2032) - X_(2027):.0f}" height="44" rx="16" fill="{BEIN_P}" {p.S} stroke-width="5"/>', X_(2027), 560, 1, None)
    c.tween(i, tb, 0.6, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power2.out")
    label(c, sh, tb + 0.3, "5 YEARS", X_(2032) + 120, 560, "tag", 32)
    tc = W(c, "no scheduled expiry", t0) - 0.3
    c.item(sh, plate("cvc", 46), 260, 660, 1, tc - 0.2, "pop")
    j = c.item(sh, f'<rect x="0" y="-22" width="{X_(2121) - X_(2027) + 60:.0f}" height="44" rx="16" fill="{CVC_G}" {p.S} stroke-width="5"/>', X_(2027), 660, 1, None, bleed=True)
    c.tween(j, tc, 1.6, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power1.inOut")
    t99 = W(c, "lifespan of 99", t0) - 0.3
    c.item(sh, hq_box("LFP MEDIA", 360, 260), 1300, 420, 0.8, t99 - 0.4, "pop")
    c.item(sh, Y.signboard("99 YEARS", 300, WHITE, BRICK, 50), 1660, 260, 1, t99, "stamp", rot=-6, sfx="thud")


# "So long after the players have retired, the club presidents have left office and the television contracts have been renegotiated, that piece of French football could still belong to someone else."
def long_after(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "players have retired,", t0) - 0.3
    pl = char(c, sh, 360, 1010, 0.95, C.player("france", "10"), face=1, pose="wave", mouth="smile", t0=t0, t1=t1, seed=720)
    pl.walk(tp, tp + 1.4, -200)
    tc = W(c, "presidents have left", t0) - 0.3
    pr = char(c, sh, 760, 1010, 0.95, CLUB_PRES, face=-1, pose="wave", mouth="smile", t0=t0, t1=t1, seed=721)
    pr.walk(tc, tc + 1.4, -200)
    tr = W(c, "have been renegotiated,", t0) - 0.4
    k_ = c.item(sh, contract("TV DEAL", 240, 300), 1100, 520, 1, None)
    c.hide(k_, tr, 0.4)
    c.item(sh, contract("NEW DEAL", 240, 300), 1100, 520, 1, tr + 0.3, "pop")
    ts = W(c, "could still belong", t0) - 0.3
    pie_slices(c, sh, 1560, 480, 170, [0.13, 0.87], [CVC_G, "#E4D8B8"], ts - 0.4)
    c.item(sh, plate("cvc", 46), 1560, 740, 1, ts, "pop")
    label(c, sh, W(c, "to someone else.", t0) - 0.3, "SOMEONE ELSE’S", 1560, 860, "red", 38)


# "Because 13% doesn't expire."
def thirteen(c, sh, t0, t1):
    bg(sh, "paper")
    pie_slices(c, sh, 960, 500, 260, [0.13, 0.87], [CVC_G, "#E4D8B8"], None)
    c.text(sh, W(c, "13% doesn’t", t0) - 0.1, "13%", 960, 500, 160, WHITE if False else INK, style="card", sfx="thud")
    label(c, sh, W(c, "doesn’t expire.", t0) - 0.1, "DOESN’T EXPIRE", 960, 900, "red", 60)
