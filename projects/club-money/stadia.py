"""Ep. 11's own sets and props: the stadiums themselves (Tottenham, the Bernabéu, the Camp Nou, Everton, San Siro), the sliding
pitch, a concert, a street in Madrid, a hospitality lounge, a roof walk, and props no earlier film has used."""
from bench import *
import places as PL

LILY, SPN = "#FBFAF4", "#1B2A55"                # Tottenham white and navy
BLAU, GRANA = "#1F4E96", "#9C2340"              # Barcelona
ROYAL = "#1F4FA3"                               # Everton
STEEL, STEEL2, GLASS = "#C9D2D6", "#AEBBC1", "#A9CBD3"
TURF, TURF2 = "#6FA36A", "#679B62"              # grass
ART, ART2 = "#8CBF7C", "#83B674"                # the artificial surface
DUSK = "#E8C9A8"


def path(d, fill="none", sw=5, op=None, stroke=None):
    st = (f'stroke="{stroke}" stroke-linecap="round" stroke-linejoin="round"' if stroke else p.S) + f' stroke-width="{sw}"' if sw else ""
    return f'<path d="{d}" fill="{fill}" {st}' + (f' opacity="{op}"' if op else "") + "/>"


def line(x0, y0, x1, y1, col=INK, w=4, op=None):
    return f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' opacity="{op}"' if op else "") + "/>"


def g(inner, x=0, y=0, s=1.0, r=0):
    return f'<g transform="translate({x} {y})' + (f" rotate({r})" if r else "") + (f" scale({s})" if s != 1 else "") + f'">{inner}</g>'


# ---------------------------------------------------------------- the stadiums (origin = pavement centre, about 1,300 wide)
def cockerel(s=1.0):
    """The golden cockerel on its ball (origin = the foot of the ball)."""
    return g(line(0, 0, 0, -20, INK, 8) + f'<circle cy="-48" r="30" fill="{GOLD}" {p.S} stroke-width="5"/>'
             + path("M-10 -78 L-8 -104 Q-52 -112 -60 -168 Q-40 -150 -22 -150 Q0 -150 14 -176 Q10 -206 34 -210 L60 -194 L42 -186 Q44 -130 14 -106 L12 -78 Z", GOLD)
             + path("M18 -206 q2 -18 12 -8 q6 -14 14 2", RED, 4), s=s)


def spurs(s=1.0, night=False, crest_=True):
    """Tottenham Hotspur Stadium from the High Road: the silver skin, the glass front of the South Stand, the cockerel."""
    sk, gl = ("#5A6B78", "#E9C97A") if night else (STEEL, GLASS)
    o = path("M-650 0 L-700 -240 Q-672 -352 -430 -392 Q0 -446 430 -392 Q672 -352 700 -240 L650 0 Z", sk, 6)
    o += "".join(path(f"M{x * .93:.0f} 0 L{x} {-240 - 0:.0f} Q{x * .96:.0f} {-330 - 60 * (1 - abs(x) / 700):.0f} {x * .8:.0f} {-372 - 46 * (1 - (x / 700) ** 2):.0f}", sw=3, op=.35) for x in range(-640, 641, 64) if abs(x) > 370)
    o += path("M-340 0 L-366 -296 Q0 -352 366 -296 L340 0 Z", gl, 6)
    o += "".join(line(k * 62, 0, k * 66, -318 + abs(k) * 5, INK, 3, .5) for k in range(-5, 6)) + "".join(path(f"M{-340 - y * .088:.0f} {-y} Q0 {-y - y * .19:.0f} {340 + y * .088:.0f} {-y}", sw=3, op=.5) for y in (74, 148, 222))
    o += path("M-700 -240 Q-672 -352 -430 -392 Q0 -446 430 -392 Q672 -352 700 -240 Q660 -300 420 -338 Q0 -386 -420 -338 Q-660 -300 -700 -240 Z", "#7D8D96" if night else LILY, 6)
    o += g(cockerel(.9), 0, -416)
    if crest_:
        o += f'<circle cy="-190" r="76" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("spurs", 0, -190, 116)
    return g(o + "".join(rect(x - 34, -84, 68, 84, INK2 if not night else "#3B4650", 4, 4) for x in (-560, -470, 470, 560)), s=s)


