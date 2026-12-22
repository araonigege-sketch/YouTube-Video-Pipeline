"""Parts 1–2 — the hook (beIN once paid €332m for two matches a week; now ~€300m for the whole league, and its chairman
runs PSG; five expensive decisions), then Canal Plus, the 2018 auction, Mediapro's €780m and Téléfoot's half a million."""
import math
import random

from common import *  # noqa: F401,F403


def match_card(home=BRICK, away="#1E2F5C", w=170, h=110):
    """One fixture: two kit colours either side of a small 'v'."""
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>'
            f'<rect x="{-w / 2 + 16}" y="-26" width="44" height="52" rx="8" fill="{home}" {p.S} stroke-width="4"/>'
            f'<rect x="{w / 2 - 60}" y="-26" width="44" height="52" rx="8" fill="{away}" {p.S} stroke-width="4"/>' + p._t("v", 0, 12, 34, INK))


KITCOLS = ["#1E2F5C", BRICK, "#7FB3D5", "#5C9A57", MUSTARD, "#C8202F", "#22282C", "#1F3A7A", WHITE, "#8E2A35"]


def flag_cn(w=180, h=120):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#DE2910" {p.S} stroke-width="5"/>'
            f'<path d="M{-w / 2 + 34} {-h / 2 + 22} l7 20 21 0 -17 12 7 20 -18 -12 -18 12 7 -20 -17 -12 21 0 Z" fill="#FFDE00"/>')


def basket(w=320):
    return (f'<path d="M{-w / 2} -60 L{w / 2} -60 L{w / 2 - 40} 80 L{-w / 2 + 40} 80 Z" fill="{WOOD}" {p.S}/>'
            + "".join(f'<line x1="{-w / 2 + 30 + k * 40}" y1="-60" x2="{-w / 2 + 50 + k * 34}" y2="80" stroke="{INK2}" stroke-width="3" opacity=".5"/>' for k in range(int(w / 40)))
            + f'<path d="M{-w / 2 + 20} -60 Q0 -260 {w / 2 - 20} -60" fill="none" {p.S} stroke-width="10"/>')


def egg(col=CREAM):
    return f'<ellipse rx="34" ry="44" fill="{col}" {p.S} stroke-width="4"/>'


