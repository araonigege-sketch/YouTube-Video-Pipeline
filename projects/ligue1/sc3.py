"""v2 (staged and acted). Parts 5–7 — 2022: broke presidents; the spotlit decision; the commercial rights carried into
LFP Media and a 13% slice of the league cake cut for CVC (€1.5bn); private equity as a coin planted for a money tree;
the €11.5bn valuation; the queue at the dividends window; the adjusting machine; CVC eating first; the blank
repayment line; the payday (PSG's big sack, €33m sacks); the €38m fees and the bonus envelope; the pawn shop; the
slice of future salary. 2024: the crane lifting the TV business; Mbappé's flight to Madrid; the empty sales pitch;
the empty auction; DAZN in, half the hoped-for money; the gauge; the split; the mirror; the wallet of cards. Ligue 1+:
the studio launch, a million subscribers, windows lit at night, the hidden reality, the €80m table for 18
presidents, the champion's envelope, Southampton's truck, the scale; the owner's CTA."""
import math
import random

from common import *  # noqa: F401,F403
from stage import *  # noqa: F401,F403
from sc1 import match_card, KITCOLS, rights_box, NASSER, thermo
from sc2 import contract, chip, gavel, virus


def person_icon(col=SKY):
    return f'<circle cy="-60" r="24" fill="{FACE}" {p.S} stroke-width="4"/><path d="M-36 0 Q0 -50 36 0 Z" fill="{col}" {p.S} stroke-width="4"/>'


def hq_box(name, w=560, h=440, col=LFP_B):
    win = "".join(f'<rect x="{-w / 2 + 50 + (k % 4) * (w - 100) / 4 + 10:.0f}" y="{-h + 50 + (k // 4) * 90}" width="{(w - 100) / 4 - 20:.0f}" height="60" fill="#BFD8E0" {p.S} stroke-width="4"/>' for k in range(8))
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="#E9DFC4" {p.S}/>{win}'
            f'<rect x="{-w / 2 - 20}" y="{-h - 90}" width="{w + 40}" height="90" rx="12" fill="{col}" {p.S}/>' + p._t(name, 0, -h - 30, 48, WHITE)
            + f'<rect x="-60" y="-150" width="120" height="150" fill="{INK2}" {p.S}/>')


def sack(txt="", s=1.0, col="#C9A46A"):
    return (f'<g transform="scale({s})"><path d="M-70 0 Q-90 -90 -30 -120 L-40 -150 L40 -150 L30 -120 Q90 -90 70 0 Z" fill="{col}" {p.S}/>'
            f'<line x1="-38" y1="-128" x2="38" y2="-128" {p.S} stroke-width="6"/>' + p._t("€", 0, -40, 60, INK) + "</g>"
            + (p._t(txt, 0, 40 * s, 30 * s, INK) if txt else ""))


def cake(w=520, h=180, slice_=0.13):
    return (f'<ellipse cx="0" cy="{-h}" rx="{w / 2}" ry="{w / 6}" fill="#F2D88A" {p.S} stroke-width="6"/>'
            f'<path d="M{-w / 2} {-h} L{-w / 2} 0 Q0 {w / 6} {w / 2} 0 L{w / 2} {-h}" fill="#E9C46A" {p.S} stroke-width="6"/>'
            f'<g transform="translate(0 {-h}) scale(0.6)">{ligue1_logo(100)}</g>')


def payslip(title="FUTURE SALARY", w=420, h=260):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="{WHITE}" {p.S}/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="70" rx="12" fill="{MONEY}" {p.S}/>' + p._t(title, 0, -h / 2 + 48, 32, WHITE)
            + "".join(f'<line x1="{-w / 2 + 40}" y1="{-h / 2 + 110 + k * 44}" x2="{w / 2 - 40 - k * 40}" y2="{-h / 2 + 110 + k * 44}" stroke="{INK2}" stroke-width="5" opacity=".35"/>' for k in range(3)))


def plane(s=1.0):
    return (f'<g transform="scale({s})"><path d="M-160 0 L140 -10 Q190 0 140 10 L-160 20 Z" fill="{WHITE}" {p.S}/>'
            f'<path d="M-20 0 L-80 -90 L-40 -90 L40 0 Z" fill="{SKY}" {p.S} stroke-width="5"/><path d="M-20 14 L-80 100 L-40 100 L40 14 Z" fill="{SKY}" {p.S} stroke-width="5"/>'
            f'<path d="M-150 0 L-190 -60 L-160 -60 L-120 0 Z" fill="{SKY}" {p.S} stroke-width="5"/></g>')


def tree(stage_=1.0):
    return (f'<rect x="-14" y="-{160 * stage_}" width="28" height="{160 * stage_}" fill="{WOOD}" {p.S} stroke-width="4"/>'
            + "".join(f'<circle cx="{(k % 3 - 1) * 70 * stage_}" cy="{-160 * stage_ - (k // 3) * 60 * stage_}" r="{60 * stage_}" fill="{MONEY}" {p.S} stroke-width="5"/>' for k in range(5))
            + "".join(f'<g transform="translate({(k - 1) * 60 * stage_} {-190 * stage_})">{p.euro_coin(16 * stage_)}</g>' for k in range(3)))


# ================================================================ PART 5
# "Of course, by 2022, the clubs had much bigger problems than an unhappy broadcaster."
def broke_presidents(c, sh, t0, t1):
    stadium_ext(sh)
    sh.add(wall_calendar("BY", "2022", 260, 230, 0.6, INK2))
    for k in range(3):
        pr = char(c, sh, 700 + k * 260, 1010, 1.0, [CLUB_PRES, CLUB_PRES2][k % 2], face=0, pose="shrug", mouth="frown", t0=t0, t1=t1, seed=500 + k)
        for side in (-1, 1):                                    # pockets turned out
            c.item(sh, f'<path d="M0 0 L30 0 L24 40 L6 40 Z" fill="{WHITE}" {p.S} stroke-width="3"/>', 700 + k * 260 + side * 50 - 15, 1010 - 190, 1, t0 + 0.3 + k * 0.1, "pop")
    cx = char(c, sh, 1640, 1010, 0.7, CANAL_EXEC, face=-1, pose="cross", mouth="frown", t0=t0, t1=t1, seed=503)
    c.item(sh, plate("canal", 30), 1640, 680, 1, W(c, "an unhappy broadcaster.", t0) - 0.4, "pop")
    label(c, sh, W(c, "much bigger problems", t0) - 0.2, "BIGGER PROBLEMS", 960, 150, "red", 44)


# "They had lost television income, spent months playing in empty stadiums and needed money rather urgently."
def presidents_office(c, sh, t0, t1):
    office(sh, None, None, win_x=1500)
    sh.add(window(1500, 360, 460, 330, skyline=False))
    sh.add(f'<g transform="translate(1500 500) scale(0.42)">{p.stadium(900, crowd=False)}</g>')
    pr = char(c, sh, 760, 1010, 1.15, CLUB_PRES, face=1, pose="facepalm", mouth="frown", t0=t0, t1=t1, seed=510)
    sh.add(desk(820, 1080, 900))
    tl = W(c, "lost television income,", t0) - 0.3
    c.item(sh, tvset("", 240, 150), 360, 860, 0.8, tl, "pop")
    c.item(sh, chip("NO TV MONEY"), 360, 700, 1, tl + 0.3, "pop")
    te = W(c, "empty stadiums", t0) - 0.3
    c.item(sh, chip("EMPTY", INK2), 1500, 620, 1, te, "pop")
    tu = W(c, "needed money", t0) - 0.3
    for k in range(6):
        c.item(sh, f'<rect x="-70" y="-40" width="140" height="80" rx="6" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t("BILL", 0, 10, 26, BRICK),
               1000 + (k % 3) * 30, 870 - k * 34, 1, tu + k * 0.12, "drop")
    c.item(sh, p.clock(60), 960, 150, 1, tu, "pop")


