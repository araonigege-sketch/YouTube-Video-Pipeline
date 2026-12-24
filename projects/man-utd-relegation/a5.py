"""Part 5: the bills that don't get relegated."""
from bench import *


# "Because the football authorities can move Manchester United into a different division."
def move_crest(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "different", t0)
    o = char(c, sh, 960, 1000, 1.4, OFFICIAL, 0, "rest", "flat", t0, t1, 1)
    sh.add(f'<g transform="translate(420 330)">{badge("premierleague", 130)}</g><g transform="translate(1500 330)">{badge("efl", 190)}</g>')
    i = c.item(sh, crest("manutd", 180, True), 420, 600, 1, None)
    tv_ = W(c, "move", t0)
    c.tween(i, tv_, .8, "translate(0 0) scale(1)", "translate(1080 0) scale(1)", "power2.inOut")
    o.look_at(t0, -.8, 0).look_at(tv_ + .4, .8, 0).pose(tv_ + .3, "point")
    c.sfx_at(tv_, "whoosh")
    sh.add("")


# "What they can’t do is go through every contract the club has ever signed" / "and shrink all the numbers to match."
def cant_shrink(c, sh, t0, t1):
    bg(sh, "desk")
    te, ts = W(c, "every contract", t0), W(c, "shrink", t0)
    for k, v in enumerate(("£££", "£££", "£££")):
        s_, _ = big_sheet(400, 540, 4, "CONTRACT", "£££")
        c.item(sh, s_, 420 + k * 540, 440, 1, t0 + .05 + k * .12, "up", rot=(-3, 1, 3)[k])
    ring(c, sh, ts, 960, 650, 160, 72, RED, 12)
    ring(c, sh, ts + .25, 412, 650, 160, 72, RED, 12, .45)
    ring(c, sh, ts + .5, 1488, 650, 160, 72, RED, 12, .45)


# "Start with the people. In that same financial year," / "United spent £302 million on employee costs."
def wages(c, sh, t0, t1):
    bg(sh)
    ts, t3 = W(c, "people.", t0), W(c, "£302", t0)
    looks = ((RED, None, "#5A4632"), ("#5C9A57", "#B98A62", "#22282C"), ("#3B4650", None, "#8A6A3A"), (MUSTARD, "#8A5A3A", "#22282C"), ("#6A3F5F", None, "#B9B4A8"), (NAVY, "#DDB592", "#5A4632"))
    for k, (col, sk, hr) in enumerate(looks):
        c.item(sh, person_bg(0, 0, 1.25, col, sk, hr), 260 + k * 280, 470, 1, t0 + .1 + k * .1, "pop")
        c.item(sh, envelope(150, 96, T("£", 0, 22, 62), flap=False), 260 + k * 280, 560, 1, t3 - .6 + k * .08, "drop")
    pen(c, sh, t3 - .1, "£302m", 960, 880, 200, RED, sfx="scribble")


# "That covers everyone at the club, though the players are the biggest part."
def everyone(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "players", t0)
    ids = [("staff", 2, "#9DB07C"), ("coaches", 3, MUSTARD), ("players", 14, RED)]
    sh.add(rect(300, 850, 1320, 12, INK, 0, 6))
    for k, (n, v, col) in enumerate(ids):
        x = 520 + k * 440
        tk = t0 + .2 + k * .25 if k < 2 else tp - .25
        c.item(sh, notes_stack(v, 260), x, 850, 1, tk, "up")
        printed(c, sh, tk + .3, n.upper(), x, 935, 44)
    c.item(sh, shirt(RED, f'<g transform="translate(26 -34)">{crest("manutd", 36)}</g>', 1.1), 1400, 330, 1, tp, "pop")


# "And here’s a detail that tells you how United planned for the future."
def detail(c, sh, t0, t1):
    bg(sh, "desk")
    b = c.item(sh, book("ANNUAL REPORT", 480, 600, RED, f'<g transform="translate(14 -60)">{crest("manutd", 210, True)}</g>'), 660, 530, 1, t0 + .1, "up", rot=-4)
    m = c.item(sh, p.magnifier(130), 1240, 420, 1, W(c, "detail", t0) - .2, "pop")
    move(c, m, W(c, "detail", t0) + .3, 1.6, 0, 0, -330, 120)


