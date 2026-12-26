"""Part 11: the television deal, and what it is really worth."""
from bench import *
import places as PL

B = 860          # the chart's floor


def _chart(c, sh, n, tnew=None, drop=None):
    """The three TV deals side by side: 2016 $500m, 2024 $182m, 2027 $342m a season."""
    bg(sh)
    sh.add(rect(330, B, 1260, 14, INK, 0, 7))
    for k, (v, y, col) in enumerate(((500, "2016", INK2), (182, "2024", BRICK), (342, "2027", MUSTARD))):
        if k >= n:
            break
        x, h = 540 + k * 420, v * 1.16
        c.item(sh, rect(-120, -h, 240, h, col, 6, 4), x, B, 1, tnew if k == n - 1 else None, "up")
        printed(c, sh, tnew if (k == n - 1 and tnew) else sh.t0 - 1, y, x, B + 66, 46, "plain")


# "Now, given everything we’ve just discovered, you might expect broadcasters to be rather nervous"
def nervous(c, sh, t0, t1):
    bg(sh, "wall")
    tn = W(c, "nervous", t0)
    ch = char(c, sh, 560, 1000, 1.5, TVEXEC, 1, "rest", "flat", t0, t1, 1)
    c.item(sh, tv(760, 440, pitch_tv(760, 440) + f'<circle r="110" fill="{WHITE}"/>{logo("tff", 0, 0, 150)}'), 1300, 520, 1, None)
    ch.look_at(t0 + .4, 1, -.1).feel(W(c, "expect", t0), "worried").pose(tn - .2, "think").shake_head(tn + .3, 3)


# "Which makes what happened in November 2026 all the more interesting."
def november(c, sh, t0, t1):
    bg(sh)
    c.item(sh, calendar("NOV", "2026", 2.6, RED), 960, 540, 1, W(c, "November", t0) - .3, "drop")
    ring(c, sh, W(c, "interesting.", t0) - .3, 960, 610, 400, 190, RED, 12)


# "In 2016, Turkish football sold its domestic TV rights for $500 million a season,"
def deal2016(c, sh, t0, t1):
    bg(sh)
    t5 = W(c, "$500", t0)
    printed(c, sh, t0 + .1, "2016", 480, 210, 54, "pill")
    c.item(sh, tv(560, 330, pitch_tv(560, 330) + f'<circle r="86" fill="{WHITE}"/>{logo("tff", 0, 0, 116)}'), 480, 540, 1, t0 + .2, "pop")
    pen(c, sh, t5 - .05, "$500 million", 1310, 540, 175, INK, sfx="scribble")
    printed(c, sh, W(c, "a season,", t0), "A SEASON", 1310, 700, 48, "tag")


# "one of the richest deals in Europe at the time."
def richest(c, sh, t0, t1):
    g = eu_map(c, sh, {"Turkey": TR_FILL})
    x, y = g["points"]["istanbul"]
    c.item(sh, bundle(20, 170, "$"), x + 60, y + 60, 1, t0 + .1, "up")
    for k, (q, n) in enumerate((("lisbon", 4), ("amsterdam", 4), ("vienna", 2))):
        a, b = g["points"][q]
        c.item(sh, bundle(n, 80, "$"), a, b, 1, t0 + .3 + k * .12, "pop")


# "But part of that agreement was denominated in lira."
def part_lira(c, sh, t0, t1):
    bg(sh, "desk")
    tp, tl = W(c, "part", t0), W(c, "lira.", t0)
    s_ = rect(-230, -300, 460, 600, WHITE, 6, 6) + f'<g transform="translate(0 -190)">{logo("tff", 0, 0, 150)}</g>' + "".join(rect(-170, -70 + q * 56, (340, 340, 220, 340, 260)[q], 16, INK2, 0, 8, .35) for q in range(5))
    c.item(sh, s_, 480, 540, 1, None, rot=-3)
    c.item(sh, note(620, 280, "", None, "$"), 1290, 360, 1, tp - .2, "right")
    c.item(sh, note(620, 280, "", None, "₺"), 1290, 720, 1, tl - .3, "right")


