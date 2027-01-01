"""Part 8: the Champions League, one achievement that switches on several incomes."""
from clubs import *


# "Take the Champions League."
def ucl_(c, sh, t0, t1):
    evening(sh, "#1B2A3E")
    c.item(sh, circ(0, 0, 250, WHITE, 7) + logo("ucl", 0, 0, 330, 330), 960, 500, 1, None)


# "UEFA sells the competition’s broadcasting and sponsorship rights centrally,"
def uefasells(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 920, 1.25, UEFAM, 0, "rest", "smile", t0, t1, 2)
    sh.add(desk(960, 720, 980))
    c.item(sh, badge("uefa", 84), 960, 890, 1, None)
    c.item(sh, folder("BROADCASTING", "#BFD6DA", 300, 200), 660, 610, 1, W(c, "broadcasting", t0) - .2, "down")
    c.item(sh, folder("SPONSORSHIP", MUSTARD, 300, 200), 1260, 610, 1, W(c, "sponsorship", t0) - .2, "down")
    b = char(c, sh, 220, 1010, 1.25, TVEXEC2, 1, "present", "smile", t0, t1, 4)
    d = char(c, sh, 1700, 1010, 1.25, PHONEX, -1, "present", "smile", t0, t1, 5)
    d.enter(W(c, "sponsorship", t0) - .1, "right")


# "and shares much of the money with the clubs."
def uefashares(c, sh, t0, t1):
    g_ = eu_map(c, sh, {k: "#C9D8DC" for k in ("United Kingdom", "Spain", "Portugal", "France", "Germany", "Italy", "Netherlands", "Belgium", "Switzerland", "Turkey", "Greece", "Norway", "Czechia")}, [("zurich", a) for a in ("london", "glasgow", "lisbon", "madrid", "paris", "munich", "milan", "amsterdam", "istanbul", "naples")], box=((-11, 35.5), (31, 59.5)))
    x0, y0 = g_["points"]["zurich"]
    for k, a in enumerate(("london", "glasgow", "lisbon", "madrid", "paris", "munich", "amsterdam", "istanbul", "naples")):
        fly(c, sh, g_, f"zurich-{a}", t0 + .1 + k * .09, 1.0, coin(40, "€"), .9)
    c.item(sh, badge("uefa", 60), x0, y0, 1, None)


# "In the 2025 to 26 season,"
def phasegate(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(640, 200, 60, 760, NAVY, 6, 6) + rect(1220, 200, 60, 760, NAVY, 6, 6) + rect(600, 130, 720, 130, NAVY, 6, 12) + T("LEAGUE PHASE", 960, 218, 66, WHITE))
    for k in range(4):
        a = c.item(sh, gshield(GCOLS[k * 2 % 8], 112), 960, 760, 1, None if k == 0 else t0 + .3 + k * .45, "fade", .1)
        slide(c, a, t0 + .05 + k * .45, .8, -800, 0, (k - 1.5) * 128, 0)
    printed(c, sh, t0 + .1, "2025–26", 300, 200, 50, "pill")


# "simply reaching the league phase was worth €18.62 million."
def phase18(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "EACH CLUB", "18,620,000", 960, 560, 1.15, "LEAGUE PHASE", "", W(c, "€18.62", t0) - .15, None, cur="€", words="Eighteen million, six hundred and twenty thousand euros")
    c.item(sh, circ(0, 0, 92, WHITE, 5) + logo("ucl", 0, 0, 124, 124), 340, 190, 1, None)


# "Every win added €2.1 million, every draw €700,000,"
def windraw(c, sh, t0, t1):
    bg(sh, "cork")
    for k, (a, b, lab, txt, x, w_) in enumerate((("2", "0", "WIN", "+€2.1m", 530, None), ("1", "1", "DRAW", "+€700,000", 1390, "every draw"))):
        t = None if w_ is None else W(c, w_, t0) - .15
        c.item(sh, rect(-350, -300, 700, 600, WHITE, 6, 8) + T(lab, 0, -200, 64) + rect(-210, -150, 180, 210, NAVY, 5, 10) + rect(30, -150, 180, 210, NAVY, 5, 10) + T(a, -120, 8, 150, WHITE) + T(b, 120, 8, 150, WHITE), x, 520, 1, t, "drop", rot=(-2, 2)[k])
        printed(c, sh, (W(c, "€2.1", t0) if k == 0 else W(c, "€700,000", t0)) - .1, txt, x, 700, 66, "pill")


# "and additional payments were available for progressing through the competition."
def progress(c, sh, t0, t1):
    bg(sh)
    sh.add(line(210, 930, 1710, 930, INK, 6))
    lab = ("LAST 16", "QUARTER-FINAL", "SEMI-FINAL", "FINAL")
    for k in range(4):
        x, h = 390 + k * 380, 130 + k * 130
        c.item(sh, rect(-170, -h, 340, h, ("#CFDDE6", "#B7CCDA", "#9DB8CB", NAVY)[k], 6, 4) + T(lab[k], 0, -h / 2 + 14, 38, INK if k < 3 else WHITE), x, 928, 1, None if k == 0 else t0 + .15 + k * .25, "up")
        c.item(sh, bundle(k + 1, 170), x, 924 - h, 1, t0 + 1.0 + k * .45, "down")