# "Which brings us to perhaps the most consequential decision in this entire story."
def spotlight(c, sh, t0, t1):
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#22282C"/>')
    sh.surface = "dark"
    sh.add(f'<path d="M780 0 L1140 0 L1420 1080 L500 1080 Z" fill="{MUSTARD}" opacity=".2"/>')
    sh.add(f'<rect x="700" y="760" width="520" height="30" rx="6" fill="{DARKWOOD}" {p.S}/><rect x="740" y="790" width="40" height="290" fill="{DARKWOOD}"/><rect x="1140" y="790" width="40" height="290" fill="{DARKWOOD}"/>')
    c.item(sh, contract("THE DEAL", 220, 160), 960, 740, 1, t0 + 0.2, "drop")
    pen = f'<rect x="-10" y="-90" width="20" height="120" rx="8" fill="{MUSTARD}" {p.S} stroke-width="4"/>'
    c.item(sh, pen, 1110, 720, 1, t0 + 0.5, "pop", rot=30)
    label(c, sh, W(c, "most consequential", t0) - 0.2, "THE MOST CONSEQUENTIAL DECISION", 960, 160, "pill", 40)


# "The league transferred its commercial rights into a new company called LFP Media and sold 13% of it to the private equity firm CVC for €1.5 billion."
def cake_cut(c, sh, t0, t1):
    """Labrune carries the box of commercial rights into the new LFP Media building; inside, CVC cuts a 13% slice of
    the league's cake and pays €1.5bn."""
    sh.add(paris_street())
    sh.surface = "sky"
    tm = W(c, "a new company", t0) - 0.3
    c.item(sh, hq_box("LFP MEDIA", 560, 460), 1380, 860, 1, tm, "up")
    lb = char(c, sh, 360, 1010, 1.0, LEAGUE_PRES, face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=520)
    hx, hy = hand_xy(360, 1010, 1.0, "hold", "R")
    bx = c.item(sh, rights_box("COMMERCIAL RIGHTS", 260, 160, MUSTARD), hx + 40, hy + 150, 0.9, t0 + 0.1, "pop")
    tw = W(c, "transferred its commercial", t0) - 0.2
    lb.walk(tw, tw + 1.6, 1240)
    c.tween(bx, tw, 1.6, "translate(0 0) scale(0.9)", "translate(880 0) scale(0.9)", "none")
    c.hide(bx, tw + 1.7, 0.2)


def cvc_slice(c, sh, t0, t1):
    room(sh, wall="#E9DFC4")
    sh.add(wall_plaque(p._t("LFP MEDIA", 0, 14, 40, WHITE).replace(f'fill="{WHITE}"', f'fill="{LFP_B}"'), 960, 200, 380, 110))
    sh.add(f'<rect x="560" y="720" width="800" height="30" rx="6" fill="{CREAM}" {p.S}/><rect x="600" y="750" width="40" height="330" fill="{DARKWOOD}"/><rect x="1280" y="750" width="40" height="330" fill="{DARKWOOD}"/>')
    lb = char(c, sh, 420, 1010, 1.05, LEAGUE_PRES, face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=521)
    cv = char(c, sh, 1500, 1010, 1.05, CVC_EXEC, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=522)
    c.item(sh, plate("cvc", 44), 1500, 500, 1, W(c, "the private equity firm", t0) - 0.2, "pop")
    c.item(sh, cake(), 960, 720, 1, None)
    ts = W(c, "sold 13% of it", t0) - 0.3
    sl = c.item(sh, f'<path d="M0 0 L70 -30 L70 -200 L0 -170 Z" fill="#E07A5F" {p.S} stroke-width="5"/>' + p._t("13%", 35, -90, 30, WHITE), 1150, 720, 1, ts, "pop")
    hx, hy = hand_xy(1500, 1010, 1.05, "hold", "L")
    c.tween(sl, ts + 0.5, 0.9, "translate(0 0) scale(1)", f"translate({hx - 1150 - 70:.0f} {hy - 720 + 140:.0f}) scale(1)", "power2.inOut")
    tb = W(c, "for €1.5 billion.", t0) - 0.4
    cheque_eur(c, sh, tb - 0.3, "LFP MEDIA", "€1.5bn", 760, 400, memo="FOR 13%", header="CVC", s=0.42, write_t=tb + 0.1, w=1100)


# "Private equity, in simple terms, involves investors buying a stake in a business with the expectation of making money from it in the future."
def money_tree(c, sh, t0, t1):
    bg(sh, "sky")
    cv = char(c, sh, 520, 1010, 1.1, CVC_EXEC, face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=530)
    pot = f'<path d="M-90 0 L90 0 L70 140 L-70 140 Z" fill="{BRICK}" {p.S}/>' + p._t("A STAKE", 0, 80, 30, WHITE)
    c.item(sh, pot, 1100, 870, 1, None)
    tb = W(c, "buying a stake", t0) - 0.3
    i = c.item(sh, p.euro_coin(30), 700, 700, 1, tb, "pop")
    c.tween(i, tb + 0.3, 0.7, "translate(0 0) scale(1)", "translate(400 160) scale(1)", "power2.in")
    tf = W(c, "in the future.", t0) - 1.2
    tr = c.item(sh, tree(1.6), 1100, 870, 1, tf, "grow")
    label(c, sh, W(c, "making money from it", t0) - 0.2, "LATER: MORE MONEY", 1500, 200, "pill", 36)


# "The deal valued the commercial business at roughly €11.5 billion, based on ambitious projections for the growth of French football's income."
def valuation(c, sh, t0, t1):
    sh.add(paris_street())
    sh.surface = "sky"
    c.item(sh, hq_box("LFP MEDIA", 560, 460), 640, 860, 1, None)
    ap = char(c, sh, 1060, 1010, 0.95, C.official(), face=-1, pose="point", mouth="smile", t0=t0, t1=t1, seed=540)
    tv = W(c, "roughly €11.5 billion,", t0) - 0.4
    c.item(sh, price_tag("€11.5bn", None, MUSTARD, INK), 640, 330, 1.1, tv, "drop", rot=-6)
    ta = W(c, "ambitious projections", t0) - 0.3
    c.item(sh, X.easel_cover(460, 300, CREAM, c.uid("ec")) + X.easel_legs(300), 1500, 700, 0.9, ta - 0.3, "pop")
    i = c.uid("proj")
    sh.add(f'<g transform="translate(1320 760)"><path id="{i}" d="M0 0 L100 -30 L200 -80 L300 -170 L380 -300" fill="none" stroke="{MONEY}" stroke-width="12" stroke-dasharray="900" stroke-dashoffset="900" stroke-linecap="round"/></g>')
    c.draw_on(f"#{i}", ta, 1.4, 900)
    label(c, sh, ta + 0.6, "AMBITIOUS PROJECTIONS", 1500, 300, "tag", 30)


# "But there was something rather unusual about the arrangement."
def fine_print(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, contract("LFP MEDIA × CVC", 520, 620), 960, 560, 1, None)
    i = c.item(sh, p.magnifier(130), 760, 520, 1.2, t0 + 0.2, "pop")
    c.tween(i, t0 + 0.6, 1.4, "translate(0 0) scale(1.2)", "translate(320 160) scale(1.2)", "sine.inOut")
    h = char(c, sh, 1700, 1150, 1.4, HOST, face=-1, pose="think", mouth="o", t0=t0, t1=t1, seed=550)


