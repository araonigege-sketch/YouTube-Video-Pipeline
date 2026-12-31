"""Code-drawn puppet characters for the Paper Explainer channel.

A character is nested SVG groups, one per joint, each rotating around its own local origin:

  pos (translate + scale) > bob (idle breathing) > lean (whole-body tilt at the hips)
    legL / legR            rotate at the hip
    torso
    armL / armR            rotate at the shoulder  > fore (rotate at the elbow) > hand
    head (tilt at the neck) > hair, face, eyes (blink), mouth shapes

Every animation is a GSAP `attr:{transform}` tween with explicit from → to values (state is tracked
here), so a paused timeline seeked to any frame gives the same picture.

Angles are degrees. For arms, positive = swing outward from the body (mirrored for the right arm);
the elbow angle continues in the same sense. Legs: positive = outward.
"""
from __future__ import annotations

import random

INK = "#165A5C"
FACE = "#FBF5E6"

# joint geometry (character units; feet at y = 0, up is negative)
HIP_Y, HIP_X = -165, 17
SHOULDER_Y, SHOULDER_X = -282, 40
UPPER, FORE = 72, 66
HEAD_Y = -368
HEAD_RX, HEAD_RY = 60, 64

POSES = {
    # name: armL (shoulder, elbow), armR, legL, legR, lean, head
    "rest":      dict(armL=(10, -6), armR=(10, -6), legL=3, legR=3, lean=0, head=0),
    "relaxed":   dict(armL=(14, -14), armR=(10, -8), legL=3, legR=4, lean=0, head=-3),
    "hips":      dict(armL=(48, -98), armR=(48, -98), legL=6, legR=6, lean=0, head=0),
    "shrug":     dict(armL=(32, 122), armR=(32, 122), legL=4, legR=4, lean=0, head=8),
    "wave":      dict(armL=(10, -6), armR=(150, 28), legL=3, legR=3, lean=-2, head=-4),
    "point":     dict(armL=(10, -6), armR=(88, 4), legL=3, legR=5, lean=-3, head=-3),
    "pointL":    dict(armL=(88, 4), armR=(10, -6), legL=5, legR=3, lean=3, head=3),
    "present":   dict(armL=(10, -6), armR=(55, 40), legL=3, legR=4, lean=0, head=-4),
    "think":     dict(armL=(22, -128), armR=(-8, -150), legL=3, legR=3, lean=0, head=-8),
    "celebrate": dict(armL=(155, 15), armR=(155, 15), legL=10, legR=10, lean=0, head=0),
    "hold":      dict(armL=(22, -96), armR=(22, -96), legL=3, legR=3, lean=0, head=0),
    "holdup":    dict(armL=(10, -6), armR=(120, 60), legL=3, legR=4, lean=-2, head=-6),
    "cross":     dict(armL=(-6, -120), armR=(-6, -120), legL=5, legR=5, lean=0, head=0),
    "facepalm":  dict(armL=(10, -6), armR=(-4, -165), legL=3, legR=3, lean=2, head=10),
    "shake":     dict(armL=(10, -6), armR=(48, -60), legL=3, legR=3, lean=-3, head=-2),
    "shakeL":    dict(armL=(48, -60), armR=(10, -6), legL=3, legR=3, lean=3, head=2),
    "fistup":    dict(armL=(10, -6), armR=(140, -10), legL=4, legR=4, lean=-2, head=-4),
    "angry":     dict(armL=(22, -40), armR=(22, -40), legL=8, legR=8, lean=4, head=6),
}

MOUTHS = ("smile", "flat", "open", "grin", "frown", "o")

_URI: dict = {}


def data_uri(path, px: int = 256) -> str:
    """A PNG as an inline data URI, downscaled to `px` (inline images are ready on the first frame)."""
    import base64
    import io
    from PIL import Image
    key = (str(path), px)
    if key not in _URI:
        im = Image.open(path).convert("RGBA")
        im.thumbnail((px, px), Image.LANCZOS)
        b = io.BytesIO()
        im.save(b, "PNG", optimize=True)
        _URI[key] = "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
    return _URI[key]