# "As the currency weakened, the contract was renegotiated, and the value of the league’s television income fell dramatically."
def fell(c, sh, t0, t1):
    bg(sh)
    tw, tf = W(c, "renegotiated,", t0), W(c, "fell", t0)
    sh.add(f'<path d="M300 180 V880 H1640" fill="none" {p.S} stroke-width="9"/>')
    stroke(c, sh, t0 + .1, "M330 290 L560 320 L780 420 L960 470", tw - t0, INK2, 16, 900)
    stroke(c, sh, tw + .2, "M960 470 L1120 560 L1240 590 L1400 730 L1570 780", tf + .3 - tw, RED, 16, 900)
    c.item(sh, tv(230, 134, pitch_tv(230, 134), stand=False), 470, 700, 1, t0 + .1, "pop")
    printed(c, sh, tw - .2, "RENEGOTIATED", 1130, 360, 48, "card")
    c.item(sh, down(RED, 1.5), 1700, 620, 1, W(c, "dramatically.", t0) - .1, "drop")


# "By March 2024, when the federation sold the rights again, they fetched $182 million a season."
def deal2024(c, sh, t0, t1):
    _chart(c, sh, 2, W(c, "fetched", t0) - .1)
    printed(c, sh, t0 - 1, "$500 MILLION", 540, B - 580 - 44, 44, "plain")
    printed(c, sh, W(c, "sold", t0), "MARCH 2024", 1290, 200, 46, "pill")
    printed(c, sh, W(c, "$182", t0), "$182 MILLION", 960, B - 211 - 44, 50, "red")


# "Then, on 30 November 2026, beIN Media Group, owner of the Turkish pay-TV company Digiturk,"
def bein(c, sh, t0, t1):
    bg(sh)
    tb, td = W(c, "beIN", t0), W(c, "Digiturk,", t0)
    printed(c, sh, t0 + .4, "30 NOVEMBER 2026", 960, 130, 46, "pill")
    c.item(sh, badge("bein", 240), 960, 440, 1, tb - .1, "pop")
    stroke(c, sh, W(c, "owner", t0), "M960 610 V720", .4, INK, 11, 140)
    if (Path(__file__).parent / "media/wiki/digiturk.png").exists() or (Path(__file__).parent / "media/wiki/digiturk.svg").exists():
        c.item(sh, badge("digiturk", 120), 960, 830, 1, td - .1, "pop")
    else:
        printed(c, sh, td - .1, "DIGITURK", 960, 780, 70, "card")


# "won the rights to Turkey’s top two divisions for five more seasons from 2027,"
def two_divisions(c, sh, t0, t1):
    bg(sh)
    tt, tf = W(c, "top two", t0), W(c, "five", t0)
    for k, tx in enumerate(("FIRST DIVISION", "SECOND DIVISION")):
        c.item(sh, rect(-430, -72, 860, 144, (RED, SOFT_BLUE)[k], 6, 14) + T(tx, 60, 20, 56, (WHITE, INK)[k]) + f'<g transform="translate(-340 0)">{p.football(46)}</g>', 960, 260 + k * 180, 1, tt - .1 + k * .25, "left")
    for k in range(5):
        c.item(sh, rect(-120, -110, 240, 220, WHITE, 6, 12) + rect(-120, -110, 240, 70, INK2, 6, 12) + f'<g transform="translate(0 34)">{tv(130, 78, pitch_tv(130, 78), stand=False)}</g>', 400 + k * 280, 780, 1, tf - .1 + k * .16, "pop")


# "at $342 million a season."
def deal342(c, sh, t0, t1):
    _chart(c, sh, 3, t0 + .05)
    pen(c, sh, t0 + .3, "$342 million", 1380, B - 397 - 90, 135, INK, sfx="scribble")


