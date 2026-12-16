"""Part 3: the comeback on the pitch, Atalanta's model, the crowds, and what's missing."""
from common import (HOST, PRESIDENT, C, Char, K, L, PH, W, X, Y, bg, char, label, logo, p, project,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)


# 195.0 "Now, looking at those numbers, you might assume"
def host_assume(c, sh, t0, t1):
    bg(sh, "wall")
    board = (f'<rect x="-300" y="-220" width="600" height="440" rx="10" fill="{WHITE}" {p.S}/>'
             f'<rect x="-200" y="-40" width="140" height="220" fill="#3D195B" {p.S} stroke-width="4"/>'
             f'<rect x="60" y="100" width="140" height="80" fill="#2F6DB5" {p.S} stroke-width="4"/>')
    c.item(sh, board + Y.signboard("", 10)[0:0], 1240, 460, 1, None)
    sh.add(f'<path d="M1060 680 L1000 1000 M1420 680 L1480 1000" {p.S} stroke-width="14"/>')
    h = char(c, sh, 600, 1000, 1.5, HOST, face=1, pose="think", mouth="flat", t0=t0, t1=t1, seed=1)
    ta = W(c, "assume", t0)
    h.pose(ta - 0.1, "shrug").mouth(ta, "o")


# 199.6 "…the last 20 years becoming steadily less relevant."
def less_relevant(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#2A3B44"/>')
    sh.surface = "dark"
    spot = c.uid("spot")
    sh.add(f'<g transform="translate(960 0)"><g id="{spot}" transform="scale(1 1)"><path d="M-80 0 L80 0 L520 1000 L-520 1000 Z" fill="#F3DE8A" opacity=".35"/></g></g>'
           f'<ellipse cx="960" cy="960" rx="520" ry="60" fill="#F3DE8A" opacity=".25"/>')
    c.item(sh, logo("seriea", 0, 0, 260), 960, 720, 1, None)
    tl_ = W(c, "less", t0)
    c.tween(spot, tl_ - 0.4, 1.4, "scale(1 1)", "scale(0.25 1)", "power2.inOut")
    c.handwrite(sh, W(c, "20 years", t0) if False else t0 + 0.3, "20 years", 140, 200, 84, CREAM, d=0.6, sfx=None)


# 203.3 "But something rather interesting has been happening on the pitch."
def lights_on(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True))
    dark = c.uid("dk")
    sh.add(f'<rect id="{dark}" x="0" y="0" width="1920" height="1080" fill="#0E1A20" opacity=".6"/>')
    tp = W(c, "pitch.", t0)
    c.tw(f'tl.set("#{dark}",{{opacity:.6}},{sh.t0:.3f});tl.to("#{dark}",{{opacity:0,duration:0.5}},{tp - 0.6:.3f});')
    c.sfx_at(tp - 0.6, "click")
    for k, kit in enumerate(("inter", "milan", "atalanta", "roma")):
        ch = Char(c, -200, 1000, 1.0, face=1, pose="rest", mouth="grin", hair=["curly", "short", "side", "quiff"][k], **C.player(kit, str(7 + k)))
        sh.add(ch.svg())
        ch.walk(tp - 0.4 + k * 0.12, t1 - 0.05, 520 + k * 300)


