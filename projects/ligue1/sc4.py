"""v2 (staged and acted). Parts 8–10 — Ligue 1+'s bills; the football-only channel's summer (empty pitch, sprinklers);
the flight to FIFA in Zurich; the draft deal; the board says no and beIN walks out with the World Cup; de Tavernost
packs his box and testifies; a fair race between broadcasters; al-Khelaïfi on both sides of the table; Deloitte's
chart; Europe's arrows; the transfer market stall. The 2026 auction in the same hall, now half empty; Disney and
beIN; the bids below the line; beIN wins (€1.5bn ÷ 5); the old €1bn poster; the good reasons; the empty chairs;
2018's crowd against 2026's two; the board seat until August 2026; the investigation board again; smaller leagues
content; the houses on the cloud. Spain's bar; LaLiga's 50-year scroll; tomorrow traded for today; the academy;
the 99-year plaque; time passing — and 13% that doesn't expire."""
import math
import random

from common import *  # noqa: F401,F403
from stage import *  # noqa: F401,F403
from sc1 import match_card, KITCOLS, rights_box, NASSER, thermo
from sc2 import contract, chip, gavel, virus
from sc3 import person_icon, hq_box, plane, sack

FIFA_OFF = dict(hair="side", hair_color="#B9B4A8", glasses=True, **C.executive("navy", tie="#326295", pin="#326295"))


def cloud(w=520, col=WHITE):
    return (f'<ellipse cx="0" cy="0" rx="{w * .5}" ry="{w * .2}" fill="{col}" {p.S}/><ellipse cx="{-w * .28}" cy="{-w * .08}" rx="{w * .22}" ry="{w * .18}" fill="{col}" {p.S}/>'
            f'<ellipse cx="{w * .18}" cy="{-w * .12}" rx="{w * .26}" ry="{w * .2}" fill="{col}" {p.S}/>')


def board_table(w=900, col=DARKWOOD):
    return (f'<rect x="{-w / 2}" y="-20" width="{w}" height="40" rx="8" fill="{col}" {p.S}/>'
            f'<rect x="{-w / 2 + 30}" y="20" width="{w - 60}" height="150" fill="#8E6A48" {p.S}/>')