# "That’s 88% more than the previous deal, and $1.71 billion over five years."
def up88(c, sh, t0, t1):
    _chart(c, sh, 3)
    arrow(c, sh, t0 + .2, 1100, B - 230, 1240, B - 380, MONEY, -30, 15, .5)
    printed(c, sh, W(c, "88%", t0), "+88%", 1090, B - 420, 64, "tag")
    printed(c, sh, W(c, "$1.71", t0) - .1, "$1.71 BILLION OVER FIVE YEARS", 1290, 170, 46, "pill")
    for k in range(5):
        c.item(sh, coin(26, "$"), 1290 + (k - 2) * 74, 268, 1, W(c, "five", t0) - .1 + k * .12, "pop")


# "Turkcell pushed it all the way, bidding $339 million before pulling out."
def auction(c, sh, t0, t1):
    bg(sh, "wall")
    tb, tp = W(c, "$339", t0), W(c, "pulling", t0)
    a = char(c, sh, 560, 1000, 1.5, TVEXEC2, 1, "rest", "flat", t0, t1, 1)
    b = char(c, sh, 1360, 1000, 1.5, TVEXEC, -1, "fistup", "flat", t0, t1, 2)
    hx, hy = hand_xy(1360, 1000, 1.5, "fistup")
    c.item(sh, paddle("", MUSTARD, 150), hx, hy + 10, 1, None)
    printed(c, sh, t0 + .1, "TURKCELL", 560, 170, 52, "card")
    c.item(sh, badge("bein", 90), 1360, 170, 1, None)
    a.pose(t0 + .3, "fistup")
    ax, ay = hand_xy(560, 1000, 1.5, "fistup")
    pd = c.item(sh, paddle("", SOFT_BLUE, 150), ax, ay + 10, 1, t0 + .45 if t0 < tb - 1 else None, "pop")
    c.hide(pd, tp - .15, .15)
    printed(c, sh, tb, "$339 MILLION", 960, 330, 56, "tag")
    a.pose(tp - .1, "rest").feel(tp, "sad")
    b.feel(tp + .2, "happy")


# "Eight days later, beIN won France’s Ligue 1 rights for the same five seasons, at an average of €300 million a season."
def france(c, sh, t0, t1):
    g = eu_map(c, sh, {"Turkey": TR_FILL, "France": "#8FAFD0"}, (), ((-9, 34.5), (45, 53)))
    tb, ta = W(c, "beIN", t0), W(c, "€300", t0)
    x, y = g["points"]["istanbul"]
    fx, fy = g["points"]["lyon"]
    c.item(sh, tv(230, 134, pitch_tv(230, 134), stand=False), x + 330, y + 90, 1, None)
    c.item(sh, tv(230, 134, pitch_tv(230, 134), stand=False), fx - 110, fy - 70, 1, tb - .1, "pop")
    c.item(sh, badge("ligue1", 130), fx - 110, fy - 260, 1, W(c, "Ligue", t0) - .1, "pop")
    c.item(sh, badge("superlig", 90), x + 330, y - 60, 1, None)
    printed(c, sh, ta, "€300 MILLION A SEASON", fx - 40, fy + 60, 44, "card")


