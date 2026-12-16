"""Part 8: getting by meanwhile — losses and debt, selling players, the Under-17s, the 1% problem, Galliani."""
from common import (HOST, PRESIDENT, ENGLISH_EXEC, C, Char, K, L, PH, W, X, Y, bg, char, label, logo, p, project,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)

COACH = dict(hair="bald", hair_color="#7D8A90", glasses=True, **C.casual("#22385E", "#22385E", scarf="#2F6DB5"))


# 768.7 "Of course, new stadiums take years."
def take_years(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    c.item(sh, X.crane(620), 1500, 900, 1, None)
    st = c.item(sh, Y.new_stadium(1000, "#2E4766"), 760, 900, 1, None)
    c.tween(st, t0 + 0.1, t1 - t0 - 0.2, "translate(0 0) scale(0.2)", "translate(0 0) scale(1)", "power1.inOut")
    for k, yr in enumerate(("YEAR 1", "YEAR 2", "YEAR 3")):
        label(c, sh, t0 + 0.2 + k * 0.8, yr, 260, 160, "tag", 40, out=t0 + 0.95 + k * 0.8 if k < 2 else None)


# 771.8 "So how do Italian clubs keep going in the meantime?"
def meantime(c, sh, t0, t1):
    bg(sh, "wall")
    pres = char(c, sh, 860, 1000, 1.45, PRESIDENT, face=1, pose="think", mouth="flat", t0=t0, t1=t1, seed=1)
    c.item(sh, Y.stopwatch(110), 1400, 420, 1, t0 + 0.1, "pop")
    c.item(sh, p.question(140), 1400, 720, 1, W(c, "meantime?", t0) - 0.2, "pop")


# 775.3 "That's where the picture gets less comfortable."
def less_comfortable(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 960, 1250, 2.4, HOST, face=0, pose="rest", mouth="flat", brows="worry", t0=t0, t1=t1, seed=2)
    h.pose(W(c, "comfortable.", t0) - 0.3, "facepalm")


# 778.3 "According to the federation's December 2026 report,"
def figc_report(c, sh, t0, t1):
    bg(sh, "desk")
    lg = L("figc")
    K.news(c, sh, t0 + 0.1, "FIGC", "Report: Italian professional football lost €760m in 2024–25; debts of €5.8bn",
           960, 520, 1120, date="December 2026", logo=c.asset(lg) if lg else None)


# 782.0 "Italian professional clubs lost €760 million in the 2024-25 season,"
def losses(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<ellipse rx="260" ry="70" fill="#22282C" {p.S}/>', 960, 860, 1, t0 + 0.05, "grow")
    for k in range(10):
        i = c.uid("lc")
        x = 700 + (k % 5) * 130
        sh.add(f'<g transform="translate({x} 200)"><g id="{i}" transform="translate(0 0)">{p.euro_coin(34)}</g></g>')
        c.tween(i, t0 + 0.2 + k * 0.15, 0.8, "translate(0 0)", f"translate({960 - x} 660)", "power2.in")
    c.handwrite(sh, W(c, "€760", t0) - 0.2, "−€760m", 1360, 420, 130, BRICK, d=0.6)
    ts = W(c, "season,", t0)
    label(c, sh, ts - 1.0, "2024–25 · ALL PROFESSIONAL CLUBS", 960, 140, "tag", 40)
    c.item(sh, logo("figc", 0, 0, 100), 1700, 820, 1, ts - 0.4, "pop")


# 788.9 "with debts of €5.8 billion."
def debts(c, sh, t0, t1):
    bg(sh, "paper")
    pres = char(c, sh, 520, 1000, 1.3, PRESIDENT, face=1, pose="rest", mouth="frown", brows="worry", t0=t0, t1=t1, seed=3)
    c.item(sh, Y.chain_ball("€5.8bn"), 1100, 900, 1.2, W(c, "debts", t0) - 0.2, "drop")
    pres.pose(W(c, "billion.", t0) - 0.2, "facepalm")
    c.handwrite(sh, W(c, "billion.", t0) - 0.1, "debts", 1000, 420, 90, BRICK, d=0.5, sfx=None)


# 793.1 "That covers the whole professional game, not just Serie A."
def whole_game(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.pyramid(("SERIE A", "SERIE B", "SERIE C"), lit=(0, 1, 2)), 960, 980, 1, t0 + 0.05, "up")
    label(c, sh, W(c, "whole", t0), "THE WHOLE PROFESSIONAL GAME", 960, 160, "card", 44)


# 796.6 "But it's why so many clubs balance their books"
def balance_books(c, sh, t0, t1):
    bg(sh, "paper")
    debt = f'<rect x="-90" y="-120" width="180" height="120" rx="10" fill="{BRICK}" {p.S}/>' + p._t("DEBT", 0, -48, 36, WHITE)
    c.item(sh, Y.scale(debt, "", tilt=-12), 960, 980, 1, t0 + 0.05, "up")
    label(c, sh, W(c, "balance", t0), "BALANCING THE BOOKS", 960, 140, "tag", 48)


# 799.6 "by selling their best players."
def sell_stars(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    star = Char(c, 760, 1000, 1.3, face=1, pose="rest", mouth="flat", hair="curly", **C.player("roma", "10"))
    sh.add(star.svg())
    suitcase = f'<rect x="-60" y="-90" width="120" height="90" rx="10" fill="{WOOD}" {p.S}/><path d="M-20 -90 L-20 -110 L20 -110 L20 -90" fill="none" {p.S} stroke-width="5"/>'
    c.item(sh, suitcase, 900, 1000, 1, t0 + 0.1, "pop")
    ts = W(c, "selling", t0)
    star.walk(ts, t1, 2200)
    for k in range(4):
        c.item(sh, p.euro_coin(30), 440 + k * 70, 600, 1, ts + 0.3 + k * 0.1, "drop")
    c.item(sh, p.plane(), 1500, 200, 0.6, ts + 0.4, "left")


# 802.7 "Italy is producing exceptional young footballers."
def academy(c, sh, t0, t1):
    bg(sh, "sky", sky="#CFE0DC", ground="#6FA36A", horizon=760)
    for k in range(5):
        c.item(sh, '<path d="M-24 0 L0 -50 L24 0 Z" fill="#E07B39" stroke="#165A5C" stroke-width="4"/>', 300 + k * 330, 980, 1, None)
    for k in range(4):
        kid = char(c, sh, 460 + k * 330, 1000, 0.8, C.player("italy", str(k + 7)), face=0, hair=["curly", "short", "side", "quiff"][k], t0=t0, t1=t1, seed=4 + k)
        kid.enter(t0 + 0.1 + k * 0.12, "pop", 0.4)
        kid.pose(W(c, "exceptional", t0) + k * 0.1, "celebrate").mouth(W(c, "exceptional", t0), "grin")
    label(c, sh, W(c, "young", t0), "ITALY'S YOUNG TALENT", 960, 150, "card", 50)


# 806.0 "The Under-17s won the European Championship in 2024 and again in 2026."
def u17_euros(c, sh, t0, t1):
    bg(sh, "night")
    c.item(sh, Y.trophy("slim"), 760, 820, 1.3, t0 + 0.05, "up")
    for k in range(3):
        kid = char(c, sh, 1100 + k * 230, 1010, 0.85, C.player("italy", str(k + 8)), face=-1, hair=["curly", "short", "side"][k], pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=8 + k)
    label(c, sh, t0 + 0.2, "UNDER-17 EUROPEAN CHAMPIONS", 960, 140, "card", 44)
    c.handwrite(sh, W(c, "2024", t0), "2024", 300, 520, 96, MUSTARD, d=0.5, sfx=None)
    c.item(sh, p.tick_chip(30), 520, 490, 1, W(c, "2024", t0) + 0.5, "pop")
    c.handwrite(sh, W(c, "2026.", t0) - 0.1, "2026", 300, 680, 96, MUSTARD, d=0.5, sfx=None)
    c.item(sh, p.tick_chip(30), 520, 650, 1, W(c, "2026.", t0) + 0.4, "pop")


# 812.5 "And on 13 December 2026, they beat Spain 3–1"
def u17_final(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True))
    c.item(sh, X.scoreboard(["ITALY  3 – 1  SPAIN", "U-17 WORLD CUP FINAL"]), 960, 240, 1, None)
    a = char(c, sh, 640, 1000, 1.15, C.player("italy", "10"), face=1, hair="curly", t0=t0, t1=t1, seed=11)
    b = char(c, sh, 1300, 1000, 1.15, C.player("spain", "9"), face=-1, hair="short", t0=t0, t1=t1, seed=12)
    tb = W(c, "beat", t0)
    a.pose(tb, "celebrate").mouth(tb, "grin")
    b.pose(tb + 0.1, "facepalm").mouth(tb + 0.1, "frown")
    c.handwrite(sh, t0 + 0.2, "13 Dec 2026", 140, 560, 70, INK, d=0.6, sfx=None, surface="busy")


# 815.6 "to win the World Cup for the first time."
def u17_world_cup(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True))
    for k in range(4):
        kid = char(c, sh, 520 + k * 290, 1010, 0.95, C.player("italy", str(7 + k)), face=0, hair=["curly", "short", "side", "quiff"][k], pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=13 + k)
        kid.jump(t0 + 0.2 + k * 0.1, 40)
    c.item(sh, Y.trophy("big"), 960, 540, 1, t0 + 0.1, "down")
    for k in range(12):
        conf = f'<rect x="-8" y="-14" width="16" height="28" rx="3" fill="{[MUSTARD, SKY, BRICK, MONEY][k % 4]}"/>'
        c.item(sh, conf, 200 + k * 140, 180 + (k % 3) * 70, 1, t0 + 0.2 + k * 0.05, "drop", rot=k * 25)
    label(c, sh, W(c, "first", t0), "FOR THE FIRST TIME", 960, 120, "card", 50)


# 819.8 "And yet, according to that same federation report,"
def bench_kid(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    c.item(sh, Y.bench(), 960, 1000, 1.2, None)
    kid = char(c, sh, 960, 1000, 1.0, C.player("italy", "18"), face=0, pose="rest", mouth="frown", hair="curly", t0=t0, t1=t1, seed=17)
    lg = L("figc")
    if lg:
        c.item(sh, X.logo(lg, 0, 0, 100), 1700, 130, 1, t0 + 0.1, "pop")
    label(c, sh, t0 + 0.3, "ON THE BENCH", 960, 150, "tag", 48)


# 824.0 "Italian players under 21 accounted for just over 1% of the minutes played in Serie A."
def minutes_1pct(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.pie(0.012, 260, BRICK, "#E6DBBE"), 760, 560, 1, t0 + 0.05, "grow")
    c.handwrite(sh, W(c, "1%", t0) - 0.2, "just over 1%", 1100, 420, 110, BRICK, d=0.7)
    label(c, sh, t0 + 0.3, "SERIE A MINUTES · ITALIANS UNDER 21", 960, 120, "tag", 40)
    c.item(sh, logo("seriea", 0, 0, 120), 1400, 720, 1, W(c, "Serie", t0), "pop")


# 829.4 "In France, it's 6%."
def france_6(c, sh, t0, t1):
    bg(sh, "paper")
    items = [("ITALY", 1.0, "#2F6DB5", None, t0 - 5, "1%"), ("FRANCE", 6.0, "#22385E", None, W(c, "6%.", t0) - 0.3, "6%")]
    K.bars(c, sh, t0, items, x0=620, bw=300, gap=260, hmax=560, vmax=6.0)
    c.item(sh, Y.flag_it(100, 66), 770, 980, 1, None)
    c.item(sh, Y.flag_fr(100, 66), 1330, 980, 1, t0 + 0.1, "pop")


# 832.8 "The rather uncomfortable thing about Italian football is that producing talented young players"
def producing(c, sh, t0, t1):
    bg(sh, "sky", sky="#CFE0DC", ground="#6FA36A", horizon=760)
    sh.add(f'<rect x="200" y="760" width="1520" height="60" fill="{INK2}"/>' + "".join(f'<circle cx="{x}" cy="790" r="22" fill="#22282C"/>' for x in range(240, 1700, 120)))
    for k in range(5):
        kid = Char(c, -150 - k * 260, 760, 0.7, face=1, pose="rest", mouth="grin", hair=["curly", "short", "side", "quiff", "bun"][k], **C.player("italy", str(k + 7)))
        sh.add(kid.svg())
        kid.move(t0 + 0.1, t1 - t0 - 0.2, x=1700 - k * 260, ease="none")
    label(c, sh, W(c, "producing", t0), "PRODUCING TALENT", 960, 150, "tag", 48)


# 838.4 "and trusting them to actually play seem to have become two different problems."
def two_problems(c, sh, t0, t1):
    bg(sh, "paper")
    a = c.item(sh, Y.puzzle_piece(MONEY, "PRODUCE"), 620, 560, 1.2, t0 + 0.05, "left")
    b = c.item(sh, Y.puzzle_piece(BRICK, "TRUST"), 1300, 560, 1.2, W(c, "trusting", t0), "right")
    c.tween(b, W(c, "different", t0), 0.5, "translate(0 0) scale(1.2)", "translate(60 -40) scale(1.2)", "power2.out")
    label(c, sh, W(c, "two", t0), "TWO DIFFERENT PROBLEMS", 960, 160, "card", 46)


# 844.1 "And if Italian clubs can't consistently outbid their wealthier rivals for the best players,"
def outbid(c, sh, t0, t1):
    bg(sh, "wall")
    star = char(c, sh, 960, 1000, 1.2, C.player("england", "10", crest=None), face=0, pose="rest", hair="short", t0=t0, t1=t1, seed=18)
    it = char(c, sh, 420, 1000, 1.25, PRESIDENT, face=1, pose="holdup", mouth="flat", t0=t0, t1=t1, seed=19)
    en = char(c, sh, 1500, 1000, 1.25, ENGLISH_EXEC, face=-1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=20)
    paddle = lambda t, col: f'<circle r="60" fill="{col}" {p.S}/>' + p._t(t, 0, 16, 40, WHITE) + f'<line x1="0" y1="60" x2="0" y2="160" {p.S} stroke-width="10"/>'
    c.item(sh, paddle("€€", INK2), 520, 420, 1, W(c, "outbid", t0) - 0.2, "pop")
    c.item(sh, paddle("€€€€", BRICK), 1420, 420, 1, W(c, "wealthier", t0), "pop", sfx="pop")


# 849.9 "getting more out of their own becomes considerably more important."
def own_players(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    c.item(sh, Y.bench(), 420, 1000, 1, None)
    coach = char(c, sh, 760, 1000, 1.2, COACH, face=-1, pose="point", mouth="grin", t0=t0, t1=t1, seed=21)
    kid = Char(c, 420, 1000, 1.0, face=1, pose="rest", mouth="grin", hair="curly", **C.player("italy", "18"))
    sh.add(kid.svg())
    to = W(c, "own", t0)
    kid.walk(to, t1 - 0.1, 1400)
    label(c, sh, W(c, "important.", t0) - 0.3, "PLAY YOUR OWN", 1300, 160, "tag", 48)


# 855.0 "That challenge now falls partly to Adriano Galliani,"
def galliani(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("galliani"):
        K.photo(c, sh, t0 + 0.05, PH("galliani"), "Adriano Galliani", 760, 520, 600, h=600, rot=-3, focus="50% 25%", credit="galliani")
    c.handwrite(sh, W(c, "Galliani,", t0) - 0.3, "the new boss", 1200, 640, 90, INK, d=0.6)


# 858.0 "who ran AC Milan through its golden era"
def golden_era_milan(c, sh, t0, t1):
    bg(sh, "wall")
    shelf = f'<rect x="-520" y="0" width="1040" height="30" rx="6" fill="{WOOD}" {p.S}/>'
    c.item(sh, shelf, 960, 760, 1, None)
    for k in range(5):
        c.item(sh, Y.trophy(["big", "slim", "plate", "big", "slim"][k]), 600 + k * 180, 760, 0.6, t0 + 0.1 + k * 0.15, "pop")
    c.item(sh, logo("milan", 0, 0, 140), 960, 300, 1, W(c, "AC Milan", t0), "pop")
    label(c, sh, W(c, "golden", t0), "THE GOLDEN ERA", 960, 900, "card", 46)


# 862.3 "and was elected president of the Italian Football Federation on 14 December 2026."
def elected(c, sh, t0, t1):
    bg(sh, "wall")
    box = (f'<rect x="-160" y="-200" width="320" height="200" rx="10" fill="{WHITE}" {p.S}/><rect x="-80" y="-206" width="160" height="16" rx="4" fill="#22282C"/>'
           + p._t("VOTE", 0, -80, 52, INK))
    c.item(sh, box, 760, 900, 1, t0 + 0.05, "up")
    for k in range(4):
        ballot = f'<rect x="-40" y="-26" width="80" height="52" rx="4" fill="{CREAM}" {p.S} stroke-width="3"/>'
        i = c.item(sh, ballot, 500 + k * 160, 300, 1, None)
        c.tween(i, t0 + 0.3 + k * 0.2, 0.5, "translate(0 0) scale(1)", f"translate({260 - k * 160} 400) scale(0.5)", "power2.in")
    lg = L("figc")
    c.item(sh, X.logo(lg, 0, 0, 160) if lg else Y.signboard("FIGC"), 1500, 260, 1, W(c, "Federation", t0), "pop")
    if PH("galliani"):
        K.photo(c, sh, W(c, "president", t0), PH("galliani"), "Galliani · FIGC president", 1200, 560, 380, h=380, rot=3, focus="50% 25%", how="pop", credit="galliani")
    c.handwrite(sh, W(c, "14", t0), "14 Dec 2026", 1420, 940, 80, INK, d=0.6, sfx=None)


# 868.4 "He's promised a two-year sprint of reform,"
def two_year_sprint(c, sh, t0, t1):
    sh.add(Y.sky_ground(sky="#CFE0DC", ground="#C9714F", horizon=760))
    sh.add("".join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="{WHITE}" stroke-width="5"/>' for y in (860, 960)))
    r = Char(c, 100, 1000, 1.1, face=1, pose="rest", mouth="grin", hair="bald", hair_color=INK2, glasses=True, **C.casual("#2F6DB5", "#22385E"))
    sh.add(r.svg())
    r.walk(t0 + 0.1, t1, 1500, step=0.2, swing=26)
    c.item(sh, Y.stopwatch(90), 1600, 300, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "two-year", t0), "A TWO-YEAR SPRINT", 960, 160, "card", 46)


# 871.7 "including more Under-23 reserve teams to give young players a pathway."
def u23_path(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.path_steps(("ACADEMY", "UNDER-23", "FIRST TEAM")), 960, 860, 1, t0 + 0.05, "up")
    kid = Char(c, 440, 740, 0.7, face=1, pose="rest", mouth="grin", hair="curly", **C.player("italy", "18"))
    sh.add(kid.svg())
    tp = W(c, "pathway.", t0)
    kid.move(W(c, "reserve", t0), 0.6, x=960, y=570, ease="power2.inOut")
    kid.move(tp - 0.3, 0.6, x=1480, y=400, ease="power2.inOut")
    kid.pose(tp + 0.3, "celebrate").mouth(tp + 0.3, "grin")