# "According to the French Senate, CVC received a preferred dividend, meaning it has priority over other shareholders when dividends are paid."
def dividend_queue(c, sh, t0, t1):
    bank(sh)
    win = (f'<rect x="-170" y="-440" width="340" height="440" fill="{DARKWOOD}" {p.S}/><rect x="-130" y="-400" width="260" height="170" fill="#BFD6DA" {p.S} stroke-width="5"/>'
           + p._t("DIVIDENDS", 0, -460, 36, INK))
    c.item(sh, win, 1660, 1000, 1, None)
    tp = W(c, "a preferred dividend,", t0) - 0.3
    cv = char(c, sh, 1400, 1010, 1.0, CVC_EXEC, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=560)
    cv.enter(tp, "right", 0.5, dist=500)
    c.item(sh, plate("cvc", 36), 1400, 570, 1, tp + 0.3, "pop")
    c.item(sh, chip("FIRST IN LINE", MONEY), 1400, 470, 1, tp + 0.5, "pop")
    rope = f'<line x1="0" y1="-90" x2="400" y2="-90" stroke="{BRICK}" stroke-width="10"/><rect x="-10" y="-120" width="20" height="120" fill="{MUSTARD}" {p.S} stroke-width="3"/><rect x="390" y="-120" width="20" height="120" fill="{MUSTARD}" {p.S} stroke-width="3"/>'
    c.item(sh, rope, 820, 1010, 1, None)
    to = W(c, "other shareholders", t0) - 0.3
    for k in range(3):
        char(c, sh, 1120 - k * 230, 1010, 0.9, [CLUB_PRES, CLUB_PRES2][k % 2], face=1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=561 + k).enter(to + k * 0.12, "pop")
    td = W(c, "dividends are paid.", t0) - 0.3
    i = c.item(sh, p.euro_coin(34), 1660, 700, 1, td, "pop")
    hx, hy = hand_xy(1400, 1010, 1.0, "hold", "R")
    c.tween(i, td + 0.3, 0.7, "translate(0 0) scale(1)", f"translate({hx - 1660:.0f} {hy - 700 - 30:.0f}) scale(1)", "power2.inOut")
    c.item(sh, dossier("FRENCH SENATE", "#7FA6A0", 300, 200), 280, 330, 0.9, t0 + 0.05, "drop", rot=-4)


# "And that dividend is calculated using a specially adjusted financial result, which includes much of the league's broadcasting and commercial income."
def adjuster(c, sh, t0, t1):
    room(sh)
    c.item(sh, Y.machine(560, 420, "ADJUSTED RESULT", SKY), 1160, 900, 1, None)
    ac = char(c, sh, 520, 1010, 1.05, dict(hair="side", hair_color="#5A4632", glasses=True, **C.executive("grey", tie=CVC_G, pin=None)), face=1, pose="hold",
              mouth="smile", t0=t0, t1=t1, seed=570)
    tb = W(c, "broadcasting and commercial", t0) - 0.3
    for k, (txt, col) in enumerate((("TV RIGHTS", MUSTARD), ("SPONSORS", "#7FA6A0"), ("COMMERCIAL", MONEY))):
        i = c.item(sh, rights_box(txt, 220, 120, col), 640, 860, 0.8, tb + k * 0.5, "pop")
        c.tween(i, tb + k * 0.5 + 0.2, 0.6, "translate(0 0) scale(0.8)", "translate(420 -200) scale(0.3)", "power2.in")
    slip = f'<rect x="-60" y="0" width="120" height="160" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t("CVC’S", 0, 50, 22, INK) + p._t("SHARE", 0, 80, 22, INK)
    c.item(sh, slip, 1460, 760, 1, tb + 1.8, "down")
    label(c, sh, W(c, "specially adjusted", t0) - 0.2, "A SPECIAL CALCULATION", 1160, 200, "tag", 36)


# "In other words, CVC's return isn't simply 13% of whatever ordinary profit happens to be left over."
def eats_first(c, sh, t0, t1):
    """The dinner table: the clubs expected CVC to take its 13% of the leftovers — but it is served first, from the
    whole pie."""
    room(sh, wall="#EADBC0", floor="#B98F62")
    sh.add(f'<rect x="300" y="860" width="1320" height="34" rx="6" fill="{CREAM}" {p.S}/>')
    for k in range(3):
        char(c, sh, 520 + k * 260, 1010, 0.9, [CLUB_PRES, CLUB_PRES2][k % 2], face=1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=580 + k)
    cv = char(c, sh, 1440, 1010, 0.95, CVC_EXEC, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=583)
    pie = f'<ellipse rx="200" ry="70" fill="#E9C46A" {p.S} stroke-width="6"/>'
    c.item(sh, pie, 960, 840, 1, None)
    to = W(c, "ordinary profit", t0) - 0.3
    crumbs = "".join(f'<circle cx="{(k - 2) * 26}" cy="0" r="9" fill="#E9C46A" {p.S} stroke-width="3"/>' for k in range(5))
    c.item(sh, crumbs, 640, 846, 1, to, "pop")
    label(c, sh, to + 0.2, "LEFT OVER", 640, 960, "tag", 28)
    c.item(sh, chip("NOT JUST 13% OF THIS"), 640, 440, 1, W(c, "isn’t simply", t0) - 0.1, "pop")
    plate_ = f'<ellipse rx="90" ry="26" fill="{WHITE}" {p.S} stroke-width="4"/><path d="M-40 -10 L40 -10 L0 -60 Z" fill="#E07A5F" {p.S} stroke-width="4"/>'
    c.item(sh, plate_, 1300, 852, 1, t0 + 0.2, "pop")
    label(c, sh, t0 + 0.4, "SERVED FIRST", 1250, 440, "pill", 28)


# "And unlike a conventional loan, the investment has no scheduled repayment date."
def no_date(c, sh, t0, t1):
    office(sh, "lfp", None)
    tl = W(c, "a conventional loan,", t0) - 0.3
    sh.add(wall_calendar("REPAY BY", "▢ ▢ ▢", 820, 300, 0.55, MONEY))
    c.item(sh, contract("LOAN", 220, 260), 820, 600, 1, tl, "pop")
    c.item(sh, f'<circle r="40" fill="none" stroke="{BRICK}" stroke-width="7"/>', 860, 380, 1, tl + 0.4, "pop")
    tn = W(c, "no scheduled repayment", t0) - 0.3
    cv = char(c, sh, 1420, 1010, 1.05, CVC_EXEC, face=-1, pose="hips", mouth="grin", t0=t0, t1=t1, seed=590)
    c.item(sh, contract("CVC STAKE", 220, 260), 1180, 600, 1, tn - 0.2, "pop")
    c.item(sh, chip("NO END DATE", INK2), 1180, 760, 1, tn + 0.2, "pop")


# "So what did French football get in exchange?"
def exchange(c, sh, t0, t1):
    room(sh)
    lb = char(c, sh, 820, 1010, 1.2, LEAGUE_PRES, face=1, pose="shake", mouth="smile", t0=t0, t1=t1, seed=600)
    cv = char(c, sh, 1100, 1010, 1.2, CVC_EXEC, face=-1, pose="shakeL", mouth="grin", t0=t0, t1=t1, seed=601)
    c.item(sh, p.question(110), 960, 260, 1, t0 + 0.3, "pop")


