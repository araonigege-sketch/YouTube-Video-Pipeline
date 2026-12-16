"""Part 4 — the salary budget, Messi, the Designated Player rule born for Beckham, and Inter Miami's rise."""
from common import (BANKER, COMMISH, COSMOS_EXEC, HOST, INVESTOR, MLS_EXEC, MLS_EXEC2, NAVY, OWNER_A, OWNER_B, US_FAN, C, Char, K, L,
                    PH, W, X, Y, bg, cal, char, crest, door, label, logo, money_pile, p, player, shield, tv_screen, us_map,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from sc3 import mls_badge, price_tag

PINK = "#F2B3C6"
RETRO = "#E7D3AE"
MIA_OWNER = dict(hair="slick", hair_color="#5A4632", **C.executive("black", tie=PINK, pin=PINK))
MESSI = dict(hair="side", hair_color="#5A4632", beard=True)


def messi(c, sh, x, y, s=1.2, face=0, pose="rest", mouth="smile", t0=0, t1=0, seed=0):
    return player(c, sh, "intermiami", x, y, s, face=face, pose=pose, mouth=mouth, number="10", t0=t0, t1=t1, seed=seed, **MESSI)


def jar(label_txt="SALARY BUDGET", w=360, h=420, fill=0.0):
    """A glass jar on its side label: the salary budget."""
    lvl = h * fill
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="40" fill="#E4EEF0" opacity=".9" {p.S}/>'
            + (f'<rect x="{-w / 2 + 14}" y="{-lvl}" width="{w - 28}" height="{lvl - 14}" rx="26" fill="{MONEY}" opacity=".85"/>' if fill else "")
            + f'<rect x="{-w / 2 - 14}" y="{-h - 40}" width="{w + 28}" height="54" rx="12" fill="{WOOD}" {p.S}/>'
            f'<rect x="{-w / 2 + 30}" y="{-h * 0.62}" width="{w - 60}" height="96" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>'
            + p._t(label_txt, 0, -h * 0.62 + 60, min(30, (w - 80) / (0.66 * len(label_txt))), INK))