def bernabeu(s=1.0, night=False, roof=True):
    """The rebuilt Bernabéu: a smooth skin of steel ribbons."""
    a, b = ("#62717C", "#85949D") if night else ("#BFC9CE", "#DDE3E5")
    body = "M-690 -40 Q-716 -200 -690 -330 Q-676 -392 -590 -404 Q0 -440 590 -404 Q676 -392 690 -330 Q716 -200 690 -40 Q680 0 620 0 H-620 Q-680 0 -690 -40 Z"
    o = path(body, a, 6)
    for k in range(9):
        y = -56 - k * 38
        o += path(f"M{-694 - 8 * math.sin(k / 8 * math.pi):.0f} {y} Q-340 {y - 34 + 10 * (k % 3)} 0 {y + 8 - 7 * (k % 2)} T{694 + 8 * math.sin(k / 8 * math.pi):.0f} {y}", stroke=b, sw=14)
    o += path(body, "none", 6)
    o += "".join(rect(x - 30, -66, 60, 66, "#E9C97A" if night else INK2, 4, 4) for x in range(-540, 541, 180))
    if roof:
        o += path("M-470 -416 Q0 -500 470 -416 Q0 -450 -470 -416 Z", "#DDE3E5", 5)
    return g(o + f'<circle cy="-230" r="70" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("realmadrid", 0, -230, 104), s=s)


def _tiers(rx, ry, n=5, cols=(BLAU, GRANA), full=1.0):
    return "".join(f'<ellipse cy="{k * 9}" rx="{rx - k * 44}" ry="{ry - k * 17}" fill="{cols[k % len(cols)]}" {p.S} stroke-width="3" opacity="{full}"/>' for k in range(n))


def campnou(s=1.0, works=True, roof=False, crest_=True):
    """The Camp Nou seen from slightly above: the open bowl, its ribs, and (works) the third tier still going up."""
    o = path("M-660 -250 L-610 0 H610 L660 -250 Z", "#E2D6BB", 6)
    o += "".join(line(x, -226 + abs(x) * .0, x * .93, -4, INK, 4, .45) for x in range(-600, 601, 60)) + path("M-638 -130 Q0 -70 638 -130", sw=4, op=.5)
    o += f'<ellipse cy="-250" rx="660" ry="128" fill="#EFE6CF" {p.S} stroke-width="6"/>' + g(_tiers(610, 108, 5), 0, -250) + f'<ellipse cy="-206" rx="392" ry="33" fill="{TURF}" {p.S} stroke-width="4"/>'
    if works:
        o += "".join(line(x, -250 - 110 * math.sqrt(max(0, 1 - (x / 650) ** 2)), x, -330 - 110 * math.sqrt(max(0, 1 - (x / 650) ** 2)), "#8A7A66", 8) for x in range(-560, 561, 80))
        o += path("M-570 -388 Q0 -500 570 -388", stroke="#8A7A66", sw=8)
    if roof:
        o += path("M-690 -300 Q-640 -470 0 -486 Q640 -470 690 -300 Q560 -410 0 -420 Q-560 -410 -690 -300 Z", LILY, 6)
    if crest_:
        o += f'<circle cy="-72" r="62" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("barcelona", 0, -72, 92)
    return g(o, s=s)


def tower_crane(h=700, s=1.0, face=1):
    return f'<g transform="scale({s * face} {s})">' + PL.crane(0, 0, h) + "</g>"


def everton(s=1.0, night=False):
    """Everton's new ground on the dock: a brick base with its lattice, a barrel of dark steel and glass on top."""
    st, br = ("#4A5A66", "#8A5A4C") if night else ("#8CA0AC", "#C98A74")
    o = path("M-640 -190 Q-660 -330 -470 -380 Q0 -440 470 -380 Q660 -330 640 -190 Z", st, 6)
    o += "".join(path(f"M{x} -190 Q{x * 1.03:.0f} -310 {x * .86:.0f} {-372 - 30 * (1 - (x / 640) ** 2):.0f}", sw=3, op=.45) for x in range(-560, 561, 80))
    o += path("M-640 -190 Q-652 -262 -606 -310 H606 Q652 -262 640 -190 Z", GLASS if not night else "#E9C97A", 4, .55)
    o += rect(-660, -196, 1320, 196, br, 6)
    o += "".join(path(f"M{x} 0 L{x + 55} -98 L{x + 110} 0 M{x} -196 L{x + 55} -98 L{x + 110} -196", sw=4, op=.4) for x in range(-660, 660, 110))
    return g(o + f'<circle cy="-98" r="72" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("everton", 0, -98, 100), s=s)


def sansiro(s=1.0):
    """San Siro: the ramps winding round it, the concrete towers, the red beams of the roof."""
    o = "".join(rect(x - 26, -500, 52, 120, RED, 5) for x in (-470, -160, 160, 470))
    o += path("M-640 -430 H640 L600 -396 H-600 Z", "#DDE3E0", 5) + rect(-660, -466, 1320, 44, RED, 6, 4) + "".join(path(f"M{x} -424 l33 -40 l33 40", sw=4, op=.6) for x in range(-650, 640, 66))
    o += rect(-600, -396, 1200, 396, "#DCD0B6", 6)
    o += "".join(path(f"M-600 {y} L600 {y - 34} V{y - 16} L-600 {y + 18} Z", "#C3B494", 3) for y in range(-340, 0, 44))
    for x in (-600, -300, 300, 600):
        o += rect(x - 52, -450, 104, 450, "#E9DFC8", 6, 10) + "".join(path(f"M{x - 52} {y} L{x + 52} {y - 24}", sw=5, op=.55) for y in range(-400, 10, 38))
    return g(o + "".join(rect(x - 34, -70, 68, 70, INK2, 4) for x in (-150, 0, 150)), s=s)


# ---------------------------------------------------------------- the two pitches, from above
def grass(w=1050, h=600, marks=True, lines=True):
    """A football pitch seen from above, centred."""
    o = rect(-w / 2, -h / 2, w, h, TURF, 0) + "".join(rect(-w / 2 + k * w / 7, -h / 2, w / 14, h, TURF2, 0) for k in range(7))
    if lines:
        q = f'fill="none" stroke="{WHITE}" stroke-width="5"'
        a, b = w / 2 - 26, h / 2 - 24
        o += f'<rect x="{-a}" y="{-b}" width="{2 * a}" height="{2 * b}" {q}/><line x1="0" y1="{-b}" x2="0" y2="{b}" {q}/><circle r="{h * .15:.0f}" {q}/>' + "".join(f'<rect x="{-a if sg < 0 else a - w * .15:.0f}" y="{-h * .29:.0f}" width="{w * .15:.0f}" height="{h * .58:.0f}" {q}/><rect x="{-a if sg < 0 else a - w * .055:.0f}" y="{-h * .13:.0f}" width="{w * .055:.0f}" height="{h * .26:.0f}" {q}/>' for sg in (-1, 1))
    return o + rect(-w / 2, -h / 2, w, h, "none", 6)


def tray(k, w=1050, h=600):
    """One of the three steel trays the grass sits on (k = 0, 1, 2 from the top)."""
    t = h / 3
    i = f"tr{k}{int(w)}{int(h)}"
    return (f'<clipPath id="{i}"><rect x="{-w / 2}" y="{-t / 2}" width="{w}" height="{t}"/></clipPath>' + rect(-w / 2, -t / 2 + 12, w, t, STEEL2, 5) + f'<g clip-path="url(#{i})"><g transform="translate(0 {(1 - k) * t:.0f})">{grass(w, h)}</g></g>' + rect(-w / 2, -t / 2, w, t, "none", 5))


def gridiron(w=1050, h=600):
    """An American football field seen from above."""
    o = rect(-w / 2, -h / 2, w, h, ART, 0)
    e = w * .085
    o += rect(-w / 2, -h / 2, e, h, SPN, 0) + rect(w / 2 - e, -h / 2, e, h, "#B8333B", 0)
    for k in range(21):
        x = -w / 2 + e + k * (w - 2 * e) / 20
        o += line(x, -h / 2 + 8, x, h / 2 - 8, WHITE, 5 if k % 2 == 0 else 2.5, .9)
        if 0 < k < 20:
            o += line(x - 0, -h * .14, x, -h * .11, WHITE, 5) + line(x, h * .11, x, h * .14, WHITE, 5)
    for k, n in enumerate((10, 20, 30, 40, 50, 40, 30, 20, 10)):
        x = -w / 2 + e + (k + 1) * (w - 2 * e) / 10
        o += T(str(n), x, h * .36, 34, WHITE) + f'<g transform="translate({x:.0f} {-h * .36:.0f}) rotate(180)">{T(str(n), 0, 0, 34, WHITE)}</g>'
    return o + rect(-w / 2, -h / 2, w, h, "none", 6)


def stand_top(w=560, h=900, cols=(LILY, "#D5DCE6")):
    """A stand seen from above: rows of seats (origin = centre)."""
    o = rect(-w / 2, -h / 2, w, h, "#D5CDB8", 6)
    return o + "".join(rect(-w / 2 + 26 + k * (w - 40) / 9, -h / 2 + 26, (w - 40) / 9 - 14, h - 52, cols[k % 2], 3, 6) for k in range(9))


def gridiron_low(sh, night=True, full=1.0, seed=4, text="", cols=(WHITE, "#8FA9C9", "#D9948A", WHITE, "#B9CDD0")):
    """The same stadium from pitch level, dressed for American football."""
    PL.pitch(sh, night, text, SPN, full, cols=cols, seed=seed)
    sh.add(rect(0, 654, 1920, 426, ART, 0) + "".join(line(960 + (x - 960) * .62, 656, 960 + (x - 960) * 1.9, 1080, WHITE, 7, .9) for x in range(0, 1921, 160)))
    sh.add("".join(path(f"M960 660 V560 M850 560 H1070 M850 560 V330 M1070 560 V330", stroke=c_, sw=w) for c_, w in ((INK, 26), (MUSTARD, 15))))


def nfl_player(s=1.0, col=SPN, trim=WHITE, num="12", arm=0):
    """An American football player in helmet and pads, standing (origin = boots)."""
    sk = "#8A5A3A"
    o = "".join(rect(x - 27, -190, 54, 150, trim, 5, 8) + rect(x - 22, -66, 44, 46, col, 5, 6) + path(f"M{x - 24} -20 H{x + 24} q12 4 12 20 H{x - 26} Z", BLACK) for x in (-40, 40))
    o += "".join(path(f"M{sg * 96} -350 L{sg * 128} -250 L{sg * 108} -190", stroke=c_, sw=w) for sg in (-1, 1) for c_, w in ((INK, 46), (sk, 34)))
    o += path("M-120 -388 Q-112 -424 -62 -424 H62 Q112 -424 120 -388 L112 -322 L78 -330 L70 -186 H-70 L-78 -330 L-112 -322 Z", col, 6) + T(num, 0, -262, 84, trim)
    o += path("M-58 -440 Q-66 -546 0 -552 Q66 -546 62 -462 L40 -430 H-30 Z", trim, 6) + rect(-8, -552, 16, 60, col, 0) + path("M-20 -488 H66 M-14 -462 H60 M22 -500 V-430", stroke=GREY, sw=8)
    return g(o, s=s)


def helmet(s=1.0, col=SPN, stripe=WHITE):
    return g(path("M-120 60 Q-150 -120 10 -130 Q140 -124 140 10 L70 20 L60 70 Q0 96 -60 84 Z", col, 6) + path("M-36 -124 Q-70 -20 -50 84", stroke=stripe, sw=16) + f'<circle cx="-14" cy="26" r="16" fill="{CREAM}" {p.S} stroke-width="4"/>'
             + path("M72 22 H190 M66 62 H178 M134 8 V92 M190 22 Q196 80 150 92 L80 86", stroke=GREY, sw=13), s=s)


def oval(s=1.0, rugby=False):
    """An American football, or a rugby ball."""
    c_, l = (WHITE, INK2) if rugby else ("#A4653C", WHITE)
    o = path("M-110 0 Q-60 -72 0 -72 Q60 -72 110 0 Q60 72 0 72 Q-60 72 -110 0 Z", c_, 6)
    o += path("M-60 -52 Q-40 0 -60 52 M60 -52 Q40 0 60 52", stroke=MONEY if rugby else WHITE, sw=9)
    return g(o + ("" if rugby else line(-34, 0, 34, 0, l, 7) + "".join(line(x, -13, x, 13, l, 6) for x in (-24, -8, 8, 24))), s=s)


def glove(s=1.0, col=RED):
    return g(path("M-70 70 Q-110 -30 -70 -90 Q-10 -130 60 -96 Q104 -60 80 20 L70 70 Z", col, 6) + path("M-74 -14 Q-20 -40 4 -4 Q16 34 -24 44", stroke=INK, sw=6) + rect(-76, 66, 152, 60, WHITE, 6, 10) + line(-50, 96, 50, 96, INK, 5), s=s)


def kart(s=1.0, col=RED, num="7"):
    """A go-kart (origin = the ground under its middle); the driver's seat is at (0, -50)."""
    o = rect(-150, -58, 290, 26, INK2, 5, 10) + path("M70 -58 L180 -58 Q196 -40 176 -32 H70 Z", col) + rect(-60, -124, 30, 76, BLACK, 5, 8) + path("M40 -58 L74 -116 M54 -122 L92 -112", stroke=INK, sw=9) + rect(-150, -96, 60, 44, STEEL2, 5, 6)
    o += "".join(f'<circle cx="{x}" cy="-34" r="34" fill="{BLACK}" {p.S}/><circle cx="{x}" cy="-34" r="13" fill="{STEEL}" {p.S} stroke-width="4"/>' for x in (-110, 110))
    return g(o + g(f'<circle r="20" fill="{WHITE}" {p.S} stroke-width="4"/>' + T(num, 0, 9, 25), 134, -62, 1), s=s)


# ---------------------------------------------------------------- a concert
def guitar(s=1.0, col=BRICK):
    return g(g(path("M-70 60 Q-96 0 -56 -36 Q-30 -56 -16 -22 Q0 -4 18 -24 Q48 -58 62 -24 Q84 30 48 66 Q0 104 -70 60 Z", col, 6) + rect(-12, -300, 24, 290, DARKWOOD, 5) + rect(-20, -352, 40, 58, WOOD, 5, 6) + "".join(line(-12, y, 12, y, CREAM, 3) for y in range(-280, -40, 30))
               + rect(-26, 8, 52, 14, INK, 0, 4) + "".join(line(x, -296, x, 30, CREAM, 2) for x in (-5, 0, 5)), r=0), s=s)


def mic(s=1.0, stand=300):
    return g(line(0, 0, 0, -stand, INK, 11) + path("M-60 0 H60", sw=13) + g(rect(-15, -10, 30, 74, BLACK, 5, 8) + f'<circle cy="-28" r="30" fill="{STEEL2}" {p.S} stroke-width="5"/>' + path("M-26 -40 H26 M-29 -24 H29", sw=3), 0, -stand, 1, -24), s=s)


def speaker(w=180, h=330):
    return rect(-w / 2, -h, w, h, BLACK, 5, 8) + "".join(f'<circle cy="{y}" r="{r}" fill="#4A5A66" {p.S} stroke-width="5"/><circle cy="{y}" r="{r * .4:.0f}" fill="{BLACK}"/>' for y, r in ((-h * .72, w * .26), (-h * .3, w * .36)))


def heads(n=16, y=1080, seed=2, col="#2B3E55", up=True, x0=-20, x1=1940, s=1.0):
    """The front of the crowd in silhouette, arms in the air."""
    r = random.Random(seed)
    o = ""
    for k in range(n):
        x = x0 + (k + .5) * (x1 - x0) / n + r.randint(-16, 16)
        h = r.randint(120, 190) * s
        if up and k % 2 == 0:
            d = r.choice((-26, 22, 34))
            o += path(f"M{x - 30 * s:.0f} {y - h + 74 * s:.0f} L{x - 48 * s + d:.0f} {y - h - 74 * s:.0f} M{x + 30 * s:.0f} {y - h + 74 * s:.0f} L{x + 46 * s + d:.0f} {y - h - 84 * s:.0f}", stroke=col, sw=int(22 * s))
        o += f'<circle cx="{x:.0f}" cy="{y - h:.0f}" r="{36 * s:.0f}" fill="{col}"/><path d="M{x - 64 * s:.0f} {y + 20} V{y - h + 90 * s:.0f} Q{x:.0f} {y - h + 20 * s:.0f} {x + 64 * s:.0f} {y - h + 90 * s:.0f} V{y + 20} Z" fill="{col}"/>'
    return o


def concert(sh, crowd=True, beams=True, seats=True):
    """Concert night inside the stadium: the stage, the lights, the crowd."""
    sh.surface = "night"
    o = rect(0, 0, 1920, 1080, "#26344F", 0)
    if seats:
        r = random.Random(9)
        o += path("M-20 640 V230 Q960 130 1940 230 V640 Z", "#35466A", 0) + "".join(f'<circle cx="{r.randint(0, 1920)}" cy="{r.randint(250, 620)}" r="{r.choice((4, 5, 7))}" fill="{r.choice((MUSTARD, WHITE, "#E9A99A"))}" opacity="{r.choice((.5, .8))}"/>' for _ in range(150))
        o += path("M-20 250 Q960 146 1940 250 V204 Q960 96 -20 204 Z", "#46587C", 5)
    if beams:
        o += "".join(f'<path d="M{x} 176 L{x + a - 120} 830 L{x + a + 120} 830 Z" fill="{c_}" opacity=".17"/>' for x, a, c_ in ((560, -180, MUSTARD), (760, 90, "#E9A99A"), (960, 0, WHITE), (1160, -90, "#E9A99A"), (1360, 180, MUSTARD)))
    o += "".join(rect(x - 20, 150, 40, 680, "#4E5D72", 5) + "".join(path(f"M{x - 20} {y} L{x + 20} {y + 40}", sw=3) for y in range(160, 800, 44)) for x in (400, 1520)) + rect(380, 140, 1160, 42, "#4E5D72", 5)
    o += "".join(rect(x - 22, 176, 44, 34, BLACK, 4, 6) + f'<circle cx="{x}" cy="208" r="13" fill="{MUSTARD}"/>' for x in (560, 760, 960, 1160, 1360))
    o += g(speaker(150, 330), 300, 830) + g(speaker(150, 330), 1620, 830)
    o += path("M330 830 H1590 L1680 890 H240 Z", "#6C5A78", 6) + rect(240, 888, 1440, 70, "#4B3E5E", 6)
    sh.add(o)
    return heads() if crowd else ""


STAR = dict(hair="long", hair_color="#D98A3C", **C.casual("#D9617E", "#3A2C52", collar=WHITE))          # the pop star (nobody real)
FANC = dict(hair="bun", hair_color="#22282C", skin="#C99A74", **C.casual("#E9A2B4", "#3B4650", collar=WHITE))   # the concert-goer we follow
FANC2 = dict(hair="long", hair_color="#5A4632", **C.casual(MUSTARD, "#4A5A6A"))


# ---------------------------------------------------------------- Madrid, by the stadium
def balcony(x, y, w=330, lit=False, night=False, open_=True):
    """A window with an iron balcony (origin = middle of its floor)."""
    gl = "#E9C97A" if lit else ("#33465A" if night else "#BFD6DA")
    o = rect(x - w * .28, y - 300, w * .56, 300, WHITE if not night else "#A7A597", 5, 4) + rect(x - w * .22, y - 282, w * .44, 282, gl, 4)
    o += rect(x - w * .42, y - 300, w * .14, 296, "#6E9C8C" if not night else "#3F5B58", 4) + rect(x + w * .28, y - 300, w * .14, 296, "#6E9C8C" if not night else "#3F5B58", 4)
    return o


def railing(x, y, w=330):
    return rect(x - w / 2, y - 6, w, 22, "#8A8F86", 5, 4) + rect(x - w / 2, y - 132, w, 12, INK, 0, 4) + "".join(line(x - w / 2 + 8 + k * (w - 16) / 11, y - 126, x - w / 2 + 8 + k * (w - 16) / 11, y - 4, INK, 5) for k in range(12))


def madrid(sh, night=True, lit=(0,), noise=False):
    """A block of flats in Chamartín with the Bernabéu at the end of the street. Returns the front layer (railings)."""
    sh.surface = "night" if night else "sky"
    sky, wall, road = (NIGHT, "#8D8674", "#3B4650") if night else ("#CFE0DC", "#EBD9B4", "#BDB6A2")
    o = rect(0, 0, 1920, 1080, sky, 0)
    o += rect(0, 930, 1920, 150, road, 0) + g(bernabeu(.72, night), 1400, 934)
    if noise:
        o += "".join(f'<path d="M{x} 600 L{x + a - 60} 90 L{x + a + 60} 90 Z" fill="{MUSTARD}" opacity=".16"/>' for x, a in ((1180, -160), (1330, -40), (1480, 60), (1620, 170)))
    o += rect(-20, -20, 860, 960, wall, 6) + "".join(line(-20, y, 840, y, INK, 4, .25) for y in (470, 930)) + line(0, 932, 1920, 932, INK, 5)
    pts = [(210, 430), (610, 430), (210, 880), (610, 880)]
    o += "".join(balcony(x, y, 330, k in lit, night) for k, (x, y) in enumerate(pts))
    sh.add(o)
    return "".join(railing(x, y) for x, y in pts)


def waves(c, sh, t, x, y, t1, n=4, col=MUSTARD, face=-1, r0=60, gap=70, every=1.1, sw=10):
    """Sound travelling through the air."""
    while t < t1 - .3:
        for k in range(n):
            i, r = c.uid("wv"), r0 + k * gap
            d = f"M{x + face * r * .64:.0f} {y - r * .77:.0f} A{r} {r} 0 0 {0 if face < 0 else 1} {x + face * r * .64:.0f} {y + r * .77:.0f}"
            sh.add(f'<path id="{i}" d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" opacity="0"/>')
            a = t + k * .14
            c.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.fromTo("#{i}",{{opacity:0}},{{opacity:.9,duration:.15,immediateRender:false}},{a:.3f});tl.to("#{i}",{{opacity:0,duration:.35}},{a + .25:.3f});')
        t += every


def meter(s=1.0, frac=.35):
    """A police sound meter: a dial whose needle sits in the green (frac 0..1)."""
    a = math.radians(-180 + 180 * frac)
    o = rect(-16, -250, 32, 90, BLACK, 5, 10) + f'<circle cy="-262" r="34" fill="{GREY}" {p.S}/>' + rect(-130, -170, 260, 400, INK2, 6, 26) + rect(-104, -140, 208, 170, WHITE, 5, 10)
    for k, c_ in enumerate((MONEY, MONEY, MUSTARD, RED)):
        b0, b1 = math.radians(-180 + k * 45), math.radians(-135 + k * 45)
        o += path(f"M{80 * math.cos(b0):.0f} {8 + 80 * math.sin(b0):.0f} A80 80 0 0 1 {80 * math.cos(b1):.0f} {8 + 80 * math.sin(b1):.0f}", stroke=c_, sw=20)
    return g(o + "".join(rect(-90 + k * 66, 70 + r * 62, 46, 40, CREAM, 4, 8) for r in range(2) for k in range(3)), s=s), (80 * math.cos(a), 8 + 80 * math.sin(a))


def needle(c, sh, x, y, s, f0, f1, t, d=.8):
    i = c.uid("nd")
    sh.add(f'<g transform="translate({x} {y + 8 * s}) scale({s})"><g id="{i}" transform="rotate({f0 * 180 - 180:.0f})">{line(0, 0, 66, 0, RED, 8)}<circle r="10" fill="{INK}"/></g></g>')
    c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"rotate({f0 * 180 - 180:.0f})"}}}},{{attr:{{transform:"rotate({f1 * 180 - 180:.0f})"}},duration:{d},ease:"power2.out",immediateRender:false}},{t:.3f});')
    c.mark(t)