# "On paper, Turkish football’s new television deal was suddenly worth more than France’s."
def on_paper(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "worth", t0)
    sh.add(f'<rect x="942" y="380" width="36" height="500" fill="{INK2}" {p.S}/><path d="M800 890 H1120 L1070 830 H850 Z" fill="{INK2}" {p.S}/>')
    beam = c.uid("bm")
    pan = f'<path d="M-170 210 H170 L120 266 H-120 Z" fill="{MUSTARD}" {p.S}/><path d="M-156 210 L0 0 L156 210" fill="none" {p.S} stroke-width="4"/>'
    for k, sx in enumerate((-1, 1)):
        fl = Y.flag_fr(230, 150) if sx > 0 else flag_tr(230, 150)
        j = c.item(sh, pan + f'<g transform="translate(0 130)">{fl}</g>', 960 + sx * 430, 380, 1, None)
        c.tween(j, tw - .4, .9, "translate(0 0) scale(1)", f"translate(0 {60 if sx < 0 else -60}) scale(1)", "power2.inOut")
    sh.add(f'<g transform="translate(960 380)"><g id="{beam}" transform="rotate(0)"><path d="M-430 0 H430" {p.S} stroke-width="20" stroke-linecap="round"/></g></g><circle cx="960" cy="380" r="26" fill="{MUSTARD}" {p.S}/>')
    c.tween(beam, tw - .4, .9, "rotate(0)", "rotate(-7.9)", "power2.inOut")
    printed(c, sh, t0 + .1, "ON PAPER", 960, 180, 52, "card")


def _contract(flag, inner):
    return rect(-300, -380, 600, 760, WHITE, 6, 6) + f'<g transform="translate(0 -260)">{flag}</g>' + rect(-230, -150, 460, 8, INK, 0) + inner


# "But this is where it gets complicated. The two deals aren’t quite alike."
def not_alike(c, sh, t0, t1):
    bg(sh, "desk")
    tt = W(c, "The two", t0)
    ln = "".join(rect(-230, -90 + q * 62, (460, 460, 300, 460, 380, 240)[q], 18, INK2, 0, 9, .35) for q in range(6))
    ln2 = "".join(rect(-230, -90 + q * 62, (380, 260)[q], 18, INK2, 0, 9, .35) for q in range(2))
    c.item(sh, _contract(flag_tr(180, 120), ln), 560, 540, 1, t0 + .15, "up", rot=-2)
    c.item(sh, _contract(Y.flag_fr(180, 120), ln2), 1360, 540, 1, tt - .1, "up", rot=2)


# "The Turkish one covers two divisions, not one."
def covers_two(c, sh, t0, t1):
    bg(sh, "desk")
    tt, tn = W(c, "two", t0), W(c, "not one.", t0)
    c.item(sh, _contract(flag_tr(180, 120), ""), 560, 540, 1, None, rot=-2)
    c.item(sh, _contract(Y.flag_fr(180, 120), ""), 1360, 540, 1, None, rot=2)
    for k in range(2):
        c.item(sh, p.football(86), 440 + k * 240, 650, 1, tt - .1 + k * .2, "pop")
    c.item(sh, p.football(86), 1360, 650, 1, tn, "pop")


# "And only half of it is paid in dollars. The other half is paid in lira," / "with payments adjusted for inflation."
def half_half(c, sh, t0, t1):
    bg(sh)
    th, to, ti = W(c, "half", t0), W(c, "other half", t0), W(c, "adjusted", t0)
    w = 1200
    for k, (cur, col, t) in enumerate((("$", EURO, th - .1), ("₺", LIRA, to - .1))):
        x = 660 + k * 600
        c.item(sh, rect(-290, -200, 580, 400, col, 7, 14) + f'<circle r="120" fill="{CREAM}" {p.S}/>' + T(cur, 0, 54, 150), x, 510, 1, t, ("left", "right")[k])
        printed(c, sh, t + .4, ("HALF IN DOLLARS", "HALF IN LIRA")[k], x, 800, 48, ("tag", "red")[k])
    if ti < t1:
        arrow(c, sh, ti, 1640, 700, 1640, 330, MONEY, 0, 18, .6)
        printed(c, sh, ti + .3, "+ INFLATION", 1260, 240, 46, "plain")


# "That offers some protection."
def protection(c, sh, t0, t1):
    bg(sh)
    c.item(sh, note(560, 250, "", None, "₺"), 960, 740, 1, None)
    c.item(sh, Y.umbrella(SKY), 960, 620, 1.5, t0 + .1, "down")


