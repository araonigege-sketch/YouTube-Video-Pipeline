"""Sets and staging pieces: the places our story happens in. Same line style as props.py (teal outline,
flat fills), drawn full-frame (1920×1080) unless a function says otherwise. Characters stand or sit inside
them; a `front` layer (table tops, sofa fronts, podiums) is returned separately where a character must be
partly hidden, so the scene can stack: back set → characters → front."""
from __future__ import annotations

import math

from channels.paper_explainer import props as p
from channels.paper_explainer.rig import data_uri

INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD = p.INK, p.INK2, p.CREAM, p.MUSTARD, p.MONEY, p.BRICK, p.SKY, p.WOOD
S = p.S
WALL = "#E9DFC4"
WALL2 = "#DCCFAE"
FLOOR = "#CDBE98"
WHITE = "#FFFDF7"
NIGHT = "#2C4A5A"


def _t(*a, **k):
    return p._t(*a, **k)


USED: dict = {}     # build-relative path -> source file; the composer copies these into build/assets/img


def _aspect(path) -> float:
    import re
    from pathlib import Path
    path = Path(path)
    if path.suffix.lower() == ".svg":
        t = path.read_text(errors="ignore")[:4000]
        m = re.search(r'viewBox="\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)', t)
        if m:
            return float(m.group(3)) / float(m.group(4))
        w = re.search(r'\swidth="([\d.]+)', t)
        h = re.search(r'\sheight="([\d.]+)', t)
        return float(w.group(1)) / float(h.group(1)) if w and h else 1.0
    from PIL import Image
    im = Image.open(path)
    return im.width / im.height


def logo(path, x, y, h, w=None):
    """A logo image centred on (x, y), h tall (aspect kept). Referenced as a build asset (copied by the composer)."""
    from pathlib import Path
    path = Path(path)
    if path.with_suffix(".png").exists() and path.suffix == ".svg" and path.parent.name == "logos":
        path = path.with_suffix(".png")
    w = w or h * _aspect(path)
    rel = f"assets/img/logo_{path.parent.name}_{path.name}"
    USED[rel] = path
    return f'<image href="{rel}" x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w:.0f}" height="{h:.0f}"/>'


# ------------------------------------------------------------------ skyline
def milan_skyline(x0, y_base, w, color=INK2, sky=None):
    """A recognisable Milan skyline strip: Duomo spires, Torre Velasca, Pirelli tower, Unicredit spire."""
    k = w / 1000
    parts = []
    if sky:
        parts.append(f'<rect x="{x0}" y="{y_base - 420 * k}" width="{w}" height="{420 * k}" fill="{sky}"/>')
    g = []
    # generic blocks
    for i, (bx, bw, bh) in enumerate(((0, 90, 120), (80, 70, 160), (420, 110, 140), (600, 80, 110), (880, 120, 150))):
        g.append(f'<rect x="{bx}" y="{-bh}" width="{bw}" height="{bh}"/>')
    # Torre Velasca (mushroom top)
    g.append('<path d="M170 0 L170 -230 L160 -250 L160 -300 L240 -300 L240 -250 L230 -230 L230 0 Z"/>')
    # Duomo
    g.append('<path d="M280 0 L280 -120 L330 -150 L380 -120 L380 0 Z"/>')
    for sx, sh in ((285, 175), (300, 200), (315, 185), (330, 250), (345, 185), (360, 200), (375, 175)):
        g.append(f'<path d="M{sx - 4} -120 L{sx} {-sh} L{sx + 4} -120 Z"/>')
    # Pirelli tower (slim tapering slab)
    g.append('<path d="M520 0 L515 -330 L565 -330 L560 0 Z"/>')
    # Unicredit tower with spire
    g.append('<path d="M700 0 L700 -280 Q760 -330 800 -360 L800 0 Z"/><line x1="790" y1="-360" x2="790" y2="-430" stroke-width="6"/>')
    parts.append(f'<g transform="translate({x0} {y_base}) scale({k})" fill="{color}" stroke="{color}">{"".join(g)}</g>')
    return "".join(parts)


