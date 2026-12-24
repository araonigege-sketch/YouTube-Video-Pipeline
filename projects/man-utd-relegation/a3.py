"""Part 3: television and matchday."""
from bench import *


# "Compared with the Premier League, Championship TV money is tiny."
def tiny_tv(c, sh, t0, t1):
    bg(sh)
    tc, tt = W(c, "Championship", t0), W(c, "tiny.", t0)
    c.item(sh, f'<g transform="scale(1.7)">{tv(420, 250, pitch_tv(420, 250))}</g>', 600, 390, 1, None)
    c.item(sh, badge("premierleague", 90), 600, 780, 1, t0 + .15, "pop")
    for k in range(3):
        c.item(sh, notes_stack(9 - k % 2, 170), 360 + k * 240, 1040 - 20, 1, None) if False else None
    c.item(sh, f'<g transform="scale(.34)">{tv(420, 250, pitch_tv(420, 250))}</g>', 1420, 630, 1, tc, "pop")
    c.item(sh, badge("efl", 110), 1420, 790, 1, tc + .15, "pop")
    pen(c, sh, tt - .1, "tiny", 1420, 480, 130, RED, sfx="scribble")


def _chute(k=1.0, txt="", col="#8E7AA8"):
    return (f'<g transform="scale({k})"><path d="M-430 60 Q-400 -300 0 -310 Q400 -300 430 60 Q358 0 287 56 Q215 0 143 56 Q72 0 0 56 Q-72 0 -143 56 Q-215 0 -287 56 Q-358 0 -430 60 Z" fill="{col}" {p.S}/>'
            f'<path d="M-143 56 Q-130 -250 0 -310 Q130 -250 143 56 Q72 0 0 56 Q-72 0 -143 56 Z" fill="{WHITE}" {p.S}/>' + T(txt, 0, -80, 96, INK)
            + "".join(f'<line x1="{x}" y1="56" x2="{x * .06:.0f}" y2="330" {p.S} stroke-width="4"/>' for x in (-430, -287, -143, 143, 287, 430)) + '</g>')


def _clouds(sh):
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#CFE0DC", 0) + "".join(f'<path transform="translate({x} {y}) scale({s})" d="M-120 30 q-40 -60 30 -66 q20 -60 90 -30 q60 -30 80 24 q60 6 36 72 Z" fill="{WHITE}" opacity=".8"/>' for x, y, s in ((250, 330, 1.2), (1700, 220, 1.1), (1560, 860, 1.4))))


# "To soften the blow, relegated clubs receive parachute payments."
def chute(c, sh, t0, t1):
    _clouds(sh)
    tp = W(c, "parachute", t0)
    g = c.uid("pc")
    sh.add(f'<g id="{g}" transform="translate(0 -160)">')
    c.item(sh, _chute(.95, "£"), 700, 400, 1, tp - .35, "grow", d=.5)
    c.item(sh, shield(SKY, 190), 700, 800, 1, None)
    sh.add("</g>")
    c.tw(f'tl.fromTo("#{g}",{{attr:{{transform:"translate(0 -220)"}}}},{{attr:{{transform:"translate(0 0)"}},duration:{t1 - t0:.2f},ease:"power1.out",immediateRender:false}},{t0:.3f});')
    pen(c, sh, tp - .1, "parachute", 1450, 470, 150)
    pen(c, sh, tp + .75, "payments", 1450, 620, 150, pencil=False)


# "They exist because a club that goes down is still paying for decisions it made with Premier League money,"
def old_decisions(c, sh, t0, t1):
    bg(sh, "desk")
    tp, td = W(c, "still paying", t0), W(c, "decisions", t0)
    for k in range(3):
        s_, _ = big_sheet(360, 480, 6, "CONTRACT")
        c.item(sh, s_ + f'<g transform="translate(0 150)">{badge("premierleague", 56)}</g>', 420 + k * 540, 470, 1, td - .7 + k * .2, "up", rot=(-4, 2, -2)[k])
    coins_fly(c, sh, tp, 960, 1060, 960, 640, 5, .18, .5, 34, -60)
    pen(c, sh, tp + .1, "still paying", 960, 960, 150, CREAM)


# "and it can’t undo those decisions overnight."
def overnight(c, sh, t0, t1):
    bg(sh, "night")
    to = W(c, "overnight.", t0)
    sh.add(rect(0, 860, 1920, 220, "#31505F", 0) + f'<circle cx="1560" cy="230" r="92" fill="{CREAM}"/><circle cx="1524" cy="206" r="82" fill="{X.NIGHT}"/>')
    sh.add(desk(1000, 760, 900, DARKWOOD, "#6E5138"))
    u = char(c, sh, 420, 1000, 1.35, CFO, 1, "rest", "worried" if False else "flat", t0, t1, 3)
    for k in range(4):
        c.item(sh, sheet(250, 90, "", 2), 880, 720 - k * 40, 1, None)
    c.item(sh, X_clock(), 1220, 640, 1, None)
    u.look_at(t0 + .1, .9, .2).pose(t0 + .3, "present").feel(to, "worried").pose(to, "facepalm")
    pen(c, sh, W(c, "can’t undo", t0), "can’t undo it", 900, 300, 160, CREAM)


