"""Like & subscribe end card in the channel's style (owner rule: every video ends with it)."""
from __future__ import annotations

from channels.paper_explainer import props as p
from channels.paper_explainer.rig import Char

INK, CREAM, BRICK, MUSTARD = p.INK, p.CREAM, p.BRICK, p.MUSTARD


def _thumb():
    return (f'<path d="M-46 -6 L-46 52 L-18 52 L-18 -6 Z" fill="{CREAM}" {p.S} stroke-width="7"/>'
            f'<path d="M-18 -4 L8 -50 Q16 -64 26 -56 Q34 -50 28 -32 L22 -12 L56 -12 Q70 -10 66 6 L56 46 Q52 54 42 54 L-18 54 Z" fill="{CREAM}" {p.S} stroke-width="7"/>')


def like_subscribe(c, sh, t0, t1):
    host = Char(c, 520, 940, 1.25, face=1, hair="quiff", glasses=True, shirt=MUSTARD, collar=INK, legwear="trousers", legwear_color="#9C7B57", shoes="shoes", shoe_color="#6B4A2E", pose="rest", mouth="grin")
    sh.add(host.svg())
    host.enter(t0 + 0.05, "left", 0.5)
    host.pose(t0 + 0.45, "wave", 0.3).wave(t0 + 0.75, 3)
    host.alive(t0, t1, 3)
    # like button
    like = (f'<rect x="-190" y="-80" width="380" height="160" rx="80" fill="{CREAM}" {p.S} stroke-width="8"/>'
            f'<g transform="translate(-118 -4) scale(1.0)">{_thumb()}</g>' + p._t("LIKE", 60, 30, 76))
    sub = (f'<rect x="-280" y="-80" width="560" height="160" rx="80" fill="{BRICK}" {p.S} stroke-width="8"/>'
           + p._t("SUBSCRIBE", 0, 30, 76, CREAM))
    # owner, 2026-12-30: the channel's name is on screen at every subscribe moment
    c.item(sh, f'<rect x="-350" y="-58" width="700" height="116" rx="58" fill="{MUSTARD}" {p.S} stroke-width="8"/>' + p._t("FOOTBALL TELLY", 0, 26, 74), 1260, 180, 1, t0 + 0.1, "pop")
    li = c.item(sh, like, 1260, 390, 1, t0 + 0.35, "pop")
    si = c.item(sh, sub, 1260, 620, 1, t0 + 0.7, "pop")
    # cursor clicks subscribe → it turns ink ("subscribed")
    cur = c.item(sh, f'<path d="M0 0 L0 70 L18 54 L32 84 L44 78 L30 48 L54 48 Z" fill="{CREAM}" {p.S} stroke-width="6"/>',
                 1720, 900, 1.2, None)
    c.tween(cur, t0 + 1.2, 0.6, "translate(0 0) scale(1.2)", "translate(-380 -300) scale(1.2)", "power2.inOut")
    c.tween(si, t0 + 1.85, 0.16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(t0 + 1.85, "click")
    sub2 = (f'<rect x="-280" y="-80" width="560" height="160" rx="80" fill="{INK}" {p.S} stroke-width="8"/>'
            + p._t("SUBSCRIBED", 0, 30, 70, CREAM))
    s2 = c.item(sh, sub2, 1260, 620, 1, None)
    c.show(s2, t0 + 1.9, 0.12)
    c.sfx_at(t0 + 2.0, "sparkle")
    for k, (x, y) in enumerate(((1560, 500), (1590, 690), (960, 520))):
        c.item(sh, p.sparkle_star(26), x, y, 1, t0 + 2.0 + k * 0.08, "pop", sfx=None)
    c.tween(li, t0 + 2.4, 0.14, "translate(0 0) scale(1)", "translate(0 0) scale(1.08)", "power1.inOut", repeat=1, yoyo=True)