def thermo(c, sh, x, y, h, frac, t, need_lbl, have_lbl=None, t_have=None, col=MONEY):
    """A tall gauge: the target line near the top; the fill rises to `frac` of it."""
    w = 130
    sh.add(f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="60" fill="{CREAM}" {p.S} stroke-width="7"/>')
    sh.add(f'<line x1="{x - w / 2 - 40}" y1="{y - h + 60}" x2="{x + w / 2 + 40}" y2="{y - h + 60}" stroke="{BRICK}" stroke-width="8" stroke-dasharray="18 12"/>')
    label(c, sh, sh.t0 if t is None else t, need_lbl, x + 330, y - h + 60, "red", 40)
    if t_have is not None:
        bar_grow(c, sh, x, y - 14, w - 36, (h - 120) * frac, col, t_have, 1.0)
        if have_lbl:
            c.handwrite(sh, t_have + 0.6, have_lbl, x + 300, y - 14 - (h - 120) * frac, 76, INK, anchor="middle")


# ================================================================ 0.0 "At the start of this decade, beIN Sports was paying French football €332 million a year just for the right to show two matches a week."
def bein_332(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("bein", 90), 960, 170, 1, t0 + 0.1, "pop")
    cal(c, sh, t0 + 0.3, "EARLY", "2020s", 300, 300, 0.75, tab=BEIN_P)
    tp = W(c, "€332 million", t0) - 0.3
    cheque_eur(c, sh, W(c, "was paying French", t0) - 0.1, "FRENCH FOOTBALL", "€332m", 960, 520, memo="A YEAR", header="beIN SPORTS",
               s=0.75, write_t=tp, w=1100)
    tw = W(c, "two matches a week.", t0) - 0.3
    for k in range(2):
        c.item(sh, tvset(pitch_tv(300, 180), 300, 180, False), 360 + k * 1200, 880, 0.8, tw + k * 0.25, "pop")
    label(c, sh, tw + 0.5, "2 MATCHES A WEEK", 960, 880, "pill", 44)


# 8.3 "In December 2026, that exact same broadcaster came back and bought the entire league."
def bought_league(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "DECEMBER", "2026", 300, 260, 0.8, tab=BEIN_P)
    b = char(c, sh, 760, 1010, 1.3, BEIN_EXEC, face=1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=1)
    b.enter(W(c, "came back", t0) - 0.3, "left", 0.6, dist=900)
    c.item(sh, plate("bein", 60), 760, 380, 1, W(c, "came back", t0) + 0.1, "pop")
    tb = W(c, "bought the entire league.", t0) - 0.3
    box = (f'<rect x="-300" y="-220" width="600" height="440" rx="20" fill="{L1_N}" {p.S}/>'
           f'<rect x="-130" y="-170" width="260" height="190" rx="20" fill="{WHITE}" {p.S} stroke-width="5"/>'
           f'<g transform="translate(0 -75)">{ligue1_logo(130)}</g>' + p._t("THE WHOLE LEAGUE", 0, 130, 40, WHITE))
    c.item(sh, box, 1360, 640, 1, tb, "drop", sfx="thud")
    b.pose(tb + 0.4, "celebrate")


# 13.4 "Every match, every derby, every single weekend for five full seasons, for an average of about €300 million a year."
def every_match(c, sh, t0, t1):
    bg(sh, "paper")
    r = random.Random(3)
    marks = (("Every match,", 0), ("every derby,", 9), ("every single weekend", 18))
    n = 0
    for w, start in marks:
        tm = W(c, w, t0) - 0.2
        for k in range(9):
            col = KITCOLS[r.randrange(len(KITCOLS))]
            col2 = KITCOLS[r.randrange(len(KITCOLS))]
            i = n
            c.item(sh, match_card(col, col2, 160, 100), 230 + (i % 9) * 182, 170 + (i // 9) * 130, 1, tm + k * 0.06, "pop")
            n += 1
    ts = W(c, "five full seasons,", t0) - 0.2
    for k in range(5):
        c.item(sh, year_card(f"{27 + k}", 170, 140, BEIN_P).replace(">YEAR<", ">SEASON<"), 380 + k * 290, 640, 1, ts + k * 0.12, "pop")
    ta = W(c, "about €300 million", t0) - 0.3
    c.handwrite(sh, ta, "~€300m a year", 960, 900, 96, INK, anchor="middle")


# 21.3 "To put it simply, beIN is now paying less for the whole of Ligue 1 than it used to pay for a fifth of it."
def fifth_of_it(c, sh, t0, t1):
    bg(sh, "paper")
    tw = W(c, "the whole of", t0) - 0.3
    pie_slices(c, sh, 1360, 520, 240, [1.0], ["#7FA6A0"], tw)
    label(c, sh, tw + 0.3, "THE WHOLE LEAGUE", 1360, 160, "tag", 40)
    c.handwrite(sh, tw + 0.6, "€300m", 1360, 880, 84, INK, anchor="middle")
    tf = W(c, "a fifth of it.", t0) - 0.4
    pie_slices(c, sh, 540, 520, 240, [0.2, 0.8], [BEIN_P, "#E4D8B8"], tf, dt=0.15)
    label(c, sh, tf + 0.2, "A FIFTH", 540, 160, "tag", 40)
    c.handwrite(sh, tf + 0.6, "€332m", 540, 880, 84, BRICK, anchor="middle")


# 27.9 "And the story gets even stranger when you look at who's signing the cheque."
def signing_cheque(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, X.cheque("LIGUE 1", 1100, 440, "", "beIN MEDIA GROUP", cur="€"), 960, 560, 0.85, t0 + 0.05, "up")
    tw = W(c, "who’s signing", t0) - 0.2
    c.item(sh, p.question(130), 1500, 260, 1, tw, "pop")
    pen = f'<g transform="rotate(35)"><rect x="-14" y="-160" width="28" height="200" rx="10" fill="{INK}"/><path d="M-14 40 L0 80 L14 40 Z" fill="{MUSTARD}" {p.S} stroke-width="3"/></g>'
    i = c.item(sh, pen, 1120, 640, 1, tw + 0.2, "pop")
    c.tween(i, tw + 0.5, 1.2, "translate(0 0) scale(1)", "translate(-160 30) scale(1)", "sine.inOut", repeat=1, yoyo=True)


# 32.0 "The chairman of beIN Media Group is Nasser al-Khelaïfi, who also happens to be the president of Paris Saint-Germain."
def nasser(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, plate("bein", 70), 420, 260, 1, t0 + 0.1, "pop")
    label(c, sh, t0 + 0.3, "CHAIRMAN", 420, 380, "tag", 36)
    tn = W(c, "Nasser al-Khelaïfi,", t0) - 0.3
    got = ph(c, sh, tn, "khelaifi", "NASSER AL-KHELAÏFI", 960, 520, 480, rot=-2)
    if got is None:
        char(c, sh, 960, 1010, 1.3, BEIN_EXEC, face=0, pose="rest", mouth="smile", t0=t0, t1=t1, seed=4)
    tp = W(c, "Paris Saint-Germain.", t0) - 0.4
    c.item(sh, f'<rect x="-110" y="-110" width="220" height="220" rx="24" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 170, "PSG"), 1500, 300, 1, tp, "pop")
    label(c, sh, tp + 0.2, "PRESIDENT", 1500, 470, "tag", 36)
    c.item(sh, arrow(1240, 520, 1400, 420, INK2, 8), 0, 0, 1, tp + 0.4, "fade")
    c.item(sh, arrow(700, 520, 540, 420, INK2, 8), 0, 0, 1, tp + 0.4, "fade")


# 39.4 "Now, the new deal might provide some much-needed financial security."
def security(c, sh, t0, t1):
    bg(sh, "sky")
    for k, x in enumerate((560, 760, 1160, 1360)):
        char(c, sh, x, 1010, 0.8, [CLUB_PRES, CLUB_PRES2][k % 2], face=0, pose="rest", mouth="smile", t0=t0, t1=t1, seed=10 + k)
    tu = W(c, "financial security.", t0) - 0.5
    c.item(sh, Y.umbrella(BEIN_P), 960, 470, 1.6, tu, "drop")
    label(c, sh, t0 + 0.2, "SOME SECURITY", 960, 150, "pill", 44)


# 43.4 "But how did a league that once commanded offers worth more than a billion euros a year end up here?"
def billion_to_here(c, sh, t0, t1):
    bg(sh, "paper")
    base = 860
    sh.add(f'<line x1="420" y1="{base}" x2="1500" y2="{base}" {p.S} stroke-width="6"/>')
    c.item(sh, badge("ligue1", 80, "LIGUE 1"), 300, 200, 1, t0 + 0.1, "pop")
    label(c, sh, t0 + 0.3, "HOW DID IT GET HERE?", 1380, 140, "pill", 44)
    tb = W(c, "more than a billion", t0) - 0.3
    bar_grow(c, sh, 700, base, 260, 600, MONEY, tb)
    c.handwrite(sh, tb + 0.6, "€1bn+", 700, base - 640, 80, INK, anchor="middle")
    label(c, sh, tb + 0.2, "OFFERS, ONCE", 700, base + 70, "plain", 36)
    th = W(c, "end up here?", t0) - 0.5
    bar_grow(c, sh, 1220, base, 260, 180, BRICK, th)
    c.handwrite(sh, th + 0.5, "€300m", 1220, base - 220, 80, BRICK, anchor="middle")
    c.item(sh, p.question(110), 1500, 420, 1, th + 0.3, "pop")


# 49.7 "Well, it took five rather expensive decisions."
def five_decisions(c, sh, t0, t1):
    bg(sh, "cork")
    tf = W(c, "five rather", t0) - 0.3
    for k in range(5):
        c.item(sh, dossier(f"DECISION {k + 1}", [MUSTARD, SKY, "#7FA6A0", MUSTARD, SKY][k], 320, 240), 260 + k * 350, 520, 1, tf + k * 0.14, "drop", rot=(k % 2 * 2 - 1) * 3)
    te = W(c, "expensive decisions.", t0) - 0.2
    for k in range(5):
        c.item(sh, price_tag("€€€", 170, BRICK, WHITE), 300 + k * 350, 760, 0.8, te + k * 0.1, "pop", rot=-8)


# 52.6 "And one of them gave an investment fund a stake in French football that could outlast just about everybody watching this video."
def outlast(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, dossier("DECISION ?", MUSTARD, 320, 240), 300, 300, 1, t0 + 0.05, "pop", rot=-3)
    ti = W(c, "an investment fund", t0) - 0.2
    c.item(sh, tower("FUND", 280, 420), 700, 640, 1, ti, "up")
    ts = W(c, "a stake in French", t0) - 0.2
    c.item(sh, (f'<circle r="120" fill="#E4D8B8" {p.S} stroke-width="6"/>'
                            f'<path d="M0 0 L0 -120 A120 120 0 0 1 61 -103 Z" fill="{CVC_G}" {p.S} stroke-width="5"/>'), 1100, 380, 1, ts, "pop")
    to = W(c, "could outlast", t0) - 0.2
    X_ = timeline(c, sh, None, (2020, 2120), 260, 1660, 860)
    i = c.item(sh, f'<rect x="0" y="-20" width="{X_(2120) - X_(2022):.0f}" height="40" rx="16" fill="{CVC_G}" {p.S} stroke-width="5"/>', X_(2022), 860, 1, None)
    c.tween(i, to, 1.6, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power1.inOut")
    tv = W(c, "watching this video.", t0) - 0.6
    for k in range(4):
        char(c, sh, 1300 + k * 140, 760, 0.55, FANS6[k], face=-1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=20 + k).enter(tv + k * 0.1, "pop")


# ================================================================ PART 2
# "For almost forty years, French football had one very rich friend: Canal Plus."
def rich_friend(c, sh, t0, t1):
    bg(sh, "wall")
    lg = char(c, sh, 640, 1010, 1.3, LEAGUE_EXEC, face=1, pose="rest", mouth="smile", t0=t0, t1=t1, seed=30)
    c.item(sh, plate("lfp", 60), 640, 330, 1, t0 + 0.2, "pop")
    tc = W(c, "Canal Plus.", t0) - 0.4
    cx = char(c, sh, 1280, 1010, 1.3, CANAL_EXEC, face=-1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=31)
    cx.enter(W(c, "very rich friend", t0) - 0.4, "right", 0.6, dist=800)
    c.item(sh, plate("canal", 70), 1280, 330, 1, tc, "pop")
    c.item(sh, money_pile(6), 1560, 960, 0.7, W(c, "very rich", t0) - 0.1, "pop")
    label(c, sh, W(c, "forty years,", t0) - 0.3, "ALMOST 40 YEARS", 960, 150, "pill", 44)
    lg.pose(tc + 0.4, "wave")


# "The broadcaster had been showing the league since 1984, and before the 2018 auction, the French domestic rights market was worth hundreds of millions of euros a year."
def since_1984(c, sh, t0, t1):
    bg(sh, "wall")
    t84 = W(c, "since 1984,", t0) - 0.3
    c.item(sh, Y.tv90s(plate("canal", 60)), 480, 640, 1.1, t0 + 0.1, "pop")
    cal(c, sh, t84, "SINCE", "1984", 900, 300, 0.8, tab=CANAL)
    tm = W(c, "rights market", t0) - 0.3
    for k in range(4):
        c.item(sh, p.money_bag("€"), 1100 + k * 190, 760 - k * 40, 0.7 + k * 0.1, tm + k * 0.15, "drop")
    th = W(c, "hundreds of millions", t0) - 0.3
    c.handwrite(sh, th, "€ hundreds of millions", 1380, 330, 64, INK, anchor="middle")
    label(c, sh, th + 0.6, "A YEAR · BEFORE 2018", 1380, 440, "tag", 34)


# "Ligue 1 never had the Premier League's global audience. What it had was Canal Plus."
def global_audience(c, sh, t0, t1):
    bg(sh, "sky")
    tp = W(c, "Premier League’s global", t0) - 0.3
    c.item(sh, badge("premierleague", 80, "PREMIER LEAGUE"), 540, 220, 1, tp, "pop")
    for k in range(9):
        c.item(sh, tvset("", 150, 96, False), 260 + (k % 3) * 280, 420 + (k // 3) * 170, 0.9, tp + 0.2 + k * 0.06, "pop")
    c.item(sh, badge("ligue1", 80, "LIGUE 1"), 1380, 220, 1, t0 + 0.05, "pop")
    c.item(sh, tvset("", 150, 96, False), 1380, 520, 0.9, t0 + 0.2, "pop")
    tc = W(c, "What it had", t0) - 0.2
    c.item(sh, plate("canal", 70), 1380, 760, 1, tc + 0.3, "pop")
    c.item(sh, f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>', 1620, 520, 0.6, tc + 0.6, "pop")


# "Then, in May 2018, the league opened a new broadcasting auction, and a complete newcomer blew everyone away."
def auction_2018(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.1, "MAY", "2018", 1660, 230, 0.75, tab=LFP_B)
    a = char(c, sh, 960, 1010, 1.2, LEAGUE_EXEC, face=0, pose="present", mouth="smile", t0=t0, t1=t1, seed=40)
    c.item(sh, f'<rect x="-180" y="-120" width="360" height="120" fill="{WOOD}" {p.S}/>' + p._t("AUCTION", 0, -40, 44, WHITE), 960, 1010, 1, None)
    label(c, sh, W(c, "broadcasting auction,", t0) - 0.3, "TV RIGHTS AUCTION", 960, 160, "pill", 44)
    for k, look in enumerate((CANAL_EXEC, BEIN_EXEC)):
        char(c, sh, 300 + k * 260, 1010, 1.0, look, face=1, pose="holdup", mouth="smile", t0=t0, t1=t1, seed=41 + k)
    tn = W(c, "a complete newcomer", t0) - 0.3
    n = char(c, sh, 1500, 1010, 1.1, MEDIAPRO_EXEC, face=-1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=44)
    n.enter(tn, "right", 0.5, dist=700)
    tb = W(c, "blew everyone away.", t0) - 0.3
    c.item(sh, f'<circle r="90" fill="{MEDIAPRO_R}" {p.S} stroke-width="6"/>' + p._t("€€€", 0, 18, 52, WHITE), 1580, 470, 1.2, tb, "pop", sfx="pop")


# "Mediapro, a Spanish-Chinese media group that had never operated a television channel in France, agreed to pay €780 million a year for most of the matches, while beIN took another package for €332 million."
def mediapro_780(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("mediapro", 80), 480, 170, 1, t0 + 0.05, "pop")
    ts = W(c, "Spanish-Chinese", t0) - 0.2
    c.item(sh, Y.flag_es(150, 100), 380, 330, 1, ts, "pop")
    c.item(sh, flag_cn(150, 100), 580, 330, 1, ts + 0.15, "pop")
    tn = W(c, "had never operated", t0) - 0.2
    c.item(sh, tvset("", 300, 190, True), 480, 620, 1, tn, "pop")
    c.item(sh, p.stamp_x(160), 480, 620, 1, W(c, "channel in France,", t0) - 0.2, "pop")
    tp = W(c, "€780 million a year", t0) - 0.4
    cheque_eur(c, sh, W(c, "agreed to pay", t0) - 0.3, "LIGUE 1", "€780m", 1300, 380, memo="A YEAR · MOST MATCHES", header="MEDIAPRO",
               s=0.6, write_t=tp, w=1100)
    tb = W(c, "while beIN took", t0) - 0.2
    cheque_eur(c, sh, tb, "LIGUE 1", "€332m", 1300, 800, memo="A YEAR · ANOTHER PACKAGE", header="beIN SPORTS", s=0.6,
               write_t=W(c, "for €332 million.", t0) - 0.2, w=1100)


# "Between those two deals alone, French football had secured more than €1.1 billion a year."
def secured_11(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("mediapro", 60), 520, 220, 1, t0 + 0.05, "pop")
    c.item(sh, plate("bein", 60), 1400, 220, 1, t0 + 0.15, "pop")
    for side, x in ((0, 520), (1, 1400)):
        i = c.item(sh, money_pile(6 if side == 0 else 3), x, 560, 0.9, t0 + 0.3 + side * 0.15, "pop")
        c.tween(i, W(c, "had secured", t0) - 0.2, 0.9, "translate(0 0) scale(0.9)", f"translate({960 - x} 120) scale(0.9)", "power2.inOut")
    tm = W(c, "more than €1.1 billion", t0) - 0.3
    c.handwrite(sh, tm, "€1.1bn+", 960, 880, 110, MONEY, anchor="middle")
    label(c, sh, W(c, "a year.", t0) - 0.2, "A YEAR", 1360, 880, "pill", 40)


# "And the timing seemed perfect. Kylian Mbappé was 19, Neymar had arrived at PSG the summer before, and France was just weeks away from winning the World Cup."
def timing_perfect(c, sh, t0, t1):
    bg(sh, "cork")
    label(c, sh, t0 + 0.1, "PERFECT TIMING?", 960, 120, "pill", 44)
    tm = W(c, "Kylian Mbappé", t0) - 0.3
    ph(c, sh, tm, "mbappe", "KYLIAN MBAPPÉ, PSG, 2018", 430, 540, 460, rot=-3, head=(500, 122), frac=0.3, force=True)   # owner: real photos, never drawn
    c.item(sh, f'<circle r="62" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p._t("19", 0, 20, 58, INK), 430, 930, 1, W(c, "was 19,", t0) - 0.2, "pop")
    tn = W(c, "Neymar had arrived", t0) - 0.3
    ph(c, sh, tn, "neymar", "NEYMAR, PSG, 2018", 960, 560, 460, rot=2, head=(468, 92), frac=0.3, force=True)
    tw = W(c, "winning the World Cup.", t0) - 0.5
    c.item(sh, Y.flag_fr(170, 110), 1500, 330, 1, W(c, "and France", t0) - 0.2, "pop")
    c.item(sh, Y.trophy("big", MUSTARD), 1500, 860, 0.9, tw, "drop", sfx="thud")


# "Now, there's nothing inherently wrong with accepting a higher bid. The question is whether the person making that bid can actually afford it."
def higher_bid(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 480, 1010, 1.2, LEAGUE_EXEC, face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=60)
    paddle = (f'<line x1="0" y1="0" x2="0" y2="160" {p.S} stroke-width="14"/><circle cy="-40" r="90" fill="{MEDIAPRO_R}" {p.S} stroke-width="6"/>'
              + p._t("€780m", 0, -26, 40, WHITE))
    c.item(sh, paddle, 1300, 520, 1, W(c, "a higher bid.", t0) - 0.4, "pop")
    c.item(sh, p.tick(110), 760, 360, 1, W(c, "nothing inherently wrong", t0) - 0.1, "pop")
    tq = W(c, "can actually afford it.", t0) - 0.5
    wallet = (f'<rect x="-150" y="-90" width="300" height="180" rx="22" fill="{WOOD}" {p.S}/><rect x="40" y="-30" width="110" height="60" rx="14" fill="#8E6A48" {p.S} stroke-width="4"/>')
    c.item(sh, wallet, 1500, 860, 1, tq - 0.4, "pop")
    c.item(sh, p.question(110), 1650, 690, 1, tq, "pop")
    label(c, sh, W(c, "The question is", t0) - 0.2, "CAN THEY AFFORD IT?", 1300, 180, "red", 44)


# "Mediapro planned to earn the money back through its own subscription channel, Téléfoot."
def telefoot(c, sh, t0, t1):
    bg(sh, "wall")
    tt = W(c, "subscription channel,", t0) - 0.2
    c.item(sh, tvset(plate("telefoot", 70), 560, 340), 960, 520, 1.1, tt, "pop")
    m = char(c, sh, 360, 1010, 1.1, MEDIAPRO_EXEC, face=1, pose="point", mouth="smile", t0=t0, t1=t1, seed=70)
    te = W(c, "earn the money back", t0) - 0.2
    for k in range(4):
        i = c.item(sh, p.euro_coin(34), 1560, 820, 1, te + k * 0.15, "pop")
        c.tween(i, te + 0.2 + k * 0.15, 0.9, "translate(0 0) scale(1)", f"translate({-1560 + 520 + k * 30} {-820 + 430}) scale(1)", "power2.inOut")
    c.item(sh, p.cash_stack(3, 160), 1600, 860, 1, None)


# "According to a subsequent French Senate investigation, the economics required roughly 2.8 million paying subscribers just to cover the cost of its Ligue 1 rights."
def need_28m(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, dossier("FRENCH SENATE REPORT", "#7FA6A0", 520, 300), 360, 300, 1, t0 + 0.1, "drop", rot=-3)
    tr = W(c, "roughly 2.8 million", t0) - 0.3
    thermo(c, sh, 1100, 960, 820, 0, tr, "2.8m NEEDED")
    tc = W(c, "cover the cost", t0) - 0.2
    c.item(sh, price_tag("THE RIGHTS", None, MEDIAPRO_R, WHITE), 360, 700, 0.9, tc, "pop", rot=-6)
    for k in range(6):
        c.item(sh, f'<circle cy="-60" r="24" fill="{FACE}" {p.S} stroke-width="4"/><path d="M-36 0 Q0 -50 36 0 Z" fill="{SKY}" {p.S} stroke-width="4"/>',
               1500 + (k % 3) * 90, 360 + (k // 3) * 110, 1, W(c, "paying subscribers", t0) - 0.2 + k * 0.06, "pop")


# "And that's before considering the other expenses involved in running a television channel."
def other_costs(c, sh, t0, t1):
    bg(sh, "dark")
    c.item(sh, Y.control_room(8), 0, 0, 1, None)
    te = W(c, "other expenses", t0) - 0.2
    for k, txt in enumerate(("STUDIOS", "CREWS", "MARKETING")):
        c.item(sh, price_tag(txt, None, MUSTARD, INK), 420 + k * 540, 980, 0.9, te + k * 0.2, "pop", rot=(k - 1) * 4)


# "It eventually attracted around half a million subscribers."
def half_million(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, plate("telefoot", 60), 420, 220, 1, None)
    th = W(c, "half a million", t0) - 0.4
    thermo(c, sh, 1100, 960, 820, 0.5 / 2.8, None, "2.8m NEEDED", "~0.5m", th, BRICK)
    for k in range(6):
        col = SKY if k == 0 else "#E4D8B8"
        c.item(sh, f'<circle cy="-60" r="24" fill="{FACE}" {p.S} stroke-width="4"/><path d="M-36 0 Q0 -50 36 0 Z" fill="{col}" {p.S} stroke-width="4"/>',
               300 + k * 90, 560, 1, None)
    label(c, sh, th + 0.8, "A FRACTION", 520, 700, "red", 40)


# "So French football's first mistake wasn't necessarily chasing a billion-euro deal. It was placing so much of its financial future in the hands of a broadcaster with an unproven business model."
def mistake_1(c, sh, t0, t1):
    bg(sh, "paper")
    c.text(sh, t0 + 0.1, "MISTAKE #1", 960, 150, 90, BRICK, style="card", sfx="pop")
    tc = W(c, "chasing a billion-euro", t0) - 0.2
    c.item(sh, price_tag("€1bn DEAL", None, MONEY, WHITE), 520, 430, 1, tc, "pop", rot=-5)
    tp = W(c, "placing so much", t0) - 0.2
    m = char(c, sh, 1200, 1010, 1.1, MEDIAPRO_EXEC, face=1, pose="point", mouth="smile", t0=t0, t1=t1, seed=80)
    i = c.item(sh, basket(300), 1560, 900, 0.8, tp, "drop")
    for k in range(5):
        c.item(sh, egg(), 1480 + k * 40, 850 - (k % 2) * 24, 0.8, tp + 0.3 + k * 0.08, "pop")
    tu = W(c, "unproven business model.", t0) - 0.4
    c.tween(i, tu, 0.25, "translate(0 0) rotate(0) scale(1)", "translate(0 0) rotate(6) scale(1)", "sine.inOut", repeat=3, yoyo=True)
    label(c, sh, tu, "UNPROVEN BUSINESS MODEL", 1400, 440, "red", 40)