# "There’s also money distributed according to the value of television markets"
def tvmarkets(c, sh, t0, t1):
    pts = {"London": (-2.6, 53.6, 190), "Madrid": (-3.9, 40.3, 130), "Paris": (2.3, 46.6, 150), "Munich": (10.9, 50.6, 160), "Rome": (12.2, 43.1, 128), "Lisbon": (-8.3, 39.6, 62), "Amsterdam": (5.9, 52.9, 72)}
    for n, (lo, la, w) in pts.items():
        CITY[n.lower() + "_tv"] = (lo, la)
    g_ = eu_map(c, sh, {"United Kingdom": UK_FILL, "Spain": "#E3C7A0", "France": "#BFD0DC", "Germany": "#D8D3B0", "Italy": "#BFD6BE", "Portugal": "#E0B9AE", "Netherlands": "#E7C79A"}, [("london_tv", n.lower() + "_tv") for n in pts if n != "London"], box=((-11, 36), (20, 57)))
    for k, (n, (lo, la, w)) in enumerate(pts.items()):
        key = n.lower(); CITY[key + "_tv"] = (lo, la)
        x, y = g_["points"][key + "_tv"]
        c.item(sh, minitv(w), x, y - 10, 1, None if k == 0 else t0 + .1 + k * .28, "pop")


# "and clubs’ historical European performances."
def history(c, sh, t0, t1):
    PL.archive(sh)
    sh.add(rect(560, 800, 800, 34, DARKWOOD, 6, 6) + rect(620, 834, 40, 250, DARKWOOD, 5) + rect(1260, 834, 40, 250, DARKWOOD, 5))
    c.item(sh, path("M0 0 Q-150 -50 -330 -14 V-270 Q-150 -310 0 -256 Q150 -310 330 -270 V-14 Q150 -50 0 0 Z", WHITE, 6) + line(0, -256, 0, 0, INK, 5) + g(cup(.9), -168, -60) + "".join(rect(60, -220 + k * 40, 220 - 50 * (k % 2), 12, INK2, 0, 6, .4) for k in range(4)), 960, 796, 1, t0 + .1, "down")


# "So two clubs achieving exactly the same results can walk away with different amounts of money."
def samediff(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "different", t0)
    for k, x in enumerate((480, 1440)):
        a = player(c, sh, ("blu", "brick")[k], x, 1010, 1.3, (1, -1)[k], "hold", "smile", (8, 8)[k], k + 1, t0, t1, k + 2)
        c.item(sh, g("".join(g(p.tick(54), (q - 2) * 112, 0) for q in range(5))), x, 300, 1, None if k == 0 else t0 + .5, "pop")
        hx, hy = hand_xy(x, 1010, 1.3, "hold")
        c.item(sh, g(sack("€", (1.35, .55)[k])), x, 1010 - (210 if k == 0 else 190) * 1.0 + 40, 1, td - .2 + k * .3, "pop")
        if k:
            a.feel(td + .6, "sad")


# "But qualifying is worth far more than the prize money."
def morethan(c, sh, t0, t1):
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#D5E5E6", 0) + rect(0, 400, 1920, 680, "#8DB6C4", 0) + path("M0 400 Q120 384 240 400 T480 400 T720 400 T960 400 T1200 400 T1440 400 T1680 400 T1920 400", stroke=INK, sw=5))
    a, b = iceberg()
    c.item(sh, g(b, s=1.25), 960, 400, 1, t0 + .7, "up", .9)
    c.item(sh, g(a, s=1.25), 960, 402, 1, None)
    printed(c, sh, t0 + .15, "PRIZE MONEY", 1420, 260, 50, "tag")


# "It means extra home matches to sell,"
def extrahome(c, sh, t0, t1):
    PL.pitch(sh, True, "", NAVY)
    for k in range(4):
        c.item(sh, ticket("CHAMPIONS LEAGUE", 400, 190, (MUSTARD, "#BFD6DA", "#E9B7A4", MUSTARD)[k], T("HOME", -50, 50, 52)), 330 + k * 420, 850 + (k % 2) * 40, 1, None if k == 0 else t0 + .1 + k * .3, "up", rot=(-5, 4, -3, 5)[k])


# "more hospitality, and more exposure for sponsors."
def exposure(c, sh, t0, t1):
    lounge(sh, False)
    a = char(c, sh, 560, 1020, 1.3, CLIENT, 1, "holdup", "smile", t0, t1, 2)
    hx, hy = hand_xy(560, 1020, 1.3, "holdup")
    c.item(sh, g(path("M-20 -84 H20 Q18 -36 0 -30 Q-18 -36 -20 -84 Z", "#F3DFA9", 5) + line(0, -30, 0, 16, INK, 6) + line(-16, 16, 16, 16, INK, 6)), hx, hy - 10, 1.2, None)
    sh.add(round_table(1000, 850, 360) + dinner(980, 850, 1.1))
    c.item(sh, rect(-300, -130, 600, 260, NAVY, 7, 10) + T("SPONSOR", 0, 30, 92, WHITE), 1480, 760, 1, W(c, "exposure", t0) - .15, "right")


# "One sporting achievement can switch on several income streams at once."
def switches(c, sh, t0, t1):
    bg(sh, "night")
    ts = W(c, "switch", t0)
    lab = (("TICKETS", ticket("", 120, 70, MUSTARD)), ("TELEVISION", tv(110, 66, pitch_tv(110, 66))), ("HOSPITALITY", g(cloche(.5), 0, 34)), ("SPONSORS", shirt(WXR, "", .46)))
    for k in range(4):
        x = 640 + k * 345
        sh.add(line(x, 0, x, 380, CREAM, 5))
        sh.add(g(lightbulb(False, 1.15), x, 480))
        c.item(sh, lightbulb(True, 1.15), x, 480, 1, ts + .25 + k * .16, "fade", .1)
        printed(c, sh, ts + .3 + k * .16, lab[k][0], x, 700, 36, "card")
    sh.add(g(switchplate(False, 1.3), 270, 560))
    c.item(sh, switchplate(True, 1.3), 270, 560, 1, ts + .15, "fade", .05)
    c.item(sh, g(p.football(46)), 270, 260, 1, t0 + .05, "pop")
    c.sfx_at(ts + .15, "click")