# 206.9 "In 2023, Italian clubs reached the finals of all three major European competitions:"
def three_finals(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (kind, lg) in enumerate((("big", "ucl"), ("slim", "uel"), ("plate", "uecl"))):
        x = 560 + k * 400
        tk = W(c, "three", t0) + k * 0.25
        c.item(sh, Y.trophy(kind), x, 760, 1.4, tk, "up")
        c.item(sh, logo(lg, 0, 0, 110), x, 900, 1, tk + 0.15, "pop")
    c.handwrite(sh, t0 + 0.2, "2023", 120, 180, 110, INK, d=0.5)
    label(c, sh, W(c, "finals", t0), "ALL THREE FINALS", 1180, 160, "card", 50)


def _finalist(c, sh, x, kit, word, t0, t1, trophy, lg, seed):
    tw = W(c, word, t0)
    c.item(sh, Y.trophy(trophy), x + 170, 900, 0.9, tw + 0.1, "pop")
    ch = Char(c, x, 1000, 1.25, face=1, pose="rest", mouth="grin", hair=["curly", "short", "side"][seed % 3], **C.player(kit, "10"))
    sh.add(ch.svg())
    ch.enter(tw - 0.15, "pop", 0.4)
    ch.alive(tw, t1, seed)
    ch.pose(tw + 0.3, "celebrate")
    c.item(sh, logo(kit, 0, 0, 110), x, 300, 1, tw, "pop")
    c.item(sh, logo(lg, 0, 0, 80), x + 170, 560, 1, tw + 0.2, "pop")


# 211.9 "Inter in the Champions League, Roma in the Europa League"
def finalists_a(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    _finalist(c, sh, 520, "inter", "Inter", t0, t1, "big", "ucl", 3)
    _finalist(c, sh, 1240, "roma", "Roma", t0, t1, "slim", "uel", 4)


# 216.8 "and Fiorentina in the Conference League."
def finalists_b(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    _finalist(c, sh, 820, "fiorentina", "Fiorentina", t0, t1, "plate", "uecl", 5)
    c.handwrite(sh, W(c, "Conference", t0), "3 finals, 3 Italian clubs", 1100, 300, 64, BRICK, d=0.9, sfx=None)


# 220.0 "And strong European results the following season earned Italy an extra Champions League place,"
def extra_place(c, sh, t0, t1):
    bg(sh, "paper")
    # 2023–24 season ranking: Italy first, Germany second — the two countries that earned an extra place
    rows = [("ITALY", Y.flag_it(70, 46), "1"), ("GERMANY", p.flag(("#22282C", "#C0453C", "#E3B14B"), 70, 46, vertical=False), "2"),
            ("…", "", "")]
    for k, (nm, fl, rk) in enumerate(rows):
        y = 330 + k * 150
        row = (f'<rect x="-420" y="-56" width="840" height="112" rx="14" fill="{"#F3DE8A" if k == 0 else WHITE}" {p.S}/>'
               f'<g transform="translate(-340 0)">{fl}</g>' + p._t(nm, -40, 16, 46, INK) + p._t(rk, 360, 18, 52, INK2))
        c.item(sh, row, 760, y, 1, t0 + 0.1 + k * 0.12, "left")
    te = W(c, "extra", t0)
    ticket = (f'<rect x="-200" y="-110" width="400" height="220" rx="16" fill="{WHITE}" {p.S}/>'
              f'<line x1="-120" y1="-110" x2="-120" y2="110" stroke="{INK}" stroke-width="4" stroke-dasharray="10 10"/>'
              + logo("ucl", -165, 0, 70) + p._t("EXTRA", 50, -10, 44, INK) + p._t("PLACE", 50, 44, 44, BRICK))
    c.item(sh, ticket, 1520, 450, 1, te - 0.1, "right")
    label(c, sh, W(c, "results", t0), "EUROPEAN RESULTS · 2023–24", 760, 140, "tag", 44)


# 226.4 "so five Italian clubs played in it in the 2024-25 season."
def five_clubs(c, sh, t0, t1):
    bg(sh, "night")
    c.item(sh, logo("ucl", 0, 0, 200), 960, 230, 1, t0 + 0.05, "pop")
    for k, kit in enumerate(("inter", "milan", "juventus", "atalanta", "bologna")):
        x = 360 + k * 300
        ch = Char(c, x, 1010, 1.0, face=0, pose="rest", mouth="grin", hair=["curly", "short", "side", "quiff", "short"][k], **C.player(kit, str(k + 7)))
        sh.add(ch.svg())
        tf = W(c, "five", t0)
        ch.enter(tf - 0.1 + k * 0.12, "pop", 0.4)
        ch.alive(tf, t1, 6 + k)
        label(c, sh, tf + 0.1 + k * 0.12, ["INTER", "MILAN", "JUVENTUS", "ATALANTA", "BOLOGNA"][k], x, 520, "card", 30)
    c.handwrite(sh, W(c, "five", t0) + 0.8, "5 Italian clubs", 1200, 400, 70, MUSTARD, d=0.6, sfx=None)
    c.handwrite(sh, W(c, "season.", t0) - 1.2, "2024–25", 120, 160, 80, CREAM, d=0.6, sfx=None)


# 231.7 "Then, in 2024, Atalanta beat Bayer Leverkusen 3–0"
def atalanta_leverkusen(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True, banner=f'<g transform="translate(960 560)">{p._t("DUBLIN · EUROPA LEAGUE FINAL 2024", 0, 0, 34, WHITE)}</g>'))
    board = X.scoreboard(["ATALANTA  3 – 0  LEVERKUSEN", "FULL TIME"])
    c.item(sh, board, 960, 240, 1, None)
    c.item(sh, logo("atalanta", 0, 0, 110), 430, 230, 1, W(c, "Atalanta", t0), "pop")
    c.item(sh, logo("leverkusen", 0, 0, 110), 1490, 230, 1, W(c, "Leverkusen", t0), "pop")
    a = char(c, sh, 640, 1000, 1.2, C.player("atalanta", "11"), face=1, hair="side", t0=t0, t1=t1, seed=12)
    b = char(c, sh, 1280, 1000, 1.2, C.player("leverkusen", "10"), face=-1, hair="short", t0=t0, t1=t1, seed=13)
    tb = W(c, "beat", t0)
    a.pose(tb, "celebrate").mouth(tb, "grin").jump(tb + 0.1, 40)
    b.pose(tb + 0.1, "facepalm").mouth(tb + 0.1, "frown")


# 235.4 "in the Europa League final."
def atalanta_trophy(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True))
    a = char(c, sh, 960, 1010, 1.4, C.player("atalanta", "11"), face=0, hair="side", pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=14)
    c.item(sh, Y.trophy("slim"), 960, 430, 0.9, t0 + 0.15, "down")
    c.item(sh, logo("uel", 0, 0, 120), 1500, 300, 1, t0 + 0.3, "pop")
    for k in range(10):
        conf = f'<rect x="-8" y="-14" width="16" height="28" rx="3" fill="{[MUSTARD, SKY, BRICK, MONEY][k % 4]}"/>'
        c.item(sh, conf, 300 + k * 140, 200 + (k % 3) * 60, 1, t0 + 0.2 + k * 0.05, "drop", rot=k * 25)


# 239.0 "Leverkusen hadn't lost in 51 matches."
def streak(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, logo("leverkusen", 0, 0, 140), 220, 200, 1, t0 + 0.05, "pop")
    marks = []
    for k in range(51):
        r, cc = divmod(k, 17)
        x, y = 420 + cc * 78, 330 + r * 150
        marks.append(f'<path class="tk" d="M{x} {y} l 0 90" stroke="{MONEY}" stroke-width="10" stroke-linecap="round"/>')
    g = c.uid("tal")
    sh.add(f'<g id="{g}">{"".join(marks)}</g>')
    c.tw(f'var tk=document.querySelectorAll("#{g} .tk");tk.forEach(function(e,i){{tl.set(e,{{opacity:0}},{sh.t0:.3f});tl.set(e,{{opacity:1}},{t0 + 0.1:.3f}+i*0.045);}});')
    c.mark(t0 + 0.1)
    c.mark(t0 + 2.0)
    c.handwrite(sh, W(c, "51", t0), "51 unbeaten", 760, 900, 96, INK, d=0.7)
    c.item(sh, f'<path d="M0 -100 L30 -20 L-20 20 L20 100" fill="none" stroke="{BRICK}" stroke-width="16" stroke-linecap="round"/>', 1780, 630, 1, t1 - 0.4, "pop", sfx="thud")


# 242.6 "Atalanta matter because they aren't one of Italy's traditional giants."
def giants(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    tg = W(c, "giants.", t0)
    for k, (kit, x) in enumerate((("milan", 420), ("inter", 960), ("juventus", 1500))):
        ch = char(c, sh, x, 1060, 2.0, C.player(kit, None), face=0, hair=["short", "curly", "side"][k], pose="hips", mouth="flat", t0=t0, t1=t1, seed=15 + k)
        c.item(sh, logo(kit, 0, 0, 80), x, 120, 1, tg - 0.3 + k * 0.1, "pop")
    a = char(c, sh, 690, 1040, 0.75, C.player("atalanta", "8"), face=1, hair="quiff", t0=t0, t1=t1, seed=18)
    a.enter(t0 + 0.1, "left", 0.5)
    a.pose(tg, "wave").wave(tg + 0.2, 2)
    label(c, sh, W(c, "traditional", t0), "NOT A GIANT", 690, 560, "card", 34)


# 247.6 "They identify undervalued players,"
def scout(c, sh, t0, t1):
    bg(sh, "sky", sky="#CFE0DC", ground="#6FA36A", horizon=760)
    sc = char(c, sh, 520, 1010, 1.3, dict(hair="side", **C.casual("#5B6E7A", "#3B4650")), face=1, pose="point", t0=t0, t1=t1, seed=19)
    c.item(sh, p.magnifier(70), 760, 600, 1, t0 + 0.15, "pop")
    kid = char(c, sh, 1300, 1000, 1.0, C.player("atalanta", "47"), face=-1, hair="curly", t0=t0, t1=t1, seed=20)
    c.item(sh, Y.price_tag("€"), 1480, 520, 1.2, W(c, "undervalued", t0), "pop")
    label(c, sh, W(c, "identify", t0), "IDENTIFY", 960, 130, "tag", 50)


# 249.9 "develop them and sell them on."
def develop_sell(c, sh, t0, t1):
    bg(sh, "sky", sky="#CFE0DC", ground="#6FA36A", horizon=760)
    for k in range(5):
        c.item(sh, '<path d="M-24 0 L0 -50 L24 0 Z" fill="#E07B39" stroke="#165A5C" stroke-width="4"/>', 300 + k * 150, 960, 1, None)
    kid = Char(c, 200, 1000, 1.05, face=1, pose="rest", mouth="grin", hair="curly", **C.player("atalanta", "47"))
    sh.add(kid.svg())
    td = W(c, "develop", t0)
    kid.walk(td - 0.1, td + 1.0, 940)
    kid.move(td + 1.0, 0.4, s=1.35, ease="back.out(1.3)")
    ts = W(c, "sell", t0)
    tag = c.item(sh, Y.price_tag("€"), 940, 380, 1.2, td, "pop")
    c.item(sh, Y.price_tag("€€€", MONEY), 940, 380, 1.4, ts, "pop", sfx="coin")
    label(c, sh, td, "DEVELOP", 600, 130, "tag", 46)
    label(c, sh, ts, "SELL", 1380, 130, "red", 46)
    buyer = char(c, sh, 1600, 1000, 1.2, C.executive("navy", tie=BRICK, hair="slick"), face=-1, t0=t0, t1=t1, seed=21)
    buyer.pose(ts + 0.1, "present")


# 252.3 "It's a model built on identifying value rather than simply outspending the competition,"
def value_scale(c, sh, t0, t1):
    bg(sh, "paper")
    left = p.magnifier(60)
    right = p.money_bag("€")
    sc = c.item(sh, Y.scale(f'<g transform="translate(0 -60) scale(.9)">{left}</g>', f'<g transform="translate(0 -10) scale(.6)">{right}</g>', tilt=0), 960, 980, 1, None)
    to = W(c, "outspending", t0)
    label(c, sh, W(c, "value", t0), "VALUE", 660, 380, "tag", 50)
    label(c, sh, to, "MONEY", 1260, 380, "red", 50)
    c.item(sh, p.tick_chip(36), 660, 280, 1, W(c, "value", t0) + 0.3, "pop")


# 257.2 "and it has produced 11 consecutive profitable years."
def profit_years(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, Y.ledger(11), 960, 540, 1, t0 + 0.02, "up")
    c.item(sh, logo("atalanta", 0, 0, 110), 1380, 240, 1, t0 + 0.2, "pop")
    marks = "".join(f'<path class="tk2" d="M{720} {540 - 300 + k * 56 + 8} l14 14 l26 -30" fill="none" stroke="{MONEY}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' for k in range(11))
    g = c.uid("pt")
    sh.add(f'<g id="{g}">{marks}</g>')
    tp = W(c, "11", t0)
    c.tw(f'var t2=document.querySelectorAll("#{g} .tk2");t2.forEach(function(e,i){{tl.set(e,{{opacity:0}},{sh.t0:.3f});tl.set(e,{{opacity:1}},{tp - 0.3:.3f}+i*0.11);}});')
    c.mark(tp)
    c.handwrite(sh, tp + 1.2, "11 years in profit", 1060, 980, 64, MONEY, d=0.7, sfx=None)


# 262.0 "Then Inter reached the Champions League final again in 2025."
def inter_2025(c, sh, t0, t1):
    bg(sh, "night")
    ch = char(c, sh, 760, 1010, 1.4, C.player("inter", "10"), face=1, hair="curly", t0=t0, t1=t1, seed=22)
    ch.enter(t0 + 0.05, "left", 0.45)
    ch.pose(W(c, "final", t0), "fistup").mouth(W(c, "final", t0), "grin")
    c.item(sh, logo("ucl", 0, 0, 190), 1300, 400, 1, W(c, "Champions", t0), "pop")
    c.handwrite(sh, W(c, "2025.", t0) - 0.3, "final again, 2025", 1080, 760, 72, MUSTARD, d=0.7, sfx=None)


# 267.1 "And the fans have been coming back."
def fans_back(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    c.item(sh, Y.old_stadium(1300, cracks=False, weeds=False), 1200, 880, 1, None)
    for k in range(3):
        c.item(sh, Y.turnstile(), 860 + k * 220, 900, 1, None)
    for k in range(6):
        lk = [C.fan("milan"), C.fan("inter"), C.fan("roma"), C.fan("juventus"), C.fan("atalanta"), C.fan("fiorentina")][k]
        ch = Char(c, -100 - k * 170, 1010, 0.85, face=1, pose="rest", mouth="grin", hair=["short", "curly", "side", "long", "quiff", "bun"][k], **lk)
        sh.add(ch.svg())
        ch.walk(t0 + 0.05 + k * 0.1, t1, 500 + k * 70)


# 269.3 "…Serie A's third in a row with an average crowd above 30,000,"
def crowd_counter(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.counter(6), 960, 420, 1.2, t0 + 0.02, "pop")
    tn = W(c, "30,000,", t0)
    num = c.uid("num")
    sh.add(f'<g id="{num}" opacity="0">{p._t("30,000+", 960, 465, 120, MUSTARD)}</g>')
    c.show(num, tn - 0.3, 0.15)
    c.sfx_at(tn - 0.3, "click")
    label(c, sh, W(c, "average", t0), "AVERAGE CROWD", 960, 200, "tag", 48)
    c.handwrite(sh, t0 + 0.4, "2025–26", 140, 1000, 84, INK, d=0.6, sfx=None)
    c.item(sh, logo("seriea", 0, 0, 110), 1700, 200, 1, t0 + 0.9, "pop")
    for k, s in enumerate(("2023–24", "2024–25", "2025–26")):
        c.item(sh, p.tick_chip(34), 620 + k * 340, 760, 1, W(c, "third", t0) - 0.1 + k * 0.2, "pop")
        label(c, sh, W(c, "third", t0) - 0.1 + k * 0.2, s, 620 + k * 340, 840, "plain", 40)


# 276.3 "something that hadn't happened since the late 1990s."
def since_90s(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.tv90s(p.pitch_mini(260, 160)), 1260, 860, 1.1, None)
    cal = (f'<rect x="-160" y="-170" width="320" height="320" rx="18" fill="{CREAM}" {p.S}/>'
           f'<rect x="-160" y="-170" width="320" height="80" rx="18" fill="{BRICK}" {p.S}/>' + p._t("1999", 0, 60, 120, INK))
    c.item(sh, cal, 560, 480, 1, W(c, "late", t0) - 0.2, "pop")
    c.handwrite(sh, W(c, "1990s.", t0), "first time since the 90s", 300, 900, 64, BRICK, d=0.8, sfx=None)


# 281.0 "In some of the oldest stadiums in Europe."
def old_and_full(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    st = Y.old_stadium(1300)
    c.item(sh, st, 960, 900, 1, None)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{[BRICK, SKY, MUSTARD, MONEY, INK2][(x + y) % 5]}"/>' for x in range(400, 1540, 32) for y in (560, 600, 640))
    c.item(sh, dots, 0, 0, 1, t0 + 0.2, "fade")
    label(c, sh, W(c, "oldest", t0), "SOME OF EUROPE'S OLDEST STADIUMS", 960, 140, "card", 44)


# 284.1 "So Italian football doesn't have to prove it can still produce good football."
def checklist_good(c, sh, t0, t1):
    bg(sh, "desk")
    pad = f'<rect x="-420" y="-300" width="840" height="600" rx="12" fill="{WHITE}" {p.S}/>'
    c.item(sh, pad, 960, 540, 1, t0 + 0.02, "up")
    c.handwrite(sh, t0 + 0.3, "Good football", 700, 450, 90, INK, d=0.7, pencil=False, sfx=None, surface="cream")
    c.item(sh, p.tick_chip(44), 640, 420, 1, W(c, "good", t0), "pop", sfx="pop")
    c.handwrite(sh, t0 + 1.1, "Fans who turn up", 700, 600, 90, INK, d=0.8, pencil=False, sfx=None, surface="cream")
    c.item(sh, p.tick_chip(44), 640, 570, 1, t0 + 2.0, "pop")


# 289.0 "What it needs is to turn that, and all those people still turning up,"
def checklist_business(c, sh, t0, t1):
    bg(sh, "desk")
    pad = f'<rect x="-420" y="-300" width="840" height="600" rx="12" fill="{WHITE}" {p.S}/>'
    c.item(sh, pad, 960, 540, 1, None)
    for k, (txt, y) in enumerate((("Good football", 450), ("Fans who turn up", 600))):
        sh.add(p._t(txt, 700, y, 90, INK, anchor="start", w=700).replace("Nunito", "Caveat"))
        c.item(sh, p.tick_chip(44), 640, y - 30, 1, None)
    c.handwrite(sh, W(c, "needs", t0), "A business that lasts", 700, 750, 90, BRICK, d=0.9, box=(690, 240, 1370, 840), surface="cream")
    c.item(sh, f'<circle r="34" fill="none" stroke="{BRICK}" stroke-width="7"/>', 640, 720, 1, W(c, "needs", t0) + 1.0, "pop")


# 293.3 "into a business that can sustain a genuine comeback."
def comeback_machine(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, Y.machine(620, 420, "BUSINESS", SKY), 960, 900, 1, t0 + 0.02, "up")
    c.item(sh, p.football(40), 400, 640, 1, t0 + 0.2, "left")
    for k in range(3):
        fan = Char(c, 200 - k * 150, 1010, 0.75, face=1, pose="rest", mouth="grin", hair="short", **C.fan(["milan", "inter", "roma"][k]))
        sh.add(fan.svg())
        fan.walk(t0 + 0.1, t0 + 1.6, 560 - k * 110)
    ts = W(c, "sustain", t0)
    for k in range(5):
        c.item(sh, p.euro_coin(30), 1320 + k * 70, 850 - (k % 2) * 40, 1, ts + k * 0.12, "pop")
    label(c, sh, W(c, "comeback.", t0), "A GENUINE COMEBACK", 960, 150, "card", 50)