def X_clock():
    return p.clock(92)


# "Even so, in an independent stress test published by The Esk" / "on 1 November 2026,"
def the_esk(c, sh, t0, t1):
    bg(sh, "desk")
    te = W(c, "The Esk", t0)
    s_, ys = big_sheet(680, 880, 6, "")
    k = sh.surface
    c.item(sh, rect(-354, -424, 700, 880, INK, 0, 10, .15) + rect(-350, -440, 700, 880, WHITE, 6, 10) + T("THE ESK", 0, -330, 84) + rect(-280, -290, 560, 8, INK, 0) + T("STRESS TEST", 0, -200, 62, INK2)
           + f'<path d="M-240 -90 L-60 -60 L90 120 L240 330" fill="none" stroke="{BRICK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>' + f'<path d="M-250 -120 V360 H260" fill="none" {p.S} stroke-width="8"/>', 600, 540, 1, t0 + .15, "up", rot=-3)
    pen(c, sh, W(c, "1 November", t0) - .1, "1 November 2026", 1430, 520, 118, CREAM)
    pen(c, sh, t0 + .7, "independent", 1430, 360, 118, CREAM)


# "the analyst Paul Quinn models United’s annual broadcasting income falling" / "from more than £200 million to around £57 million, parachute included."
def tv_fall(c, sh, t0, t1):
    bg(sh)
    tq, t2, t5, tp = W(c, "Paul Quinn", t0), W(c, "£200 million", t0), W(c, "£57 million,", t0), W(c, "parachute", t0)
    sh.add(rect(470, 900, 1130, 12, INK, 0, 6))
    c.item(sh, f'<g transform="scale(.7)">{tv(420, 250, pitch_tv(420, 250))}</g>', 260, 300, 1, None)
    c.item(sh, rect(-150, -600, 300, 600, MONEY, 6, 6), 720, 900, 1, t0 + 1.0, "up")
    c.item(sh, rect(-150, -170, 300, 170, BRICK, 6, 6), 1330, 900, 1, t5 - .3, "up")
    pen(c, sh, tq - .1, "Paul Quinn’s model", 1300, 180, 110)
    pen(c, sh, t2 - .1, "£200m+", 1090, 430, 140)
    arrow(c, sh, t5 - .5, 930, 520, 1230, 690, RED, -30)
    pen(c, sh, t5, "£57m", 1680, 850, 160, RED, sfx="scribble")
    c.item(sh, _chute(.26), 1330, 600, 1, tp, "drop")


# "But a parachute is designed to slow your fall."
def slows(c, sh, t0, t1):
    _clouds(sh)
    g = c.uid("ps")
    sh.add(f'<g id="{g}" transform="translate(0 -200)">')
    sh.add(f'<g transform="translate(700 400)">{_chute(.95, "£")}</g><g transform="translate(700 800)">{crest("manutd", 170, True)}</g></g>')
    c.tw(f'tl.fromTo("#{g}",{{attr:{{transform:"translate(0 -260)"}}}},{{attr:{{transform:"translate(0 20)"}},duration:{t1 - t0:.2f},ease:"none",immediateRender:false}},{t0:.3f});')
    ts = W(c, "slow", t0)
    pen(c, sh, ts, "slower fall", 1510, 500, 130)


# "It isn’t designed to keep you in the air."
def lands(c, sh, t0, t1):
    bg(sh, "grass", horizon=800)
    tk = W(c, "keep you", t0)
    g = c.uid("pl")
    sh.add(f'<g id="{g}" transform="translate(0 -300)"><g transform="translate(700 560)">{_chute(.8, "£")}</g><g transform="translate(700 900)">{crest("manutd", 170, True)}</g></g>')
    c.tw(f'tl.fromTo("#{g}",{{attr:{{transform:"translate(0 -330)"}}}},{{attr:{{transform:"translate(0 0)"}},duration:{tk - t0:.2f},ease:"power1.in",immediateRender:false}},{t0:.3f});')
    c.sfx_at(tk, "thud")
    pen(c, sh, tk, "still lands", 1500, 480, 150, RED)


