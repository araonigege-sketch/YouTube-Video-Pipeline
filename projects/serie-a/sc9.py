"""Part 9: what getting back to the top looks like — and what shouldn't change."""
from common import (HOST, PRESIDENT, ENGLISH_EXEC, C, Char, K, L, PH, W, X, Y, bg, char, label, logo, p, project,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)


# 877.1 "So what would getting back to the top actually look like?"
def top_question(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, p.podium_steps(("2", "1", "3"), (240, 340, 160), 340), 1180, 880, 1, None)
    pres = char(c, sh, 360, 990, 1.3, PRESIDENT, face=1, pose="think", mouth="flat", t0=t0, t1=t1, seed=1)
    c.item(sh, p.question(180), 1180, 400, 1, W(c, "look", t0), "pop")


# 880.7 "Well, Italian clubs don't necessarily need to earn as much as their English counterparts"
def earn_less(c, sh, t0, t1):
    bg(sh, "paper")
    items = [("ENGLISH CLUBS", 8.1, "#3D195B", L("premierleague"), t0 + 0.1, "more"), ("ITALIAN CLUBS", 3.0, "#2F6DB5", L("seriea"), t0 + 0.6, "less")]
    K.bars(c, sh, t0, items, x0=620, bw=300, gap=260, hmax=520, vmax=8.1, write=False)
    label(c, sh, W(c, "earn", t0), "REVENUE", 960, 120, "tag", 46)


# 885.0 "to start beating them on the biggest European nights."
def beating_them(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True))
    c.item(sh, logo("ucl", 0, 0, 120), 960, 200, 1, t0 + 0.05, "pop")
    a = char(c, sh, 700, 1000, 1.25, C.player("inter", "10"), face=1, hair="curly", t0=t0, t1=t1, seed=2)
    b = char(c, sh, 1240, 1000, 1.25, dict(C.player("england", "7", crest=None), shirt="#C0453C", legwear_color=WHITE), face=-1, hair="short", t0=t0, t1=t1, seed=3)
    tb = W(c, "beating", t0)
    a.pose(tb, "celebrate").mouth(tb, "grin").jump(tb + 0.1, 30)
    b.pose(tb + 0.1, "facepalm").mouth(tb + 0.1, "frown")
    label(c, sh, W(c, "nights.", t0) - 0.3, "BIG EUROPEAN NIGHTS", 960, 400, "card", 44)