# "But if the lira weakens faster than those payments rise, the dollar value of that half can still shrink."
def shrink(c, sh, t0, t1):
    bg(sh)
    tw, ts = W(c, "weakens", t0), W(c, "shrink.", t0)
    sh.add(rect(330, B, 1260, 14, INK, 0, 7))
    sh.add(rect(520, B - 480, 300, 480, EURO, 6, 4) + T("$", 670, B - 200, 150, CREAM))
    sh.add(f'<rect x="1100" y="{B - 480}" width="300" height="480" fill="none" stroke="{INK2}" stroke-width="5" stroke-dasharray="18 16"/>')
    level(c, sh, 1250, B, 300, 480, 250, tw - .1, max(1.2, ts - tw), LIRA)
    sh.add(T("₺", 1250, B - 80, 130, CREAM))
    c.item(sh, down(RED, 1.6), 1500, B - 350, 1, ts - .4, "pop")
    printed(c, sh, W(c, "dollar value", t0), "VALUE IN DOLLARS", 960, B + 80, 46, "plain")


# "And even after an 88% increase, the new deal is still almost a third below what Turkey signed for in 2016."
def third_below(c, sh, t0, t1):
    _chart(c, sh, 3)
    ta = W(c, "almost", t0)
    printed(c, sh, W(c, "88%", t0), "+88%", 1130, B - 330, 50, "tag")
    ring(c, sh, W(c, "2016.", t0) - .1, 540, B + 52, 110, 50, RED, 9)
    sh.add(f'<path d="M660 {B - 580} H1600" stroke="{INK2}" stroke-width="6" stroke-dasharray="18 16"/>')
    arrow(c, sh, ta - .2, 1380, B - 575, 1380, B - 410, RED, 0, 15, .4)
    pen(c, sh, ta + .1, "almost a third less", 1330, B - 580 - 95, 120, RED, sfx="scribble")


# "The French comparison also says as much about France’s own television troubles as it does about Turkey’s strength."
def french_trouble(c, sh, t0, t1):
    bg(sh, "wall")
    tf, tt = W(c, "France’s own", t0), W(c, "Turkey’s strength", t0)
    r = random.Random(3)
    noise = "".join(f'<rect x="{r.uniform(-270, 240):.0f}" y="{r.uniform(-158, 146):.0f}" width="{r.uniform(20, 60):.0f}" height="7" fill="{(WHITE, INK, INK2)[k % 3]}" opacity=".55"/>' for k in range(90))
    c.item(sh, tv(600, 350, f'<g opacity=".55">{Y.flag_fr(560, 310)}</g>' + noise), 520, 500, 1, None)
    c.item(sh, tv(600, 350, flag_tr(560, 310)), 1400, 500, 1, tt - .4, "pop")
    c.item(sh, f'<path d="M20 -100 L-40 10 H4 L-24 100 L50 -20 H8 Z" fill="{MUSTARD}" {p.S}/>', 520, 205, .9, tf, "drop")


# "So why is a broadcaster still prepared to pay more?"
def why_pay(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "prepared", t0)
    ch = char(c, sh, 700, 1000, 1.55, TVEXEC, 1, "think", "flat", t0, t1, 1)
    ch.pose(tp - .1, "present").feel(tp, "pleased")
    hx, hy = hand_xy(700, 1000, 1.55, "present")
    c.item(sh, sack("$", 1.7), 1330, 1000, 1, tp + .2, "drop")
    c.item(sh, note(230, 104, "", None, "$"), hx + 56, hy - 30, 1, tp, "pop")


# "Turkey has an enormous, deeply engaged football audience,"
def huge_audience(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "deeply", t0)
    c.item(sh, tv(660, 350, pitch_tv(660, 350)), 960, 250, 1, None)
    for k, lk in enumerate((FAN_GS, FAN_FB, FAN_BJ, FAN_TS, FAN_GS2, FAN_FB2, KID)):
        ch = char(c, sh, 240 + k * 240, 1040, 1.12, lk, 0, "rest", "smile", t0, t1, k)
        ch.look_at(t0 + .2, (.6, .4, .2, 0, -.2, -.4, -.6)[k], -.9)
        ch.pose(te - .1 + (k * 3 % 7) * .12, "celebrate").feel(te + (k * 3 % 7) * .12, "happy")


