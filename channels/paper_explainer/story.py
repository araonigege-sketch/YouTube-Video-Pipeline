"""More sets and props for full episodes (same line style). Functions return SVG strings drawn around their own
origin unless noted (backgrounds are full-frame 1920×1080)."""
from __future__ import annotations

import math

from channels.paper_explainer import props as p
from channels.paper_explainer import sets as X

INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD = p.INK, p.INK2, p.CREAM, p.MUSTARD, p.MONEY, p.BRICK, p.SKY, p.WOOD
S = p.S
WHITE = X.WHITE
_t = p._t


# ------------------------------------------------------------------ backgrounds
def sky_ground(sky="#CFE0DC", ground="#BDB08E", horizon=880, skyline=None, skyline_color="#B5CBC6"):
    out = f'<rect x="0" y="0" width="1920" height="1080" fill="{sky}"/>'
    if skyline == "milan":
        out += X.milan_skyline(-40, horizon, 2000, skyline_color)
    elif skyline == "generic":
        for k, (x, w, h) in enumerate(((0, 160, 260), (180, 120, 380), (330, 200, 220), (1500, 180, 340), (1700, 220, 240), (1380, 110, 180))):
            out += f'<rect x="{x}" y="{horizon - h}" width="{w}" height="{h}" fill="{skyline_color}"/>'
    out += f'<rect x="0" y="{horizon}" width="1920" height="{1080 - horizon}" fill="{ground}"/>'
    out += f'<line x1="0" y1="{horizon}" x2="1920" y2="{horizon}" stroke="{INK}" stroke-width="4" opacity=".5"/>'
    return out


def cork_board():
    dots = "".join(f'<circle cx="{(k * 97) % 1920}" cy="{(k * 61) % 1080}" r="{2 + k % 3}" fill="#9C7A55" opacity=".5"/>' for k in range(420))
    return f'<rect x="0" y="0" width="1920" height="1080" fill="#C9A47A"/>{dots}<rect x="0" y="0" width="1920" height="1080" fill="none" stroke="#7A5B3C" stroke-width="40"/>'


def desk_top():
    return (f'<rect x="0" y="0" width="1920" height="1080" fill="#B5845A"/>'
            + "".join(f'<path d="M0 {y} Q960 {y + 30} 1920 {y}" fill="none" stroke="#A3744E" stroke-width="6"/>' for y in range(60, 1080, 110)))


def night_sky():
    stars = "".join(f'<circle cx="{(k * 137) % 1920}" cy="{(k * 71) % 600}" r="{1.5 + (k % 3) * .7}" fill="{CREAM}" opacity=".7"/>' for k in range(90))
    return f'<rect x="0" y="0" width="1920" height="1080" fill="{X.NIGHT}"/>{stars}'


def desert():
    return (f'<rect x="0" y="0" width="1920" height="1080" fill="#F1D9A8"/>'
            f'<circle cx="1600" cy="220" r="90" fill="#F3C25B"/>'
            f'<path d="M0 760 Q400 680 800 760 T1600 740 T1920 760 L1920 1080 L0 1080 Z" fill="#E2B877"/>'
            f'<path d="M0 860 Q500 800 1000 870 T1920 850 L1920 1080 L0 1080 Z" fill="#D7A865"/>')


# ------------------------------------------------------------------ football things
def goal(w=760, h=300):
    net = "".join(f'<line x1="{x}" y1="{-h}" x2="{x}" y2="0" stroke="{INK2}" stroke-width="2" opacity=".5"/>' for x in range(int(-w / 2) + 30, int(w / 2), 30))
    net += "".join(f'<line x1="{-w / 2}" y1="{y}" x2="{w / 2}" y2="{y}" stroke="{INK2}" stroke-width="2" opacity=".5"/>' for y in range(-h + 30, 0, 30))
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{WHITE}" opacity=".35"/>{net}'
            f'<path d="M{-w / 2} 0 L{-w / 2} {-h} L{w / 2} {-h} L{w / 2} 0" fill="none" stroke="{WHITE}" stroke-width="16" stroke-linejoin="round"/>'
            f'<path d="M{-w / 2} 0 L{-w / 2} {-h} L{w / 2} {-h} L{w / 2} 0" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')