# 889.3 "But imagine what those clubs could do with modern stadiums,"
def imagine_stadiums(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    st = c.item(sh, Y.old_stadium(1000), 960, 900, 1, None)
    nw = c.item(sh, Y.new_stadium(1100, "#2E4766"), 960, 900, 1, None)
    c.show(nw, W(c, "modern", t0) - 0.2, 0.5)
    c.hide(st, W(c, "modern", t0) - 0.2, 0.5)
    c.sfx_at(W(c, "modern", t0) - 0.2, "rise")


# 892.9 "a much larger international audience"
def bigger_audience(c, sh, t0, t1):
    g = project({"projection": "orthographic", "rotate": [-20, -30], "scale": 280, "translate": [0, 0], "land": True, "sphere": True, "clipAngle": 90})
    globe = (f'<path d="{g["paths"]["__sphere"]}" fill="{SKY}" {p.S} stroke-width="8"/>'
             f'<path d="{g["paths"]["__land"]}" fill="{MONEY}" stroke="{INK}" stroke-width="3"/>')
    c.item(sh, globe, 960, 560, 1, t0 + 0.02, "grow")
    for k, (x, y) in enumerate(((440, 280), (1480, 280), (440, 840), (1480, 840), (960, 140))):
        c.item(sh, p.tv(200, 130, CREAM, X.logo(L("seriea"), 0, 0, 70)), x, y, 0.9, t0 + 0.3 + k * 0.15, "pop")


# 895.6 "and a business model that didn't depend so heavily on selling their best footballers."
def keep_stars(c, sh, t0, t1):
    bg(sh, "wall")
    star = char(c, sh, 760, 1000, 1.3, C.player("roma", "10"), face=1, hair="curly", t0=t0, t1=t1, seed=4)
    suitcase = f'<rect x="-60" y="-90" width="120" height="90" rx="10" fill="{WOOD}" {p.S}/><path d="M-20 -90 L-20 -110 L20 -110 L20 -90" fill="none" {p.S} stroke-width="5"/>'
    sc = c.item(sh, suitcase, 900, 1000, 1, None)
    tl_ = W(c, "selling", t0)
    c.tween(sc, tl_, 0.4, "translate(0 0) scale(1)", "translate(80 0) scale(1)", "power2.out")
    pres = char(c, sh, 1360, 1000, 1.3, PRESIDENT, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=5)
    contract = f'<rect x="-110" y="-140" width="220" height="280" rx="8" fill="{WHITE}" {p.S}/>' + p._t("NEW DEAL", 0, -80, 30, INK)
    c.item(sh, contract, 1100, 520, 1, W(c, "depend", t0), "pop")
    star.pose(W(c, "footballers.", t0) - 0.3, "shake").mouth(W(c, "footballers.", t0) - 0.3, "grin")


# 901.2 "And that brings us back to Perth."
def back_to_perth(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "rotate": [-60, 0], "fit": {"points": [[-12, 62], [158, -45]], "pad": 70}, "land": True,
                 "countries": ["Italy", "Australia"], "points": {"pe": [115.86, -31.95]}, "arcs": {"mp": [[9.19, 45.464], [115.86, -31.95]]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>'
           f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/><path d="{g["paths"]["Australia"]}" fill="{MUSTARD}" {p.S} stroke-width="3"/>'
           f'<path d="{g["lines"]["mp"]}" fill="none" stroke="{BRICK}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 22"/>')
    x, y = g["points"]["pe"]
    c.item(sh, p.pin(SKY, 0.9), x, y, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "Perth.", t0) - 0.2, "BACK TO PERTH", x - 60, y - 140, "card", 46)


# 903.8 "Italian football wants new audiences around the world."
def new_audiences(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (city, x, y) in enumerate((("NEW YORK", 210, 30), ("TOKYO", 990, 30), ("LAGOS", 210, 548), ("SYDNEY", 990, 548))):
        back, front, deco = X.living_room(city, ["#D9CBAA", "#CBD6C4", "#E2C8B0", "#C9D3DA"][k], X.logo(L("seriea"), 0, 0, 60))
        v = Char(c, 170, 440, 0.7, face=1, pose="relaxed", mouth="smile", hair=["short", "bun", "curly", "long"][k], **C.casual(["#7FA6A0", MUSTARD, "#C0453C", "#C9A2A0"][k]))
        g = c.uid("rm")
        sh.add(f'<g transform="translate({x} {y}) scale(1.19)"><g id="{g}">{back}{v.svg()}{front}{deco}</g></g>')
        t = t0 + 0.1 + k * 0.3
        c.tw(f'tl.set("#{g}",{{opacity:0}},{sh.t0:.3f});tl.to("#{g}",{{opacity:1,duration:0.25}},{t:.3f});')
        c.mark(t)
        v.alive(t, t1, 6 + k)


# 907.5 "But what makes it attractive to them is exactly what no other league can copy."
def cant_copy(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.photocopier(), 960, 980, 1.2, None)
    orig = f'<rect x="-160" y="-110" width="320" height="220" rx="6" fill="{WHITE}" {p.S}/>' + p.stadium(260, roof=INK, towers=True, lights=False).replace("<g", "<g", 1)
    c.item(sh, orig, 960, 300, 0.9, t0 + 0.1, "down")
    tc = W(c, "copy.", t0)
    blank = f'<rect x="-160" y="-110" width="320" height="220" rx="6" fill="{WHITE}" {p.S}/>' + p._t("?", 0, 30, 100, INK2)
    c.item(sh, blank, 1420, 640, 0.75, tc - 0.25, "pop")
    label(c, sh, tc, "CAN'T BE COPIED", 1420, 460, "red", 40)


# 912.9 "The historic clubs, the city rivalries and the culture."
def what_is_special(c, sh, t0, t1):
    bg(sh, "cork")
    th = W(c, "historic", t0)
    for k, club in enumerate(("milan", "inter", "juventus", "roma", "fiorentina", "como")):
        c.item(sh, logo(club, 0, 0, 100), 260 + (k % 3) * 170, 330 + (k // 3) * 170, 1, th - 0.2 + k * 0.07, "pop")
    label(c, sh, th, "HISTORIC CLUBS", 430, 640, "tag", 34)
    tr = W(c, "rivalries", t0)
    a = char(c, sh, 860, 1000, 0.8, C.fan("milan", hair="short"), face=1, pose="fistup", mouth="open", t0=t0, t1=t1, seed=10)
    b = char(c, sh, 1060, 1000, 0.8, C.fan("inter", hair="side"), face=-1, pose="fistup", mouth="open", t0=t0, t1=t1, seed=11)
    label(c, sh, tr, "CITY RIVALRIES", 960, 560, "red", 34)
    tc = W(c, "culture.", t0)
    cup = (f'<path d="M-50 -60 L50 -60 L40 20 Q0 40 -40 20 Z" fill="{WHITE}" {p.S}/><path d="M50 -40 q 40 0 30 30 q -10 20 -34 10" fill="none" {p.S} stroke-width="6"/>'
           f'<ellipse cx="0" cy="34" rx="80" ry="14" fill="{WHITE}" {p.S} stroke-width="4"/><path d="M-10 -80 q 10 -20 0 -40 M14 -80 q 10 -20 0 -40" fill="none" stroke="{INK2}" stroke-width="4"/>')
    c.item(sh, cup, 1540, 420, 1.2, tc - 0.1, "pop")
    c.item(sh, Y.flag_it(140, 92), 1540, 700, 1, tc, "pop")
    label(c, sh, tc + 0.1, "CULTURE", 1540, 840, "tag", 34)


# 917.5 "For years, the question surrounding Serie A has been whether Italian football could somehow"
def the_question(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 560, 1000, 1.4, HOST, face=1, pose="think", t0=t0, t1=t1, seed=12)
    card = f'<rect x="-420" y="-140" width="840" height="280" rx="18" fill="{WHITE}" {p.S}/>' + p._t("CAN SERIE A BE", 0, -20, 54, INK) + p._t("WHAT IT WAS?", 0, 60, 54, INK)
    c.item(sh, card, 1300, 520, 1, W(c, "question", t0) - 0.1, "pop")


# 921.9 "become what it was in the 1990s again."
def nineties_again(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.tv90s(p.pitch_mini(260, 160) + p._t("1990s", 0, -70, 30, WHITE)), 960, 860, 1.3, t0 + 0.05, "pop")
    c.handwrite(sh, W(c, "1990s", t0), "the 1990s, again?", 1180, 260, 80, INK, d=0.8, sfx=None)


# 926.2 "But perhaps that's the wrong question."
def wrong_question(c, sh, t0, t1):
    bg(sh, "wall")
    card = f'<rect x="-420" y="-140" width="840" height="280" rx="18" fill="{WHITE}" {p.S}/>' + p._t("CAN SERIE A BE", 0, -20, 54, INK) + p._t("WHAT IT WAS?", 0, 60, 54, INK)
    c.item(sh, card, 960, 520, 1, None)
    c.strike(sh, W(c, "wrong", t0), 960, 520, 620)
    c.item(sh, p.reject_chip(36), 1380, 380, 1, W(c, "wrong", t0) + 0.3, "pop")


# 929.2 "Because Italian football has already shown that it can still produce brilliant teams,"
def brilliant_teams(c, sh, t0, t1):
    bg(sh, "night")
    for k, (kit, lg) in enumerate((("inter", "ucl"), ("atalanta", "uel"), ("roma", "uel"), ("fiorentina", "uecl"))):
        x = 360 + k * 400
        ch = char(c, sh, x, 1000, 0.95, C.player(kit, "10"), face=0, hair=["curly", "side", "short", "quiff"][k], pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=13 + k)
        ch.enter(t0 + 0.1 + k * 0.2, "pop", 0.4)
        c.item(sh, logo(kit, 0, 0, 90), x, 420, 1, t0 + 0.2 + k * 0.2, "pop")
    label(c, sh, W(c, "brilliant", t0), "BRILLIANT TEAMS", 960, 140, "card", 50)


# 933.0 "extraordinary footballers"
def extraordinary(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True))
    for k in range(3):
        kid = char(c, sh, 620 + k * 340, 1010, 1.05, C.player("italy", str(8 + k)), face=0, hair=["curly", "short", "side"][k], pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=17 + k)
    c.item(sh, Y.trophy("big"), 960, 540, 0.9, t0 + 0.1, "down")
    label(c, sh, t0 + 0.2, "WORLD CHAMPIONS · UNDER-17", 960, 120, "card", 44)


# 934.9 "and some of the most memorable nights in European football."
def memorable_nights(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True))
    for k in range(4):
        c.item(sh, p.firework(110, [MUSTARD, SKY, BRICK, MONEY][k]), 420 + k * 360, 300 + (k % 2) * 80, 1, t0 + 0.2 + k * 0.25, "pop")
    a = char(c, sh, 960, 1010, 1.3, C.player("atalanta", "11"), face=0, hair="side", pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=20)
    c.item(sh, Y.trophy("slim"), 960, 470, 0.8, t0 + 0.3, "down")


# 939.7 "What it needs is a business capable of sustaining all of that."
def foundation(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    for r in range(3):
        for k in range(8):
            c.item(sh, f'<rect x="-90" y="-36" width="180" height="72" rx="6" fill="{["#B9785F", "#C98B5E"][(k + r) % 2]}" {p.S} stroke-width="4"/>',
                   330 + k * 180 + (r % 2) * 90, 990 - r * 76, 1, t0 + 0.1 + (r * 8 + k) * 0.05, "up")
    c.item(sh, Y.new_stadium(1000, "#2E4766"), 960, 760, 0.9, W(c, "sustaining", t0) - 0.2, "down")
    label(c, sh, W(c, "business", t0), "A BUSINESS THAT SUSTAINS IT", 960, 140, "card", 46)


# 944.3 "The stadiums need to change."
def change_stadiums(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    st = c.item(sh, Y.old_stadium(1000), 960, 900, 1, None)
    nw = c.item(sh, Y.new_stadium(1100, "#2E4766"), 960, 900, 1, None)
    c.show(nw, W(c, "change.", t0) - 0.3, 0.4)
    c.hide(st, W(c, "change.", t0) - 0.3, 0.4)
    label(c, sh, t0 + 0.05, "1. STADIUMS", 960, 140, "tag", 50)


# 946.0 "The way the league sells its football needs to change."
def change_selling(c, sh, t0, t1):
    sh.add(Y.control_room())
    label(c, sh, t0 + 0.05, "2. HOW THE LEAGUE SELLS", 960, 60, "tag", 46)
    c.item(sh, X.logo(L("seriea"), 0, 0, 130), 960, 920, 1, t0 + 0.3, "pop")


# 949.4 "And the way its clubs finance themselves needs a different approach."
def change_finance(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, Y.ledger(9), 960, 540, 1, None)
    for k in range(9):
        i = c.uid("lg")
        sh.add(f'<g id="{i}">{p._t("−", 1100, 540 - 300 + k * 56 + 46, 44, BRICK)}</g>')
        j = c.uid("lg")
        sh.add(f'<g id="{j}" opacity="0">{p._t("+", 1100, 540 - 300 + k * 56 + 46, 44, MONEY)}</g>')
        tt = W(c, "different", t0) - 0.4 + k * 0.08
        c.tw(f'tl.set("#{i}",{{opacity:0}},{tt:.3f});tl.set("#{j}",{{opacity:1}},{tt:.3f});')
    c.mark(W(c, "different", t0))
    label(c, sh, t0 + 0.05, "3. HOW CLUBS FINANCE THEMSELVES", 960, 100, "tag", 42)


# 953.9 "The one thing it probably shouldn't change"
def shouldnt_change(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 960, 1250, 2.4, HOST, face=0, pose="rest", mouth="smile", t0=t0, t1=t1, seed=21)
    h.pose(W(c, "shouldn't", t0), "holdup").mouth(W(c, "shouldn't", t0), "grin")


# 957.3 "is the reason people fell in love with Italian football in the first place."
def curva(c, sh, t0, t1):
    bg(sh, "night")
    tifo = "".join(f'<rect x="{x}" y="{y}" width="60" height="40" fill="{["#3E8E5A", WHITE, "#C0453C"][(x // 640)]}"/>' for x in range(0, 1920, 64) for y in range(200, 640, 44))
    c.item(sh, tifo, 0, 0, 1, t0 + 0.1, "fade")
    for k in range(8):
        fan = char(c, sh, 160 + k * 230, 1040, 0.85, C.fan(["milan", "inter", "roma", "juventus", "fiorentina", "atalanta", "como", "milan"][k],
                   hair=["short", "curly", "side", "bun", "long", "quiff", "short", "side"][k]), face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=22 + k)
        fan.jump(t0 + 0.3 + k * 0.08, 24)
    heart = f'<path d="M0 30 C-80 -30 -60 -110 0 -70 C60 -110 80 -30 0 30 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 960, 420, 1.6, W(c, "love", t0), "pop", sfx="sparkle")


# 961.2 "Because Serie A's greatest opportunity isn't to become another Premier League."
def not_another_pl(c, sh, t0, t1):
    bg(sh, "wall")
    pres = char(c, sh, 960, 1000, 1.5, PRESIDENT, face=0, pose="rest", mouth="smile", t0=t0, t1=t1, seed=30)
    mask = f'<rect x="-90" y="-80" width="180" height="160" rx="40" fill="#3D195B" {p.S}/>' + (X.logo(L("premierleague"), 0, 0, 90) if L("premierleague") else "")
    m = c.item(sh, mask, 960, 455, 1, t0 + 0.1, "pop")
    tp = W(c, "Premier", t0)
    c.tween(m, tp + 0.2, 0.6, "translate(0 0) scale(1)", "translate(1200 900) scale(1)", "power2.in")
    pres.pose(tp + 0.2, "shake").mouth(tp + 0.4, "grin")


# 966.1 "It's to build a better business around what makes Italian football special."
def finale(c, sh, t0, t1):
    sh.add(Y.sky_ground(sky="#F3C9A0", ground="#BFA77F", skyline="milan", skyline_color="#D9A57E"))
    sh.add(f'<circle cx="1500" cy="380" r="150" fill="#F3DE8A" opacity=".8"/>')
    c.item(sh, p.stadium(1300, roof=INK, towers=True), 960, 900, 1, None)
    c.item(sh, X.logo(L("seriea"), 0, 0, 160), 960, 220, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "special.", t0) - 0.4, "WHAT MAKES ITALIAN FOOTBALL SPECIAL", 960, 420, "card", 44)