# "Istanbul’s rivalries sell subscriptions,"
def rivalries(c, sh, t0, t1):
    ist_bg(sh, 860)
    for k, n in enumerate(CLUBS[:3]):
        c.item(sh, crest(n, 230, True), 480 + k * 480, 420, 1, t0 + .05 + k * .2, "drop")
    for k in range(3):
        c.item(sh, tv(230, 134, pitch_tv(230, 134), stand=True), 480 + k * 480, 900, 1, W(c, "subscriptions,", t0) - .3 + k * .12, "pop")


# "and live football sits at the heart of Digiturk’s business."
def heart(c, sh, t0, t1):
    bg(sh)
    th = W(c, "heart", t0)
    i = c.item(sh, f'<path d="M0 250 C-420 -20 -300 -330 -110 -270 C-40 -250 -10 -200 0 -170 C10 -200 40 -250 110 -270 C300 -330 420 -20 0 250 Z" fill="{RED}" {p.S} stroke-width="9"/><g transform="translate(0 -40)">{p.football(92)}</g>', 960, 480, 1, th - .4, "pop")
    c.tween(i, th + .3, .3, "translate(0 0) scale(1)", "translate(0 0) scale(1.06)", "sine.inOut", repeat=5, yoyo=True)
    printed(c, sh, W(c, "Digiturk’s", t0) - .1, "DIGITURK", 960, 860, 60, "card")


def _bucket(c, sh, h0, h1, t, d, patches=(), pt=None):
    k = c.uid("bk")
    body = "M640 380 L720 900 H1200 L1280 380 Z"
    sh.add(f'<clipPath id="{k}"><path d="{body}"/></clipPath><path d="{body}" fill="{WHITE}"/><g clip-path="url(#{k})">')
    level(c, sh, 960, 900, 660, h0, h1, t, d, MUSTARD)
    sh.add(f'</g><path d="{body}" fill="none" {p.S} stroke-width="8"/><path d="M640 380 Q960 60 1280 380" fill="none" {p.S} stroke-width="12"/>')
    for q, (x, y, x1) in enumerate(((752, 800, 560), (1168, 800, 1360), (1190, 700, 1500))):
        sh.add(f'<circle cx="{x}" cy="{y}" r="22" fill="{INK}"/>')
        s_ = c.uid("lk")
        sh.add(f'<g id="{s_}"><path d="M{x} {y} Q{x1} {y - 30} {x1} 1000" fill="none" stroke="{MUSTARD}" stroke-width="26" stroke-linecap="round"/><ellipse cx="{x1}" cy="1004" rx="120" ry="20" fill="{MUSTARD}"/></g>')
        if q in patches:
            c.item(sh, f'<g transform="rotate({(18, -20, 24)[q]})">' + rect(-60, -26, 120, 52, "#E2B994", 5, 24) + rect(-20, -20, 40, 40, "#F1D9BE", 0, 6) + "</g>", x, y, 1, pt + q * .5, "stamp")
            c.hide(s_, pt + q * .5 + .2, .2)


# "Turkish football hadn’t escaped its economic problems."
def still_leaks(c, sh, t0, t1):
    bg(sh)
    _bucket(c, sh, 330, 190, t0 + .1, 3.2)


# "It had secured another opportunity to do something about them."
def patch(c, sh, t0, t1):
    bg(sh)
    to = W(c, "another", t0)
    _bucket(c, sh, 190, 390, to, 1.8, (0, 1), W(c, "something", t0) - .1)
    coins_fly(c, sh, t0 + .4, 960, -40, 960, 470, 8, .26, .5, 34, 0, "$")