# "The club’s annual report says most first-team contracts" / "include pay rises linked to playing in the Champions League."
# "It doesn’t mention any relegation wage cuts,"
def checklist(c, sh, t0, t1):
    bg(sh)
    tr, tn = W(c, "pay rises", t0), W(c, "relegation wage", t0)
    s_, ys = (rect(-276, -404, 580, 840, INK, 0, 10, .15) + rect(-290, -420, 580, 840, WHITE, 6, 10) + T("PLAYER CONTRACT", 0, -330, 48) + rect(-230, -296, 460, 7, INK, 0), None)
    c.item(sh, s_, 480, 540, 1, t0 + .05, "left")
    sh.add("")
    c.item(sh, badge("ucl", 120), 480, 420, 1, W(c, "contracts", t0), "pop")
    c.item(sh, badge("efl", 150), 480, 760, 1, tn - .3, "pop")
    printed(c, sh, tr, "PAY RISE", 1190, 418, 46)
    c.item(sh, p.tick(90), 1640, 410, 1, tr + .7, "pop")
    printed(c, sh, tn + .2, "PAY CUT", 1190, 758, 46, "red")
    c.item(sh, cross(90), 1640, 750, 1, tn + .8, "pop")


# "and according to reporting by Al Jazeera," / "United are understood not to include those provisions in their player contracts."
def jazeera(c, sh, t0, t1):
    bg(sh, "desk")
    ta, tn = W(c, "Al Jazeera,", t0), W(c, "not to include", t0)
    c.item(sh, rect(-316, -84, 640, 190, INK, 0, 14, .15) + rect(-326, -96, 640, 190, WHITE, 6, 14) + T("AL JAZEERA", -6, 24, 82, "#C98A1E"), 480, 380, 1, ta - .4, "left", rot=-3)
    s_, ys = big_sheet(560, 820, 6, "PLAYER CONTRACT", )
    c.item(sh, s_ + rect(-250, 130, 500, 250, WHITE, 0), 1340, 540, 1, t0 + .5, "up", rot=2)
    c.item(sh, rect(-225, -70, 450, 140, "none", 7, 12).replace('fill="none"', f'fill="none" stroke-dasharray="20 16"'), 1326, 790, 1, tn - .4, "fade")
    c.item(sh, badge("efl", 112), 1230, 787, 1, tn - .2, "pop", rot=2)
    c.item(sh, cross(74), 1420, 793, 1, tn + .5, "pop")


# "If that’s right, a club that planned carefully for missing the Champions League"
def umbrella(c, sh, t0, t1):
    bg(sh, "grey")
    tp = W(c, "planned", t0)
    u = char(c, sh, 760, 1000, 1.45, CHIEF, 0, "rest", "smile", t0, t1, 2)
    g = f'<line x1="0" y1="40" x2="0" y2="-320" {p.S} stroke-width="12"/><path d="M-320 -250 Q-260 -480 0 -490 Q260 -480 320 -250 Q240 -300 160 -250 Q80 -300 0 -250 Q-80 -300 -160 -250 Q-240 -300 -320 -250 Z" fill="{SKY}" {p.S}/>'
    u.pose(t0 + .05, "holdup")
    hx, hy = hand_xy(760, 1000, 1.45, "holdup")
    c.item(sh, g, hx, hy + 60, .8, t0 + .2, "pop")
    rain(c, sh, t0, t1, 26)
    c.item(sh, badge("ucl", 110) + f'<path d="M-90 -76 L90 76 M90 -76 L-90 76" stroke="{RED}" stroke-width="16" stroke-linecap="round" opacity=".85"/>', 1500, 600, 1, W(c, "missing", t0), "pop")


# "never really planned for this."
def flood(c, sh, t0, t1):
    bg(sh, "grey")
    u = char(c, sh, 960, 1000, 1.45, CHIEF, 0, "holdup", "flat", t0, t1, 3)
    u.feel(t0 + .1, "worried")
    hx, hy = hand_xy(960, 1000, 1.45, "holdup")
    sh.add(f'<g transform="translate({hx} {hy + 60}) scale(.8)"><line x1="0" y1="40" x2="0" y2="-320" {p.S} stroke-width="12"/><path d="M-320 -250 Q-260 -480 0 -490 Q260 -480 320 -250 Q240 -300 160 -250 Q80 -300 0 -250 Q-80 -300 -160 -250 Q-240 -300 -320 -250 Z" fill="{SKY}" {p.S}/></g>')
    rain(c, sh, t0, t1, 26)
    level(c, sh, 960, 1090, 2000, 0, 330, t0 + .05, 1.6, "#5F8FA3")


# "Then there are the players United have already bought."
def bought(c, sh, t0, t1):
    bg(sh, "sky")
    for k in range(4):
        x = 390 + k * 380
        q = player(c, sh, "united", x, 1000, 1.25, 0, "rest", "smile", 6 + k, k, t0, t1, 10 + k)
        c.item(sh, rect(-96, -44, 192, 88, WHITE, 5, 12) + T("£", 0, 24, 62, INK), x, 395, 1, t0 + .4 + k * .12, "drop")