# ------------------------------------------------------------------ boardroom
def boardroom(screen: str = "", skyline=True, night=False):
    """Back wall, a big window onto Milan, a wall screen (content drawn into a 520×300 box centred at 1320,330).
    Returns (back, front): front is the long table, to stack after seated characters."""
    sky = "#BFD6DA" if not night else NIGHT
    back = [f'<rect x="0" y="0" width="1920" height="1080" fill="{WALL}"/>',
            # wainscot and floor
            f'<rect x="0" y="760" width="1920" height="320" fill="{FLOOR}"/>',
            f'<line x1="0" y1="760" x2="1920" y2="760" {S} stroke-width="5"/>',
            # window
            f'<rect x="120" y="120" width="760" height="520" rx="8" fill="{sky}" {S}/>',
            milan_skyline(150, 640, 700, "#8FB1B2" if not night else "#4E7183"),
            f'<line x1="500" y1="120" x2="500" y2="640" {S}/><line x1="120" y1="380" x2="880" y2="380" {S} stroke-width="5"/>',
            f'<rect x="100" y="630" width="800" height="24" rx="6" fill="{WALL2}" {S} stroke-width="5"/>',
            # wall screen
            f'<rect x="1040" y="160" width="560" height="340" rx="16" fill="#22282C" {S}/>',
            f'<rect x="1060" y="180" width="520" height="300" rx="8" fill="{CREAM}"/>',
            f'<g transform="translate(1320 330)">{screen}</g>',
            # plant
            f'<path d="M1750 760 L1730 660 L1830 660 L1810 760 Z" fill="{WOOD}" {S}/>'
            + "".join(f'<path d="M1780 660 q {dx} -80 {dx * 2} -150" fill="none" stroke="{MONEY}" stroke-width="16" stroke-linecap="round"/>' for dx in (-40, -10, 25, 45)),
            ]
    front = (f'<rect x="330" y="720" width="1260" height="380" fill="#86593A" {S}/>'
             + "".join(f'<rect x="{x}" y="760" width="250" height="300" rx="8" fill="none" stroke="#6E4930" stroke-width="5"/>' for x in (380, 680, 990, 1290))
             + f'<rect x="300" y="700" width="1320" height="44" rx="12" fill="{WOOD}" {S}/>'
             f'<rect x="300" y="700" width="1320" height="14" rx="7" fill="#B5845A"/>')
    return "".join(back), front


def chair_back(x, y, color="#3B4650"):
    return f'<rect x="{x - 70}" y="{y}" width="140" height="190" rx="30" fill="{color}" {S}/>'


def paper_stack(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="-60" y="-14" width="120" height="16" rx="3" fill="{WHITE}" {S} stroke-width="4"/>'
            f'<rect x="-56" y="-26" width="112" height="14" rx="3" fill="{WHITE}" {S} stroke-width="4"/></g>')


# ------------------------------------------------------------------ street
def signpost(x, ground, arrows):
    """A street signpost; arrows = [(text, direction ±1, color), ...] top to bottom."""
    out = [f'<rect x="{x - 9}" y="{ground - 560}" width="18" height="560" rx="6" fill="{INK2}" {S}/>']
    for k, (txt, d, col) in enumerate(arrows):
        y = ground - 520 + k * 110
        w = 26 * len(txt) + 90
        if d > 0:
            path = f"M{x - 20} {y} L{x + w - 40} {y} L{x + w} {y + 40} L{x + w - 40} {y + 80} L{x - 20} {y + 80} Z"
            tx = x + (w - 40) / 2
        else:
            path = f"M{x + 20} {y} L{x - w + 40} {y} L{x - w} {y + 40} L{x - w + 40} {y + 80} L{x + 20} {y + 80} Z"
            tx = x - (w - 40) / 2
        out.append(f'<g class="arrow"><path d="{path}" fill="{col}" {S}/>' + _t(txt, tx, y + 56, 44, WHITE) + '</g>')
    return out