def trophy(kind="big", color=MUSTARD):
    """Generic cups (not replicas): big = two big handles, slim = tall cup, plate = small cup on a plinth."""
    if kind == "big":
        return (f'<path d="M-70 -260 Q-80 -140 -20 -110 L-20 -60 L-50 -40 L50 -40 L20 -60 L20 -110 Q80 -140 70 -260 Z" fill="{color}" {S}/>'
                f'<path d="M-70 -240 Q-160 -250 -140 -170 Q-120 -120 -40 -130" fill="none" {S} stroke-width="14"/>'
                f'<path d="M-70 -240 Q-160 -250 -140 -170 Q-120 -120 -40 -130" fill="none" stroke="{color}" stroke-width="7"/>'
                f'<path d="M70 -240 Q160 -250 140 -170 Q120 -120 40 -130" fill="none" {S} stroke-width="14"/>'
                f'<path d="M70 -240 Q160 -250 140 -170 Q120 -120 40 -130" fill="none" stroke="{color}" stroke-width="7"/>'
                f'<rect x="-70" y="-40" width="140" height="40" rx="6" fill="{INK2}" {S}/>')
    if kind == "slim":
        return (f'<path d="M-50 -280 L50 -280 L30 -120 L12 -100 L12 -50 L-12 -50 L-12 -100 L-30 -120 Z" fill="{color}" {S}/>'
                f'<rect x="-60" y="-50" width="120" height="50" rx="6" fill="{INK2}" {S}/>')
    return (f'<path d="M-60 -200 Q-60 -110 0 -100 Q60 -110 60 -200 Z" fill="{color}" {S}/>'
            f'<rect x="-12" y="-100" width="24" height="50" fill="{color}" {S} stroke-width="4"/>'
            f'<rect x="-70" y="-50" width="140" height="50" rx="6" fill="{INK2}" {S}/>')


def old_stadium(w=1100, cracks=True, weeds=True):
    k = w / 1100
    out = [f'<g transform="scale({k:.3f})">', p.shadow(560, 20, 4),
           f'<path d="M-540 0 L-540 -300 Q0 -380 540 -300 L540 0 Z" fill="#D9CCB0" {S}/>',
           "".join(f'<path d="M{x} 0 L{x} -250 Q{x + 40} -290 {x + 80} -250 L{x + 80} 0" fill="#BFAE8C" {S} stroke-width="4"/>' for x in range(-500, 480, 120)),
           f'<path d="M-560 -300 Q0 -380 560 -300 L560 -330 Q0 -410 -560 -330 Z" fill="#9C8F78" {S}/>']
    if cracks:
        out.append(f'<path d="M-300 -220 l20 40 l-15 30 l25 50 M180 -260 l-20 50 l18 30 l-12 40 M420 -200 l15 30 l-20 40" fill="none" stroke="{INK}" stroke-width="4"/>')
    if weeds:
        out.append("".join(f'<path d="M{x} 0 q -10 -40 -26 -50 M{x} 0 q 4 -50 2 -64 M{x} 0 q 12 -36 28 -44" fill="none" stroke="{MONEY}" stroke-width="6" stroke-linecap="round"/>' for x in (-470, -120, 260, 490)))
    out.append("</g>")
    return "".join(out)


def new_stadium(w=1100, color="#2E4766", name=None):
    k = w / 1100
    ribs = "".join(f'<path d="M{x} -40 Q{x * 0.9:.0f} -260 {x * 0.7:.0f} -330" fill="none" stroke="{CREAM}" stroke-width="10" opacity=".85"/>' for x in range(-500, 520, 90))
    out = (f'<g transform="scale({k:.3f})">' + p.shadow(570, 20, 4) +
           f'<path d="M-560 0 L-520 -260 Q0 -400 520 -260 L560 0 Z" fill="{color}" {S}/>{ribs}'
           f'<path d="M-520 -260 Q0 -400 520 -260 L500 -230 Q0 -360 -500 -230 Z" fill="{SKY}" {S} stroke-width="5"/>'
           + "".join(f'<rect x="{x}" y="-60" width="60" height="60" rx="6" fill="#F3DE8A" {S} stroke-width="4"/>' for x in range(-420, 420, 120)))
    if name:
        out += f'<rect x="-300" y="-190" width="600" height="80" rx="12" fill="{WHITE}" {S}/>' + _t(name, 0, -134, 46, INK)
    return out + "</g>"