# "Transfer fees are usually paid in installments," / "so the cash is owed on a schedule of its own."
def instalments(c, sh, t0, t1):
    bg(sh)
    ti, tc = W(c, "installments,", t0), W(c, "schedule", t0)
    for k in range(4):
        x = 330 + k * 420
        c.item(sh, p.calendar(str(2025 + k), "", 300, 280, INK2 if k else RED), x, 400, 1, t0 + .1 + k * .12, "pop")
        c.item(sh, notes_stack(4, 180), x, 520, 1, ti - .3 + k * .16, "drop")
    arrow(c, sh, tc, 330, 880, 1600, 880, INK, 40, 11, .8)


# "At the end of June 2026, United still owed £375 million in transfer fees and related costs," / "with around £218 million of that due within a year."
def owed_map(c, sh, t0, t1):
    src = ("milan", "munich", "lisbon", "madrid", "paris", "amsterdam", "dortmund")
    prs = [("manchester", s) for s in src]
    g = eu_map(c, sh, {"United Kingdom": UK_FILL}, prs, dx=150)
    t3, t2 = W(c, "£375", t0), W(c, "£218", t0)
    x, y = g["points"]["manchester"]
    for k, s in enumerate(src):
        route(c, sh, g, f"manchester-{s}", t0 + .5 + k * .13, .6, RED, 7)
        q = g["points"][s]
        c.item(sh, coin(34), q[0], q[1], 1, t0 + .95 + k * .13, "pop")
    c.item(sh, crest("manutd", 130, True), x, y, 1, None)
    pen(c, sh, t3 - .1, "£375m", 345, 540, 150, INK, sfx="scribble")
    printed(c, sh, t3 - .1 + .7, "OWED FOR TRANSFERS", 345, 620, 38)
    printed(c, sh, t2 - .1, "£218M DUE WITHIN A YEAR", 330, 708, 38, "red")


# "And finally, there’s the actual debt:" / "£689 million of borrowings at the same date."
def debt(c, sh, t0, t1):
    bg(sh)
    td, t6 = W(c, "debt:", t0), W(c, "£689", t0)
    c.item(sh, crest("manutd", 230, True), 470, 640, 1, None)
    ln = "".join(f'<ellipse cx="{k * 56}" cy="{abs(k - 3.5) * -9 + 30:.0f}" rx="34" ry="{20 if k % 2 else 12}" fill="none" stroke="#4E5D62" stroke-width="13"/>' for k in range(8))
    c.item(sh, ln, 640, 720, 1, td - .3, "right")
    c.item(sh, f'<circle r="260" fill="#33434A" {p.S} stroke-width="8"/><path d="M-170 -120 Q-110 -200 -10 -210" fill="none" stroke="#6E8087" stroke-width="16" stroke-linecap="round"/>', 1320, 640, 1, td - .1, "drop")
    pen(c, sh, t6 - .1, "£689m", 1320, 690, 150, CREAM, sfx="scribble", surface="night")
    printed(c, sh, W(c, "borrowings", t0), "BORROWINGS", 1320, 218, 48)


# "So the bank doesn’t get relegated." / "The clubs waiting for their transfer money don’t get relegated." / "Only Manchester United does."
def only_united(c, sh, t0, t1):
    bg(sh)
    tb, tc, tu = W(c, "the bank", t0), W(c, "The clubs", t0), W(c, "Only Manchester", t0)
    for x, w in ((400, 440), (960, 440), (1520, 440)):
        i = c.item(sh, rect(-w / 2, 0, w, 30, DARKWOOD, 6, 6), x, 560, 1, None)
        if x == 1520:
            c.tween(i, tu + .35, .6, "translate(0 0) scale(1)", "translate(0 700) scale(1)", "power2.in")
    c.item(sh, bank_front(.78), 400, 558, 1, None)
    for k, col in enumerate((SKY, MUSTARD, "#9DB07C")):
        c.item(sh, shield(col, 116), 820 + k * 140, 480, 1, None)
    c.item(sh, p.tick(70), 400, 700, 1, W(c, "doesn’t", t0) + .3, "pop")
    c.item(sh, p.tick(70), 960, 700, 1, W(c, "don’t get", t0) + .3, "pop")
    m = c.item(sh, crest("manutd", 220, True), 1520, 425, 1, None)
    c.tween(m, tu + .35, .7, "translate(0 0) scale(1)", "translate(0 420) scale(1)", "bounce.out")
    c.sfx_at(tu + .7, "thud")