def street(night=False):
    sky = "#CFE0DC" if not night else NIGHT
    return (f'<rect x="0" y="0" width="1920" height="1080" fill="{sky}"/>'
            + milan_skyline(-40, 860, 2000, "#A9C3BF")
            + f'<rect x="0" y="860" width="1920" height="220" fill="#BDB08E"/>'
            f'<rect x="0" y="860" width="1920" height="26" fill="#A99C78"/>'
            f'<line x1="0" y1="860" x2="1920" y2="860" {S} stroke-width="5"/>')


# ------------------------------------------------------------------ stadium & pitch
def pitch_scene(stands=True, night=False, banner=None):
    """Low-angle view from the pitch: grass foreground, a stand with crowd dots, floodlights."""
    sky = "#BFD6DA" if not night else NIGHT
    out = [f'<rect x="0" y="0" width="1920" height="1080" fill="{sky}"/>']
    if stands:
        out.append(f'<path d="M-20 620 L-20 260 Q960 150 1940 260 L1940 620 Z" fill="{WALL2}" {S}/>')
        cols = (BRICK, MUSTARD, SKY, MONEY, INK2, CREAM)
        dots = []
        for row in range(6):
            for j in range(48):
                x = 20 + j * 40 + (row % 2) * 20
                y = 300 + row * 48 - 40 * math.cos((x - 960) / 1200)
                dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{cols[(j * 5 + row * 7) % 6]}"/>')
        out.append("".join(dots))
        out.append(f'<path d="M-20 260 Q960 150 1940 260" fill="none" {S} stroke-width="8"/>')
        out.append(f'<rect x="-20" y="600" width="1960" height="40" fill="{INK2}" {S} stroke-width="5"/>')
        if banner:
            out.append(banner)
        for lx in (160, 1760):
            out.append(f'<line x1="{lx}" y1="260" x2="{lx}" y2="40" {S} stroke-width="10"/>'
                       f'<rect x="{lx - 70}" y="10" width="140" height="60" rx="8" fill="{MUSTARD}" {S}/>')
    out.append(f'<rect x="0" y="640" width="1920" height="440" fill="#6FA36A"/>')
    out.append("".join(f'<rect x="{k * 240}" y="640" width="120" height="440" fill="#679B62"/>' for k in range(9)))
    out.append(f'<path d="M0 900 Q960 860 1920 900" fill="none" stroke="{WHITE}" stroke-width="6" opacity=".8"/>')
    return "".join(out)


def scoreboard(lines, w=760, h=260, id_=None):
    """A stadium scoreboard: dark panel, amber dot-matrix-ish lines (list of str)."""
    out = [f'<rect x="{-w / 2 + 12}" y="{-h / 2 + 14}" width="{w}" height="{h}" rx="16" fill="{INK}" opacity=".18"/>',
           f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="16" fill="#22282C" {S} stroke-width="8"/>',
           f'<line x1="{-w / 4}" y1="{h / 2}" x2="{-w / 4}" y2="{h / 2 + 140}" {S} stroke-width="14"/>'
           f'<line x1="{w / 4}" y1="{h / 2}" x2="{w / 4}" y2="{h / 2 + 140}" {S} stroke-width="14"/>']
    n = len(lines)
    for k, ln in enumerate(lines):
        y = -h / 2 + (k + 1) * h / (n + 1) + 22
        out.append(_t(ln, 0, y, 64 if n < 3 else 52, MUSTARD))
    return "".join(out)


def gate(sign="CLOSED", sub=""):
    """A stadium entrance gate with a sign hung across it (drawn around its own origin, bottom centre)."""
    bars = "".join(f'<line x1="{x}" y1="-380" x2="{x}" y2="0" {S} stroke-width="8"/>' for x in range(-230, 240, 46))
    return (p.shadow(320, 16, 4) +
            f'<rect x="-320" y="-520" width="90" height="520" fill="{WALL2}" {S}/><rect x="230" y="-520" width="90" height="520" fill="{WALL2}" {S}/>'
            f'<path d="M-330 -520 Q0 -600 330 -520 L330 -480 Q0 -560 -330 -480 Z" fill="{INK2}" {S}/>'
            f'<rect x="-240" y="-390" width="480" height="20" fill="{INK2}" {S} stroke-width="4"/>{bars}'
            f'<line x1="-150" y1="-380" x2="-110" y2="-300" {S} stroke-width="4"/><line x1="150" y1="-380" x2="110" y2="-300" {S} stroke-width="4"/>'
            f'<g class="sign" transform="rotate(-3)"><rect x="-170" y="-310" width="340" height="120" rx="10" fill="{WHITE}" {S}/>'
            + _t(sign, 0, -245, 60, BRICK) + (_t(sub, 0, -206, 28, INK) if sub else "") + '</g>')