def bench(n=3, w=520):
    return (f'<path d="M{-w / 2} -160 Q0 -230 {w / 2} -160 L{w / 2} 0 L{-w / 2} 0 Z" fill="#BFD6DA" fill-opacity=".55" {S}/>'
            f'<rect x="{-w / 2 + 20}" y="-70" width="{w - 40}" height="26" rx="8" fill="{INK2}" {S} stroke-width="4"/>')


def bracket(slots, w=1300, h=560):
    """A semi-final bracket board: slots = 4 (label, fill colour) pairs, left-to-right top-to-bottom; drawn as card + lines."""
    out = [f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="20" fill="{WHITE}" {S}/>',
           _t("SEMI-FINALS", 0, -h / 2 + 64, 44, INK2)]
    pos = [(-w / 2 + 170, -60), (-w / 2 + 170, 140), (w / 2 - 170, -60), (w / 2 - 170, 140)]
    for (x, y) in pos:
        out.append(f'<line x1="{x}" y1="{y}" x2="{0 if x < 0 else 0}" y2="{40}" stroke="{INK2}" stroke-width="4" opacity=".5"/>')
    out.append(f'<g transform="translate(0 40)">{trophy("big")}</g>'.replace('transform="translate(0 40)"', 'transform="translate(0 120) scale(.55)"'))
    return "".join(out), pos


def counter(digits=5, w=110, h=150):
    cells = "".join(f'<rect x="{-digits * w / 2 + k * w + 6}" y="{-h / 2}" width="{w - 12}" height="{h}" rx="10" fill="#22282C" {S} stroke-width="4"/>' for k in range(digits))
    return f'<rect x="{-digits * w / 2 - 20}" y="{-h / 2 - 20}" width="{digits * w + 40}" height="{h + 40}" rx="18" fill="{INK2}" {S}/>{cells}'


def turnstile():
    return (f'<rect x="-50" y="-160" width="100" height="160" rx="10" fill="{INK2}" {S}/>'
            f'<line x1="50" y1="-110" x2="150" y2="-110" {S} stroke-width="12"/><line x1="50" y1="-110" x2="130" y2="-60" {S} stroke-width="12"/>'
            f'<circle cx="0" cy="-130" r="12" fill="{MONEY}"/>')


def scale(left_svg="", right_svg="", tilt=0):
    return (f'<rect x="-14" y="-420" width="28" height="420" fill="{INK2}" {S}/><path d="M-120 0 L120 0 L80 -40 L-80 -40 Z" fill="{INK2}" {S}/>'
            f'<g transform="translate(0 -420) rotate({tilt})"><line x1="-320" y1="0" x2="320" y2="0" {S} stroke-width="14"/>'
            f'<g transform="translate(-300 0) rotate({-tilt})"><path d="M-110 120 L110 120 L80 160 L-80 160 Z" fill="{MUSTARD}" {S}/>'
            f'<line x1="-100" y1="120" x2="0" y2="0" {S} stroke-width="3"/><line x1="100" y1="120" x2="0" y2="0" {S} stroke-width="3"/>'
            f'<g transform="translate(0 115)">{left_svg}</g></g>'
            f'<g transform="translate(300 0) rotate({-tilt})"><path d="M-110 120 L110 120 L80 160 L-80 160 Z" fill="{MUSTARD}" {S}/>'
            f'<line x1="-100" y1="120" x2="0" y2="0" {S} stroke-width="3"/><line x1="100" y1="120" x2="0" y2="0" {S} stroke-width="3"/>'
            f'<g transform="translate(0 115)">{right_svg}</g></g></g>')