# ---------------------------------------------------------------- inside the stadium
def lounge(sh, night=False, cols=CROWD if "CROWD" in globals() else None, col=GRANA):
    """A hospitality suite: a long window on the pitch, warm walls, a low lamp or two."""
    PL.base(sh, "#EFE3CB", "#C9A98A", 800, "wall")
    sh.add(rect(150, 110, 1620, 430, DARKWOOD, 6, 8) + rect(172, 132, 1576, 386, "#CFE0DC" if not night else NIGHT, 4))
    r = random.Random(7)
    sh.add(path("M172 330 Q960 268 1748 330 V200 Q960 140 172 200 Z", "#E3D6B8", 4) + "".join(f'<circle cx="{190 + k * 31}" cy="{226 + 24 * q - 44 * math.cos((190 + k * 31 - 960) / 1000) + 30:.0f}" r="8" fill="{r.choice(PL.CROWD)}"/>' for q in range(3) for k in range(51)))
    sh.add(rect(172, 338, 1576, 180, TURF, 0) + path("M172 430 H1748 M960 338 V518", stroke=WHITE, sw=5) + f'<ellipse cx="960" cy="430" rx="150" ry="44" fill="none" stroke="{WHITE}" stroke-width="5"/>' + "".join(rect(150 + k * 540 - 9, 120, 18, 410, DARKWOOD, 0) for k in (1, 2)) + rect(150, 110, 1620, 430, "none", 6, 8))