def crane(h=620):
    lat = "".join(f'<path d="M-18 {-y} L18 {-y - 40} M18 {-y} L-18 {-y - 40}" stroke="{INK}" stroke-width="3"/>' for y in range(0, h, 40))
    return (f'<rect x="-22" y="{-h}" width="44" height="{h}" fill="none" {S} stroke-width="5"/>{lat}'
            f'<path d="M-120 {-h} L420 {-h} L420 {-h - 26} L-120 {-h - 26} Z" fill="{MUSTARD}" {S}/>'
            f'<rect x="-150" y="{-h - 10}" width="70" height="60" fill="{INK2}" {S}/>'
            f'<line x1="360" y1="{-h}" x2="360" y2="{-h + 220}" {S} stroke-width="3"/>'
            f'<path d="M346 {-h + 220} q14 22 28 0" fill="none" {S} stroke-width="5"/>')


# ------------------------------------------------------------------ homes (living-room vignettes)
def living_room(city, wall="#D9CBAA", tv_content="", night=False):
    """A 600×420 framed vignette (origin top-left): wall, window, TV on a stand at right. A viewer is
    composed by the scene on a sofa (sofa front returned separately)."""
    win = "#2C4A5A" if night else "#BFD6DA"
    back = (f'<rect x="0" y="0" width="600" height="420" fill="{wall}"/>'
            f'<rect x="40" y="50" width="150" height="150" rx="6" fill="{win}" {S} stroke-width="5"/>'
            f'<line x1="115" y1="50" x2="115" y2="200" {S} stroke-width="4"/><line x1="40" y1="125" x2="190" y2="125" {S} stroke-width="4"/>'
            f'<rect x="0" y="330" width="600" height="90" fill="#BBA97F"/>'
            f'<rect x="400" y="300" width="170" height="40" rx="6" fill="{WOOD}" {S} stroke-width="5"/>'
            f'<g transform="translate(485 230)">{p.tv(190, 120, "#6FA36A", tv_content)}</g>')
    front = (f'<rect x="20" y="300" width="300" height="120" rx="26" fill="{BRICK}" {S} stroke-width="5"/>'
             f'<rect x="20" y="345" width="300" height="75" rx="20" fill="#A94D44" {S} stroke-width="5"/>')
    label = (f'<rect x="16" y="16" width="{24 * len(city) + 40}" height="54" rx="12" fill="{INK}"/>' + _t(city, 36 + 12 * len(city), 56, 36, WHITE))
    frame = f'<rect x="0" y="0" width="600" height="420" rx="4" fill="none" stroke="{INK}" stroke-width="10"/>'
    return back, front, label + frame