def machine(w=520, h=380, label="", color=SKY):
    gears = "".join(f'<g transform="translate({x} {y})"><circle r="{r}" fill="{MUSTARD}" {S} stroke-width="5"/><circle r="{r * .3:.0f}" fill="{INK2}"/></g>'
                    for x, y, r in ((-w / 2 + 90, -h + 90, 50), (-w / 2 + 170, -h + 140, 34)))
    return (p.shadow(w * .6, 16, 4) + f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="20" fill="{color}" {S}/>{gears}'
            f'<rect x="{w / 2 - 40}" y="-150" width="90" height="70" rx="10" fill="{INK2}" {S}/>'
            f'<rect x="-120" y="{-h - 50}" width="160" height="56" rx="10" fill="{INK2}" {S}/>'
            + (_t(label, 40, -60, 44, WHITE) if label else ""))


def photocopier():
    return (p.shadow(260, 16, 4) + f'<rect x="-230" y="-330" width="460" height="330" rx="20" fill="{CREAM}" {S}/>'
            f'<rect x="-250" y="-380" width="500" height="60" rx="12" fill="{INK2}" {S}/>'
            f'<rect x="230" y="-230" width="110" height="20" rx="6" fill="{WHITE}" {S} stroke-width="4"/>'
            f'<rect x="-180" y="-280" width="200" height="40" rx="8" fill="#22282C"/><circle cx="120" cy="-260" r="14" fill="{MONEY}"/>')


def townhouse():
    win = "".join(f'<rect x="{x}" y="{y}" width="70" height="100" rx="4" fill="#BFD6DA" {S} stroke-width="5"/>' for x in (-150, -40, 70) for y in (-520, -360))
    return (p.shadow(240, 14, 4) + f'<rect x="-220" y="-640" width="440" height="640" fill="{WHITE}" {S}/>'
            f'<path d="M-240 -640 L240 -640 L240 -680 L-240 -680 Z" fill="{INK2}" {S}/>{win}'
            f'<rect x="-50" y="-170" width="100" height="170" rx="8" fill="#22385E" {S}/><circle cx="30" cy="-90" r="7" fill="{MUSTARD}"/>'
            + "".join(f'<path d="M{x} -200 q 20 -30 40 0" fill="none" stroke="{MONEY}" stroke-width="10"/>' for x in (-160, 100)))


def palazzo(tired=True):
    cols = "".join(f'<rect x="{x}" y="-430" width="36" height="300" fill="#E8D7B5" {S} stroke-width="4"/>' for x in range(-440, 460, 110))
    wins = "".join(f'<path d="M{x} -560 L{x} -630 Q{x + 35} -665 {x + 70} -630 L{x + 70} -560 Z" fill="{"#22282C" if tired and (x // 110) % 2 else "#BFD6DA"}" {S} stroke-width="4"/>' for x in range(-400, 420, 110))
    out = (p.shadow(520, 18, 4) + f'<rect x="-500" y="-700" width="1000" height="700" fill="#E9C9A0" {S}/>'
           f'<path d="M-540 -700 L540 -700 L500 -760 L-500 -760 Z" fill="#C98B5E" {S}/>{wins}{cols}'
           f'<rect x="-500" y="-130" width="1000" height="130" fill="#D8B48A" {S}/><path d="M-70 0 L-70 -110 Q0 -170 70 -110 L70 0 Z" fill="{WOOD}" {S}/>')
    if tired:
        out += (f'<path d="M-380 -480 l30 50 l-20 40 M300 -650 l-20 40 l20 30" fill="none" stroke="{INK}" stroke-width="4"/>'
                f'<path d="M420 -700 L420 -300 L460 -300" fill="none" stroke="#7D8A90" stroke-width="14"/>'
                f'<g class="drip"><path d="M460 -300 q 8 20 0 30 q -8 -10 0 -30" fill="{SKY}"/></g>')
    return out