def round_table(x, y, w=340, cloth=WHITE, inner=""):
    return rect(x - 16, y, 32, 1080 - y, DARKWOOD, 5) + path(f"M{x - w / 2} {y} H{x + w / 2} L{x + w / 2 - 26} {y + 96} Q{x + w / 4} {y + 74} {x} {y + 98} Q{x - w / 4} {y + 74} {x - w / 2 + 26} {y + 96} Z", cloth) + inner


def dinner(x, y, s=1.0):
    """A plate under a silver dome, a glass."""
    return g(rect(-90, -12, 180, 12, WHITE, 4, 6) + path("M-72 -12 A72 62 0 0 1 72 -12 Z", STEEL) + f'<circle cy="-80" r="9" fill="{STEEL2}" {p.S} stroke-width="4"/>' + path("M128 0 H168 M148 0 V-46 M124 -104 H172 Q170 -46 148 -46 Q126 -46 124 -104 Z", "#E9A99A", 4), x, y, s)


def burger(s=1.0):
    return g(path("M-80 -60 Q-80 -124 0 -124 Q80 -124 80 -60 Z", "#D9A25A") + rect(-88, -62, 176, 20, MONEY, 4, 10) + rect(-82, -44, 164, 24, "#7A4A32", 4, 10) + rect(-80, -22, 160, 24, "#D9A25A", 5, 10) + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{CREAM}"/>' for x, y in ((-34, -96), (0, -106), (34, -94))), s=s)


def pint(s=1.0):
    return g(path("M-40 -130 H40 L32 0 H-32 Z", "#E3A83C") + path("M-44 -142 Q-30 -164 -10 -150 Q10 -170 26 -150 Q50 -154 44 -126 H-44 Z", WHITE), s=s)


def vseat(col=GRANA, s=1.0, gold=True):
    """A padded hospitality seat with arm rests (origin = floor)."""
    return g(rect(-78, -232, 156, 168, col, 6, 30) + "".join(line(x, -214, x, -84, INK, 3, .4) for x in (-26, 26)) + rect(-92, -96, 184, 52, col, 6, 18) + rect(-118, -140, 36, 84, DARKWOOD, 5, 12) + rect(82, -140, 36, 84, DARKWOOD, 5, 12) + rect(-16, -46, 32, 46, INK2, 5) + (f'<circle cy="-196" r="17" fill="{GOLD}" {p.S} stroke-width="4"/>' if gold else ""), s=s)


def fold(col=BLAU, s=1.0):
    """An ordinary folding stadium seat."""
    return g(rect(-50, -150, 100, 78, col, 5, 12) + path("M-52 -66 H52 L44 -44 H-44 Z", col) + rect(-8, -72, 16, 72, INK2, 4), s=s)


def rows(c, sh, x0, y0, nx, ny, dx, dy, col, s=.5, draw=None, skip=()):
    d = draw or fold
    for r_ in range(ny):
        sh.add("".join(g(d(col, s), x0 + k * dx, y0 + r_ * dy) for k in range(nx) if (k, r_) not in skip))


# ---------------------------------------------------------------- London from the roof, the Mersey
def london(y=620, col="#C9A892", s=1.0):
    """A low London skyline: towers, the Shard, a gherkin, the Eye."""
    o = "".join(rect(x, y - h, w, h, col, 0) for x, w, h in ((40, 90, 90), (150, 60, 140), (230, 120, 70), (380, 70, 170), (560, 90, 110), (690, 60, 190), (1000, 110, 90), (1180, 70, 150), (1290, 140, 80), (1480, 60, 180), (1570, 100, 110), (1720, 150, 90)))
    o += f'<path d="M820 {y} L862 {y - 330} L904 {y} Z M470 {y} Q450 {y - 130} 505 {y - 190} Q560 {y - 130} 540 {y} Z" fill="{col}"/>'
    return g(o + f'<circle cx="1390" cy="{y - 120}" r="100" fill="none" stroke="{col}" stroke-width="9"/>' + "".join(line(1390, y - 120, 1390 + 100 * math.cos(a), y - 120 + 100 * math.sin(a), col, 4) for a in [k * math.pi / 6 for k in range(12)]), s=s)


def roof(sh):
    """The edge of Tottenham's roof at dusk, the golden cockerel, and London below."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, DUSK, 0) + f'<circle cx="1500" cy="330" r="110" fill="#F4E3BE"/>' + london(640, "#CFA98D") + rect(0, 640, 1920, 440, "#B99A84", 0))
    sh.add(path("M-40 1120 L-40 800 Q960 600 1960 800 L1960 1120 Z", STEEL, 6) + "".join(path(f"M{960 + (x - 960) * 1.0:.0f} {800 - 100 * (1 - ((x - 960) / 1000) ** 2):.0f} L{960 + (x - 960) * 1.25:.0f} 1100", sw=3, op=.3) for x in range(0, 1921, 160)))
    sh.add(g(cockerel(1.5), 1560, 738))


def ferry(s=1.0):
    return g(path("M-210 -50 H220 L180 20 H-180 Z", "#B8333B") + rect(-170, -110, 330, 60, WHITE, 5) + rect(-90, -166, 180, 56, WHITE, 5) + rect(-20, -226, 46, 62, MUSTARD, 5) + "".join(f'<circle cx="{x}" cy="-80" r="13" fill="{SOFT_BLUE}" {p.S} stroke-width="4"/>' for x in range(-136, 150, 46)), s=s)


def gull(s=1.0):
    return g(path("M-46 -14 Q-22 -30 0 0 Q22 -30 46 -14", stroke=INK, sw=7), s=s)


def mersey(sh, night=False, x=1000, s=1.0):
    """Everton's stadium at the water's edge."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#D5E2E0" if not night else NIGHT, 0) + "".join(rect(a, 700 - h, w, h, "#BACBCB" if not night else "#2E4056", 0) for a, w, h in ((20, 120, 150), (170, 70, 260), (260, 130, 110), (1690, 90, 210), (1800, 130, 130))))
    sh.add(rect(0, 740, 1920, 60, "#C7B79A" if not night else "#5B5A58", 5) + g(everton(s, night), x, 742) + rect(0, 800, 1920, 280, "#8FB1BC" if not night else "#35506A", 0) + line(0, 800, 1920, 800, INK, 5)
           + "".join(f'<path d="M{a} {b} q30 -10 60 0 t60 0" fill="none" stroke="{WHITE}" stroke-width="4" opacity=".6"/>' for a, b in ((120, 880), (560, 1000), (900, 900), (1320, 1010), (1640, 880))))