# ------------------------------------------------------------------ money & documents
def cheque(payee="LEGA SERIE A", w=1100, h=440, memo="OFFER · ~10% of the international rights company", header="US INVESTMENT FIRM", cur="€"):
    """A cheque on the table; the amount box is left empty for the pencil to write in (at 160, -10 local)."""
    return (f'<rect x="{-w / 2 + 14}" y="{-h / 2 + 16}" width="{w}" height="{h}" rx="16" fill="{INK}" opacity=".16"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="16" fill="#EEF3E4" {S}/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="70" rx="16" fill="{MONEY}" {S}/>'
            + _t(header, -w / 2 + 40, -h / 2 + 48, 30, WHITE, anchor="start", w=800)
            + _t("PAY TO", -w / 2 + 40, -h / 2 + 150, 30, INK2, anchor="start", w=800)
            + _t(payee, -w / 2 + 170, -h / 2 + 152, 44, INK, anchor="start")
            + f'<line x1="{-w / 2 + 165}" y1="{-h / 2 + 166}" x2="{w / 2 - 330}" y2="{-h / 2 + 166}" stroke="{INK2}" stroke-width="3"/>'
            + f'<rect x="{w / 2 - 330}" y="{-h / 2 + 100}" width="290" height="80" rx="10" fill="{WHITE}" {S} stroke-width="4"/>'
            + _t(cur, w / 2 - 305, -h / 2 + 156, 44, INK2, anchor="start")
            + _t("AMOUNT", -w / 2 + 40, 40, 30, INK2, anchor="start", w=800)
            + f'<line x1="{-w / 2 + 170}" y1="54" x2="{w / 2 - 60}" y2="54" stroke="{INK2}" stroke-width="3"/>'
            + _t("MEMO", -w / 2 + 40, h / 2 - 50, 26, INK2, anchor="start", w=800)
            + _t(memo, -w / 2 + 140, h / 2 - 50, 28, INK2, anchor="start", w=700)
            + f'<line x1="{w / 2 - 360}" y1="{h / 2 - 60}" x2="{w / 2 - 60}" y2="{h / 2 - 60}" stroke="{INK2}" stroke-width="3"/>')


def satellite_truck():
    return (p.shadow(260, 14, 6) +
            f'<rect x="-250" y="-190" width="380" height="160" rx="12" fill="{WHITE}" {S}/>'
            f'<path d="M130 -150 L210 -150 L250 -90 L250 -30 L130 -30 Z" fill="{WHITE}" {S}/>'
            f'<path d="M145 -138 L200 -138 L230 -96 L145 -96 Z" fill="#BFD6DA" {S} stroke-width="4"/>'
            f'<rect x="-250" y="-120" width="380" height="22" fill="{BRICK}"/>'
            + "".join(f'<g transform="translate({x} -28)"><circle r="34" fill="#22282C" {S} stroke-width="4"/><circle r="12" fill="{CREAM}"/></g>' for x in (-160, 170))
            + f'<line x1="-60" y1="-190" x2="-60" y2="-250" {S} stroke-width="10"/>'
            f'<g transform="translate(-60 -270) rotate(-30)"><path d="M-80 0 A80 50 0 0 0 80 0 Z" fill="{CREAM}" {S}/>'
            f'<line x1="0" y1="0" x2="0" y2="-50" {S} stroke-width="5"/><circle cx="0" cy="-54" r="8" fill="{BRICK}"/></g>')


def signal_arcs(n=3, r0=40, gap=34, color=MUSTARD, id_=None):
    return "".join(f'<path class="sig{k}" d="M{-r0 - k * gap} 0 A{r0 + k * gap} {r0 + k * gap} 0 0 1 {r0 + k * gap} 0" fill="none" '
                   f'stroke="{color}" stroke-width="10" stroke-linecap="round"/>' for k in range(n))


# ------------------------------------------------------------------ press conference
def press_wall(logos_list, w=1920, h=700):
    """A step-and-repeat backdrop with the given logo paths tiled."""
    out = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{WHITE}"/>']
    k = 0
    for row in range(5):
        for col in range(9):
            x = 110 + col * 220 + (row % 2) * 110
            y = 80 + row * 140
            out.append(f'<g opacity=".42">{logo(logos_list[k % len(logos_list)], x, y, 74)}</g>')
            k += 1
    out.append(f'<line x1="0" y1="{h}" x2="{w}" y2="{h}" {S} stroke-width="5"/>')
    return "".join(out)


def podium(logo_path=None):
    return (f'<path d="M-160 -300 L160 -300 L130 0 L-130 0 Z" fill="#2E4766" {S}/>'
            f'<rect x="-180" y="-330" width="360" height="40" rx="8" fill="#3B5A80" {S}/>'
            + (logo(logo_path, 0, -170, 120) if logo_path else "")
            + f'<path d="M-30 -330 q -10 -60 10 -110" fill="none" {S} stroke-width="5"/><circle cx="-20" cy="-445" r="12" fill="#22282C"/>'
            f'<path d="M30 -330 q 10 -60 -10 -110" fill="none" {S} stroke-width="5"/><circle cx="20" cy="-445" r="12" fill="#22282C"/>')