def restaurant(name="TRATTORIA", awning=BRICK, own=False):
    stripes = "".join(f'<rect x="{x}" y="-560" width="60" height="80" fill="{awning if (x // 60) % 2 == 0 else WHITE}"/>' for x in range(-360, 360, 60))
    out = (p.shadow(380, 14, 4) + f'<rect x="-360" y="-900" width="720" height="900" fill="#E3D3B5" {S}/>'
           + "".join(f'<rect x="{x}" y="-840" width="120" height="140" rx="6" fill="#BFD6DA" {S} stroke-width="5"/>' for x in (-300, -60, 180))
           + f'<path d="M-380 -480 L380 -480 L360 -560 L-360 -560 Z" fill="{WHITE}" {S}/>{stripes}'
           f'<rect x="-280" y="-440" width="300" height="260" rx="6" fill="#BFD6DA" {S}/>'
           f'<rect x="80" y="-440" width="160" height="440" rx="6" fill="{WOOD}" {S}/>'
           f'<rect x="-250" y="-660" width="500" height="80" rx="10" fill="{INK2}" {S}/>' + _t(name, 0, -604, 48, WHITE))
    if own:
        out += f'<g transform="translate(250 -760)"><rect x="-90" y="-40" width="180" height="80" rx="10" fill="{MONEY}" {S}/>' + _t("OWNED", 0, 16, 34, WHITE) + '</g>'
    return out


def control_room(screens=12):
    out = [f'<rect x="0" y="0" width="1920" height="1080" fill="#2A3B44"/>']
    for r in range(3):
        for k in range(4):
            x, y = 260 + k * 360, 90 + r * 220
            out.append(f'<rect x="{x}" y="{y}" width="320" height="190" rx="10" fill="#22282C" stroke="#3E7F80" stroke-width="6"/>'
                       f'<g transform="translate({x + 160} {y + 95}) scale(1.35)">{p.pitch_mini(200, 120)}</g>')
    out.append(f'<path d="M0 820 L1920 820 L1920 1080 L0 1080 Z" fill="#3B4650"/>'
               f'<path d="M200 760 L1720 760 L1800 880 L120 880 Z" fill="#53646D" stroke="{INK}" stroke-width="6"/>'
               + "".join(f'<rect x="{x}" y="780" width="70" height="40" rx="6" fill="{["#C0453C", MUSTARD, MONEY, SKY][k % 4]}"/>' for k, x in enumerate(range(300, 1650, 120))))
    return "".join(out)


def vault(logo_svg=""):
    bolts = "".join(f'<circle cx="{math.cos(math.radians(a)) * 260:.0f}" cy="{math.sin(math.radians(a)) * 260:.0f}" r="16" fill="{INK2}" {S} stroke-width="4"/>' for a in range(0, 360, 30))
    return (f'<circle r="300" fill="#9AA7AD" {S} stroke-width="10"/>{bolts}<circle r="210" fill="#B7C2C7" {S}/>'
            f'<g class="wheel"><circle r="70" fill="none" {S} stroke-width="14"/>'
            + "".join(f'<line x1="0" y1="0" x2="{math.cos(math.radians(a)) * 120:.0f}" y2="{math.sin(math.radians(a)) * 120:.0f}" {S} stroke-width="14"/>' for a in (0, 120, 240))
            + f'</g>{logo_svg}')


def umbrella(color=SKY):
    return (f'<path d="M-200 0 Q-200 -170 0 -180 Q200 -170 200 0 Q150 -30 100 0 Q50 -30 0 0 Q-50 -30 -100 0 Q-150 -30 -200 0 Z" fill="{color}" {S}/>'
            f'<line x1="0" y1="0" x2="0" y2="220" {S} stroke-width="8"/><path d="M0 220 q 0 30 -30 30" fill="none" {S} stroke-width="8"/>')


def box(label="RISK", w=300, h=220, color=WOOD):
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="10" fill="{color}" {S}/>'
            f'<line x1="{-w / 2}" y1="{-h + 50}" x2="{w / 2}" y2="{-h + 50}" stroke="{INK}" stroke-width="4" opacity=".4"/>' + _t(label, 0, -h / 2 + 30, 56, WHITE))