# ---------------------------------------------------------------- building things
def beam(w=420, s=1.0):
    """A steel I-beam, seen from the side."""
    return g(rect(-w / 2, -40, w, 18, STEEL2, 4) + rect(-w / 2, -24, w, 48, STEEL, 4) + rect(-w / 2, 22, w, 18, STEEL2, 4) + "".join(f'<circle cx="{x}" cy="0" r="6" fill="{INK}"/>' for x in (-w / 2 + 26, w / 2 - 26)), s=s)


def brace(s=1.0, col=MUSTARD):
    """One structural reinforcement: a steel prop under a slab."""
    return g(rect(-44, -16, 88, 16, INK2, 4) + rect(-44, -170, 88, 16, INK2, 4) + rect(-13, -156, 26, 142, col, 4) + path("M-38 -18 L-12 -66 M38 -18 L12 -66 M-38 -152 L-12 -104 M38 -152 L12 -104", stroke=INK, sw=8), s=s)


def scaffold(w=600, h=420, n=5, m=3):
    return "".join(line(-w / 2 + k * w / n, 0, -w / 2 + k * w / n, -h, "#8A7A66", 9) for k in range(n + 1)) + "".join(line(-w / 2 - 16, -h * (k + 1) / m, w / 2 + 16, -h * (k + 1) / m, "#8A7A66", 9) + rect(-w / 2, -h * (k + 1) / m - 12, w, 12, WOOD, 3) for k in range(m)) + "".join(line(-w / 2 + k * w / n, -h * j / m, -w / 2 + (k + 1) * w / n, -h * (j + 1) / m, "#8A7A66", 5, .7) for k in range(0, n, 2) for j in range(m))