# "Well, the clubs received a substantial injection of money at a time when many of them desperately needed it. PSG alone was allocated €200 million, while several smaller top-flight clubs were allocated just €33 million each."
def payday(c, sh, t0, t1):
    """CVC's man hands out the sacks: an enormous one for PSG's president, small ones for the smaller clubs."""
    room(sh, wall="#E4D3B0")
    sh.add(f'<rect x="200" y="120" width="1520" height="90" rx="10" fill="{CVC_G}" {p.S}/>' + p._t("PAYDAY · 2022", 960, 182, 46, WHITE))
    cv = char(c, sh, 960, 1010, 1.0, CVC_EXEC, face=0, pose="present", mouth="grin", t0=t0, t1=t1, seed=610)
    ti = W(c, "a substantial injection", t0) - 0.3
    c.item(sh, money_pile(9), 960, 1000, 0.7, ti, "drop")
    tp = W(c, "PSG alone", t0) - 0.3
    pp = char(c, sh, 420, 1010, 1.05, dict(CLUB_PRES2, tie="#1E2F5C", pin="#C8202F"), face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=611)
    pp.mouth(tp + 0.4, "grin")
    c.item(sh, f'<rect x="-60" y="-60" width="120" height="120" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 90, "PSG"), 420, 470, 1, tp + 0.3, "pop")
    c.item(sh, sack("€200m", 2.0), 600, 1010, 1, W(c, "€200 million,", t0) - 0.3, "drop", sfx="thud")
    ts = W(c, "several smaller top-flight", t0) - 0.3
    for k in range(3):
        x = 1300 + k * 200
        char(c, sh, x, 1010, 0.85, [CLUB_PRES, CLUB_PRES2][k % 2], face=-1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=612 + k)
        c.item(sh, sack("", 0.7), x - 60, 1010, 1, W(c, "just €33 million", t0) - 0.2 + k * 0.1, "drop")
    label(c, sh, W(c, "just €33 million", t0) + 0.2, "€33m EACH", 1500, 480, "tag", 34)


# "According to the Senate's investigation, nearly €38 million was also allocated to fees and remuneration associated with the transaction. That included an exceptional bonus of €3 million for Vincent Labrune."
def fees_party(c, sh, t0, t1):
    room(sh, wall="#3B2F3A", floor="#2A2230", skirting=False)
    sh.surface = "dark"
    c.item(sh, dossier("SENATE INVESTIGATION", "#7FA6A0", 420, 220), 380, 200, 0.85, t0 + 0.05, "drop", rot=-3)
    tf = W(c, "nearly €38 million", t0) - 0.3
    for k in range(3):
        adv = char(c, sh, 360 + k * 220, 1010, 0.85, dict(hair=["slick", "side", "bald"][k], hair_color="#22282C", **C.executive(["black", "navy", "grey"][k], tie=MUSTARD)),
                   face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=620 + k)
        hx, hy = hand_xy(360 + k * 220, 1010, 0.85, "hold", "R")
        c.item(sh, f'<rect x="-40" y="-26" width="80" height="52" rx="5" fill="{CREAM}" {p.S} stroke-width="4"/>', hx + 10, hy - 20, 1, tf + k * 0.15, "pop")
    c.handwrite(sh, tf + 0.3, "~€38m in fees", 580, 420, 64, CREAM, anchor="middle", surface="dark")
    tb = W(c, "an exceptional bonus", t0) - 0.3
    lb = char(c, sh, 1400, 1010, 1.1, LEAGUE_PRES, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=630)
    lb.enter(tb - 0.3, "pop")
    env = (f'<rect x="-110" y="-70" width="220" height="140" rx="10" fill="{MUSTARD}" {p.S}/><path d="M-110 -70 L0 10 L110 -70" fill="none" {p.S} stroke-width="5"/>'
           + p._t("BONUS", 0, 50, 30, INK))
    hx, hy = hand_xy(1400, 1010, 1.1, "hold", "L")
    c.item(sh, env, hx - 40, hy - 50, 0.9, tb + 0.1, "pop", rot=6)
    c.handwrite(sh, W(c, "€3 million for", t0) - 0.2, "€3m", 1640, 420, 72, MUSTARD, anchor="middle", surface="dark")
    label(c, sh, W(c, "Vincent Labrune.", t0) - 0.3, "VINCENT LABRUNE", 1400, 345, "tag", 34)
    for k in range(3):
        c.item(sh, f'<path d="M0 0 L-14 -80 L14 -80 Z" fill="#F2D88A" {p.S} stroke-width="3"/>', 900 + k * 60, 760, 1, tf + 0.5 + k * 0.1, "pop")


# "Whatever the immediate benefits, French football had done something quite different from borrowing money to get through a difficult period."
def pawn_shop(c, sh, t0, t1):
    sh.add(paris_street())
    sh.surface = "sky"
    sh.add(f'<g transform="translate(560 860)">{door(300, 520, "#7FA6A0", "BANK · LOANS")}</g>')
    sh.add(f'<g transform="translate(1360 860)">{door(300, 520, BRICK, "WE BUY · FOREVER")}</g>')
    lb = char(c, sh, 300, 1010, 1.0, LEAGUE_PRES, face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=640)
    tb = W(c, "borrowing money", t0) - 0.3
    lb.walk(t0 + 0.4, tb, 560)
    lb.walk(tb + 0.4, tb + 1.6, 1360)
    c.item(sh, chip("NOT A LOAN"), 560, 260, 1, tb + 0.2, "pop")


# "It had sold a slice of its future salary to help pay last month's rent."
def salary(c, sh, t0, t1):
    room(sh)
    w = char(c, sh, 460, 1010, 1.15, dict(C.casual(LFP_B, "#22385E"), hair="short", hair_color="#3A2A1E"), face=1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=650)
    c.item(sh, badge("ligue1", 34, "LIGUE 1"), 460, 770, 1, None)
    ts = W(c, "future salary", t0) - 0.5
    c.item(sh, payslip(), 900, 560, 1, ts, "pop")
    cut = f'<path d="M0 0 L120 0 L120 150 Z" fill="{CVC_G}" {p.S} stroke-width="5"/>'
    i = c.item(sh, cut, 990, 430, 1, ts + 0.4, "pop")
    cv = char(c, sh, 1300, 1010, 0.95, CVC_EXEC, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=651)
    hx, hy = hand_xy(1300, 1010, 0.95, "hold", "L")
    c.tween(i, ts + 0.9, 0.8, "translate(0 0) scale(1)", f"translate({hx - 1060:.0f} {hy - 470:.0f}) scale(1)", "power2.inOut")
    tr = W(c, "last month’s rent.", t0) - 0.5
    ll = char(c, sh, 1680, 1010, 0.95, LANDLORD, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=652)
    ll.enter(tr - 0.3, "right", 0.5, dist=400)
    bill = f'<rect x="-90" y="-110" width="180" height="220" rx="10" fill="{WHITE}" {p.S}/>' + p._t("RENT", 0, -50, 40, INK) + p._t("DUE", 0, 60, 34, BRICK)
    c.item(sh, bill, 1680, 440, 0.8, tr, "pop")


# ================================================================ PART 6
# "And much of the financial optimism surrounding the deal depended on French football being able to rebuild its television business."
def crane_tv(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, X.crane(620), 1420, 960, 0.9, None)
    frame_ = "".join(f'<rect x="{-260 + k * 130}" y="-420" width="20" height="420" fill="#9AA3A8" {p.S} stroke-width="3"/>' for k in range(5)) + f'<rect x="-270" y="-430" width="540" height="20" fill="#9AA3A8" {p.S} stroke-width="3"/>'
    c.item(sh, frame_, 900, 960, 1, None)
    lb = char(c, sh, 420, 1010, 1.05, dict(LEAGUE_PRES, cap=MUSTARD), face=1, pose="point", mouth="smile", t0=t0, t1=t1, seed=660)
    tr = W(c, "rebuild its television", t0) - 0.6
    i = c.item(sh, tvset(ligue1_logo(70), 420, 260), 1100, 220, 0.9, tr, "down")
    c.tween(i, tr + 0.6, 1.4, "translate(0 0) scale(0.9)", "translate(-200 300) scale(0.9)", "power2.inOut")
    cv = char(c, sh, 1720, 1010, 0.8, CVC_EXEC, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=661)
    c.item(sh, Y.signboard("OPTIMISM", 300, WHITE, MONEY, 40), 420, 300, 1, W(c, "financial optimism", t0) - 0.2, "pop")


# "Well, let's see how that worked out."
def curtain(c, sh, t0, t1):
    room(sh, wall="#3B2F3A", floor="#2A2230", skirting=False)
    sh.surface = "dark"
    h = char(c, sh, 760, 1010, 1.3, HOST, face=1, pose="present", mouth="smile", t0=t0, t1=t1, seed=670)
    cu = c.item(sh, f'<rect x="0" y="0" width="700" height="880" fill="{BRICK}" {p.S}/>' + "".join(f'<line x1="{40 + k * 80}" y1="0" x2="{40 + k * 80}" y2="880" stroke="#8E2A35" stroke-width="10"/>' for k in range(9)),
                1060, 60, 1, None)
    c.tween(cu, t0 + 0.4, 0.8, "translate(0 0) scale(1)", "translate(600 0) scale(1)", "power2.inOut")
    c.hide(cu, t0 + 1.2, 0.05)
    cal(c, sh, t0 + 0.9, "THEN", "2024", 1400, 480, 0.9, tab=INK2)


# "When Amazon's agreement expired in 2024, the league was still pursuing its ambition of a billion-euro domestic broadcasting deal. Unfortunately, it was also the summer Kylian Mbappé left PSG for Real Madrid."
def amazon_leaves(c, sh, t0, t1):
    office(sh, "lfp", ("SUMMER", "2024", INK2))
    lb = char(c, sh, 560, 1010, 1.1, LEAGUE_PRES, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=680)
    hx, hy = hand_xy(560, 1010, 1.1, "hold", "R")
    tb = W(c, "a billion-euro domestic", t0) - 0.3
    c.item(sh, Y.signboard("TARGET: €1bn", 340, WHITE, MONEY, 40), hx + 60, hy - 80, 0.9, tb, "pop")
    ta = W(c, "agreement expired", t0) - 0.4
    am = char(c, sh, 1300, 1010, 1.0, AMAZON_EXEC, face=1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=681)
    c.item(sh, plate("amazon", 40), 1300, 520, 1, None)
    am.walk(ta, ta + 1.4, 2100)
    c.item(sh, chip("EXPIRED", INK2), 1300, 420, 1, ta + 0.2, "pop")


def mbappe_flight(c, sh, t0, t1):
    """Paris to Madrid: on the map his plane leaves the PSG crest for the Real Madrid one; his photos either side."""
    pts = europe_map(c, sh, keys=("France", "Spain"), box=[[-9.5, 36], [8.5, 51]])
    par, mad = pts["paris"], pts["madrid"]
    c.item(sh, f'<rect x="-60" y="-60" width="120" height="120" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("psg", 90, "PSG"), par[0], par[1] - 90, 1, t0 + 0.05, "pop")
    tm = W(c, "Kylian Mbappé left", t0) - 0.3
    ph(c, sh, tm, "mbappe", "KYLIAN MBAPPÉ, PSG", par[0] + 330, par[1] + 40, 340, rot=4, head=(500, 122), frac=0.3, force=True)
    i = c.uid("route")
    sh.add(f'<path id="{i}" d="M{par[0]} {par[1]} Q{(par[0] + mad[0]) / 2 - 200} {(par[1] + mad[1]) / 2} {mad[0]} {mad[1]}" fill="none" stroke="{BRICK}" stroke-width="8" stroke-dasharray="1200" stroke-dashoffset="1200"/>')
    c.draw_on(f"#{i}", tm + 0.2, 1.4, 1200)
    pl = c.item(sh, plane(0.4), par[0], par[1], 1, tm + 0.2, "pop", rot=120)
    c.tween(pl, tm + 0.2, 1.4, "translate(0 0) scale(1)", f"translate({(mad[0] - par[0]) / 1:.0f} {(mad[1] - par[1]) / 1:.0f}) scale(1)", "power1.inOut")
    tr = W(c, "for Real Madrid.", t0) - 0.3
    c.item(sh, f'<rect x="-60" y="-60" width="120" height="120" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("realmadrid", 90, "RMA"), mad[0], mad[1] - 90, 1, tr, "pop")
    ph(c, sh, tr + 0.2, "mbappe_rm", "MBAPPÉ, REAL MADRID, 2025", mad[0] - 340, mad[1] - 60, 320, rot=-3, force=True)


# "Trying to sell your league for a billion euros just as its biggest global star walks out of the door is a rather difficult sales pitch."
def sales_pitch(c, sh, t0, t1):
    room(sh, wall="#E4D3B0")
    c.item(sh, X.easel_cover(460, 300, MUSTARD, c.uid("ec")) + X.easel_legs(300), 820, 640, 0.9, None)
    label(c, sh, t0 + 0.2, "LIGUE 1 · €1bn", 820, 500, "pill", 40)
    lb = char(c, sh, 420, 1010, 1.05, LEAGUE_PRES, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=690)
    lb.talk(t0 + 0.2, W(c, "a billion euros", t0) + 0.6, c.words)
    buyers = []
    for k, (look, key) in enumerate(((CANAL_EXEC, "canal"), (BEIN_EXEC, "bein"), (DAZN_EXEC, "dazn"))):
        b = char(c, sh, 1240 + k * 220, 1010, 0.9, look, face=-1, pose="cross", mouth="flat", t0=t0, t1=t1, seed=691 + k)
        buyers.append(b)
    sh.add(window(1500, 300, 520, 300, skyline=True))
    tw = W(c, "walks out of", t0) - 0.6
    ph(c, sh, W(c, "its biggest global star", t0) - 0.3, "mbappe", "KYLIAN MBAPPÉ, PSG", 1500, 300, 260, rot=3, head=(500, 122), frac=0.3,
       force=True, how="pop", out=tw + 0.4)
    td = W(c, "difficult sales pitch.", t0) - 0.5
    for k, b in enumerate(buyers):
        b.mouth(td, "frown")
        b.walk(td + 0.2 + k * 0.15, td + 1.4 + k * 0.15, 2200)


# "Canal Plus stayed away, Amazon didn't renew, and with the new season approaching, Ligue 1 still hadn't secured its main domestic broadcasting agreement."
def empty_auction(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2024", ("AUGUST", "2024", INK2))
    lb = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=0, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=700)
    lectern(sh)
    sh.add(chairs_row(1080, [340, 600, 1320, 1580], "#3B4650", 1.0))
    for k, (key, w) in enumerate((("canal", "Canal Plus stayed"), ("amazon", "Amazon didn’t renew,"))):
        c.item(sh, plate(key, 34), [340, 1580][k], 900, 1, W(c, w, t0) - 0.2, "pop")
        c.item(sh, chip("EMPTY SEAT", INK2), [340, 1580][k], 820, 0.8, W(c, w, t0) + 0.2, "pop")
    tn = W(c, "new season approaching,", t0) - 0.3
    c.item(sh, p.clock(70), 1610, 380, 1, tn, "pop")
    c.item(sh, chip("NO MAIN DEAL"), 960, 760, 1, W(c, "still hadn’t secured", t0) - 0.1, "pop")


# "Eventually, DAZN agreed to pay an average of around €400 million a season for eight matches per round, while beIN secured the remaining match for a package worth roughly €100 million."
def dazn_in(c, sh, t0, t1):
    auction_hall(sh, "LIGUE 1 TV RIGHTS · 2024", ("AUGUST", "2024", INK2))
    lb = char(c, sh, 960, 520, 0.8, LEAGUE_EXEC, face=1, pose="point", mouth="smile", t0=t0, t1=t1, seed=700)
    lectern(sh)
    td = W(c, "DAZN agreed", t0) - 0.4
    dz = char(c, sh, 1360, 1010, 1.0, DAZN_EXEC, face=-1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=701)
    dz.enter(td, "right", 0.5, dist=500)
    c.item(sh, plate("dazn", 44), 1360, 520, 1, td + 0.3, "pop")
    hx, hy = hand_xy(1360, 1010, 1.0, "hold", "R")
    c.item(sh, rights_box("8 MATCHES A ROUND", 290, 170, "#22282C"), hx, hy + 150, 0.85, W(c, "eight matches per", t0) - 0.3, "drop")
    chalk(c, sh, W(c, "around €400 million", t0) - 0.3, "~€400m", 1610, 330, 66)
    tb = W(c, "while beIN secured", t0) - 0.2
    b = char(c, sh, 520, 1010, 1.0, BEIN_EXEC, face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=702)
    b.enter(tb, "left", 0.5, dist=500)
    c.item(sh, plate("bein", 40), 520, 520, 1, tb + 0.3, "pop")
    bx, by = hand_xy(520, 1010, 1.0, "hold", "R")
    c.item(sh, rights_box("1 MATCH", 160, 110, BEIN_P), bx + 20, by + 150, 0.85, W(c, "the remaining match", t0) - 0.2, "drop")
    chalk(c, sh, W(c, "roughly €100 million.", t0) - 0.2, "~€100m", 1610, 440, 56)


# "Half of what the league had been hoping for."
def half_banner(c, sh, t0, t1):
    room(sh)
    lb = char(c, sh, 820, 1010, 1.2, LEAGUE_PRES, face=0, pose="hold", mouth="frown", t0=t0, t1=t1, seed=710)
    full = f'<rect x="-300" y="-70" width="600" height="140" rx="12" fill="none" stroke="{INK2}" stroke-width="6" stroke-dasharray="20 14"/>'
    c.item(sh, full, 960, 340, 1, None)
    half = f'<path d="M-300 -70 L0 -70 L-20 -30 L10 0 L-16 30 L0 70 L-300 70 Z" fill="{MONEY}" {p.S}/>' + p._t("€1bn", -150, 18, 56, WHITE)
    c.item(sh, half, 960, 340, 1, t0 + 0.2, "pop")
    c.item(sh, chip("HALF"), 1360, 340, 1, t0 + 0.5, "pop")


# "And even that arrangement didn't last. DAZN reportedly attracted around half a million subscribers, well short of the 1.5 million threshold built into its contract."
def dazn_gauge(c, sh, t0, t1):
    office(sh, "dazn", None, plaque_x=320)
    th = W(c, "half a million", t0) - 0.4
    thermo(c, sh, 960, 980, 820, 0.5 / 1.5, None, "1.5m IN THE CONTRACT", "~0.5m", th, BRICK)
    dz = char(c, sh, 1420, 1010, 1.15, DAZN_EXEC, face=-1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=720)
    dz.pose(th + 1.0, "facepalm").mouth(th + 1.0, "frown")
    c.item(sh, chip("DIDN’T LAST"), 320, 470, 1, W(c, "didn’t last.", t0) - 0.3, "pop")


# "There were disagreements over pricing, piracy and the commercial performance of the service. By the spring of 2025, the two sides had agreed to separate, with DAZN reportedly paying around €100 million in compensation for terminating the deal early."
def piracy_split(c, sh, t0, t1):
    """A fan watches on a pirate stream at home (pricing, piracy); then the league and DAZN sign the separation."""
    room(sh, wall="#D9CBAA")
    c.item(sh, couch(520), 420, 1010, 0.85, None)
    f = char(c, sh, 420, 1000, 0.8, FR_FAN, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=730)
    lap = (f'<rect x="-70" y="-60" width="140" height="90" rx="6" fill="#22282C" {p.S} stroke-width="4"/><rect x="-60" y="-52" width="120" height="70" fill="#6FA36A"/>'
           f'<path d="M-24 -40 L-24 0 M-24 -40 L10 -30 L-24 -20" fill="none" stroke="#22282C" stroke-width="5"/>')
    hx, hy = hand_xy(420, 1000, 0.8, "hold", "R")
    c.item(sh, lap, hx - 10, hy - 10, 1, W(c, "piracy", t0) - 0.2, "pop")
    c.item(sh, price_tag("PRICE?", None, MUSTARD, INK), 420, 420, 0.8, W(c, "over pricing,", t0) - 0.2, "pop", rot=-6)
    label(c, sh, W(c, "piracy", t0) - 0.1, "PIRATE STREAM", 420, 520, "red", 28)
    ts = W(c, "the spring of 2025,", t0) - 0.3
    sh.add(f'<rect x="900" y="760" width="900" height="34" rx="6" fill="{DARKWOOD}" {p.S}/>')
    lg = char(c, sh, 1060, 1010, 1.0, LEAGUE_PRES, face=1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=731)
    dz = char(c, sh, 1640, 1010, 1.0, DAZN_EXEC, face=-1, pose="rest", mouth="flat", t0=t0, t1=t1, seed=732)
    cal(c, sh, ts, "SPRING", "2025", 1350, 230, 0.6, tab=MONEY)
    c.item(sh, contract("SEPARATION", 220, 160), 1350, 740, 1, W(c, "agreed to separate,", t0) - 0.2, "pop")
    tc = W(c, "€100 million in compensation", t0) - 0.4
    cheque_eur(c, sh, tc, "THE LEAGUE", "~€100m", 1350, 480, memo="COMPENSATION", header="DAZN", s=0.4, write_t=tc + 0.4, w=1100)
    dz.walk(W(c, "terminating the deal early.", t0) - 0.2, t1, 2200)


# "French football had spent years trying to price its product for the league it wished it had, rather than the one it actually had."
def mirror(c, sh, t0, t1):
    room(sh)
    mir = (f'<ellipse rx="300" ry="380" fill="#DDE7E4" stroke="{WOOD}" stroke-width="24"/>'
           f'<g transform="translate(0 120) scale(0.75)">{p.stadium(700, towers=True)}</g>')
    c.item(sh, mir, 1300, 480, 1, None)
    lb = char(c, sh, 560, 1010, 1.15, LEAGUE_PRES, face=1, pose="hips", mouth="grin", t0=t0, t1=t1, seed=740)
    tw = W(c, "it wished it had,", t0) - 0.3
    c.item(sh, price_tag("€€€", 200, MONEY, WHITE), 1300, 860, 1, W(c, "price its product", t0) - 0.2, "pop", rot=-5)
    label(c, sh, tw, "THE LEAGUE IT WISHED IT HAD", 1300, 60, "tag", 30)
    ta = W(c, "it actually had.", t0) - 0.3
    c.item(sh, p.stadium(380), 560, 470, 0.8, ta, "pop")
    label(c, sh, ta + 0.2, "THE ONE IT HAD", 560, 300, "tag", 30)


# "And some French supporters had changed football subscriptions more often than they changed their phones."
def wallet_cards(c, sh, t0, t1):
    room(sh, wall="#D9CBAA")
    f = char(c, sh, 560, 1010, 1.15, FR_FAN2, face=1, pose="hold", mouth="frown", t0=t0, t1=t1, seed=750)
    hx, hy = hand_xy(560, 1010, 1.15, "hold", "R")
    tc = W(c, "changed football subscriptions", t0) - 0.3
    for k, key in enumerate(("canal", "bein", "telefoot", "amazon", "dazn", "l1plus")):
        i = c.item(sh, plate(key, 40), hx + 40, hy - 40, 0.8, tc + k * 0.18, "pop")
        c.tween(i, tc + k * 0.18 + 0.1, 0.7, "translate(0 0) scale(0.8)", f"translate({200 + (k % 3) * 240} {-260 + (k // 3) * 140}) scale(0.8)", "power2.out")
    tp = W(c, "their phones.", t0) - 0.4
    ph_ = f'<rect x="-40" y="-70" width="80" height="140" rx="14" fill="#22282C" {p.S}/><rect x="-30" y="-56" width="60" height="100" rx="6" fill="#BFD8E0"/>'
    c.item(sh, ph_, 1500, 860, 1, tp, "pop")
    c.item(sh, chip("SAME PHONE", INK2), 1500, 740, 1, tp + 0.2, "pop")


# ================================================================ PART 7
# "Now, you have to give the league credit for what it tried next, because it was genuinely impressive."
def applause(c, sh, t0, t1):
    room(sh)
    h = char(c, sh, 520, 1010, 1.2, HOST, face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=760)
    lb = char(c, sh, 1300, 1010, 1.2, LEAGUE_PRES, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=761)
    for k in range(5):
        c.item(sh, p.sparkle_star(34), 800 + k * 100, 360 - (k % 2) * 60, 1, W(c, "genuinely impressive.", t0) - 0.4 + k * 0.08, "pop")


# "Rather than relying on another broadcaster to build a subscription service, the league decided to create its own. Ligue 1 Plus launched in August 2025 at around €15 a month and attracted more than 600,000 subscribers around its opening weekend."
def l1plus_opening(c, sh, t0, t1):
    tv_studio(sh, "l1plus")
    sh.add(studio_camera(260, 1080, 0.85, 1) + studio_camera(1660, 1080, 0.85, -1))
    tr = W(c, "relying on another", t0) - 0.3
    for k, key in enumerate(("dazn", "amazon")):
        c.item(sh, plate(key, 40), 200, 220 + k * 110, 1, tr + k * 0.1, "pop")
    c.strike(sh, W(c, "create its own.", t0) - 0.3, 200, 275, 220)
    lb = char(c, sh, 960, 820, 0.9, LEAGUE_PRES, face=0, pose="present", mouth="grin", t0=t0, t1=t1, seed=770)
    rib = c.item(sh, f'<line x1="-360" y1="0" x2="360" y2="0" stroke="{BRICK}" stroke-width="16"/><path d="M-30 -24 L0 0 L-30 24 Z M30 -24 L0 0 L30 24 Z" fill="{BRICK}"/>', 960, 640, 1, None)
    tl = W(c, "Ligue 1 Plus launched", t0) - 0.3
    c.hide(rib, tl + 0.2, 0.2)
    cal(c, sh, tl + 0.2, "AUGUST", "2025", 1700, 200, 0.6, tab=L1_N)
    c.item(sh, price_tag("~€15/MONTH", None, MUSTARD, INK), 1640, 640, 0.85, W(c, "around €15 a month", t0) - 0.2, "pop", rot=-5)
    ts = W(c, "more than 600,000", t0) - 0.3
    c.handwrite(sh, ts, "600,000+", 960, 960, 80, CREAM, anchor="middle", surface="dark")


# "Within its first month, it had passed a million." / "So the problem was never simply that French supporters didn't care about their football."
def windows_lit(c, sh, t0, t1):
    lit = list(range(32))
    order = lit[:]
    random.Random(3).shuffle(order)
    times = {k: t0 + 0.2 + j * 0.06 for j, k in enumerate(order)}
    apt_windows_night(c, sh, t0, 8, 3, [k for k in lit if k < 24], 3, times)
    tm = W(c, "passed a million.", t0) - 0.5
    c.handwrite(sh, tm, "1,000,000+", 960, 960, 80, MUSTARD, anchor="middle", surface="night")


def fans_cheer(c, sh, t0, t1):
    room(sh, wall="#D9CBAA")
    c.item(sh, tvset(pitch_tv(420, 260), 420, 260), 1500, 520, 1, None)
    c.item(sh, couch(700), 700, 1010, 0.95, None)
    for k in range(3):
        char(c, sh, 520 + k * 180, 990, 0.85, FANS6[k], face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=780 + k)
    c.item(sh, f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>', 700, 300, 0.8, W(c, "didn’t care", t0) - 0.2, "pop")


# "But hidden inside that encouraging start was a rather uncomfortable financial reality."
def gift_box(c, sh, t0, t1):
    room(sh)
    lb = char(c, sh, 560, 1010, 1.15, LEAGUE_PRES, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=790)
    lid = c.item(sh, f'<rect x="-230" y="-40" width="460" height="70" rx="12" fill="{MONEY}" {p.S}/><rect x="-30" y="-40" width="60" height="70" fill="{MUSTARD}" {p.S} stroke-width="4"/>',
                 1200, 600, 1, None)
    c.item(sh, f'<rect x="-210" y="0" width="420" height="380" rx="12" fill="{MONEY}" {p.S}/><rect x="-30" y="0" width="60" height="380" fill="{MUSTARD}" {p.S} stroke-width="4"/>', 1200, 630, 1, None)
    tr = W(c, "uncomfortable financial reality.", t0) - 0.7
    c.tween(lid, tr, 0.5, "translate(0 0) rotate(0) scale(1)", "translate(300 -200) rotate(40) scale(1)", "power2.out")
    c.item(sh, Y.crack_coins(), 1200, 560, 0.9, tr + 0.4, "pop")
    lb.mouth(tr + 0.5, "o")


# "In August 2025, the league issued its initial distribution forecasts for the season. After accounting for various costs, payments to CVC and financial support for relegated clubs, the 18 Ligue 1 clubs were initially expected to share just over €80 million."
def eighteen_table(c, sh, t0, t1):
    """The distribution meeting: the pot on the table; costs, CVC and the relegated clubs take theirs first; 18
    presidents round the table share what's left."""
    room(sh, wall="#E4D3B0")
    sh.add(wall_calendar("AUGUST", "2025", 260, 220, 0.55, L1_N))
    sh.add(f'<rect x="420" y="120" width="1080" height="80" rx="10" fill="{L1_N}" {p.S}/>' + p._t("DISTRIBUTION FORECAST · 2025–26", 960, 176, 38, WHITE))
    for k in range(9):                                              # back row of presidents behind the table
        char(c, sh, 360 + k * 150, 700, 0.55, [CLUB_PRES, CLUB_PRES2, LEAGUE_EXEC][k % 3], face=0, pose="rest", mouth="flat", t0=t0, t1=t1, seed=800 + k)
    sh.add(f'<path d="M260 700 L1660 700 L1760 860 L160 860 Z" fill="{DARKWOOD}" {p.S}/>')
    for k in range(9):                                              # front row (backs to us: drawn smaller, lower)
        char(c, sh, 300 + k * 165, 1080, 0.6, [CLUB_PRES2, CLUB_PRES, LEAGUE_EXEC][k % 3], face=0, pose="rest", mouth="flat", t0=t0, t1=t1, seed=810 + k)
    pot = c.item(sh, money_pile(9), 960, 790, 0.9, W(c, "distribution forecasts", t0) - 0.2, "drop")
    for k, (w, look, txt, x) in enumerate((("various costs,", C.official(), "COSTS", 1720), ("payments to CVC", CVC_EXEC, "CVC", 1820),
                                           ("relegated clubs,", CLUB_PRES, "RELEGATED", 1620))):
        tk = W(c, w, t0) - 0.3
        i = c.item(sh, p.cash_stack(3, 140), 960, 760, 0.8, tk, "pop")
        c.tween(i, tk + 0.2, 0.8, "translate(0 0) scale(0.8)", f"translate({x - 960} {-320 + k * 90}) scale(0.6)", "power2.in")
        c.item(sh, chip(txt, [INK2, CVC_G, BRICK][k]), x, 420 + k * 90, 0.8, tk + 0.6, "pop")
    t18 = W(c, "the 18 Ligue 1", t0) - 0.3
    label(c, sh, t18, "18 CLUBS SHARE", 760, 290, "tag", 34)
    c.handwrite(sh, W(c, "just over €80 million.", t0) - 0.2, "€80m+", 1120, 300, 64, BRICK, anchor="middle")


# "The French champions were in line to receive less than €5 million. That was less than Montpellier had received the previous season for finishing bottom."
def champions_envelope(c, sh, t0, t1):
    room(sh)
    ch = char(c, sh, 520, 1010, 1.1, CLUB_PRES2, face=1, pose="hold", mouth="grin", t0=t0, t1=t1, seed=820)
    hx, hy = hand_xy(520, 1010, 1.1, "hold", "R")
    c.item(sh, Y.trophy("big", MUSTARD), 300, 1010, 0.6, None)
    label(c, sh, t0 + 0.2, "THE CHAMPIONS, 2025–26", 520, 360, "tag", 32)
    te = W(c, "less than €5 million.", t0) - 0.4
    env = f'<rect x="-50" y="-30" width="100" height="60" rx="5" fill="{CREAM}" {p.S} stroke-width="4"/><path d="M-50 -30 L0 6 L50 -30" fill="none" {p.S} stroke-width="4"/>'
    c.item(sh, env, hx + 30, hy - 30, 0.9, te, "pop")
    c.handwrite(sh, te + 0.3, "< €5m", 760, 440, 64, BRICK, anchor="middle")
    ch.mouth(te + 0.6, "o")
    tm = W(c, "less than Montpellier", t0) - 0.3
    mp = char(c, sh, 1400, 1010, 1.1, dict(CLUB_PRES, tie="#E8712B", pin="#1F3A7A"), face=-1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=821)
    mp.enter(tm, "right", 0.5, dist=500)
    mono = MEDIA / "montpellier_mono.png"
    badge_ = f'<circle r="70" fill="#1F3A7A" {p.S} stroke-width="5"/>' + (X.logo(mono, 0, 0, 120) if mono.exists() else p._t("MHSC", 0, 12, 34, WHITE))
    c.item(sh, badge_, 1400, 420, 1, tm + 0.3, "pop")
    tb = W(c, "finishing bottom.", t0) - 0.4
    c.item(sh, chip("BOTTOM, 2024–25", INK2), 1400, 300, 1, tb, "pop")
    mx, my = hand_xy(1400, 1010, 1.1, "hold", "L")
    c.item(sh, f'<rect x="-80" y="-50" width="160" height="100" rx="6" fill="{CREAM}" {p.S} stroke-width="4"/><path d="M-80 -50 L0 10 L80 -50" fill="none" {p.S} stroke-width="4"/>',
           mx - 40, my - 50, 0.9, tb + 0.2, "pop")
    c.item(sh, chip("MORE", MONEY), 1180, 560, 1, tb + 0.4, "pop")


# "And if that doesn't quite put things into perspective, consider Southampton."
def to_southampton(c, sh, t0, t1):
    pts = europe_map(c, sh, keys=("United Kingdom", "France"), box=[[-6, 47], [4, 53.5]])
    sx, sy = project({"projection": "mercator", "fit": {"points": [[-6, 47], [4, 53.5]], "pad": 60}, "countries": ["France"],
                      "points": {"soton": [-1.40, 50.90]}})["points"]["soton"]
    par = pts["paris"]
    c.item(sh, pin(BRICK, 18), par[0], par[1], 1, t0 + 0.05, "pop")
    c.item(sh, Y.flag_fr(70, 46), par[0] + 70, par[1] - 60, 1, t0 + 0.1, "pop")
    i = c.uid("route")
    sh.add(f'<path id="{i}" d="M{par[0]} {par[1]} Q{(par[0] + sx) / 2} {min(par[1], sy) - 200} {sx} {sy}" fill="none" stroke="{BRICK}" stroke-width="8" stroke-dasharray="1200" stroke-dashoffset="1200"/>')
    c.draw_on(f"#{i}", t0 + 0.2, 1.2, 1200)
    c.item(sh, f'<rect x="-80" y="-90" width="160" height="180" rx="18" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest("southampton", 150, "SFC"), sx, sy - 140, 1,
           W(c, "consider Southampton.", t0) - 0.3, "pop")


# "For finishing last in the Premier League in 2025, Southampton received more than £100 million from broadcasting rights alone."
def money_truck(c, sh, t0, t1):
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/><rect x="0" y="860" width="1920" height="220" fill="#BDB08E"/>')
    sh.surface = "sky"
    c.item(sh, badge("premierleague", 60, "PREMIER LEAGUE"), 300, 170, 1, t0 + 0.05, "pop")
    c.item(sh, p.table([("18", "· · ·", "", INK2), ("19", "· · ·", "", INK2), ("20", "SOUTHAMPTON", "", BRICK)], hl=(2,), w=440), 360, 440, 0.9,
           W(c, "finishing last", t0) - 0.2, "pop")
    pr = char(c, sh, 520, 1010, 1.0, dict(CLUB_PRES2, tie="#D71920", pin=WHITE), face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=830)
    tb = W(c, "more than £100 million", t0) - 0.6
    truck = (f'<rect x="-320" y="-300" width="440" height="240" rx="12" fill="{MONEY}" {p.S}/>' + p._t("£ £ £", -100, -160, 60, WHITE)
             + f'<path d="M120 -220 L240 -220 L300 -140 L300 -60 L120 -60 Z" fill="{WHITE}" {p.S}/><rect x="150" y="-200" width="80" height="60" fill="#BFD6DA" {p.S} stroke-width="4"/>'
             + "".join(f'<circle cx="{x}" cy="-50" r="44" fill="#22282C" {p.S} stroke-width="5"/>' for x in (-220, 0, 220)))
    i = c.item(sh, truck, 2400, 960, 1, tb, "pop")
    c.tween(i, tb, 1.0, "translate(0 0) scale(1)", "translate(-1100 0) scale(1)", "power3.out")
    c.handwrite(sh, tb + 1.0, "£100m+", 1300, 500, 96, MONEY, anchor="middle")
    label(c, sh, W(c, "broadcasting rights alone.", t0) - 0.3, "TV MONEY ALONE", 1300, 380, "tag", 34)


# "One relegated English club received more than the entire French top division was initially expecting to share under its audiovisual distribution forecast."
def big_scale(c, sh, t0, t1):
    bg(sh, "paper")
    left = sack("", 1.2) + f'<g transform="translate(0 -230) scale(0.45)">{crest("southampton", 230, "SFC")}</g>'
    right = "".join(f'<g transform="translate({(k % 6 - 2.5) * 34} {-40 - (k // 6) * 40})">{shield(KITCOLS[k % 10], 30)}</g>' for k in range(18))
    c.item(sh, Y.scale(left, right, -12), 960, 1000, 1.1, t0 + 0.05, "up")
    label(c, sh, W(c, "One relegated English", t0) + 0.2, "ONE RELEGATED CLUB · £100m+", 560, 160, "tag", 32)
    label(c, sh, W(c, "the entire French", t0) - 0.2, "ALL 18 LIGUE 1 CLUBS · €80m+", 1360, 160, "tag", 32)


# "By the way, if you want more stories about the money behind the game, subscribe to Football Telly."
def mid_cta(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.4, HOST, face=1, t0=t0, t1=t1, seed=840)
    host.pose(t0 + 0.2, "wave").wave(t0 + 0.5, 3)
    tm = W(c, "the money behind", t0) - 0.2
    for k in range(3):
        i = c.item(sh, p.euro_coin(30), 1730, 360, 1, tm + k * 0.15, "pop")
        c.tween(i, tm + 0.2 + k * 0.15, 0.7, "translate(0 0) scale(1)", f"translate({(k - 1) * 90} 60) scale(1)", "power2.out")
    ts = W(c, "subscribe to Football", t0)
    sub = (f'<rect x="-280" y="-80" width="560" height="160" rx="80" fill="{BRICK}" {p.S} stroke-width="8"/>' + p._t("SUBSCRIBE", 0, 30, 70, CREAM))
    si = c.item(sh, sub, 1300, 860, 1, ts - 0.2, "pop")
    c.tween(si, ts + 0.5, 0.16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + 0.5, "click")
    label(c, sh, W(c, "Football Telly.", t0) - 0.2, "FOOTBALL TELLY", 1300, 300, "pill", 54)