def easel_cover(w=640, h=420, color=BRICK, id_="cover"):
    """A cloth draped over an easel board (the reveal pulls it off)."""
    return (f'<g id="{id_}"><path d="M{-w / 2 - 20} {-h / 2 - 20} Q0 {-h / 2 - 60} {w / 2 + 20} {-h / 2 - 20} L{w / 2 + 40} {h / 2 + 30} '
            f'Q{w / 4} {h / 2 + 10} 0 {h / 2 + 40} Q{-w / 4} {h / 2 + 10} {-w / 2 - 40} {h / 2 + 30} Z" fill="{color}" {S}/>'
            + "".join(f'<path d="M{x} {-h / 2 - 30} q {10 if x < 0 else -10} {h / 2} 0 {h}" fill="none" stroke="#A94D44" stroke-width="6"/>' for x in (-180, -60, 70, 190))
            + '</g>')


def easel_legs(h=420):
    return (f'<path d="M-200 {h / 2} L-260 {h / 2 + 330} M200 {h / 2} L260 {h / 2 + 330} M0 {h / 2} L0 {h / 2 + 300}" '
            f'{S} stroke-width="16"/>')


def camera_crowd(n=4, x0=120, gap=420, y=1080):
    """Press photographers' cameras raised at the bottom edge (heads and cameras)."""
    out = []
    for k in range(n):
        x = x0 + k * gap
        out.append(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="120" ry="90" fill="#3B4650" {S}/>'
                   f'<circle cx="0" cy="-90" r="58" fill="#22282C" {S}/>'
                   f'<g transform="translate({60 if k % 2 else -60} -150) rotate({-8 if k % 2 else 8})"><rect x="-58" y="-36" width="116" height="72" rx="10" fill="#22282C" {S} stroke-width="4"/>'
                   f'<circle cx="0" cy="0" r="22" fill="{INK2}" {S} stroke-width="4"/><rect x="-46" y="-52" width="34" height="18" rx="4" fill="#22282C" {S} stroke-width="3"/>'
                   f'<g class="flash" opacity="0"><circle cx="-30" cy="-44" r="70" fill="{WHITE}" opacity=".85"/>'
                   + "".join(f'<line x1="-30" y1="-44" x2="{-30 + 120 * math.cos(math.radians(a)):.0f}" y2="{-44 + 120 * math.sin(math.radians(a)):.0f}" stroke="{WHITE}" stroke-width="8" stroke-linecap="round"/>' for a in range(0, 360, 45))
                   + '</g></g></g>')
    return "".join(out)


# ------------------------------------------------------------------ walls
def brick_wall(color="#B9785F"):
    rows = []
    for r in range(0, 1080, 60):
        off = 0 if (r // 60) % 2 else 60
        for x in range(-120 + off, 1920, 120):
            rows.append(f'<rect x="{x + 3}" y="{r + 3}" width="114" height="54" rx="4" fill="{color}"/>')
    return f'<rect x="0" y="0" width="1920" height="1080" fill="#9E6450"/>{"".join(rows)}'


# ------------------------------------------------------------------ the pencil (CineCode dataviz grammar)
def pencil():
    """Red–blue editing pencil, tip at the origin, body up and to the right."""
    return ('<g transform="rotate(-38)">'
            f'<path d="M0 0 L-12 -40 L12 -40 Z" fill="#E7C9A0" {S} stroke-width="4"/>'
            f'<path d="M-4 -12 L0 0 L4 -12 Z" fill="#3A3F44"/>'
            f'<rect x="-14" y="-260" width="28" height="220" fill="{BRICK}" {S} stroke-width="4"/>'
            f'<rect x="-14" y="-400" width="28" height="140" fill="#3D6C9A" {S} stroke-width="4"/>'
            f'<line x1="0" y1="-400" x2="0" y2="-40" stroke="#000" stroke-width="2" opacity=".15"/></g>')