def puzzle_piece(color=SKY, label=""):
    d = "M-120 -120 L-30 -120 Q-30 -170 0 -170 Q30 -170 30 -120 L120 -120 L120 -30 Q170 -30 170 0 Q170 30 120 30 L120 120 L-120 120 Z"
    return f'<path d="{d}" fill="{color}" {S}/>' + (_t(label, 0, 18, 40, WHITE) if label else "")


def ledger(rows=11, ticks=0, w=560):
    out = [f'<rect x="{-w / 2}" y="-360" width="{w}" height="720" rx="14" fill="{WHITE}" {S}/>',
           f'<line x1="{-w / 2 + 70}" y1="-360" x2="{-w / 2 + 70}" y2="360" stroke="{BRICK}" stroke-width="3" opacity=".6"/>']
    for k in range(rows):
        y = -300 + k * 56
        out.append(f'<line x1="{-w / 2 + 20}" y1="{y + 30}" x2="{w / 2 - 20}" y2="{y + 30}" stroke="{SKY}" stroke-width="2" opacity=".6"/>')
    return "".join(out)


def cake(candles=66, w=520):
    out = [p.shadow(300, 14, 4), f'<rect x="{-w / 2}" y="-220" width="{w}" height="220" rx="20" fill="#F3DE8A" {S}/>',
           f'<path d="M{-w / 2} -170 Q{-w / 4} -130 0 -170 Q{w / 4} -130 {w / 2} -170 L{w / 2} -200 Q{w / 2} -220 {w / 2 - 20} -220 L{-w / 2 + 20} -220 Q{-w / 2} -220 {-w / 2} -200 Z" fill="{WHITE}" {S} stroke-width="4"/>']
    for k in range(min(candles, 33)):
        x = -w / 2 + 30 + k * (w - 60) / 32
        out.append(f'<rect x="{x - 4:.0f}" y="-290" width="8" height="70" fill="{[BRICK, SKY, MONEY][k % 3]}"/>'
                   f'<path d="M{x:.0f} -306 q 8 10 0 16 q -8 -6 0 -16" fill="{MUSTARD}"/>')
    return "".join(out)


def shields_grid(n=20, cols=5, lit=(), colors=None, w=150, gap=40):
    """A grid of club shields; `lit` = indices to colour (others pale). Returns (svg, centres)."""
    out, centres = [], []
    rows = math.ceil(n / cols)
    for k in range(n):
        r, cc = divmod(k, cols)
        x = (cc - (cols - 1) / 2) * (w + gap)
        y = (r - (rows - 1) / 2) * (w + gap)
        centres.append((x, y))
        col = (colors[k] if colors else MUSTARD) if k in lit else "#E6DBBE"
        out.append(f'<path d="M{x - w / 2} {y - w / 2} L{x + w / 2} {y - w / 2} L{x + w / 2} {y} Q{x + w / 2} {y + w * .45} {x} {y + w * .6} '
                   f'Q{x - w / 2} {y + w * .45} {x - w / 2} {y} Z" fill="{col}" {S} stroke-width="5"/>')
    return "".join(out), centres


def tv90s(inner=""):
    return (p.shadow(220, 14, 4) + f'<rect x="-230" y="-330" width="460" height="330" rx="40" fill="{WOOD}" {S}/>'
            f'<rect x="-190" y="-290" width="300" height="250" rx="40" fill="#22282C" {S}/>'
            f'<g transform="translate(-40 -165)">{inner}</g>'
            + "".join(f'<circle cx="160" cy="{y}" r="18" fill="{CREAM}" {S} stroke-width="4"/>' for y in (-260, -200))
            + f'<line x1="-60" y1="-330" x2="-140" y2="-440" {S} stroke-width="5"/><line x1="20" y1="-330" x2="100" y2="-440" {S} stroke-width="5"/>')