def builder(hair="short", skin=None, vest=MUSTARD):
    return dict(hair=hair, hair_color="#5A4632", skin=skin, **C.casual(vest, "#3B4650", collar=WHITE))


def hardhat(s=1.0, col=MUSTARD):
    return g(path("M-58 0 Q-56 -62 0 -66 Q56 -62 58 0 Z", col) + rect(-70, -8, 140, 15, col, 5, 7) + rect(-9, -66, 18, 60, col, 4, 6), s=s)


def hourglass(s=1.0, top=.7):
    o = path("M-70 -150 H70 Q66 -50 14 0 Q66 50 70 150 H-70 Q-66 50 -14 0 Q-66 -50 -70 -150 Z", "#DCE8EA") + path(f"M{-40 - 20 * top:.0f} {-120 * top:.0f} H{40 + 20 * top:.0f} Q46 -40 8 0 H-8 Q-46 -40 {-40 - 20 * top:.0f} {-120 * top:.0f} Z", MUSTARD, 0) + path(f"M-62 146 Q0 {146 - 190 * (1 - top):.0f} 62 146 Z", MUSTARD, 0)
    return g(o + path("M-70 -150 H70 Q66 -50 14 0 Q66 50 70 150 H-70 Q-66 50 -14 0 Q-66 -50 -70 -150 Z") + rect(-90, -176, 180, 28, DARKWOOD, 5, 8) + rect(-90, 148, 180, 28, DARKWOOD, 5, 8), s=s)


def mortgage(w=560, h=640, big="MORTGAGE"):
    o, _ = big_sheet(w, h, 7, big)
    return o + g(house(.5), 0, h / 2 - 40)


def key(s=1.0, col=GOLD):
    return g(f'<circle cx="-70" r="44" fill="none" {p.S} stroke-width="30"/><circle cx="-70" r="44" fill="none" stroke="{col}" stroke-width="19"/>' + rect(-28, -11, 160, 22, col, 5) + rect(84, 8, 18, 40, col, 5) + rect(114, 8, 18, 30, col, 5), s=s)


def parking(s=1.0):
    return g(rect(-8, -210, 16, 210, GREY, 5) + rect(-70, -330, 140, 140, "#2F6FB5", 6, 16) + T("P", 0, -224, 110, WHITE), s=s)


def film_cam(s=1.0):
    return g(rect(-90, -60, 150, 110, INK2, 6, 12) + path("M60 -30 L120 -58 V48 L60 20 Z", BLACK) + f'<circle cx="-50" cy="-88" r="36" fill="{INK2}" {p.S}/><circle cx="26" cy="-88" r="36" fill="{INK2}" {p.S}/>' + line(-20, 50, -70, 210, INK, 9) + line(-20, 50, 30, 210, INK, 9), s=s)