# "Then there’s matchday income." / "And this is where you might push back a little."
def matchday(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "push back", t0)
    c.item(sh, f'<g transform="scale(2.1)">{Y.turnstile()}</g>', 960, 1000, 1, None)
    f = char(c, sh, 330, 1000, 1.35, FAN_A, 1, "rest", "smile", t0, t1, 4)
    f.pose(t0 + .3, "present")
    hx, hy = hand_xy(330, 1000, 1.35, "present")
    c.item(sh, ticket("", 210, 110, MUSTARD, f'<g transform="translate(-28 0)">{crest("manutd", 50)}</g>'), hx + 90, hy, 1, t0 + .3, "pop")
    h = char(c, sh, 1560, 1000, 1.35, HOST, -1, "rest", "smile", t0, t1, 5)
    h.pose(tp - .1, "shrug").feel(tp, "happy")
    pen(c, sh, W(c, "matchday", t0), "matchday", 960, 270, 170)


# "Old Trafford isn’t going anywhere,"
def old_trafford(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0 + .05, "oldtrafford", "Old Trafford", 760, 520, 1060, 560, -2)
    pen(c, sh, W(c, "isn’t going", t0) + .1, "still here", 1590, 540, 130, INK)


# "and because the Championship has 24 teams," / "United would actually get four extra home league games a season."
def teams24(c, sh, t0, t1):
    bg(sh)
    t24, tf = W(c, "24", t0), W(c, "four extra", t0)
    cols = (SKY, MUSTARD, "#9DB07C", "#C98B5E", "#8E7AA8", "#8FB0B8")
    for k in range(24):
        c.item(sh, shield(cols[(k * 5 + k // 8) % 6], 84) if k != 11 else crest("manutd", 80, True), 200 + (k % 6) * 140, 230 + (k // 6) * 150, 1, t0 + .1 + k * .03, "pop")
    pen(c, sh, t24 - .1, "24 teams", 550, 940, 150)
    for k in range(4):
        c.item(sh, ticket("HOME GAME", 420, 110, MUSTARD), 1450, 230 + k * 150, 1, tf - .1 + k * .14, "right")
    pen(c, sh, tf + .1, "+4 home games", 1450, 940, 130, INK, sfx="scribble")


# "Surely that money would hold up?"
def hold_up(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 760, 1000, 1.45, HOST, 1, "rest", "smile", t0, t1, 6)
    c.item(sh, notes_stack(9, 260), 1330, 1000, 1, None)
    h.look_at(t0 + .1, .8, 0).pose(t0 + .2, "present").pose(W(c, "hold up?", t0), "shrug")
    pen(c, sh, W(c, "hold up?", t0) - .1, "right?", 1330, 560, 170)


# "Well, partly. The fans would almost certainly keep coming."
def keep_coming(c, sh, t0, t1):
    bg(sh, "sky")
    sh.add(f'<g transform="translate(1390 880)">{stadium_ot(820)}</g>')
    tf = W(c, "The fans", t0)
    for k, lk in enumerate((FAN_A, MUM, GRANDAD, FAN_D)):
        x = 760 - k * 200
        f = char(c, sh, x - 330, 1040, 1.08, lk, 1, "rest", "smile", t0, t1, 7 + k)
        f.walk(t0 + .05, max(t0 + 2.2, t1 - .5), x)
    pen(c, sh, tf + .2, "still coming", 480, 270, 150)


# "The issue is what each match is worth."
def each_match(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "worth.", t0)
    c.item(sh, ticket("MAN UNITED v …", 1000, 470, MUSTARD, f'<g transform="translate(-60 30)">{crest("manutd", 170, True)}</g>'), 960, 440, 1, t0 + .05, "drop", rot=-3)
    pen(c, sh, tw - .3, "worth £… ?", 960, 890, 190, RED)


# "The corporate boxes, the premium seats,"
def boxes(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "premium seats,", t0)
    box = (rect(-330, -200, 660, 400, DARKWOOD, 7, 10) + rect(-300, -170, 600, 300, SOFT_BLUE, 5, 6) + "".join(person_bg(x, 130, 1.15, col, sk, hr) for x, col, sk, hr in ((-190, NAVY, None, "#5A4632"), (0, INK2, "#B98A62", "#22282C"), (190, "#6A3F5F", None, "#8A6A3A")))
           + rect(-330, 130, 660, 70, RED, 6, 6) + "".join(f'<path d="M{x - 14} 92 L{x + 14} 92 L{x + 4} 114 L{x + 4} 128 L{x - 4} 128 L{x - 4} 114 Z" fill="{MUSTARD}" {p.S} stroke-width="3"/>' for x in (-100, 96)))
    c.item(sh, box, 560, 440, 1, t0 + .05, "pop")
    seat = rect(-90, -230, 180, 200, RED, 6, 24) + rect(-104, -50, 208, 60, RED, 6, 16) + rect(-124, -110, 34, 120, DARKWOOD, 5, 10) + rect(90, -110, 34, 120, DARKWOOD, 5, 10) + rect(-70, 10, 20, 60, INK, 4) + rect(50, 10, 20, 60, INK, 4) + f'<g transform="translate(0 -140)">{crest("manutd", 74)}</g>'
    for k in range(2):
        c.item(sh, seat, 1240 + k * 300, 570, 1.1, ts - .1 + k * .15, "pop")
    pen(c, sh, t0 + .3, "boxes", 560, 840, 150)
    pen(c, sh, ts + .05, "best seats", 1390, 840, 150)


# "the visitors who fly in from abroad,"
def fly_in(c, sh, t0, t1):
    src = ("new_york", "lagos", "mumbai", "tokyo", "sao", "sydney")
    prs = [(s, "manchester") for s in src]
    g = world_map(c, sh, {"United Kingdom": RED}, prs)
    for k, (a, b) in enumerate(prs):
        route(c, sh, g, f"{a}-{b}", t0 + .05 + k * .08, 1.3, INK2, 6)
        fly(c, sh, g, f"{a}-{b}", t0 + .05 + k * .08, 1.6, p.plane(), .5, turn=True, every=6)
    x, y = g["points"]["manchester"]
    c.item(sh, crest("manutd", 96, True), x, y, 1, None)


# "all of that is priced on the idea that you’re watching one of the best teams in the world."
def best_team(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "best teams", t0)
    c.item(sh, ticket("", 860, 400, MUSTARD, f'<g transform="translate(-100 0)">{crest("manutd", 200, True)}</g>'), 580, 480, 1, t0 + .05, "pop", rot=-3)
    for k in range(5):
        c.item(sh, p.sparkle_star(56, MUSTARD) + f'<path d="M0 -56 Q8 -8 56 0 Q8 8 0 56 Q-8 8 -56 0 Q-8 -8 0 -56 Z" fill="none" {p.S} stroke-width="5"/>', 1180 + k * 135, 400, 1, tb - .3 + k * .1, "pop")
    pen(c, sh, tb, "world’s best", 1450, 610, 130)
    tag = f'<path d="M0 0 q -30 90 -10 150" fill="none" {p.S} stroke-width="5"/><g transform="translate(-10 200)">' + rect(-120, -56, 240, 112, WHITE, 6, 14) + T("£££", 0, 26, 74, INK) + "</g>"
    c.item(sh, tag, 520, 690, 1, W(c, "priced", t0), "drop")


# "Quinn’s model assumes a Premier League home game is worth around £7.7 million to United."
def g77(c, sh, t0, t1):
    bg(sh)
    tv_ = W(c, "£7.7", t0)
    c.item(sh, ticket("HOME GAME", 760, 380, MUSTARD, f'<g transform="translate(-60 40)">{badge("premierleague", 120)}</g>'), 560, 400, 1, t0 + .05, "left")
    c.item(sh, notes_stack(11, 230), 1420, 760, 1, tv_ - .4, "up")
    pen(c, sh, tv_ - .1, "£7.7m", 1420, 400, 230, INK, sfx="scribble")
    pen(c, sh, t0 + .5, "per game", 560, 760, 130)


# "A Championship one, around £4.5 million."
def g45(c, sh, t0, t1):
    bg(sh)
    tv_ = W(c, "£4.5", t0)
    c.item(sh, ticket("HOME GAME", 760, 380, "#C9C2A6", f'<g transform="translate(-60 40)">{badge("efl", 170)}</g>'), 560, 400, 1, t0 + .05, "left")
    c.item(sh, notes_stack(6, 230), 1420, 760, 1, tv_ - .35, "up")
    pen(c, sh, tv_ - .15, "£4.5m", 1420, 520, 230, RED, sfx="scribble")
    pen(c, sh, t0 - .5, "per game", 560, 760, 130)


# "Same stadium, same fans, very different price."
def same_same(c, sh, t0, t1):
    bg(sh)
    ts, tf, tp = W(c, "Same stadium,", t0), W(c, "same fans,", t0), W(c, "very different", t0)
    for k, x in enumerate((500, 1420)):
        c.item(sh, stadium_ot(620), x, 560, 1, ts - .1 + k * .1, "pop")
        for q, col in enumerate((RED, "#4A5A6A", RED, "#5C9A57")):
            c.item(sh, person_bg(0, 0, .8, col, (None, "#B98A62", None, None)[q], ("#5A4632", "#22282C", "#8A6A3A", "#22282C")[q]), x - 210 + q * 140, 740, 1, tf - .1 + q * .05, "pop")
    sh.add(f'<line x1="960" y1="150" x2="960" y2="960" stroke="{INK}" stroke-width="6" stroke-dasharray="4 20" stroke-linecap="round"/>')
    pen(c, sh, tp - .1, "£7.7m", 500, 930, 170)
    pen(c, sh, tp + .4, "£4.5m", 1420, 930, 170, RED)