# 351.6 "Under the league's own rules,"
def rulebook(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    book = (f'<rect x="-460" y="-300" width="920" height="600" rx="14" fill="{NAVY}" {p.S}/>'
            f'<rect x="-430" y="-276" width="420" height="552" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>'
            f'<rect x="10" y="-276" width="420" height="552" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>'
            + "".join(f'<line x1="-390" y1="{-200 + k * 50}" x2="-60" y2="{-200 + k * 50}" stroke="{INK2}" stroke-width="4" opacity=".5"/>'
                      f'<line x1="50" y1="{-200 + k * 50}" x2="390" y2="{-200 + k * 50}" stroke="{INK2}" stroke-width="4" opacity=".5"/>' for k in range(9)))
    c.item(sh, book, 960, 560, 1, t0 + 0.05, "up")
    c.item(sh, mls_badge(80), 740, 380, 1, t0 + 0.35, "pop")
    label(c, sh, W(c, "rules,", t0) - 0.2, "MLS ROSTER RULES", 960, 140, "tag", 50)


# 353.0 "each MLS club's salary budget for 2026 was $6.425 million."
def budget_jar(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, jar("SALARY BUDGET", 380, 460, 0.55), 760, 900, 1, t0 + 0.05, "up")
    cal(c, sh, W(c, "2026", t0) - 0.3, "SEASON", "2026", 1500, 300, 0.85, how="pop")
    tw = W(c, "$6.425", t0)
    c.handwrite(sh, tw - 0.1, "$6.425 million", 1080, 700, 100, INK, d=0.9)
    label(c, sh, W(c, "each", t0), "PER CLUB", 760, 290, "tag", 44)


# 360.5 "Messi, on his own,"
def messi_alone(c, sh, t0, t1):
    bg(sh, "paper")
    m = messi(c, sh, 960, 1010, 1.45, t0=t0, t1=t1, seed=1)
    m.enter(t0 + 0.05, "pop", 0.4)
    label(c, sh, W(c, "own,", t0) - 0.2, "ON HIS OWN", 960, 200, "pill", 54)


# 362.3 "has guaranteed compensation of around $28.3 million a year."
def messi_pile(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, jar("SALARY BUDGET", 220, 280, 0.55), 340, 900, 1, None)
    m = messi(c, sh, 760, 1010, 1.25, face=1, t0=t0, t1=t1, seed=2)
    tw = W(c, "$28.3", t0)
    for k in range(4):
        c.item(sh, money_pile(8), 1360, 960 - k * 150, 1.15, tw - 0.9 + k * 0.15, "drop" if k else "up")
    c.handwrite(sh, tw - 0.1, "$28.3 million a year", 1000, 200, 84, INK, d=1.0)
    m.pose(tw + 0.3, "present").mouth(tw + 0.3, "grin")
    label(c, sh, W(c, "guaranteed", t0), "GUARANTEED COMPENSATION", 960, 330, "tag", 36)


# 367.3 "That's more than the combined player compensation of 25 of the league's 30 clubs."
def more_than_25(c, sh, t0, t1):
    bg(sh, "paper")
    beam = c.uid("beam")
    sh.add(f'<g transform="translate(960 640)"><rect x="-30" y="0" width="60" height="320" fill="{INK2}" {p.S}/>'
           f'<g id="{beam}" transform="rotate(0)"><rect x="-680" y="-16" width="1360" height="32" rx="10" fill="{WOOD}" {p.S}/>'
           f'<g transform="translate(-560 -16)"><rect x="-190" y="-26" width="380" height="26" rx="8" fill="{MUSTARD}" {p.S} stroke-width="5"/></g>'
           f'<g transform="translate(560 -16)"><rect x="-190" y="-26" width="380" height="26" rx="8" fill="{MUSTARD}" {p.S} stroke-width="5"/></g></g></g>')
    t25 = W(c, "25", t0) - 0.4
    tt = t25 + 0.9
    dy = 560 * 0.1045                       # sin(6°)
    wr = c.uid("wr")
    sh.add(f'<g id="{wr}" transform="translate(0 0)">')
    for k in range(25):
        x = 960 + 560 + (k % 5 - 2) * 72
        y = 640 - 42 - 70 - (k // 5) * 74
        c.item(sh, shield([NAVY, BRICK, MONEY, SKY, "#2F5D9E"][k % 5], 64), x, y, 1, t25 + k * 0.03, "pop")
    sh.add('</g>')
    m = messi(c, sh, 960 - 560, 600, 0.75, t0=t0, t1=t1, seed=3)
    c.tw(f'tl.to("#{beam}",{{attr:{{transform:"rotate(-6)"}},duration:0.8,ease:"power2.inOut"}},{tt:.3f});'
         f'tl.fromTo("#{wr}",{{attr:{{transform:"translate(0 0)"}}}},{{attr:{{transform:"translate(0 {-dy:.0f})"}},duration:0.8,ease:"power2.inOut",immediateRender:false}},{tt:.3f});')
    m.move(tt, 0.8, y=600 + dy)
    c.mark(tt)
    label(c, sh, W(c, "25", t0), "25 CLUBS' PLAYER PAY", 1520, 120, "tag", 40)
    label(c, sh, W(c, "combined", t0) - 0.2, "MESSI", 400, 200, "pill", 48)


# 373.7 "Now, you might reasonably wonder whether somebody at MLS has forgotten how arithmetic works."
def arithmetic(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 1360, 1010, 1.3, MLS_EXEC, face=-1, pose="think", mouth="o", t0=t0, t1=t1, seed=4)
    calc = (f'<rect x="-200" y="-280" width="400" height="560" rx="30" fill="#3B4650" {p.S}/>'
            f'<rect x="-160" y="-240" width="320" height="110" rx="10" fill="#CFE0DC" {p.S} stroke-width="5"/>'
            + "".join(f'<rect x="{-150 + (k % 4) * 78}" y="{-100 + (k // 4) * 92}" width="64" height="70" rx="10" fill="{CREAM}" {p.S} stroke-width="4"/>' for k in range(16)))
    c.item(sh, calc, 640, 560, 1, t0 + 0.05, "up")
    ex.pose(W(c, "wonder", t0), "shrug")
    c.item(sh, mls_badge(70), 1360, 300, 1, W(c, "somebody", t0), "pop")
    c.item(sh, p._t("6.425 < 28.3", 0, 18, 40, INK), 640, 375, 1, W(c, "arithmetic", t0) - 0.3, "pop")
    for k in range(3):
        c.item(sh, p.question(80), 1560 + k * 90, 360 - k * 40, 1, W(c, "forgotten", t0) + k * 0.1, "pop")


# 380.0 "But the salary budget isn't a ceiling on what a team can actually pay."
def not_ceiling(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-960" y="-40" width="1920" height="80" fill="#9AA3A8" {p.S}/>' + p._t("SALARY BUDGET", -500, 14, 40, INK), 960, 360, 1, None)
    tc = W(c, "ceiling", t0)
    stack = c.uid("stk")
    sh.add(f'<g id="{stack}" transform="translate(0 0) scale(1)">'
           + "".join(f'<g transform="translate(1200 {960 - k * 120})">{money_pile(6)}</g>' for k in range(5)) + '</g>')
    c.tween(stack, tc - 0.4, 0.01, "translate(0 600) scale(1)", "translate(0 600) scale(1)", "none")
    c.tw(f'tl.set("#{stack}",{{attr:{{transform:"translate(0 600) scale(1)"}}}},{sh.t0:.3f});')
    c.tween(stack, tc, 1.0, "translate(0 600) scale(1)", "translate(0 -60) scale(1)", "power2.out")
    hole = f'<path d="M-160 -40 L-60 -60 L40 -30 L150 -60 L170 40 L60 60 L-60 40 L-170 50 Z" fill="{X.WALL}" {p.S} stroke-width="5"/>'
    c.item(sh, hole, 1200, 360, 1, tc + 0.6, "pop")
    label(c, sh, W(c, "isn't", t0), "NOT A CEILING", 520, 640, "red", 56)


# 384.9 "And its most famous exception exists because American soccer wanted David Beckham."
def beckham(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("beckham")
    tb = W(c, "David Beckham.", t0)
    if ph:
        K.photo(c, sh, tb - 0.5, ph, "David Beckham, LA Galaxy", 1180, 520, 560, rot=3, credit="beckham")
    else:
        pl = player(c, sh, "galaxy", 1180, 1010, 1.35, face=-1, number="23", t0=t0, t1=t1, seed=5, hair="slick", hair_color="#C9A46A")
        pl.enter(tb - 0.6, "right", 0.5, dist=700)
        label(c, sh, tb, "DAVID BECKHAM", 1180, 220, "pill", 54)
    c.item(sh, crest("galaxy", 150, "LAG", NAVY), 1640, 220, 1, tb, "pop")
    c.item(sh, Y.signboard("EXCEPTION", 340, MUSTARD, INK, 48), 520, 520, 1, W(c, "exception", t0) - 0.2, "pop", rot=-4)


# 390.8 "Ahead of the 2007 season,"
def season_2007(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "SEASON", "2007", 960, 520, 1.4)
    c.item(sh, crest("galaxy", 130, "LAG", NAVY), 1460, 380, 1, t0 + 0.4, "pop")


# 392.4 "MLS introduced the Designated Player rule,"
def dp_rule(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    pg = (f'<rect x="-360" y="-420" width="720" height="840" rx="10" fill="{WHITE}" {p.S}/>'
          + p._t("RULE", -200, -330, 44, INK2)
          + "".join(f'<line x1="-280" y1="{-120 + k * 56}" x2="{280 - (k % 3) * 80}" y2="{-120 + k * 56}" stroke="{INK2}" stroke-width="5" opacity=".45"/>' for k in range(8)))
    c.item(sh, pg, 960, 560, 1, t0 + 0.05, "up")
    c.item(sh, mls_badge(60), 1200, 230, 1, t0 + 0.3, "pop")
    c.handwrite(sh, W(c, "Designated", t0) - 0.1, "Designated Player rule", 660, 370, 64, INK, d=0.9, box=(620, 300, 1300, 420), surface="cream")
    c.item(sh, f'<circle r="90" fill="none" stroke="{BRICK}" stroke-width="10"/>' + p._t("NEW", 0, 16, 46, BRICK), 1240, 800, 1,
           W(c, "introduced", t0), "stamp", rot=-12, sfx="stamp")


# 395.9 "allowing clubs to sign stars like Beckham"
def sign_star(c, sh, t0, t1):
    bg(sh, "wall")
    own = char(c, sh, 520, 1010, 1.25, OWNER_A, face=1, pose="present", t0=t0, t1=t1, seed=6)
    st = player(c, sh, "galaxy", 1380, 1010, 1.25, face=-1, number="23", t0=t0, t1=t1, seed=7, hair="slick", hair_color="#C9A46A")
    c.item(sh, p.letter(("CONTRACT", "", "")), 960, 640, 0.7, t0 + 0.2, "pop")
    label(c, sh, t0 + 0.3, "DESIGNATED PLAYER", 960, 220, "pill", 50)
    ts = W(c, "sign", t0)
    st.pose(ts + 0.1, "shake").mouth(ts + 0.1, "grin")
    own.pose(ts + 0.1, "shakeL")
    c.item(sh, p.sparkle_star(40), 1460, 380, 1, W(c, "stars", t0), "pop")


# 397.7 "without counting their entire salary against the budget."
def not_counted(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, jar("SALARY BUDGET", 380, 460, 0.45), 600, 920, 1, None)
    tw = W(c, "entire salary", t0)
    for k in range(3):
        c.item(sh, money_pile(8), 1360, 960 - k * 150, 1.1, tw - 0.6 + k * 0.12, "drop" if k else "up")
    label(c, sh, tw, "STAR'S SALARY", 1360, 330, "tag", 40)
    sl = c.item(sh, money_pile(2), 1240, 560, 0.8, None)
    tb = W(c, "budget.", t0)
    c.tween(sl, tb - 0.5, 0.8, "translate(0 0) scale(0.8)", "translate(-640 160) scale(0.6)", "power2.inOut")
    label(c, sh, tb, "ONLY PART COUNTS", 600, 300, "pill", 44)


# 402.2 "In 2026, a player like Messi counted for just $803,125."
def counted_803(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, jar("SALARY BUDGET", 380, 460, 0.45), 520, 920, 1, None)
    m = messi(c, sh, 1440, 1010, 1.2, face=-1, t0=t0, t1=t1, seed=8)
    cal(c, sh, t0 + 0.05, "SEASON", "2026", 1700, 230, 0.7)
    tw = W(c, "$803,125.", t0)
    sl = c.item(sh, money_pile(1), 1180, 640, 0.6, tw - 0.6, "pop")
    c.tween(sl, tw - 0.3, 0.7, "translate(0 0) scale(0.6)", "translate(-660 140) scale(0.5)", "power2.inOut")
    c.handwrite(sh, tw - 0.1, "$803,125", 820, 300, 110, INK, d=0.8)
    label(c, sh, W(c, "counted", t0), "COUNTS AGAINST THE BUDGET", 760, 160, "tag", 36)


# 409.3 "Inter Miami pays the rest outside the budget."
def pays_rest(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, jar("SALARY BUDGET", 300, 380, 0.5), 360, 920, 1, None)
    own = char(c, sh, 900, 1010, 1.25, MIA_OWNER, face=1, pose="present", t0=t0, t1=t1, seed=9)
    c.item(sh, f'<circle r="80" fill="{WHITE}" {p.S}/>' + crest("intermiami", 120, "MIA", PINK), 900, 260, 1, t0 + 0.1, "pop")
    tr = W(c, "the rest", t0)
    for k in range(3):
        c.item(sh, money_pile(8), 1480, 960 - k * 150, 1.1, tr - 0.4 + k * 0.12, "drop" if k else "up")
    label(c, sh, W(c, "outside", t0), "OUTSIDE THE BUDGET", 1480, 380, "pill", 40)


# 412.5 "It's one of several exceptions that let MLS control spending"
def several_exceptions(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    for k, txt in enumerate(("DESIGNATED PLAYERS", "EXCEPTION", "EXCEPTION")):
        card = (f'<rect x="-250" y="-160" width="500" height="320" rx="14" fill="{WHITE}" {p.S}/>'
                + p._t(txt, 0, -90, 34 if k == 0 else 40, INK)
                + "".join(f'<line x1="-180" y1="{-20 + j * 50}" x2="180" y2="{-20 + j * 50}" stroke="{INK2}" stroke-width="5" opacity=".45"/>' for j in range(3)))
        c.item(sh, card, 450 + k * 510, 520 + (k % 2) * 40, 0.92, t0 + 0.1 + k * 0.25, "drop", rot=-6 + k * 6)
    label(c, sh, W(c, "control spending", t0), "SPENDING STILL CONTROLLED", 960, 920, "tag", 44)


# 416.0 "while still attracting the global stars who bring in new fans and sponsors."
def stars_fans(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    m = messi(c, sh, 960, 1010, 1.3, t0=t0, t1=t1, seed=10)
    c.item(sh, p.sparkle_star(50), 1080, 470, 1, W(c, "global stars", t0), "pop")
    tf = W(c, "fans", t0)
    for k in range(4):
        fan = char(c, sh, 260 + k * 150 if k < 2 else 1500 + (k - 2) * 150, 1010, 0.8, US_FAN if k % 2 else dict(hair="long", **C.fan("intermiami")),
                   face=1 if k < 2 else -1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=11 + k)
        fan.enter(tf - 0.2 + k * 0.08, "up", 0.4, dist=400)
    ts = W(c, "sponsors.", t0)
    for k in range(3):
        board = f'<rect x="-150" y="-50" width="300" height="100" rx="10" fill="{[MUSTARD, WHITE, SKY][k]}" {p.S}/>' + p._t("SPONSOR", 0, 14, 36, INK)
        c.item(sh, board, 480 + k * 480, 200, 1, ts - 0.3 + k * 0.1, "drop")


# 421.6 "And look at what that has done."
def look_done(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 760, 1010, 1.35, HOST, face=1, t0=t0, t1=t1, seed=15)
    host.pose(t0 + 0.1, "present").mouth(t0 + 0.1, "grin")
    c.item(sh, f'<circle r="140" fill="{WHITE}" {p.S}/>' + crest("intermiami", 200, "MIA", PINK), 1340, 460, 1, t0 + 0.3, "pop")


# 423.6 "According to Sportico, Inter Miami overtook LAFC in 2026"
def overtook(c, sh, t0, t1):
    bg(sh, "paper")
    track = f'<rect x="-860" y="-150" width="1720" height="300" rx="150" fill="#C9A47A" {p.S}/><line x1="-760" y1="0" x2="760" y2="0" stroke="{WHITE}" stroke-width="6" stroke-dasharray="40 30"/>'
    c.item(sh, track, 960, 620, 1, None)
    c.item(sh, f'<rect x="-4" y="-150" width="8" height="300" fill="{WHITE}"/>', 1700, 620, 1, None)
    a = c.item(sh, f'<circle r="80" fill="{WHITE}" {p.S}/>' + crest("lafc", 120, "LAFC", "#22282C"), 600, 540, 1, None)
    b = c.item(sh, f'<circle r="80" fill="{WHITE}" {p.S}/>' + crest("intermiami", 120, "MIA", PINK), 300, 700, 1, None)
    to = W(c, "overtook", t0)
    c.tween(a, t0 + 0.1, 3.0, "translate(0 0) scale(1)", "translate(800 0) scale(1)", "none")
    c.tween(b, t0 + 0.1, 3.0, "translate(0 0) scale(1)", "translate(1300 0) scale(1)", "power1.in")
    K.news(c, sh, t0 + 0.05, "SPORTICO", "MLS franchise valuations", 960, 180, 900, date="2026")
    c.mark(to)


# 429.3 "to become the most valuable club in the league, at $1.45 billion."
def most_valuable(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.podium_steps(("2", "1", "3")), 960, 980, 1.2, None)
    c.item(sh, f'<circle r="100" fill="{WHITE}" {p.S}/>' + crest("intermiami", 150, "MIA", PINK), 960, 470, 1, t0 + 0.1, "drop")
    c.item(sh, f'<circle r="80" fill="{WHITE}" {p.S}/>' + crest("lafc", 120, "LAFC", "#22282C"), 600, 590, 1, t0 + 0.3, "pop")
    tw = W(c, "$1.45", t0)
    c.handwrite(sh, tw - 0.1, "$1.45 billion", 1180, 300, 100, INK, d=0.8)
    label(c, sh, W(c, "most valuable", t0), "MOST VALUABLE CLUB", 960, 140, "pill", 48)


# 434.4 "That season, Miami were involved in eight of the 10 best-attended matches in MLS."
def best_attended(c, sh, t0, t1):
    bg(sh, "paper")
    te = W(c, "eight", t0) - 0.2
    for k in range(10):
        x, y = 370 + (k % 5) * 295, 420 + (k // 5) * 300
        tk = (f'<rect x="-120" y="-90" width="240" height="180" rx="14" fill="{WHITE}" {p.S}/>'
              + p._t(f"#{k + 1}", -70, -40, 32, INK2))
        c.item(sh, tk, x, y, 1, t0 + 0.05 + k * 0.04, "pop")
        if k not in (4, 8):
            c.item(sh, crest("intermiami", 90, "MIA", PINK), x + 20, y + 20, 1, te + k * 0.07, "pop")
    label(c, sh, W(c, "best-attended", t0), "TOP 10 CROWDS", 960, 140, "tag", 48)
    c.handwrite(sh, W(c, "matches", t0) - 0.1, "8 of 10", 1560, 960, 90, INK, d=0.5)


# 440.9 "Which is a little ironic."
def ironic(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=16)
    host.pose(t0 + 0.1, "shrug").mouth(t0 + 0.2, "grin")
    c.item(sh, f'<rect x="-30" y="-30" width="60" height="60" rx="10" fill="{MUSTARD}" {p.S} stroke-width="4"/>', 1260, 400, 0.001, None)
    label(c, sh, W(c, "ironic.", t0) - 0.2, "IRONIC", 1360, 400, "pill", 56)


# 442.5 "MLS was designed partly to avoid repeating the mistakes of the Cosmos era."
def cosmos_mistakes(c, sh, t0, t1):
    bg(sh, "wall")
    frame = f'<rect x="-280" y="-220" width="560" height="440" rx="12" fill="{RETRO}" stroke="{WOOD}" stroke-width="24"/>'
    c.item(sh, frame, 560, 470, 1, None)
    c.item(sh, crest("cosmos", 200, "NYC", "#2F7D4A"), 560, 440, 1, W(c, "Cosmos", t0) - 0.3, "pop")
    label(c, sh, W(c, "mistakes", t0), "THE COSMOS ERA", 560, 760, "tag", 40)
    c.item(sh, mls_badge(110), 1360, 380, 1, t0 + 0.1, "pop")
    c.item(sh, Y.signboard("DON'T REPEAT", 440, BRICK, WHITE, 44), 1360, 620, 1, W(c, "avoid", t0), "pop", rot=-3)



# 448.1 "Now its most valuable club has a global superstar,"
def miami_superstar(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True, night=True))
    sh.surface = "busy"
    m = messi(c, sh, 960, 1010, 1.4, t0=t0, t1=t1, seed=17)
    c.item(sh, f'<circle r="90" fill="{WHITE}" {p.S}/>' + crest("intermiami", 130, "MIA", PINK), 420, 300, 1, t0 + 0.05, "pop")
    ts = W(c, "superstar,", t0)
    for k in range(5):
        c.item(sh, p.sparkle_star(30 + (k % 2) * 12), 700 + k * 130, 300 - (k % 2) * 60, 1, ts - 0.4 + k * 0.08, "pop")
    m.pose(ts, "wave").mouth(ts, "grin")


# 451.0 "the biggest payroll in the league"
def payroll(c, sh, t0, t1):
    bg(sh, "paper")
    base = 940
    hs = [140, 180, 120, 160, 200, 150, 130, 520, 170, 110]
    tp = W(c, "payroll", t0) - 0.5
    for k, h in enumerate(hs):
        x = 420 + k * 120
        col = PINK if k == 7 else "#CFC3A4"
        i = c.uid("pb")
        sh.add(f'<g transform="translate({x} {base})"><g id="{i}" transform="translate(0 0) scale(1 0.001)"><rect x="-44" y="{-h}" width="88" height="{h}" fill="{col}" {p.S} stroke-width="5"/></g></g>')
        c.tween(i, tp + k * 0.04, 0.5, "translate(0 0) scale(1 0.001)", "translate(0 0) scale(1 1)", "power2.out")
    c.item(sh, f'<circle r="60" fill="{WHITE}" {p.S}/>' + crest("intermiami", 90, "MIA", PINK), 420 + 7 * 120, base - 520 - 80, 1, tp + 0.8, "pop")
    c.item(sh, f'<line x1="-640" y1="0" x2="640" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    label(c, sh, W(c, "biggest", t0), "BIGGEST PAYROLL", 760, 200, "tag", 48)


# 452.9 "and crowds that follow it from city to city."
def follow_crowds(c, sh, t0, t1):
    pts = us_map(c, sh, None, keys=("mia", "la", "ny", "chi", "sea", "dal", "atl", "tor"))
    mx, my = pts["mia"]
    c.item(sh, f'<circle r="54" fill="{WHITE}" {p.S}/>' + crest("intermiami", 80, "MIA", PINK), mx, my - 60, 1, t0 + 0.05, "pop")
    tc = W(c, "city to city.", t0) - 0.8
    for k, key in enumerate(("atl", "ny", "chi", "dal", "la", "sea", "tor")):
        x, y = pts[key]
        i = c.uid("arc")
        L_ = 2600
        cx, cy = (mx + x) / 2, min(my, y) - 220
        sh.add(f'<path id="{i}" d="M{mx} {my - 60} Q{cx:.0f} {cy:.0f} {x} {y}" fill="none" stroke="{BRICK}" stroke-width="6" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>')
        c.draw_on(f"#{i}", tc + k * 0.1, 0.7, L_)
        c.item(sh, "".join(f'<circle cx="{(j % 3) * 22 - 22}" cy="{-(j // 3) * 22}" r="10" fill="{[PINK, MUSTARD, BRICK][j % 3]}" {p.S} stroke-width="3"/>' for j in range(6)),
               x, y - 20, 1, tc + 0.5 + k * 0.1, "pop")
    label(c, sh, W(c, "crowds", t0), "CROWDS FOLLOW", 960, 120, "tag", 48)


# 456.6 "The difference is that MLS has built a system designed to accommodate that kind of ambition"
def accommodate(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    bld = (f'<rect x="-520" y="-560" width="1040" height="560" fill="{WHITE}" {p.S}/>'
           + "".join(f'<rect x="{-470 + (k % 5) * 190}" y="{-500 + (k // 5) * 170}" width="150" height="120" rx="8" fill="{SKY}" {p.S} stroke-width="5"/>' for k in range(15)))
    c.item(sh, bld, 760, 1000, 1, None)
    c.item(sh, mls_badge(90), 760, 360, 1, t0 + 0.05, "pop")
    ta = W(c, "accommodate", t0)
    wing = (f'<rect x="0" y="-420" width="420" height="420" fill="{PINK}" {p.S}/>'
            f'<rect x="80" y="-340" width="260" height="200" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>')
    c.item(sh, wing, 1280, 1000, 1, ta - 0.4, "left")
    c.item(sh, p.sparkle_star(40), 1490, 560, 1, ta + 0.1, "pop")
    label(c, sh, W(c, "system", t0), "A SYSTEM WITH ROOM FOR STARS", 960, 120, "tag", 40)


# 461.4 "without allowing it to bring down the entire league."
def stays_up(c, sh, t0, t1):
    bg(sh, "paper")
    lay = [(-180, 0), (-60, 0), (60, 0), (180, 0), (-120, -110), (0, -110), (120, -110), (-60, -220), (60, -220), (0, -330)]
    for k, (x, y) in enumerate(lay):
        col = PINK if k == 9 else [MUSTARD, NAVY, SKY, WHITE][k % 4]
        c.item(sh, f'<rect x="-58" y="-50" width="116" height="100" rx="8" fill="{col}" {p.S} stroke-width="5"/>', 760 + x, 950 + y, 1, None)
    tb = W(c, "bring down", t0)
    c.item(sh, p.tick(160), 1400, 560, 1, W(c, "entire league.", t0) - 0.3, "stamp", sfx="ding")
    label(c, sh, tb, "STILL STANDING", 1400, 820, "pill", 48)