def marquee(title="SERIE A", sub="NOW SHOWING"):
    bulbs = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{MUSTARD}" {S} stroke-width="3"/>' for x in range(-420, 440, 60) for y in (-300, -60))
    return (f'<rect x="-460" y="-340" width="920" height="320" rx="18" fill="#22385E" {S}/>{bulbs}'
            f'<rect x="-400" y="-260" width="800" height="170" rx="10" fill="{WHITE}" {S}/>'
            + _t(title, 0, -148, 96, BRICK) + _t(sub, 0, -276, 28, MUSTARD)
            + f'<rect x="-30" y="-20" width="60" height="260" fill="{INK2}" {S}/>')


def signboard(text, w=None, color=WHITE, ink=INK, size=48):
    w = w or (len(text) * size * 0.66 + 60)
    return f'<rect x="{-w / 2}" y="-50" width="{w}" height="100" rx="12" fill="{color}" {S}/>' + _t(text, 0, size * 0.36, size, ink)


def folder(label="", color=MUSTARD):
    return (f'<path d="M-90 -120 L-20 -120 L0 -100 L90 -100 L90 0 L-90 0 Z" fill="{color}" {S} stroke-width="5"/>'
            f'<rect x="-80" y="-90" width="160" height="80" rx="4" fill="{WHITE}" {S} stroke-width="3"/>' + (_t(label, 0, -38, 28, INK) if label else ""))


def stopwatch(r=120):
    return (f'<rect x="-22" y="{-r - 50}" width="44" height="34" rx="6" fill="{INK2}" {S} stroke-width="4"/>'
            f'<circle r="{r}" fill="{WHITE}" {S} stroke-width="10"/>'
            + "".join(f'<line x1="{math.cos(math.radians(a)) * r * .8:.0f}" y1="{math.sin(math.radians(a)) * r * .8:.0f}" x2="{math.cos(math.radians(a)) * r * .92:.0f}" y2="{math.sin(math.radians(a)) * r * .92:.0f}" {S} stroke-width="4"/>' for a in range(0, 360, 30))
            + f'<g class="hand"><line x1="0" y1="0" x2="0" y2="{-r * .75:.0f}" stroke="{BRICK}" stroke-width="8" stroke-linecap="round"/></g><circle r="10" fill="{INK}"/>')


def chain_ball(label="€5.8bn"):
    links = "".join(f'<ellipse cx="{-260 + k * 52}" cy="0" rx="30" ry="16" fill="none" {S} stroke-width="9"/>' for k in range(5))
    return links + f'<circle cx="60" cy="40" r="120" fill="#3B4650" {S}/>' + _t(label, 60, 60, 56, WHITE)


def crack_coins():
    return "".join(f'<g transform="translate({x} {y})">{p.euro_coin(26)}</g>' for x, y in ((0, 0), (30, 60), (-20, 120), (10, 190)))


def shopwindow(items_svg="", label="TRANSFER MARKET"):
    return (f'<rect x="-520" y="-640" width="1040" height="640" fill="#E3D3B5" {S}/>'
            f'<rect x="-460" y="-520" width="920" height="420" rx="8" fill="#DCEBEA" {S}/>{items_svg}'
            f'<rect x="-380" y="-610" width="760" height="70" rx="10" fill="{INK2}" {S}/>' + _t(label, 0, -562, 44, WHITE))


def price_tag(text="€€€", color=MUSTARD):
    return (f'<path d="M-70 -34 L50 -34 L90 0 L50 34 L-70 34 Z" fill="{color}" {S} stroke-width="4"/><circle cx="52" cy="0" r="7" fill="{WHITE}" {S} stroke-width="3"/>'
            + _t(text, -14, 13, 36, INK))


def card_player(color, number=""):
    return (f'<rect x="-70" y="-100" width="140" height="200" rx="12" fill="{WHITE}" {S} stroke-width="5"/>'
            f'<circle cx="0" cy="-30" r="34" fill="{FACE_}" {S} stroke-width="4"/><path d="M-50 60 Q0 0 50 60 Z" fill="{color}" {S} stroke-width="4"/>'
            + (_t(number, 0, 88, 26, INK) if number else ""))