# ---------------------------------------------------------------- this film's cast
SPEX = dict(hair="slick", hair_color="#5A4632", **C.executive("navy", tie=LILY, pocket=LILY, pin=LILY))                         # Tottenham's director
BEX = dict(hair="quiff", hair_color="#8E8A82", skin="#DDB592", **C.executive("ink", tie=GRANA, pocket=GOLD, pin=BLAU))          # Barcelona's
REX = dict(hair="side", hair_color="#B9B4A8", glasses=True, skin="#DDB592", **C.executive("grey", tie="#4B3A82", pocket=WHITE, pin=GOLD))   # Real Madrid's
LIGAO = dict(hair="bald", hair_color="#22282C", glasses=True, skin="#DDB592", **C.executive("charcoal", tie=RED, pocket=WHITE, pin=RED))    # La Liga's
PROMO = dict(hair="curly", hair_color="#22282C", sunglasses=True, skin="#B98A62", **C.executive("black", tie=None, pocket=MUSTARD))         # the concert promoter
CLERK = dict(hair="bun", hair_color="#8A7A66", glasses=True, **C.casual("#7FA6A0", "#3B4650", collar=WHITE))                    # the town hall
GUARD = dict(hair="bald", hair_color="#22282C", skin="#8A5A3A", **C.casual("#22385E", "#22282C", collar=WHITE))
CLEANER = dict(hair="side", hair_color="#B9B4A8", mustache=True, **C.casual("#6E9C74", "#4A5A6A", collar=WHITE))
NEIGH = dict(hair="bun", hair_color="#B9B4A8", glasses=True, skin="#DDB592", **C.casual("#B58CB5", "#5B4A6A", collar=WHITE))    # the lady on the balcony
WAITER = dict(hair="slick", hair_color="#22282C", skin="#DDB592", **C.executive("black", tie=BLACK, pocket=WHITE))
VIP = dict(hair="quiff", hair_color="#5A4632", skin="#DDB592", **C.executive("camel", tie=BLAU, pocket=WHITE))                   # the licence holder
VIPK = dict(hair="bun", hair_color="#5A4632", skin="#DDB592", **C.casual(GRANA, "#22385E", scarf=BLAU))
FANS_ = dict(hair="short", hair_color="#5A4632", **C.casual(SPN, "#4A5A6A", scarf=LILY))                                        # a Tottenham supporter
FANB = dict(hair="curly", hair_color="#22282C", skin="#DDB592", **C.casual(BLAU, "#3B4650", scarf=GRANA))                       # a Barcelona supporter
FANU = dict(hair="bald", hair_color="#5A4632", beard=True, skin="#B98A62", **C.casual("#B8333B", "#22282C", scarf=GOLD))         # an American football fan
FANE = dict(hair="side", hair_color="#8A6A3A", **C.casual(ROYAL, "#3B4650", scarf=WHITE))


def broom(s=1.0):
    return g(rect(-7, -300, 14, 260, WOOD, 4, 5) + path("M-44 -44 H44 L58 0 H-58 Z", MUSTARD), s=s)


def door_(w=230, h=430, col=DARKWOOD, top=""):
    """A plain door with its frame (origin = floor)."""
    return rect(-w / 2 - 18, -h - 18, w + 36, h + 18, WHITE, 5, 6) + rect(-w / 2, -h, w, h, col, 5, 4) + f'<circle cx="{w * .34:.0f}" cy="{-h * .46:.0f}" r="10" fill="{MUSTARD}" {p.S} stroke-width="4"/>' + top


def iso(svg, x=0, y=0):
    """Lay a plan flat, as if on the ground seen from the front."""
    return f'<g transform="translate({x} {y}) matrix(1 0 -.42 .46 0 0)">{svg}</g>'


def player_(c, sh, x, y, s, t0, t1, num=10, k=0, seed=1, pose="rest", face=0, mouth="smile", shirt_=LILY, sh_=SPN, so=LILY, cr=None, **kw):
    """A footballer (Tottenham white by default)."""
    return player(c, sh, "plain", x, y, s, face, pose, mouth, num, k, t0, t1, seed, shirt=shirt_, legwear_color=sh_, socks=so, **kw)


def spurs_walk(sh, night=False):
    """The High Road outside the stadium."""
    sh.surface = "night" if night else "sky"
    sh.add(rect(0, 0, 1920, 1080, NIGHT if night else "#CFE0DC", 0) + "".join(rect(x, 820 - h, w, h, "#3A4F66" if night else "#BACBC8", 0) for x, w, h in ((-10, 130, 210), (130, 110, 290), (1700, 120, 250), (1820, 120, 180)))
           + rect(0, 820, 1920, 260, "#4B5560" if night else "#BDB6A2", 0) + line(0, 820, 1920, 820, INK, 5))


def scales(c, sh, x, y, s, a0, a1, t, L_="", R_="", d=.8):
    """A pair of kitchen scales (origin = foot): the beam tips from a0 to a1 degrees at t (+ = right side down)."""
    i, l, r = c.uid("bm"), c.uid("pl"), c.uid("pr")
    R = 330
    pan = lambda inner: path("M0 0 L-120 150 H120 Z", sw=5) + path("M-140 150 H140 Q110 200 0 200 Q-110 200 -140 150 Z", BRASS) + g(inner, 0, 150)
    at = lambda a, sd: (sd * R * math.cos(math.radians(a)), sd * R * math.sin(math.radians(a)) - 430)
    sh.add(f'<g transform="translate({x} {y}) scale({s})">' + path("M-130 0 H130 L80 -36 H-80 Z", DARKWOOD) + rect(-12, -430, 24, 400, BRASS, 5)
           + "".join(f'<g id="{k}" transform="translate({at(a0, sd)[0]:.1f} {at(a0, sd)[1]:.1f})">{pan(q)}</g>' for k, sd, q in ((l, -1, L_), (r, 1, R_)))
           + f'<g transform="translate(0 -430)"><g id="{i}" transform="rotate({a0})">{rect(-R, -11, 2 * R, 22, BRASS, 5, 8)}</g><circle r="22" fill="{MUSTARD}" {p.S}/></g></g>')
    n = 10
    if a0 != a1 and t + d > sh.t0:
        c.tween(i, t, d, f"rotate({a0})", f"rotate({a1})", "sine.inOut")
        for k, sd in ((l, -1), (r, 1)):
            p0, p1 = at(a0, sd), at(a1, sd)
            c.tween(k, t, d, f"translate({p0[0]:.1f} {p0[1]:.1f})", f"translate({p1[0]:.1f} {p1[1]:.1f})", "sine.inOut")
    elif a0 != a1:
        c.tw(f'tl.set("#{i}",{{attr:{{transform:"rotate({a1})"}}}},{sh.t0:.3f});' + "".join(f'tl.set("#{k}",{{attr:{{transform:"translate({at(a1, sd)[0]:.1f} {at(a1, sd)[1]:.1f})"}}}},{sh.t0:.3f});' for k, sd in ((l, -1), (r, 1))))


def caution(s=1.0, txt="!"):
    """A yellow folding floor sign."""
    return g(path("M-40 -330 L70 -330 L150 0 H60 Z", "#C99A3C") + path("M-60 -330 H50 L110 0 H-130 Z", "#F2C53D", 6) + path("M-4 -250 L56 -130 H-66 Z", WHITE, 6) + T(txt, -5, -146, 70), s=s)


def speed30(s=1.0, txt="30"):
    return g(rect(-9, -60, 18, 560, GREY, 5) + f'<circle cy="-190" r="190" fill="{RED}" {p.S}/><circle cy="-190" r="142" fill="{WHITE}" {p.S}/>' + T(txt, 0, -128, 170), s=s)