# ================================================================ PART 8
# "Now, those French forecasts improved as Ligue 1 Plus attracted more subscribers."
def forecast_up(c, sh, t0, t1):
    office(sh, "l1plus", None)
    c.item(sh, X.easel_cover(460, 300, CREAM, c.uid("ec")) + X.easel_legs(300), 860, 680, 0.9, None)
    i = c.uid("fc")
    sh.add(f'<g transform="translate(700 760)"><path id="{i}" d="M0 -40 L100 -60 L200 -110 L300 -190" fill="none" stroke="{MONEY}" stroke-width="12" stroke-dasharray="600" stroke-dashoffset="600" stroke-linecap="round"/></g>')
    c.draw_on(f"#{i}", t0 + 0.3, 1.0, 600)
    lb = char(c, sh, 420, 1010, 1.05, LEAGUE_PRES, face=1, pose="point", mouth="grin", t0=t0, t1=t1, seed=900)
    ts = W(c, "more subscribers.", t0) - 0.6
    for k in range(8):
        c.item(sh, person_icon([SKY, MUSTARD, "#7FA6A0"][k % 3]), 1300 + (k % 4) * 110, 820 + (k // 4) * 130, 1.1, ts + k * 0.05, "pop")


# "But running your own broadcasting service also means paying for production, technology, marketing and everything else that a television network needs."
def l1plus_bills(c, sh, t0, t1):
    tv_studio(sh, "l1plus")
    sh.add(studio_camera(300, 1080, 0.9, 1) + studio_camera(1620, 1080, 0.9, -1))
    lb = char(c, sh, 960, 820, 0.9, LEAGUE_PRES, face=0, pose="hold", mouth="flat", t0=t0, t1=t1, seed=910)
    for k, (w, txt, x, y) in enumerate((("for production,", "PRODUCTION", 320, 520), ("technology,", "TECHNOLOGY", 1600, 520),
                                         ("marketing", "MARKETING", 420, 200), ("and everything else", "EVERYTHING ELSE", 1500, 200))):
        bill = f'<rect x="-120" y="-70" width="240" height="140" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t(txt, 0, -16, min(28, 200 / (0.66 * len(txt))), INK) + p._t("€€€", 0, 40, 30, BRICK)
        c.item(sh, bill, x, y, 1, W(c, w, t0) - 0.2, "drop", rot=(k % 2 * 2 - 1) * 4)
    lb.mouth(W(c, "network needs.", t0) - 0.3, "o")


# "And unlike an established broadcaster, a dedicated football service faces another interesting problem."
def two_studios(c, sh, t0, t1):
    room(sh, wall="#3B4F5C", floor="#22282C", skirting=False)
    sh.surface = "dark"
    sh.add(f'<line x1="960" y1="0" x2="960" y2="1080" stroke="{CREAM}" stroke-width="8"/>')
    for k, (x, lbl) in enumerate(((480, "FILMS · NEWS · SHOWS · SPORT"), (1440, "FOOTBALL ONLY"))):
        if k == 0:
            inner = "".join(f'<rect x="{-190 + (j % 3) * 130}" y="{-100 + (j // 3) * 110}" width="110" height="90" rx="8" fill="{col}" {p.S} stroke-width="3"/>'
                            for j, col in enumerate((SKY, MUSTARD, "#7FA6A0", BRICK, "#6FA36A", "#D9CBAA")))
        else:
            inner = pitch_tv(420, 240)
        c.item(sh, tvset(inner, 440, 260, False), x, 400, 1, t0 + 0.1 + k * 0.4 if k else None, "pop")
        label(c, sh, t0 + 0.2 + k * 0.4, lbl, x, 170, "tag", 30)
    char(c, sh, 480, 1010, 0.9, BEIN_EXEC, face=1, pose="hips", mouth="grin", t0=t0, t1=t1, seed=920)
    lb = char(c, sh, 1440, 1010, 0.9, LEAGUE_PRES, face=-1, pose="think", mouth="flat", t0=t0, t1=t1, seed=921)
    c.item(sh, p.question(80), 1600, 760, 1, W(c, "interesting problem.", t0) - 0.4, "pop")


# "What happens when the football stops?"
def summer_pitch(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "grass"
    c.item(sh, f'<circle r="100" fill="{MUSTARD}" {p.S} stroke-width="6"/>', 1680, 160, 1, None)
    for k, x in enumerate((500, 960, 1420)):
        spr = (f'<rect x="-8" y="-30" width="16" height="30" fill="#9AA3A8" {p.S} stroke-width="3"/>'
               + "".join(f'<path d="M0 -30 Q{(j - 2) * 60} -140 {(j - 2) * 110} -40" fill="none" stroke="#7FB3D5" stroke-width="5" stroke-dasharray="10 10"/>' for j in range(5)))
        c.item(sh, spr, x, 960, 1, t0 + 0.1 + k * 0.1, "fade")
    c.item(sh, p.football(30), 760, 980, 1, None)
    label(c, sh, t0 + 0.3, "SUMMER: NO MATCHES", 960, 160, "tag", 40)


# "To give supporters a reason to remain subscribed over the summer, Ligue 1 Plus began negotiating with FIFA for the rights to the 2026 World Cup."
def fifa_flight(c, sh, t0, t1):
    pts = europe_map(c, sh, keys=("France", "Switzerland"), box=[[-2, 44], [11, 50.5]])
    zx, zy = project({"projection": "mercator", "fit": {"points": [[-2, 44], [11, 50.5]], "pad": 60}, "countries": ["France"],
                      "points": {"zur": [8.54, 47.37]}})["points"]["zur"]
    par = pts["paris"]
    c.item(sh, plate("l1plus", 40), par[0], par[1] - 80, 1, t0 + 0.1, "pop")
    tn = W(c, "began negotiating with", t0) - 0.3
    i = c.uid("route")
    sh.add(f'<path id="{i}" d="M{par[0]} {par[1]} Q{(par[0] + zx) / 2} {min(par[1], zy) - 260} {zx} {zy}" fill="none" stroke="{BRICK}" stroke-width="8" stroke-dasharray="1200" stroke-dashoffset="1200"/>')
    c.draw_on(f"#{i}", tn, 1.3, 1200)
    pl = c.item(sh, plane(0.35), par[0], par[1], 1, tn, "pop", rot=10)
    c.tween(pl, tn, 1.3, "translate(0 0) scale(1)", f"translate({zx - par[0]:.0f} {zy - par[1]:.0f}) scale(1)", "power1.inOut")
    c.item(sh, badge("fifa", 50, "FIFA"), zx, zy - 90, 1, W(c, "with FIFA", t0) - 0.2, "pop")
    tw = W(c, "the 2026 World Cup.", t0) - 0.5
    c.item(sh, Y.trophy("big", MUSTARD), zx + 150, zy + 160, 0.5, tw, "drop")
    sub = f'<rect x="-90" y="-60" width="180" height="120" rx="12" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t("SUMMER", 0, -10, 26, INK) + p._t("SUBSCRIBERS", 0, 26, 22, INK2)
    c.item(sh, sub, par[0] - 200, par[1] + 120, 1, W(c, "remain subscribed", t0) - 0.2, "pop")


# "By January, the two sides had developed a proposed agreement covering every match of the tournament, with the most prominent matches also available on free television."
def fifa_draft(c, sh, t0, t1):
    room(sh, wall="#D9E3EA", floor="#9AA8B4")
    sh.add(wall_plaque(f'<g transform="scale(0.9)">{X.logo(L("fifa"), 0, 0, 60) if L("fifa") else p._t("FIFA", 0, 14, 40, INK)}</g>', 960, 200, 260, 120))
    sh.add(wall_calendar("BY", "JANUARY", 300, 220, 0.55, INK2))
    tv_ = char(c, sh, 520, 1010, 1.0, TAVERNOST, face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=930)
    ff = char(c, sh, 1400, 1010, 1.0, FIFA_OFF, face=-1, pose="present", mouth="smile", t0=t0, t1=t1, seed=931)
    sh.add(f'<g transform="translate(960 880)">{board_table(900)}</g>')
    tp = W(c, "a proposed agreement", t0) - 0.3
    c.item(sh, contract("DRAFT DEAL", 240, 160), 960, 860, 1, tp, "pop")
    c.item(sh, chip("EVERY MATCH", MONEY), 960, 740, 1, W(c, "every match", t0) - 0.2, "pop")
    tf = W(c, "free television.", t0) - 0.5
    c.item(sh, tvset(pitch_tv(240, 150), 240, 150, False), 1560, 420, 1, tf, "pop")
    c.item(sh, chip("FREE TO AIR", SKY), 1560, 300, 0.9, tf + 0.2, "pop")
    label(c, sh, t0 + 0.2, "NICOLAS DE TAVERNOST · LIGUE 1+", 520, 420, "tag", 26)


# "But FIFA's board never approved the agreement. Instead, the pay-TV rights went to beIN."
def fifa_no(c, sh, t0, t1):
    room(sh, wall="#D9E3EA", floor="#9AA8B4")
    sh.add(wall_plaque(f'<g transform="scale(0.9)">{X.logo(L("fifa"), 0, 0, 60) if L("fifa") else p._t("FIFA", 0, 14, 40, INK)}</g>', 960, 160, 260, 120))
    for k in range(5):
        ch = char(c, sh, 520 + k * 220, 860, 0.7, [FIFA_OFF, SENATOR, CLUB_PRES2, SENATOR, FIFA_OFF][k], face=0, pose="cross", mouth="flat", t0=t0, t1=t1, seed=940 + k)
        ch.shake_head(W(c, "never approved", t0) + k * 0.1, 2)
    sh.add(f'<g transform="translate(960 860)">{board_table(1200)}</g>')
    c.item(sh, contract("DRAFT DEAL", 200, 140), 960, 830, 1, None)
    c.item(sh, chip("NOT APPROVED"), 960, 480, 1, W(c, "never approved", t0) - 0.1, "pop")
    ti = W(c, "the pay-TV rights", t0) - 0.3
    b = char(c, sh, 1700, 1010, 0.95, BEIN_EXEC, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=946)
    b.enter(ti, "right", 0.4, dist=300)
    hx, hy = hand_xy(1700, 1010, 0.95, "hold", "R")
    c.item(sh, Y.trophy("big", MUSTARD), hx, hy + 40, 0.4, ti + 0.3, "pop")
    c.item(sh, plate("bein", 40), 1700, 540, 1, W(c, "went to beIN.", t0) - 0.3, "pop")
    b.walk(W(c, "went to beIN.", t0) + 0.2, t1, 2300)


# "Nicolas de Tavernost, the executive who had overseen the launch of Ligue 1 Plus, subsequently announced his departure."
def tav_packs(c, sh, t0, t1):
    office(sh, "l1plus", None)
    tv_ = char(c, sh, 760, 1010, 1.15, TAVERNOST, face=1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=950)
    got = ph(c, sh, t0 + 0.1, "tavernost", "NICOLAS DE TAVERNOST", 1500, 560, 340, rot=3)
    label(c, sh, t0 + 0.2, "NICOLAS DE TAVERNOST", 1150, 380, "tag", 32)
    hx, hy = hand_xy(760, 1010, 1.15, "hold", "R")
    box = (f'<rect x="-130" y="-110" width="260" height="110" fill="{WOOD}" {p.S}/><path d="M-130 -110 L-150 -150 L-60 -150 L-40 -110 Z" fill="#B58A5E" {p.S} stroke-width="4"/>'
           f'<rect x="-60" y="-160" width="40" height="60" fill="{MONEY}" {p.S} stroke-width="3"/><circle cx="40" cy="-140" r="26" fill="{MUSTARD}" {p.S} stroke-width="3"/>')
    bi = c.item(sh, box, hx + 20, hy + 120, 0.9, W(c, "the launch of", t0) - 0.2, "pop")
    c.item(sh, door(260, 480, INK2, "EXIT"), 300, 1010, 1, None)
    td = W(c, "announced his departure.", t0) - 0.6
    tv_.walk(td, td + 1.4, 300)
    c.tween(bi, td, 1.4, "translate(0 0) scale(0.9)", "translate(-460 0) scale(0.9)", "none")


# "In testimony before the French Senate, he questioned the way the negotiations had ended and raised concerns about the competing interests involved."
def tav_senate(c, sh, t0, t1):
    screen = (f'<circle cx="-70" cy="0" r="80" fill="{BEIN_P}" fill-opacity=".45" {p.S} stroke-width="5"/>'
              f'<circle cx="70" cy="0" r="80" fill="#1E2F5C" fill-opacity=".45" {p.S} stroke-width="5"/>')
    senate(sh, screen)
    senators(c, sh, t0, t1, 7, 960)
    tv_ = char(c, sh, 860, 1150, 1.1, TAVERNOST, face=0, pose="present", mouth="flat", t0=t0, t1=t1, seed=970)
    witness_table(sh, 960, 1080, "N. DE TAVERNOST")
    tv_.talk(W(c, "he questioned", t0), W(c, "interests involved.", t0) + 0.6, c.words)
    tq = W(c, "questioned the way", t0) - 0.2
    c.item(sh, p.question(80), 1180, 760, 1, tq, "pop")
    tc = W(c, "competing interests", t0) - 0.2
    c.item(sh, plate("bein", 30), 880, 175, 1, tc, "pop")
    c.item(sh, f'<rect x="-40" y="-40" width="80" height="80" rx="10" fill="{WHITE}" {p.S} stroke-width="4"/>' + crest("psg", 60, "PSG"), 1040, 175, 1, tc + 0.15, "pop")
    label(c, sh, tc + 0.4, "COMPETING INTERESTS", 1380, 860, "red", 30)


# "That doesn't establish that beIN acted improperly. Broadcasters competing for valuable television rights is, after all, perfectly normal."
def fair_race(c, sh, t0, t1):
    bg(sh, "sky")
    sh.add(f'<rect x="0" y="780" width="1920" height="300" fill="#C1754E"/>' + "".join(f'<line x1="0" y1="{820 + k * 70}" x2="1920" y2="{820 + k * 70}" stroke="{WHITE}" stroke-width="4"/>' for k in range(4)))
    c.item(sh, chip("NOTHING IMPROPER ESTABLISHED", INK2), 960, 200, 1, t0 + 0.3, "pop")
    tb = W(c, "Broadcasters competing", t0) - 0.3
    runners = []
    for k, (look, key) in enumerate(((BEIN_EXEC, "bein"), (DISNEY_EXEC, "disney"), (CANAL_EXEC, "canal"))):
        r = char(c, sh, 200, 880 + k * 70, 0.6, look, face=1, pose="fistup", mouth="grin", t0=t0, t1=t1, seed=980 + k)
        r.walk(tb + k * 0.05, t1, 1300 + k * 80)
    c.item(sh, Y.trophy("big", MUSTARD), 1700, 760, 0.5, None)
    label(c, sh, 0.0 + W(c, "perfectly normal.", t0) - 0.3, "NORMAL COMPETITION", 1600, 400, "pill", 34)
    ref = char(c, sh, 1480, 1060, 0.7, C.official(), face=-1, pose="fistup", mouth="o", t0=t0, t1=t1, seed=984)


# "But it does illustrate the peculiar position French football finds itself in when one of its most important commercial partners is led by the president of its wealthiest club."
def both_sides(c, sh, t0, t1):
    """One negotiating table: on one side the league asks what its broadcaster will pay; on the other — the same man,
    in beIN's colours. Then in PSG's. He changes chairs."""
    room(sh, wall="#E4D3B0")
    sh.add(f'<g transform="translate(960 900)">{board_table(900)}</g>')
    lb = char(c, sh, 380, 1010, 1.05, LEAGUE_PRES, face=1, pose="present", mouth="flat", t0=t0, t1=t1, seed=990)
    c.item(sh, plate("lfp", 36), 380, 520, 1, None)
    n = char(c, sh, 1540, 1010, 1.05, NASSER, face=-1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=991)
    tc = W(c, "most important commercial", t0) - 0.3
    c.item(sh, plate("bein", 40), 1540, 520, 1, tc, "pop")
    tw = W(c, "its wealthiest club.", t0) - 0.6
    n.move(tw, 0.6, x=1180)
    c.item(sh, f'<rect x="-50" y="-50" width="100" height="100" rx="12" fill="{WHITE}" {p.S} stroke-width="4"/>' + crest("psg", 76, "PSG"), 1180, 520, 1, tw + 0.5, "pop")
    ph(c, sh, W(c, "is led by", t0) - 0.2, "khelaifi", "NASSER AL-KHELAÏFI", 760, 500, 260, rot=4)
    label(c, sh, W(c, "the peculiar position", t0) - 0.2, "A PECULIAR POSITION", 960, 140, "pill", 40)


# "And all this uncertainty was having a measurable effect on the clubs themselves."
def fog(c, sh, t0, t1):
    bg(sh, "sky", sky="#C9D3D2")
    for k in range(4):
        char(c, sh, 420 + k * 360, 1010, 0.95, [CLUB_PRES, CLUB_PRES2][k % 2], face=0, pose="think", mouth="frown", t0=t0, t1=t1, seed=1000 + k)
    for k in range(4):
        i = c.item(sh, f'<rect x="-500" y="-60" width="1000" height="120" rx="60" fill="{WHITE}" opacity=".5"/>', -400 + k * 300, 640 + k * 90, 1, None)
        c.tween(i, t0, t1 - t0, "translate(0 0) scale(1)", "translate(500 0) scale(1)", "none")
    for k in range(5):
        c.item(sh, p.question(60), 300 + k * 330, 300 + (k % 2) * 80, 1, t0 + 0.2 + k * 0.1, "pop")


# "According to Deloitte, Ligue 1 club revenues fell by 15% in the twenty twenty-four to twenty-five season, from around €2.6 billion to €2.2 billion."
def deloitte_chart(c, sh, t0, t1):
    room(sh)
    ac = char(c, sh, 380, 1010, 1.05, dict(hair="long", hair_color="#22282C", glasses=True, **C.executive("black", tie="#86BC25", pocket=WHITE)), face=1,
              pose="point", mouth="smile", t0=t0, t1=t1, seed=1010)
    c.item(sh, badge("deloitte", 40, "DELOITTE"), 380, 500, 1, t0 + 0.05, "pop")
    sh.add(f'<g transform="translate(1120 760)">{X.easel_cover(760, 520, CREAM, c.uid("ec")) + X.easel_legs(520)}</g>')
    label(c, sh, t0 + 0.3, "LIGUE 1 CLUB REVENUES", 1120, 290, "tag", 30)
    base = 820
    ta = W(c, "around €2.6 billion", t0) - 0.3
    bar_grow(c, sh, 960, base, 180, 420, "#7FA6A0", ta)
    c.handwrite(sh, ta + 0.5, "€2.6bn", 960, base - 450, 50, INK, anchor="middle")
    tb = W(c, "to €2.2 billion.", t0) - 0.3
    bar_grow(c, sh, 1280, base, 180, 355, BRICK, tb)
    c.handwrite(sh, tb + 0.5, "€2.2bn", 1280, base - 385, 50, BRICK, anchor="middle")
    c.item(sh, chip("−15%"), 1560, 400, 1, W(c, "fell by 15%", t0) - 0.1, "pop")
    label(c, sh, W(c, "to twenty-five season,", t0) - 0.3, "2023–24 → 2024–25", 1120, 900, "plain", 30)


# "It was the only one of Europe's five biggest leagues to record a decline."
def europe_arrows(c, sh, t0, t1):
    pts = europe_map(c, sh, keys=("United Kingdom", "Spain", "Italy", "Germany", "France"), box=[[-11, 35.5], [19, 57]])
    for k, (nm, key) in enumerate((("london", "premierleague"), ("madrid", "laliga"), ("milan", "seriea"), ("munich", "bundesliga"), ("paris", "ligue1"))):
        x, y = pts[nm]
        up = key != "ligue1"
        c.item(sh, badge(key, 40, key.upper()), x, y + 50, 1, t0 + 0.05 + k * 0.08, "pop")
        c.item(sh, arrow(x + 80, y + 40 if up else y - 60, x + 80, y - 60 if up else y + 40, MONEY if up else BRICK, 14), 0, 0, 1, t0 + 0.4 + k * 0.1, "fade")
    c.item(sh, chip("THE ONLY DECLINE"), pts["paris"][0], pts["paris"][1] + 140, 1, W(c, "record a decline.", t0) - 0.3, "pop")


# "And when clubs lose that much income, keeping their best players becomes considerably more difficult. Selling them can become a financial necessity."
def market_stall(c, sh, t0, t1):
    sh.add(paris_street())
    sh.surface = "sky"
    awning = "".join(f'<rect x="{-400 + k * 100}" y="-60" width="100" height="60" fill="{[BRICK, CREAM][k % 2]}" {p.S} stroke-width="3"/>' for k in range(8))
    c.item(sh, awning + f'<rect x="-420" y="-90" width="840" height="40" rx="6" fill="{DARKWOOD}" {p.S}/>' + p._t("TRANSFER MARKET", 0, -62, 30, WHITE), 760, 420, 1, None)
    pr = char(c, sh, 460, 1010, 1.0, CLUB_PRES, face=1, pose="present", mouth="frown", t0=t0, t1=t1, seed=1020)
    pls = []
    for k in range(3):
        pl = char(c, sh, 720 + k * 180, 1010, 0.85, C.player(["generic_a", "generic_b", "lille"][k], str([9, 10, 7][k])), face=1, pose="rest", mouth="smile",
                  t0=t0, t1=t1, seed=1021 + k)
        pls.append(pl)
    tk = W(c, "keeping their best", t0) - 0.2
    pr.pose(tk, "hold")
    ts = W(c, "Selling them", t0) - 0.3
    for k in range(3):
        c.item(sh, price_tag("SOLD", 110, MUSTARD, INK), 720 + k * 180, 560, 0.6, ts + k * 0.12, "pop", rot=-8)
    buyer = char(c, sh, 1640, 1010, 1.0, dict(hair="slick", hair_color="#22282C", sunglasses=True, **C.executive("charcoal", tie=MONEY, pin=MONEY)),
                 face=-1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=1024)
    buyer.enter(ts - 0.2, "right", 0.5, dist=500)
    for k, pl in enumerate(pls):
        pl.walk(W(c, "financial necessity.", t0) - 0.3 + k * 0.1, t1, 2200)


# ================================================================ PART 9
# "So, in November 2026, French football went back to the market, offering the broadcasting rights for another five seasons, beginning in 2027."
def auction26(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2027–32", ("NOVEMBER", "2026", LFP_B))
    sh.add(chairs_row(1080, [300 + k * 260 for k in range(6)], "#3B4650", 1.0))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="present", mouth="smile", t0=t0, t1=t1, seed=1100)
    lectern(sh)
    tf = W(c, "another five seasons,", t0) - 0.3
    for k in range(5):
        card = f'<rect x="-80" y="-44" width="160" height="88" rx="10" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t(f"20{27 + k}–{28 + k}", 0, 12, 30, LFP_B)
        c.item(sh, card, 1460 + (k % 2) * 180, 300 + (k // 2) * 110, 1, tf + k * 0.1, "pop")


# "Two serious bidders emerged: Disney Plus and beIN Sports."
def two_bidders(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2027–32", ("NOVEMBER", "2026", LFP_B))
    sh.add(chairs_row(1080, [300 + k * 260 for k in range(6)], "#3B4650", 1.0))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="present", mouth="smile", t0=t0, t1=t1, seed=1100)
    lectern(sh)
    td = W(c, "Disney Plus", t0) - 0.3
    d = char(c, sh, 560, 1010, 1.0, DISNEY_EXEC, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=1110)
    d.enter(td, "left", 0.5, dist=600)
    c.item(sh, plate("disney", 44), 560, 520, 1, td + 0.3, "pop")
    tb = W(c, "and beIN Sports.", t0) - 0.3
    b = char(c, sh, 1360, 1010, 1.0, BEIN_EXEC, face=-1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=1111)
    b.enter(tb, "right", 0.5, dist=600)
    c.item(sh, plate("bein", 44), 1360, 520, 1, tb + 0.3, "pop")


# "Neither initially offered what the league was reportedly hoping to receive, and negotiations continued into December."
def below_line(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2027–32", ("NOVEMBER", "2026", LFP_B))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="shrug", mouth="frown", t0=t0, t1=t1, seed=1100)
    lectern(sh)
    sh.add(f'<line x1="1450" y1="300" x2="1770" y2="300" stroke="{BRICK}" stroke-width="7" stroke-dasharray="16 10"/>')
    label(c, sh, W(c, "hoping to receive,", t0) - 0.3, "HOPED FOR", 1610, 270, "red", 24)
    for k, (look, key, x, h) in enumerate(((DISNEY_EXEC, "disney", 560, 120), (BEIN_EXEC, "bein", 1360, 160))):
        ch = char(c, sh, x, 1010, 1.0, look, face=1 if k == 0 else -1, pose="holdup", mouth="smile", t0=t0, t1=t1, seed=1110 + k)
        c.item(sh, plate(key, 40), x, 520, 1, None)
        c.item(sh, f'<rect x="-50" y="{-h}" width="100" height="{h}" fill="{[DISNEY_N, BEIN_P][k]}" {p.S} stroke-width="4"/>', 1540 + k * 140, 500, 1, t0 + 0.3 + k * 0.3, "grow")
    tdc = W(c, "continued into December.", t0) - 0.5
    cal(c, sh, tdc, "DECEMBER", "2026", 300, 300, 0.55, tab=BEIN_P)


# "Eventually, beIN won with a guaranteed minimum of €1.5 billion over five seasons. An average of €300 million a year."
def bein_wins(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2027–32", ("DECEMBER", "2026", BEIN_P))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="rest", mouth="smile", t0=t0, t1=t1, seed=1100)
    lectern(sh)
    tw = W(c, "beIN won", t0) - 0.3
    g = c.item(sh, gavel(), 1080, 400, 1, None)
    c.tween(g, tw, 0.2, "translate(0 0) scale(1)", "translate(-20 50) scale(1)", "power3.in", repeat=1, yoyo=True)
    c.sfx_at(tw + 0.2, "thud")
    b = char(c, sh, 1360, 1010, 1.0, BEIN_EXEC, face=-1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=1111)
    c.item(sh, plate("bein", 44), 1360, 520, 1, None)
    d = char(c, sh, 560, 1010, 1.0, DISNEY_EXEC, face=1, pose="rest", mouth="frown", t0=t0, t1=t1, seed=1110)
    chalk(c, sh, W(c, "of €1.5 billion", t0) - 0.2, "€1.5bn", 1610, 310, 64)
    chalk(c, sh, W(c, "over five seasons.", t0) - 0.2, "÷ 5 seasons", 1610, 390, 40)
    chalk(c, sh, W(c, "An average of", t0) + 0.1, "= €300m/yr", 1610, 470, 46)


# "Remember that billion-euro broadcasting ambition? French football had just accepted a deal worth less than a third of it."
def old_poster(c, sh, t0, t1):
    office(sh, "lfp", ("DECEMBER", "2026", BEIN_P))
    post = (f'<rect x="-220" y="-300" width="440" height="600" fill="{CREAM}" {p.S}/>' + p._t("OUR TARGET", 0, -220, 40, INK)
            + p._t("€1bn", 0, 0, 140, MONEY) + p._t("A YEAR", 0, 120, 40, INK2))
    pi = c.item(sh, post, 1300, 520, 0.9, W(c, "billion-euro broadcasting", t0) - 0.4, "pop", rot=3)
    lb = char(c, sh, 560, 1010, 1.1, LEAGUE_PRES, face=1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=1120)
    ta = W(c, "just accepted", t0) - 0.3
    hx, hy = hand_xy(560, 1010, 1.1, "hold", "R")
    small = f'<rect x="-75" y="-50" width="150" height="100" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t("€300m", 0, 12, 34, BRICK)
    c.item(sh, small, hx + 40, hy - 40, 1, ta, "pop")
    c.item(sh, chip("LESS THAN ⅓"), 1300, 900, 1, W(c, "less than a third", t0) - 0.2, "pop")
    c.tween(pi, W(c, "less than a third", t0) + 0.3, 0.6, "translate(0 0) rotate(0) scale(0.9)", "translate(0 30) rotate(6) scale(0.9)", "power2.in")


# "Now, there are perfectly good reasons for accepting the offer. BeIN is an experienced broadcaster, it has an established distribution network, and a guaranteed income is considerably more useful to clubs trying to plan their budgets than another year of uncertainty. It also made the stronger financial offer."
def good_reasons(c, sh, t0, t1):
    room(sh, wall="#E4D3B0")
    b = char(c, sh, 380, 1010, 1.05, BEIN_EXEC, face=1, pose="point", mouth="grin", t0=t0, t1=t1, seed=1130)
    c.item(sh, plate("bein", 40), 380, 520, 1, None)
    items = (("an experienced broadcaster,", "EXPERIENCED"), ("established distribution network,", "DISTRIBUTION"),
             ("a guaranteed income", "GUARANTEED INCOME"), ("the stronger financial", "THE STRONGER OFFER"))
    for k, (w, txt) in enumerate(items):
        tk = W(c, w, t0) - 0.3
        card = f'<rect x="-300" y="-56" width="600" height="112" rx="18" fill="{CREAM}" {p.S}/>' + p._t(txt, 30, 16, 36, INK)
        c.item(sh, card, 980, 260 + k * 150, 1, tk, "left")
        c.item(sh, p.tick(60), 720, 260 + k * 150, 1, tk + 0.3, "pop")
    tp = W(c, "plan their budgets", t0) - 0.4
    for k in range(2):
        pr = char(c, sh, 1480 + k * 200, 1010, 0.85, [CLUB_PRES, CLUB_PRES2][k], face=-1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=1131 + k)
        pr.enter(tp + k * 0.15, "pop")
    c.item(sh, ledger_card("BUDGET", 2, 240), 1580, 560, 0.8, tp + 0.3, "pop")


# "But consider how much the league's bargaining position had changed."
def few_cards(c, sh, t0, t1):
    room(sh, wall="#E4D3B0")
    lb = char(c, sh, 960, 900, 1.1, LEAGUE_PRES, face=0, pose="hold", mouth="frown", t0=t0, t1=t1, seed=1140)
    sh.add(f'<g transform="translate(960 900)">{board_table(900)}</g>')
    hx, hy = hand_xy(960, 900, 1.1, "hold", "R")
    cards = "".join(f'<rect x="{-40 + k * 30}" y="-60" width="70" height="100" rx="8" fill="{WHITE}" {p.S} stroke-width="4" transform="rotate({(k - 0.5) * 12})"/>' for k in range(2))
    c.item(sh, cards, hx - 20, hy - 40, 1, t0 + 0.3, "pop")
    label(c, sh, W(c, "bargaining position", t0) - 0.2, "FEWER CARDS TO PLAY", 960, 180, "pill", 40)


# "Mediapro was gone. Amazon had walked away. DAZN had terminated its agreement, and Canal Plus hadn't returned to the bidding."
def empty_chairs(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2027–32", ("DECEMBER", "2026", BEIN_P))
    sh.add(chairs_row(1080, [280, 680, 1240, 1640], "#3B4650", 1.1))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=1100)
    lectern(sh)
    for k, (key, w, x) in enumerate((("mediapro", "Mediapro was gone.", 280), ("amazon", "Amazon had walked", 680), ("dazn", "DAZN had terminated", 1240), ("canal", "Canal Plus hadn’t", 1640))):
        tk = W(c, w, t0) - 0.2
        c.item(sh, plate(key, 40), x, 880, 1, tk, "pop")
        c.item(sh, chip("GONE", INK2), x, 800, 0.8, tk + 0.3, "pop")
    web = f'<path d="M0 0 L60 0 M0 0 L0 60 M0 0 L44 44 M20 0 Q14 14 0 20 M40 0 Q28 28 0 40" fill="none" stroke="#9AA3A8" stroke-width="3"/>'
    c.item(sh, web, 220, 930, 1, W(c, "Mediapro was gone.", t0) + 0.3, "fade")


# "There was still competition from Disney, but it was a considerably smaller and less valuable auction than French football had once been able to command."
def then_now(c, sh, t0, t1):
    room(sh, wall="#E4D3B0", floor=CARPET, horizon=760)
    sh.add(f'<line x1="960" y1="0" x2="960" y2="1080" stroke="{CREAM}" stroke-width="10"/>')
    label(c, sh, t0 + 0.1, "2018", 480, 120, "tag", 40)
    label(c, sh, t0 + 0.2, "2026", 1440, 120, "tag", 40)
    for k, look in enumerate((CANAL_EXEC, BEIN_EXEC, MEDIAPRO_EXEC, AMAZON_EXEC, CLUB_PRES2, DAZN_EXEC)):
        char(c, sh, 180 + (k % 3) * 300, 700 + (k // 3) * 300, 0.6, look, face=1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=1150 + k)
    for k, look in enumerate((DISNEY_EXEC, BEIN_EXEC)):
        char(c, sh, 1260 + k * 360, 1000, 0.8, look, face=-1 if k else 1, pose="holdup", mouth="smile", t0=t0, t1=t1, seed=1160 + k)
    c.item(sh, chip("SMALLER · LESS VALUABLE"), 1440, 300, 1, W(c, "considerably smaller", t0) - 0.2, "pop")


# "And the winning broadcaster was led by the president of PSG, who had himself served on the league's board until August 2026."
def board_seat(c, sh, t0, t1):
    room(sh, wall="#E4D3B0")
    sh.add(wall_plaque(plate("lfp", 50), 960, 180, 260, 110))
    for k in range(4):
        x = 560 + k * 320
        look = NASSER if k == 3 else [LEAGUE_PRES, CLUB_PRES, CLUB_PRES2][k]
        ch = char(c, sh, x, 900, 0.85, look, face=0, pose="rest", mouth="flat", t0=t0, t1=t1, seed=1170 + k)
        if k == 3:
            nas = ch
    sh.add(f'<g transform="translate(960 900)">{board_table(1500)}</g>')
    sh.add(nameplate("N. AL-KHELAÏFI", 1500, 920, BEIN_P, 280))
    label(c, sh, W(c, "the league’s board", t0) - 0.3, "THE LEAGUE’S BOARD", 960, 320, "pill", 36)
    tu = W(c, "until August 2026.", t0) - 0.6
    cal(c, sh, tu, "UNTIL AUGUST", "2026", 1700, 420, 0.55, tab=LFP_B)
    nas.walk(tu + 0.4, tu + 1.6, 2200)
    ph(c, sh, W(c, "the president of PSG,", t0) - 0.3, "khelaifi", "NASSER AL-KHELAÏFI", 260, 420, 300, rot=-4)


# "Even if everyone involved behaves impeccably, those overlapping commercial interests deserve scrutiny."
def investigate(c, sh, t0, t1):
    corkboard(sh)
    nodes = ((520, 380, "bein"), (1300, 380, None), (910, 760, "lfp"))
    for (a, b) in ((0, 1), (1, 2), (0, 2)):
        c.item(sh, thread(nodes[a][0], nodes[a][1], nodes[b][0], nodes[b][1]), 0, 0, 1, t0 + 0.2 + a * 0.1, "fade")
    c.item(sh, plate("bein", 50), 520, 380, 1, None)
    c.item(sh, f'<rect x="-70" y="-70" width="140" height="140" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 110, "PSG"), 1300, 380, 1, None)
    c.item(sh, plate("lfp", 50), 910, 760, 1, None)
    h = char(c, sh, 1640, 1080, 1.2, HOST, face=-1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=1180)
    ts = W(c, "deserve scrutiny.", t0) - 0.5
    i = c.item(sh, p.magnifier(110), 1450, 620, 1, ts, "pop")
    c.tween(i, ts + 0.3, 1.0, "translate(0 0) scale(1)", "translate(-450 -80) scale(1)", "sine.inOut")
    c.item(sh, chip("EVEN IF ALL BEHAVE IMPECCABLY", INK2), 960, 150, 1, W(c, "behaves impeccably,", t0) - 0.2, "pop")


# "Because the real problem for French football isn't simply that €300 million is a disappointing number. Smaller leagues manage perfectly well with smaller broadcasting deals."
def small_leagues(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, price_tag("€300m", 220, BRICK, WHITE), 380, 280, 1, W(c, "€300 million is", t0) - 0.3, "pop", rot=-5)
    ts = W(c, "Smaller leagues", t0) - 0.3
    for k in range(3):
        x = 900 + k * 350
        c.item(sh, p.stadium(300), x, 880, 1, ts + k * 0.12, "up")
        char(c, sh, x, 1040, 0.55, FANS6[k], face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=1190 + k).enter(ts + 0.3 + k * 0.12, "pop")
    c.item(sh, chip("THEY MANAGE FINE", MONEY), 1250, 400, 1, W(c, "manage perfectly well", t0) - 0.2, "pop")


# "The problem is that French clubs built their financial expectations around money that the broadcasting market was no longer prepared to provide."
def cloud_houses(c, sh, t0, t1):
    bg(sh, "sky")
    cl = c.item(sh, cloud(760) + p._t("€1bn TV MONEY", 0, 30, 50, INK2), 960, 560, 1, t0 + 0.05, "pop")
    tb = W(c, "built their financial", t0) - 0.3
    hs = []
    for k in range(3):
        hs.append(c.item(sh, f'<rect x="-90" y="-180" width="180" height="180" fill="#E9DFC4" {p.S}/><path d="M-110 -180 L0 -260 L110 -180 Z" fill="{BRICK}" {p.S}/>'
                         f'<rect x="-24" y="-80" width="48" height="80" fill="{INK2}"/>', 760 + k * 200, 480, 0.8, tb + k * 0.15, "drop"))
    for k in range(3):
        char(c, sh, 520 + k * 440, 1010, 0.8, [CLUB_PRES, CLUB_PRES2][k % 2], face=0, pose="point", mouth="smile", t0=t0, t1=t1, seed=1200 + k)
    tn = W(c, "no longer prepared", t0) - 0.2
    c.hide(cl, tn + 0.3, 0.5)
    for k, i in enumerate(hs):
        c.tween(i, tn + 0.4 + k * 0.08, 0.6, "translate(0 0) rotate(0) scale(0.8)", f"translate(0 420) rotate({(k - 1) * 12}) scale(0.8)", "power2.in")


# ================================================================ PART 10
# "And before supporters in Spain laugh too loudly, there's a rather familiar name in their own league's finances."
def spanish_bar(c, sh, t0, t1):
    room(sh, wall="#E8C9A0", floor="#8E6A48")
    sh.add(f'<g transform="translate(300 230)">{Y.flag_es(160, 106)}</g>')
    tv = c.item(sh, tvset(f'<g transform="scale(0.8)">{ligue1_logo(110)}</g>', 420, 240, False), 1300, 300, 1, None)
    fans = []
    for k in range(3):
        f = char(c, sh, 520 + k * 300, 1010, 0.9, dict(hair=["short", "curly", "long"][k], **C.casual(["#C8202F", "#F2C511", "#C8202F"][k], "#22385E")),
                 face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=1300 + k)
        fans.append(f)
    sh.add(f'<rect x="200" y="760" width="1520" height="60" rx="8" fill="{DARKWOOD}" {p.S}/><rect x="220" y="820" width="1480" height="260" fill="#8E6A48" {p.S}/>')
    tf = W(c, "a rather familiar name", t0) - 0.3
    c.item(sh, tvset(f'<g transform="scale(1)">{plate("cvc", 70)}</g>', 420, 240, False), 1300, 300, 1, tf, "fade")
    for f in fans:
        f.mouth(tf + 0.3, "o").pose(tf + 0.3, "rest")


# "In 2021, La Liga agreed to a partnership with CVC that gave the investor a share of commercial earnings over a 50-year period. Real Madrid and Barcelona were among the clubs that opposed the arrangement."
def laliga_scroll(c, sh, t0, t1):
    room(sh, wall="#E4D3B0")
    sh.add(wall_plaque(badge("laliga", 50, "LALIGA"), 420, 200, 240, 120))
    sh.add(wall_calendar("IN", "2021", 760, 220, 0.5, BRICK))
    ll = char(c, sh, 420, 1010, 1.0, dict(hair="short", hair_color="#5A4632", **C.executive("navy", tie=BRICK, pin=MUSTARD)), face=1, pose="shake", mouth="grin", t0=t0, t1=t1, seed=1310)
    cv = char(c, sh, 720, 1010, 1.0, CVC_EXEC, face=-1, pose="shakeL", mouth="grin", t0=t0, t1=t1, seed=1311)
    c.item(sh, plate("cvc", 40), 720, 520, 1, W(c, "with CVC", t0) - 0.2, "pop")
    ty = W(c, "a 50-year period.", t0) - 0.8
    scroll = c.item(sh, f'<rect x="0" y="-30" width="900" height="60" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t("50 YEARS OF COMMERCIAL EARNINGS", 450, 10, 30, INK), 820, 330, 1, None)
    c.tween(scroll, ty, 1.2, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power2.out")
    tr = W(c, "Real Madrid and Barcelona", t0) - 0.3
    for k, n in enumerate(("realmadrid", "barcelona")):
        x = 1280 + k * 300
        pr = char(c, sh, x, 1010, 0.95, [dict(hair="bald", hair_color="#B9B4A8", glasses=True, **C.executive("navy", tie="#4B3F8F")),
                                        dict(hair="side", hair_color="#B9B4A8", glasses=True, **C.executive("charcoal", tie="#A50044"))][k],
                  face=-1, pose="cross", mouth="frown", t0=t0, t1=t1, seed=1312 + k)
        pr.enter(tr + k * 0.2, "pop")
        c.item(sh, f'<rect x="-60" y="-60" width="120" height="120" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest(n, 90, n[:3].upper()), x, 520, 1, tr + 0.2 + k * 0.2, "pop")
    c.item(sh, chip("OPPOSED"), 1430, 400, 1, W(c, "opposed the arrangement.", t0) - 0.3, "pop")


# "Spain's deal has different terms, and its financial circumstances are different. But it raises the same fundamental question."
def two_deals(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, contract("FRANCE · CVC", 340, 440), 600, 520, 1, t0 + 0.05, "pop")
    c.item(sh, contract("SPAIN · CVC", 340, 440), 1320, 520, 1, t0 + 0.2, "pop")
    c.item(sh, p._t("≠", 0, 40, 160, BRICK), 960, 520, 1, W(c, "different terms,", t0) - 0.2, "pop")
    c.item(sh, p.question(120), 960, 900, 1, W(c, "the same fundamental", t0) - 0.2, "pop")


# "How much of tomorrow's income should a football league give away to finance its ambitions today?"
def trade_today(c, sh, t0, t1):
    room(sh)
    lg = char(c, sh, 560, 1010, 1.1, LEAGUE_EXEC, face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=1320)
    hx, hy = hand_xy(560, 1010, 1.1, "hold", "R")
    basket = "".join(f'<g transform="translate({(k - 1) * 60} -20)">{p.cash_stack(1, 60)}</g>' for k in range(3))
    bi = c.item(sh, f'<rect x="-120" y="-10" width="240" height="70" rx="10" fill="{WOOD}" {p.S}/>' + basket + p._t("TOMORROW", 0, 40, 24, WHITE), hx + 70, hy - 10, 1, t0 + 0.2, "pop")
    cv = char(c, sh, 1400, 1010, 1.1, CVC_EXEC, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=1321)
    tg = W(c, "give away", t0) - 0.2
    c.tween(bi, tg, 0.9, "translate(0 0) scale(1)", "translate(600 0) scale(1)", "power2.inOut")
    tt = W(c, "its ambitions today?", t0) - 0.5
    c.item(sh, p.cash_stack(4, 200), hx + 200, hy + 60, 1, tt, "pop")
    label(c, sh, tt + 0.2, "TODAY", hx + 200, hy - 80, "pill", 30)


# "France still produces some of the finest footballers on earth. What it can no longer produce, at least not on the same terms, is competition for its television rights."
def academy(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=False))
    sh.surface = "grass"
    c.item(sh, Y.flag_fr(170, 110), 300, 220, 1, t0 + 0.05, "pop")
    for k in range(4):
        pl = char(c, sh, 560 + k * 260, 1000, 0.85, C.player("france", str([10, 7, 9, 8][k])), face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=1330 + k)
    label(c, sh, W(c, "the finest footballers", t0) - 0.2, "SOME OF THE FINEST FOOTBALLERS ON EARTH", 960, 160, "tag", 32)


def lonely_hall(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS", None)
    sh.add(chairs_row(1080, [300 + k * 260 for k in range(6)], "#3B4650", 1.0))
    a = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="present", mouth="frown", t0=t0, t1=t1, seed=1340)
    lectern(sh)
    c.item(sh, chip("WHERE IS THE COMPETITION?", INK2), 960, 820, 1, t0 + 0.3, "pop")


# "And while the new beIN agreement lasts five years, CVC's ownership stake has no scheduled expiry date. The company itself was established with a statutory lifespan of 99 years."
def plaque_99(c, sh, t0, t1):
    sh.add(paris_street())
    sh.surface = "sky"
    c.item(sh, hq_box("LFP MEDIA", 640, 500), 960, 860, 1, None)
    flag = f'<line x1="0" y1="0" x2="0" y2="-180" {p.S} stroke-width="6"/><rect x="0" y="-180" width="140" height="80" fill="{CVC_G}" {p.S} stroke-width="4"/>' + p._t("CVC 13%", 70, -128, 26, WHITE)
    c.item(sh, flag, 1200, 270, 1, None)
    tb = W(c, "lasts five years,", t0) - 0.4
    for k in range(5):
        pg = c.item(sh, f'<rect x="-60" y="-50" width="120" height="100" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t(f"{2027 + k}", 0, 12, 30, BEIN_P), 300, 400, 1, tb + k * 0.15, "pop")
        c.tween(pg, tb + 0.4 + k * 0.15, 0.6, "translate(0 0) rotate(0) scale(1)", f"translate({-200 + k * 20} 500) rotate(40) scale(1)", "power2.in")
    c.item(sh, chip("beIN: 5 YEARS", BEIN_P), 300, 260, 1, tb, "pop")
    tc = W(c, "no scheduled expiry", t0) - 0.3
    c.item(sh, chip("CVC: NO END DATE", CVC_G), 1500, 200, 1, tc, "pop")
    t99 = W(c, "lifespan of 99", t0) - 0.4
    pl = f'<rect x="-170" y="-60" width="340" height="120" rx="12" fill="{MUSTARD}" {p.S}/>' + p._t("EST. 2022 · 99 YEARS", 0, 12, 30, INK)
    c.item(sh, pl, 960, 760, 1, t99, "stamp", sfx="thud")


# "So long after the players have retired, the club presidents have left office and the television contracts have been renegotiated, that piece of French football could still belong to someone else."
def time_passes(c, sh, t0, t1):
    sh.add(paris_street())
    sh.surface = "sky"
    c.item(sh, hq_box("LFP MEDIA", 640, 500), 1400, 860, 1, None)
    flag = f'<line x1="0" y1="0" x2="0" y2="-180" {p.S} stroke-width="6"/><rect x="0" y="-180" width="140" height="80" fill="{CVC_G}" {p.S} stroke-width="4"/>' + p._t("CVC 13%", 70, -128, 26, WHITE)
    c.item(sh, flag, 1640, 270, 1, None)
    tp = W(c, "players have retired,", t0) - 0.4
    pl = char(c, sh, 560, 1010, 0.95, C.player("france", "10"), face=-1, pose="wave", mouth="smile", t0=t0, t1=t1, seed=1350)
    pl.walk(tp, tp + 1.4, -300)
    tc = W(c, "presidents have left", t0) - 0.4
    pr = char(c, sh, 760, 1010, 0.95, CLUB_PRES, face=-1, pose="wave", mouth="smile", t0=t0, t1=t1, seed=1351)
    pr.walk(tc, tc + 1.4, -300)
    tr = W(c, "have been renegotiated,", t0) - 0.5
    for k in range(3):
        c.item(sh, contract(["TV DEAL", "NEW DEAL", "NEXT DEAL"][k], 160, 200), 300 + k * 60, 520 - k * 20, 1, tr + k * 0.2, "pop", rot=(k - 1) * 6)
    ts = W(c, "could still belong", t0) - 0.3
    cv = char(c, sh, 1100, 1010, 0.95, dict(CVC_EXEC, hair_color="#E8E4DA"), face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=1352)
    cv.enter(ts, "pop")
    cane = f'<line x1="0" y1="0" x2="0" y2="180" stroke="{WOOD}" stroke-width="10"/><path d="M0 0 Q-30 -20 -40 10" fill="none" stroke="{WOOD}" stroke-width="10"/>'
    hx, hy = hand_xy(1100, 1010, 0.95, "hold", "R")
    c.item(sh, cane, hx + 10, hy - 10, 1, ts + 0.3, "pop")
    c.item(sh, chip("STILL HERE"), 1100, 430, 1, W(c, "to someone else.", t0) - 0.4, "pop")


# "Because 13% doesn't expire."
def the_end(c, sh, t0, t1):
    sh.add(paris_street())
    sh.surface = "sky"
    c.item(sh, hq_box("LFP MEDIA", 640, 500), 960, 860, 1, None)
    flag = f'<line x1="0" y1="0" x2="0" y2="-220" {p.S} stroke-width="8"/><rect x="0" y="-220" width="220" height="120" fill="{CVC_G}" {p.S} stroke-width="5"/>' + p._t("13%", 110, -142, 60, WHITE)
    c.item(sh, flag, 1060, 280, 1, None)
    c.item(sh, chip("DOESN’T EXPIRE"), 760, 150, 1, W(c, "doesn’t expire.", t0) - 0.1, "pop", sfx="thud")