FACE_ = "#FBF5E6"


def euro_sign_rain(n=14, seed=1):
    import random
    r = random.Random(seed)
    return [(r.uniform(150, 1770), r.uniform(-500, -60), r.uniform(.6, 1.1)) for _ in range(n)]


def pyramid(levels=("SERIE A", "SERIE B", "SERIE C"), lit=(0, 1, 2)):
    out = []
    for k, lb in enumerate(levels):
        w = 520 + k * 300
        y = -(len(levels) - k) * 150
        col = MUSTARD if k in lit else "#E6DBBE"
        size = min(48, 0.85 * (w - 116) / (0.64 * max(1, len(lb))))     # the label fits its tier (the top tier is narrow)
        out.append(f'<path d="M{-w / 2} {y + 150} L{w / 2} {y + 150} L{w / 2 - 150} {y} L{-w / 2 + 150} {y} Z" fill="{col}" {S}/>' + _t(lb, 0, y + 75 + size * 0.36, round(size), INK))
    return "".join(out)


def path_steps(labels=("ACADEMY", "UNDER-23", "FIRST TEAM")):
    out = []
    for k, lb in enumerate(labels):
        x, y = -520 + k * 520, -k * 170
        out.append(f'<rect x="{x - 220}" y="{y - 120}" width="440" height="120" rx="12" fill="{[CREAM, MUSTARD, MONEY][k]}" {S}/>' + _t(lb, x, y - 46, 46, INK))
    return "".join(out)


def flag_tr(w=180, h=120):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#E30A17" {S} stroke-width="4"/>'
            f'<circle cx="{-w * .08:.0f}" cy="0" r="{h * .3:.0f}" fill="{WHITE}"/><circle cx="{-w * .02:.0f}" cy="0" r="{h * .24:.0f}" fill="#E30A17"/>'
            f'<path d="M{w * .14:.0f} 0 l{-w * .1:.0f} {h * .07:.0f} l{w * .04:.0f} {-h * .12:.0f} l{w * .03:.0f} {h * .12:.0f} l{-w * .1:.0f} {-h * .07:.0f} z" fill="{WHITE}"/>')


def flag_it(w=180, h=120):
    return p.flag(("#3E8E5A", WHITE, "#C0453C"), w, h)


def flag_fr(w=180, h=120):
    return p.flag(("#22385E", WHITE, "#C0453C"), w, h)


def flag_es(w=180, h=120):
    return p.flag(("#C8202F", "#F3C25B", "#C8202F"), w, h, vertical=False)


def flag_us(w=180, h=120):
    stripes = "".join(f'<rect x="{-w / 2}" y="{-h / 2 + k * h / 7:.1f}" width="{w}" height="{h / 14 + .5:.1f}" fill="#C0453C"/>' for k in range(7))
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{WHITE}"/>{stripes}'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w * .42:.0f}" height="{h * .54:.0f}" fill="#22385E"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="none" {S} stroke-width="4"/>')


def flag_en(w=180, h=120):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{WHITE}" {S} stroke-width="4"/>'
            f'<rect x="{-w * .07:.0f}" y="{-h / 2}" width="{w * .14:.0f}" height="{h}" fill="#C8102E"/>'
            f'<rect x="{-w / 2}" y="{-h * .1:.0f}" width="{w}" height="{h * .2:.0f}" fill="#C8102E"/>')


def flag_sa(w=180, h=120):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#1F7A45" {S} stroke-width="4"/>' + _t("…", 0, 10, 40, WHITE)


def flag_id(w=180, h=120):
    return p.flag(("#C8202F", WHITE), w, h, vertical=False)


def flag_de(w=180, h=120):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h / 3:.1f}" fill="#22282C"/>'
            f'<rect x="{-w / 2}" y="{-h / 6:.1f}" width="{w}" height="{h / 3:.1f}" fill="#C8202F"/>'
            f'<rect x="{-w / 2}" y="{h / 6:.1f}" width="{w}" height="{h / 3:.1f}" fill="#F2C511"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="none" {S} stroke-width="4"/>')