def traffic(s=1.0, on=2):
    o = rect(-12, -120, 24, 420, GREY, 5) + rect(-90, -560, 180, 450, BLACK, 6, 30)
    for k, col in enumerate((RED, MUSTARD, "#4FB36A")):
        o += f'<circle cy="{-490 + k * 145}" r="56" fill="{col if k == on else "#3A4448"}" {p.S}/>'
    return g(o, s=s)


def price_tag(txt, s=1.0, col=MUSTARD, w=300):
    return g(path(f"M{-w / 2} -60 H{w / 2 - 50} L{w / 2} 0 L{w / 2 - 50} 60 H{-w / 2} Z", col, 6) + f'<circle cx="{w / 2 - 44}" r="12" fill="{WHITE}" {p.S} stroke-width="4"/>' + T(txt, -24, 16, min(50, (w - 110) / (.64 * len(txt))), WHITE if col in (MONEY, BRICK, INK2, GRANA) else INK), s=s)


def rulebook(title, name=None, col=INK2, w=440, h=560):
    lines_ = title.split("|")
    return book("", w, h, col, "") + rect(-w / 2 + 60, -30 - 34 * len(lines_), w - 100, 76 * len(lines_) + 30, CREAM, 5, 6) + "".join(T(q, 10, 26 - 34 * len(lines_) + 50 + k * 66 - 24, min(50, (w - 130) / (.66 * max(map(len, lines_))))) for k, q in enumerate(lines_)) + ((rect(-w / 2 + 60, -h / 2 + 36, w - 100, 132, CREAM, 5, 6) + logo(name, 10, -h / 2 + 102, 96)) if name else "")


MUEX = dict(hair="slick", hair_color="#8A6A3A", **C.executive("charcoal", tie="#B8202B", pocket=WHITE, pin="#B8202B"))
EVEX = dict(hair="side", hair_color="#22282C", glasses=True, skin="#C99A74", **C.executive("navy", tie=ROYAL, pocket=WHITE, pin=ROYAL))
POLICE = dict(hair="short", hair_color="#5A4632", skin="#DDB592", **C.casual("#2F4A86", "#1E2A44", collar=WHITE))


def name_card(txt, w=420, h=130):
    """A name on a card held by a paper clip."""
    return rect(-w / 2 + 8, -h / 2 + 10, w, h, INK, 0, 10, .14) + rect(-w / 2, -h / 2, w, h, WHITE, 6, 8) + T(txt, 34, 18, min(52, (w - 130) / (.64 * len(txt)))) + path(f"M{-w / 2 + 40} {-h / 2 + 46} v-58 q0 -18 16 -18 q16 0 16 18 v48 q0 10 -9 10 q-9 0 -9 -10 v-36", stroke=STEEL2, sw=8)


def telescope(s=1.0):
    return g(path("M0 -260 L-110 0 M0 -260 L110 0 M0 -260 V0", stroke=DARKWOOD, sw=18) + g(rect(-170, -32, 200, 64, BRASS, 6, 8) + rect(30, -46, 190, 92, INK2, 6, 10) + rect(-210, -22, 44, 44, BLACK, 5, 6), 0, -280, 1, -14), s=s)


def stopwatch(s=1.0):
    return g(rect(-26, -262, 52, 60, STEEL2, 6, 8) + f'<circle r="200" fill="{STEEL}" {p.S}/><circle r="164" fill="{WHITE}" {p.S}/>' + "".join(line(146 * math.sin(a), -146 * math.cos(a), 122 * math.sin(a), -122 * math.cos(a), INK, 7) for a in [math.pi / 6 * k for k in range(12)]), s=s)


def park_meter(s=1.0):
    return g(rect(-14, -330, 28, 330, GREY, 5) + path("M-90 -330 V-500 Q-90 -590 0 -590 Q90 -590 90 -500 V-330 Z", INK2, 6) + path("M-58 -470 A58 58 0 0 1 58 -470 Z", WHITE, 5) + rect(-30, -430, 60, 14, INK, 0, 6) + T("£", 0, -350, 54, CREAM), s=s)


def pylon(s=1.0):
    return g(path("M-90 0 L-26 -420 H26 L90 0 M-76 -90 L62 -190 M76 -90 L-62 -190 M-60 -200 L44 -310 M60 -200 L-44 -310 M-150 -330 H150 M-120 -400 H120", sw=9), s=s)


def newspaper(title, s=1.0, w=620, h=760, pic_=""):
    return g(rect(-w / 2 + 10, -h / 2 + 12, w, h, INK, 0, 4, .15) + rect(-w / 2, -h / 2, w, h, "#F4F0E2", 6, 4) + T(title, 0, -h / 2 + 104, min(96, (w - 80) / (.64 * len(title)))) + rect(-w / 2 + 40, -h / 2 + 138, w - 80, 8, INK, 0)
             + rect(-w / 2 + 40, -h / 2 + 176, w - 80, 250, "#CFE0DC", 5) + g(pic_, 0, -h / 2 + 412) + "".join(rect(-w / 2 + 40 + k * ((w - 60) / 2), y, (w - 100) / 2, 12, INK2, 0, 6, .3) for k in range(2) for y in range(int(-h / 2 + 466), int(h / 2 - 40), 36)), s=s)


def binoculars(s=1.0):
    return g("".join(path(f"M{x - 34} 44 L{x - 22} -40 H{x + 22} L{x + 34} 44 Z", BLACK) + rect(x - 24, -66, 48, 30, INK2, 5, 6) for x in (-42, 42)) + rect(-14, -28, 28, 40, INK2, 5, 4), s=s)


def policecap(s=1.0):
    return g(path("M-66 -8 Q-84 -58 0 -66 Q84 -58 66 -8 Z", "#1E2A44") + rect(-60, -20, 120, 20, WHITE, 4) + "".join(rect(-58 + k * 24 + (12 if r_ else 0), -20 + r_ * 10, 12, 10, "#1E2A44", 0) for k in range(5) for r_ in range(2)) + path("M-56 0 Q0 26 56 0 Z", BLACK), s=s)


def bernabeu_works(sh, x=960, y=900, s=1.0):
    sh.add(g(tower_crane(640), x - 520, y) + g(tower_crane(560, 1.0, -1), x + 540, y) + g(bernabeu(s, roof=False), x, y) + g(scaffold(300, 300, 3, 3), x - 560 * s, y))


def cloud(s=1.0):
    return g(path("M-150 40 Q-190 -10 -130 -40 Q-110 -110 -30 -96 Q20 -140 84 -90 Q150 -84 146 -30 Q190 0 150 40 Z", "#E3ECE8", 0).replace('stroke-width="0"', 'stroke="none"'), s=s)


def clouds(c, sh, t0, t1, *at, dx=110):
    """Two or three pale clouds drifting over a still view."""
    for x, y, s in at:
        i = c.item(sh, cloud(s), x, y, 1, None, bleed=True)
        slide(c, i, t0 - .05, t1 - t0 + .2, 0, 0, dx, 0, ease="none")