def _f(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


class Char:
    _seq = 0

    def __init__(self, c, x: float, y: float, s: float = 1.0, face: int = 0, *,
                 shirt: str = INK, pattern: str | None = None, pattern_color: str | None = None,
                 jacket: str | None = None, tie: str | None = None, collar: str | None = None,
                 hair: str = "short", hair_color: str = INK, glasses: bool = False,
                 mustache: bool = False, beard: bool = False, sunglasses: bool = False,
                 number: str | None = None, mouth: str = "smile", pose: str = "rest",
                 brows: str = "calm", blush: bool = True, cap: str | None = None, scarf: str | None = None,
                 sleeves: str = "long", legwear: str | None = None, legwear_color: str = INK,
                 socks: str | None = None, shoes: str = "shoes", shoe_color: str = INK,
                 crest: str | None = None, pocket: str | None = None, pin: str | None = None,
                 cuffs: bool = False, belt: str | None = None, skin: str | None = None,
                 held: dict | None = None):
        Char._seq += 1
        self.c, self.id = c, f"ch{Char._seq}"
        self.x, self.y, self.s, self.face = x, y, s, face
        self.look = dict(shirt=shirt, pattern=pattern, pattern_color=pattern_color, jacket=jacket, tie=tie,
                         collar=collar, hair=hair, hair_color=hair_color, glasses=glasses, mustache=mustache,
                         beard=beard, sunglasses=sunglasses, number=number, brows=brows, blush=blush, cap=cap,
                         scarf=scarf, sleeves=sleeves, legwear=legwear, legwear_color=legwear_color, socks=socks,
                         shoes=shoes, shoe_color=shoe_color, crest=crest, pocket=pocket, pin=pin, cuffs=cuffs, belt=belt)
        # acting (ep. 7, 2026-12-23): skin tone; `held` = {"R": svg, "L": svg} props drawn IN the hand (origin = the
        # palm, up = towards the elbow's far side), so they travel with every gesture and step
        self.skin = skin or FACE
        self.held = held or {}
        self._brow = brows
        self._gaze = (0.0, 0.0)
        p = POSES[pose]
        self.st = {"armL": tuple(p["armL"]), "armR": tuple(p["armR"]), "legL": p["legL"], "legR": p["legR"],
                   "lean": p["lean"], "head": p["head"], "mouth": mouth, "pos": (x, y, s)}
        self.mouth0 = mouth

    # ------------------------------------------------------------ drawing
    def sel(self, part: str) -> str:
        return f"#{self.id}-{part}"

    @staticmethod
    def _limb(y0, y1, color, w, halo=False):
        """An outlined limb segment along the local y axis: teal outline, cloth or skin fill."""
        h = f'<line x1="0" y1="{y0}" x2="0" y2="{y1}" stroke="#F2EAD3" stroke-width="{w + 12}" stroke-linecap="round"/>' if halo else ""
        return (h + f'<line x1="0" y1="{y0}" x2="0" y2="{y1}" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round"/>'
                f'<line x1="0" y1="{y0}" x2="0" y2="{y1}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')

    def _arm(self, side: str) -> str:
        sh, el = self.st[f"arm{side}"]
        sx = -SHOULDER_X if side == "L" else SHOULDER_X
        sg = 1 if side == "L" else -1
        lk = self.look
        sleeve = lk["jacket"] or lk["shirt"]
        if lk["sleeves"] == "short":
            upper = self._limb(0, UPPER, self.skin, 13) + self._limb(-2, UPPER * 0.5, sleeve, 20)
            fore = self._limb(0, FORE, self.skin, 13, halo=True)
        else:
            upper = self._limb(0, UPPER, sleeve, 18)
            fore = self._limb(0, FORE - 6, sleeve, 17, halo=True)
            if lk["cuffs"] or lk["jacket"]:
                fore += f'<line x1="0" y1="{FORE - 8}" x2="0" y2="{FORE - 1}" stroke="{lk["shirt"] if lk["jacket"] else FACE}" stroke-width="15" stroke-linecap="butt"/>'
        hand = (f'<circle cx="0" cy="{FORE + 7}" r="17" fill="#F2EAD3"/>'
                f'<circle cx="0" cy="{FORE + 7}" r="12" fill="{self.skin}" stroke="{INK}" stroke-width="4.5"/>')
        if side in self.held:                     # the prop sits upright when the arm hangs; the fingers close over it
            hand = (f'<g transform="translate(0 {FORE + 7})"><g id="{self.id}-held{side}">{self.held[side]}</g></g>' + hand)
        return (f'<g transform="translate({sx} {SHOULDER_Y})"><g id="{self.id}-arm{side}" transform="rotate({_f(sg * sh)})">'
                f'{upper}<g transform="translate(0 {UPPER})"><g id="{self.id}-fore{side}" transform="rotate({_f(sg * el)})">'
                f'{fore}{hand}</g></g></g></g>')

    def _shoe(self, L, toe, kind, color):
        k = 1.15
        d = (f'M{_f(-11 * toe)} {L - 10} q {_f(30 * toe * k)} -8 {_f(36 * toe * k)} 6 q {toe} 8 {-7 * toe} 8 '
             f'l {_f(-36 * toe * k + 7 * toe)} 0 q {_f(-5 * toe)} -6 0 -14 z')
        out = f'<path d="{d}" fill="{color}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        if kind == "boots":
            out += "".join(f'<circle cx="{_f((x) * toe)}" cy="{L + 5}" r="3" fill="{INK}"/>' for x in (-4, 10, 24))
        return out

    def _leg(self, side: str) -> str:
        a = self.st[f"leg{side}"]
        lk = self.look
        hx = -HIP_X if side == "L" else HIP_X
        sg = 1 if side == "L" else -1
        L = -HIP_Y
        toe = self.face if self.face else (-1 if side == "L" else 1)
        lw, lc = lk["legwear"], lk["legwear_color"]
        if lw == "trousers":
            body = self._limb(0, L - 16, lc, 24)
        elif lw == "shorts":
            body = self._limb(0, L - 14, self.skin, 14)
            if lk["socks"]:
                body += self._limb(L - 70, L - 14, lk["socks"], 19)
            body += self._limb(-4, 48, lc, 30)
        else:
            body = f'<line x1="0" y1="0" x2="0" y2="{L - 4}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
        foot = self._shoe(L, toe, lk["shoes"], lk["shoe_color"])
        return (f'<g transform="translate({hx} {HIP_Y})"><g id="{self.id}-leg{side}" transform="rotate({_f(sg * a)})">'
                f'{body}{foot}</g></g>')

    def _waist(self) -> str:
        lk = self.look
        lw, lc = lk["legwear"], lk["legwear_color"]
        if lw == "trousers":
            return (f'<path d="M-40 -196 L40 -196 L38 -150 Q0 -140 -38 -150 Z" fill="{lc}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                    + (f'<rect x="-42" y="-164" width="84" height="9" rx="4" fill="{lk["belt"]}"/>' if lk["belt"] else ""))
        if lw == "shorts":
            return f'<path d="M-44 -196 L44 -196 L50 -128 L6 -128 L0 -146 L-6 -128 L-50 -128 Z" fill="{lc}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
        return ""

    def _torso(self) -> str:
        lk, i = self.look, self.id
        x0, y0, w, h = -48, -304, 96, 152
        out = [f'<clipPath id="{i}-tc"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="30"/></clipPath>',
               f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="30" fill="{lk["shirt"]}"/>']
        if lk["pattern"] == "stripes":
            bars = "".join(f'<rect x="{x0 + k * 24 + 6}" y="{y0}" width="12" height="{h}" fill="{lk["pattern_color"] or INK}"/>'
                           for k in range(4))
            out.append(f'<g clip-path="url(#{i}-tc)">{bars}</g>')
        if lk["pattern"] == "halves":            # Galatasaray (ep. 8)
            out.append(f'<g clip-path="url(#{i}-tc)"><rect x="0" y="{y0}" width="{w / 2}" height="{h}" fill="{lk["pattern_color"] or INK}"/></g>')
        if lk["pattern"] == "hoops":
            bars = "".join(f'<rect x="{x0}" y="{y0 + k * 34 + 14}" width="{w}" height="14" fill="{lk["pattern_color"] or INK}"/>'
                           for k in range(4))
            out.append(f'<g clip-path="url(#{i}-tc)">{bars}</g>')
        if lk["jacket"]:
            out.append(f'<g clip-path="url(#{i}-tc)"><path d="M{x0} {y0} L-6 {y0} L0 {y0 + 70} L6 {y0} L{x0 + w} {y0} '
                       f'L{x0 + w} {y0 + h} L{x0} {y0 + h} Z" fill="{lk["jacket"]}"/>'
                       f'<path d="M-6 {y0} L0 {y0 + 70} L6 {y0} Z" fill="{lk["shirt"]}"/></g>')
            out.append(f'<path d="M-22 {y0 + 2} L-4 {y0 + 64} M22 {y0 + 2} L4 {y0 + 64}" stroke="{FACE}" stroke-width="3" opacity="0.35"/>')
        if lk["tie"]:
            out.append(f'<path d="M-6 {y0 + 2} L6 {y0 + 2} L4 {y0 + 14} L9 {y0 + 58} L0 {y0 + 70} L-9 {y0 + 58} L-4 {y0 + 14} Z" fill="{lk["tie"]}"/>')
        if lk["collar"]:
            out.append(f'<path d="M-26 {y0 + 1} Q0 {y0 + 26} 26 {y0 + 1}" fill="none" stroke="{lk["collar"]}" stroke-width="9" stroke-linecap="round"/>')
        if lk["number"]:
            out.append(f'<text x="0" y="{y0 + 92}" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="54" '
                       f'fill="{FACE}" stroke="{INK}" stroke-width="3" paint-order="stroke">{lk["number"]}</text>')
        if lk["scarf"]:
            out.append(f'<path d="M-40 {y0 + 4} Q0 {y0 + 26} 40 {y0 + 4}" fill="none" stroke="{lk["scarf"]}" stroke-width="18" stroke-linecap="round"/>'
                       f'<path d="M18 {y0 + 14} l 10 58 l 16 -4 l -8 -56 z" fill="{lk["scarf"]}"/>')
        if lk["pocket"]:
            out.append(f'<path d="M14 {y0 + 58} l 10 -9 l 6 7 l 6 -7 l 2 9 z" fill="{lk["pocket"]}"/>'
                       f'<line x1="12" y1="{y0 + 59}" x2="40" y2="{y0 + 59}" stroke="{FACE}" stroke-width="2.5" opacity=".5"/>')
        if lk["pin"]:
            out.append(f'<circle cx="-26" cy="{y0 + 36}" r="5.5" fill="{lk["pin"]}" stroke="{INK}" stroke-width="1.5"/>')
        if lk["crest"]:
            href = data_uri(lk["crest"], 160)
            out.append(f'<image href="{href}" x="12" y="{y0 + 22}" width="28" height="28" preserveAspectRatio="xMidYMid meet"/>')
        out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="30" fill="none" stroke="{INK}" stroke-width="5"/>')
        return "".join(out)

    def _hair(self, back: bool) -> str:
        hs, hc, f = self.look["hair"], self.look["hair_color"], self.face
        if back:
            if hs == "long":
                return f'<path d="M-66 -10 C-76 -90 76 -90 66 -10 L70 70 Q0 86 -70 70 Z" fill="{hc}"/>'
            if hs == "bun":
                return f'<circle cx="{-f * 30}" cy="-74" r="26" fill="{hc}"/>'
            return ""
        shapes = {
            "short": "M-61 -6 C-66 -78 66 -78 61 -6 C52 -34 28 -44 0 -44 C-28 -44 -52 -34 -61 -6 Z",
            "side": "M-62 -2 C-70 -82 66 -84 62 -6 C50 -30 24 -40 -4 -38 C-16 -52 -40 -38 -62 -2 Z",
            "quiff": "M-61 -8 C-68 -72 -20 -96 28 -92 C60 -90 74 -60 61 -10 C50 -36 30 -42 8 -40 C-4 -60 -36 -46 -61 -8 Z",
            "curly": "M-62 -4 C-82 -30 -60 -78 -30 -74 C-20 -100 20 -100 30 -74 C60 -80 82 -30 62 -4 C40 -40 -40 -40 -62 -4 Z",
            "bald": "M-62 -6 C-70 -30 -60 -34 -52 -30 L-54 4 Z M62 -6 C70 -30 60 -34 52 -30 L54 4 Z",
            "slick": "M-61 -10 C-62 -76 62 -76 61 -10 C40 -50 -40 -50 -61 -10 Z",
            "long": "M-62 -2 C-70 -84 70 -84 62 -2 C40 -40 -10 -50 -40 -30 C-48 -22 -56 -12 -62 -2 Z",
            "bun": "M-61 -6 C-66 -78 66 -78 61 -6 C40 -40 -40 -40 -61 -6 Z",
            "none": "",
        }
        d = shapes.get(hs, shapes["short"])
        out = f'<path d="{d}" fill="{hc}" transform="scale({-1 if f < 0 else 1} 1)"/>' if d else ""
        if self.look["cap"]:
            cc = self.look["cap"]
            out += (f'<path d="M-60 -18 C-62 -88 62 -88 60 -18 Z" fill="{cc}"/>'
                    f'<path d="M{_f(-10 + 60 * (f or 1))} -22 q {_f(46 * (f or 1))} -2 {_f(52 * (f or 1))} 8 l {_f(-52 * (f or 1))} 6 z" fill="{cc}"/>'
                    f'<circle cx="0" cy="-80" r="5" fill="{cc}"/>')
        return out

    def _face(self) -> str:
        lk, f, i = self.look, self.face, self.id
        ex = 21
        dx = 9 * f
        out = []
        # ears
        if lk["hair"] not in ("long",):
            for sx in (-1, 1):
                if f and sx == -f:
                    continue
                out.append(f'<ellipse cx="{sx * 60}" cy="6" rx="10" ry="14" fill="{self.skin}" stroke="{INK}" stroke-width="5"/>')
        out.append(self._hair(back=True))
        out.append(f'<ellipse cx="0" cy="0" rx="{HEAD_RX}" ry="{HEAD_RY}" fill="{self.skin}" stroke="{INK}" stroke-width="6"/>')
        if lk["blush"]:
            out.append(f'<circle cx="{-34 + dx}" cy="22" r="10" fill="#E9A99A" opacity="0.55"/>'
                       f'<circle cx="{34 + dx}" cy="22" r="10" fill="#E9A99A" opacity="0.55"/>')
        # eyes (each in its own group so it can blink around its centre), inside a gaze group (look())
        out.append(f'<g id="{i}-gaze" transform="translate(0 0)">')
        for k, sx in enumerate((-1, 1)):
            out.append(f'<g transform="translate({sx * ex + dx} -2)"><g id="{i}-eye{k}" transform="scale(1 1)">'
                       f'<ellipse cx="0" cy="0" rx="6.5" ry="8" fill="{INK}"/></g></g>')
        out.append("</g>")
        brows = {"calm": (-4, 0), "up": (-10, 0), "angry": (-4, -1), "worry": (-8, 1)}[lk["brows"]]
        for sx in (-1, 1):
            tilt = brows[1] * sx * 10
            out.append(f'<g id="{i}-browg{0 if sx < 0 else 1}" transform="translate(0 0)">')
            out.append(f'<line x1="{sx * ex + dx - 10}" y1="{-22 + brows[0] - tilt / 2}" x2="{sx * ex + dx + 10}" '
                       f'y2="{-22 + brows[0] + tilt / 2}" stroke="{INK}" stroke-width="5" stroke-linecap="round" id="{i}-brow{0 if sx < 0 else 1}"/></g>')
        if f:
            out.append(f'<path d="M{dx + 6 * f} 6 q {6 * f} 10 {-2 * f} 14" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        if lk["glasses"]:
            out.append(f'<g fill="none" stroke="{INK}" stroke-width="4.5"><circle cx="{-ex + dx}" cy="-2" r="17"/>'
                       f'<circle cx="{ex + dx}" cy="-2" r="17"/><path d="M{-ex + dx + 17} -4 q {ex - 17} -6 {2 * ex - 34} 0"/></g>')
        if lk["sunglasses"]:
            out.append(f'<g fill="{INK}"><rect x="{-ex + dx - 19}" y="-14" width="36" height="22" rx="9"/>'
                       f'<rect x="{ex + dx - 17}" y="-14" width="36" height="22" rx="9"/>'
                       f'<rect x="{-ex + dx + 14}" y="-8" width="{2 * ex - 30}" height="5"/></g>')
        if lk["beard"]:
            out.append(f'<path d="M-56 10 C-54 74 54 74 56 10 C40 34 24 38 0 38 C-24 38 -40 34 -56 10 Z" fill="{lk["hair_color"]}"/>')
        if lk["mustache"]:
            out.append(f'<path d="M{dx - 22} 26 q 11 -10 22 -3 q 11 -7 22 3 q -11 6 -22 0 q -11 6 -22 0 z" fill="{lk["hair_color"]}"/>')
        # mouths
        mx, my = dx, 34 if not lk["beard"] else 45      # inside the beard, or a grin vanishes against the face
        MC = FACE if lk["beard"] else INK
        shapes = {
            "smile": f'<path d="M-14 -2 Q0 12 14 -2" fill="none" stroke="{MC}" stroke-width="5" stroke-linecap="round"/>',
            "flat": f'<path d="M-11 2 L11 2" fill="none" stroke="{MC}" stroke-width="5" stroke-linecap="round"/>',
            "open": f'<ellipse cx="0" cy="2" rx="10" ry="11" fill="{MC}"/>',
            "grin": f'<path d="M-18 -4 Q0 24 18 -4 Z" fill="{MC}" stroke="{MC}" stroke-width="3" stroke-linejoin="round"/>',
            "frown": f'<path d="M-13 8 Q0 -4 13 8" fill="none" stroke="{MC}" stroke-width="5" stroke-linecap="round"/>',
            "o": f'<ellipse cx="0" cy="3" rx="6" ry="7" fill="{MC}"/>',
        }
        for name, d in shapes.items():
            op = 1 if name == self.st["mouth"] else 0
            out.append(f'<g id="{i}-m-{name}" opacity="{op}" transform="translate({mx} {my})">{d}</g>')
        out.append(self._hair(back=False))
        return "".join(out)

    def svg(self) -> str:
        x, y, s = self.st["pos"]
        i = self.id
        return (f'<g id="{i}-pos" transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">'
                f'<ellipse cx="0" cy="4" rx="78" ry="11" fill="{INK}" opacity="0.13"/>'
                f'<g id="{i}-bob" transform="translate(0 0)">'
                f'<g id="{i}-lean" transform="rotate({_f(self.st["lean"])})">'
                f'{self._leg("L")}{self._leg("R")}{self._waist()}'
                f'{self._torso()}'
                f'<g transform="translate(0 -302)"><g id="{i}-head" transform="rotate({_f(self.st["head"])})">'
                f'<g transform="translate(0 {HEAD_Y + 302})">{self._face()}</g></g></g>'
                f'{self._arm("L")}{self._arm("R")}'
                f'</g></g></g>')

    # ------------------------------------------------------------ animation
    def _tw(self, part, t, d, frm, to, ease="power2.inOut"):
        self.c.tw(f'tl.fromTo("{self.sel(part)}",{{attr:{{transform:"{frm}"}}}},{{attr:{{transform:"{to}"}},'
                  f'duration:{d:.3f},ease:"{ease}",immediateRender:false}},{t:.3f});')
        self.c.mark(t)

    def pose(self, t: float, name: str | None = None, d: float = 0.34, ease="back.out(1.15)", **joints):
        p = dict(POSES[name]) if name else {}
        p.update(joints)
        for side in ("L", "R"):
            k = f"arm{side}"
            if k in p:
                sg = 1 if side == "L" else -1
                (a0, e0), (a1, e1) = self.st[k], p[k]
                if a0 != a1:
                    self._tw(f"arm{side}", t, d, f"rotate({_f(sg * a0)})", f"rotate({_f(sg * a1)})", ease)
                if e0 != e1:
                    self._tw(f"fore{side}", t, d, f"rotate({_f(sg * e0)})", f"rotate({_f(sg * e1)})", ease)
                self.st[k] = tuple(p[k])
            k = f"leg{side}"
            if k in p and p[k] != self.st[k]:
                sg = 1 if side == "L" else -1
                self._tw(k, t, d, f"rotate({_f(sg * self.st[k])})", f"rotate({_f(sg * p[k])})", "power2.inOut")
                self.st[k] = p[k]
        for k in ("lean", "head"):
            if k in p and p[k] != self.st[k]:
                self._tw(k, t, d, f"rotate({_f(self.st[k])})", f"rotate({_f(p[k])})", "power2.inOut")
                self.st[k] = p[k]
        return self

    def mouth(self, t: float, shape: str):
        if shape == self.st["mouth"]:
            return self
        a, b = self.st["mouth"], shape
        self.c.tw(f'tl.set("{self.sel("m-" + a)}",{{attr:{{opacity:0}}}},{t:.3f});'
                  f'tl.set("{self.sel("m-" + b)}",{{attr:{{opacity:1}}}},{t:.3f});')
        self.st["mouth"] = b
        return self

    BROWS = {"calm": (-4, 0), "up": (-12, 0), "angry": (-2, -1.3), "worry": (-9, 1.2)}

    def brow(self, t: float, shape: str, d: float = 0.18):
        """Change the eyebrows (calm | up | angry | worry): the quickest way to read a reaction with the sound off."""
        if shape == self._brow:
            return self
        b0 = {"calm": (-4, 0), "up": (-10, 0), "angry": (-4, -1), "worry": (-8, 1)}[self.look["brows"]]
        ex, dx = 21, 9 * self.face
        import math
        def st(name, sx):
            if name == self.look["brows"] and not getattr(self, "_brow_moved", False):
                return "translate(0 0)"
            y, k = self.BROWS[name]
            rot = math.degrees(math.atan2((k - b0[1]) * sx * 10, 20))
            cx, cy = sx * ex + dx, -22 + b0[0]
            return f"translate(0 {_f(y - b0[0])}) rotate({_f(rot)} {_f(cx)} {_f(cy)})"
        for k, sx in enumerate((-1, 1)):
            a, b = st(self._brow, sx), st(shape, sx)
            if a == "translate(0 0)":
                a = f"translate(0 0) rotate(0 {_f(sx * ex + dx)} {_f(-22 + b0[0])})"
            if b == "translate(0 0)":
                b = f"translate(0 0) rotate(0 {_f(sx * ex + dx)} {_f(-22 + b0[0])})"
            self._tw(f"browg{k}", t, d, a, b)
        self._brow = shape
        self._brow_moved = True
        return self

    def look_at(self, t: float, dx: float = 0, dy: float = 0, d: float = 0.16):
        """Turn the eyes: dx −1 (left) … 1 (right), dy −1 (up) … 1 (down)."""
        g = (max(-1, min(1, dx)) * 8.0, max(-1, min(1, dy)) * 7.0)
        if g != self._gaze:
            self._tw("gaze", t, d, f"translate({_f(self._gaze[0])} {_f(self._gaze[1])})", f"translate({_f(g[0])} {_f(g[1])})")
            self._gaze = g
        return self

    def feel(self, t: float, mood: str):
        """A whole reaction at once: mouth and brows (happy, worried, shocked, angry, sad, smug, calm)."""
        m, b = {"happy": ("grin", "up"), "worried": ("frown", "worry"), "shocked": ("o", "up"), "angry": ("frown", "angry"),
                "sad": ("frown", "worry"), "smug": ("smile", "up"), "calm": ("flat", "calm"), "pleased": ("smile", "calm")}[mood]
        return self.mouth(t, m).brow(t, b)

    def let_go(self, t: float, side: str = "R", d: float = 0.12):
        """The hand lets go of its prop (the scene draws where it lands)."""
        self.c.tw(f'tl.to("{self.sel("held" + side)}",{{opacity:0,duration:{d}}},{t:.3f});')
        return self

    def take(self, t: float, side: str = "R", d: float = 0.12):
        """The held prop appears in the hand at t (hidden before)."""
        self.c.tw(f'tl.set("{self.sel("held" + side)}",{{opacity:0}},0);tl.to("{self.sel("held" + side)}",{{opacity:1,duration:{d}}},{t:.3f});')
        return self

    def move(self, t: float, d: float, x=None, y=None, s=None, ease="power2.inOut"):
        x0, y0, s0 = self.st["pos"]
        x1, y1, s1 = (x if x is not None else x0), (y if y is not None else y0), (s if s is not None else s0)
        self._tw("pos", t, d, f"translate({_f(x0)} {_f(y0)}) scale({_f(s0)})",
                 f"translate({_f(x1)} {_f(y1)}) scale({_f(s1)})", ease)
        self.st["pos"] = (x1, y1, s1)
        return self

    def enter(self, t: float, how: str = "pop", d: float = 0.5, dist: float = 900, sfx: str | None = None):
        """Bring the character in. pop = scale from 0; left/right = slide in from off-screen; drop = fall in."""
        x, y, s = self.st["pos"]
        sh = self.c.shots[-1] if getattr(self.c, "shots", None) else None
        if sh is not None and t > sh.t0 + 0.02:
            # 2026-12-21: before its entrance the character used to stand at its final place, then vanish
            # and come back in. Off stage (scale 0 / beyond the edge) from the start of the shot until then.
            self.c.tw(f'tl.set("{self.sel("pos")}",{{opacity:0}},{sh.t0:.3f});tl.set("{self.sel("pos")}",{{opacity:1}},{t:.3f});')
        if how == "pop":
            self._tw("pos", t, d, f"translate({_f(x)} {_f(y)}) scale(0.001)", f"translate({_f(x)} {_f(y)}) scale({_f(s)})", "back.out(1.3)")
        elif how in ("left", "right"):
            x0 = x - dist if how == "left" else x + dist
            self._tw("pos", t, d, f"translate({_f(x0)} {_f(y)}) scale({_f(s)})", f"translate({_f(x)} {_f(y)}) scale({_f(s)})", "power3.out")
        elif how == "drop":
            self._tw("pos", t, d + 0.2, f"translate({_f(x)} {_f(y - 1100)}) scale({_f(s)})", f"translate({_f(x)} {_f(y)}) scale({_f(s)})", "bounce.out")
            pass
        if sfx:
            self.c.sfx_at(t, sfx)
        else:
            self.c.mark(t)
        return self

    def wave(self, t: float, n: int = 3, period: float = 0.32, side="R"):
        sg = 1 if side == "L" else -1
        sh, el = self.st[f"arm{side}"]
        self.c.tw(f'tl.fromTo("{self.sel("fore" + side)}",{{attr:{{transform:"rotate({_f(sg * el)})"}}}},'
                  f'{{attr:{{transform:"rotate({_f(sg * (el - 40))})"}},duration:{period / 2:.3f},ease:"sine.inOut",'
                  f'repeat:{n * 2 - 1},yoyo:true,immediateRender:false}},{t:.3f});')
        return self

    def nod(self, t: float, n: int = 2, amp: float = 6):
        h = self.st["head"]
        self.c.tw(f'tl.fromTo("{self.sel("head")}",{{attr:{{transform:"rotate({_f(h)})"}}}},'
                  f'{{attr:{{transform:"rotate({_f(h + amp)})"}},duration:0.16,ease:"sine.inOut",repeat:{n * 2 - 1},yoyo:true,immediateRender:false}},{t:.3f});')
        return self

    def shake_head(self, t: float, n: int = 3, amp: float = 7):
        h = self.st["head"]
        self.c.tw(f'tl.fromTo("{self.sel("head")}",{{attr:{{transform:"rotate({_f(h - amp)})"}}}},'
                  f'{{attr:{{transform:"rotate({_f(h + amp)})"}},duration:0.14,ease:"sine.inOut",repeat:{n * 2 - 1},yoyo:true,immediateRender:false}},{t:.3f});'
                  f'tl.set("{self.sel("head")}",{{attr:{{transform:"rotate({_f(h)})"}}}},{t + n * 0.28:.3f});')
        return self

    def jump(self, t: float, h: float = 60):
        self.c.tw(f'tl.fromTo("{self.sel("bob")}",{{attr:{{transform:"translate(0 0)"}}}},{{attr:{{transform:"translate(0 {-h})"}},'
                  f'duration:0.18,ease:"power2.out",yoyo:true,repeat:1,immediateRender:false}},{t:.3f});')
        return self

    def walk(self, t0: float, t1: float, x1: float, step: float = 0.26, swing: float = 20):
        """Walk to x1 between t0 and t1: legs scissor, arms counter-swing, body bobs."""
        x0, y0, s0 = self.st["pos"]
        self._tw("pos", t0, t1 - t0, f"translate({_f(x0)} {_f(y0)}) scale({_f(s0)})", f"translate({_f(x1)} {_f(y0)}) scale({_f(s0)})", "none")
        self.st["pos"] = (x1, y0, s0)
        n = max(1, int((t1 - t0) / step))
        if n % 2:
            n -= 1 if n > 1 else -1
        for side, sg in (("L", 1), ("R", -1)):
            a = self.st[f"leg{side}"]
            ph = 1 if side == "L" else -1
            self.c.tw(f'tl.fromTo("{self.sel("leg" + side)}",{{attr:{{transform:"rotate({_f(sg * a - ph * swing)})"}}}},'
                      f'{{attr:{{transform:"rotate({_f(sg * a + ph * swing)})"}},duration:{step:.3f},ease:"sine.inOut",'
                      f'repeat:{n - 1},yoyo:true,immediateRender:false}},{t0:.3f});'
                      f'tl.set("{self.sel("leg" + side)}",{{attr:{{transform:"rotate({_f(sg * a)})"}}}},{t0 + n * step:.3f});')
        self.c.tw(f'tl.fromTo("{self.sel("bob")}",{{attr:{{transform:"translate(0 0)"}}}},{{attr:{{transform:"translate(0 -7)"}},'
                  f'duration:{step / 2:.3f},ease:"sine.inOut",repeat:{2 * n - 1},yoyo:true,immediateRender:false}},{t0:.3f});')
        return self

    def alive(self, t0: float, t1: float, seed: int = 0, breathe: bool = True):
        """Idle life for a shot: blinks every 2.5–5 s and a slow breathing bob."""
        r = random.Random(f"{self.id}-{seed}")
        t = t0 + r.uniform(0.6, 1.8)
        while t < t1 - 0.2:
            for k in (0, 1):
                self.c.tw(f'tl.fromTo("{self.sel(f"eye{k}")}",{{attr:{{transform:"scale(1 1)"}}}},{{attr:{{transform:"scale(1 0.12)"}},'
                          f'duration:0.06,yoyo:true,repeat:1,ease:"none",immediateRender:false}},{t:.3f});')
            t += r.uniform(2.5, 5.0)
        if breathe and t1 - t0 > 1.0:
            per = 1.4
            n = max(1, int((t1 - t0) / per))
            self.c.tw(f'tl.fromTo("{self.sel("bob")}",{{attr:{{transform:"translate(0 0)"}}}},{{attr:{{transform:"translate(0 -4)"}},'
                      f'duration:{per / 2:.3f},ease:"sine.inOut",repeat:{2 * n - 1},yoyo:true,immediateRender:false}},{t0:.3f});')
        return self

    def talk(self, t0: float, t1: float, words, rest: str | None = None):
        """Mouth flaps on each narration word between t0 and t1 (open on the word, closed between)."""
        rest = rest or self.st["mouth"]
        for w in words.words:
            if w["s"] < t0 or w["s"] >= t1:
                continue
            a, b = w["s"], min(w["e"], t1)
            if b - a < 0.08:
                continue
            self.mouth(a, "open")
            self.mouth(a + (b - a) * 0.55, "o" if (b - a) > 0.25 else rest)
            self.mouth(b, rest)
        self.mouth(t1, rest)
        return self
