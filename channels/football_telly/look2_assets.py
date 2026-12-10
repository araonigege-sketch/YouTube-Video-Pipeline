"""Football Telly look v2 (owner, 2026-12-10): baked assets for the Athletic-Interest-grammar look on an ash-grey ground.

Everything is drawn here once, with PIL + numpy, so the browser only moves finished pictures (no CSS filters at
render time, which are slow without a GPU):
  ground()  the ash-grey grit ground: radial light, mottled concrete grain, fine speckle, a few faint scratches.
  rim()     a cut-out person with a thin light rim and a coloured glow behind (the "lit from behind" lineup look).
  neon()    a logo as a neon sign: white core, coloured glow (dark wordmarks vanish on a dark ground otherwise).
  plate()   a logo on a white paper plate with a soft shadow (full-colour crests).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

GOLD = (217, 168, 69)
ICE = (120, 170, 255)


def _noise(h, w, scale, rng):
    """Smooth value noise: random grid upscaled with bicubic resampling."""
    g = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255


def ground(out: Path, w=2304, h=1296, seed=7, centre=(86, 86, 90), edge=(38, 38, 41)):
    """Ash-grey grit. Bigger than the frame so the camera can drift and push without showing an edge."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - w * 0.5) / (w * 0.62)) ** 2 + ((yy - h * 0.45) / (h * 0.70)) ** 2)
    light = np.clip(1 - r, 0, 1) ** 1.35                                   # radial pool of light, never a linear gradient
    base = np.array(edge, np.float32) + (np.array(centre, np.float32) - np.array(edge, np.float32)) * light[..., None]
    mottle = (_noise(h, w, 180, rng) - .5) * 16 + (_noise(h, w, 60, rng) - .5) * 10 + (_noise(h, w, 14, rng) - .5) * 7
    speck = rng.random((h, w)).astype(np.float32)
    grit = np.where(speck > .985, 14, 0) - np.where(speck < .012, 12, 0) + (rng.random((h, w)) - .5) * 9
    img = base + (mottle + grit)[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")                                          # a few faint hairline scratches
    for _ in range(26):
        x, y = rng.integers(0, w), rng.integers(0, h)
        ln, ang = rng.integers(60, 260), rng.uniform(0, np.pi)
        d.line([(x, y), (x + ln * np.cos(ang), y + ln * np.sin(ang))], fill=(255, 255, 255, int(rng.integers(6, 16))), width=1)
    im.save(out, quality=94)
    return out


def _glow(alpha: Image.Image, colour, radius, strength) -> Image.Image:
    a = alpha.filter(ImageFilter.GaussianBlur(radius))
    a = a.point(lambda v: min(255, int(v * strength)))
    layer = Image.new("RGBA", alpha.size, colour + (0,))
    layer.putalpha(a)
    return layer


def rim(src: Path, out: Path, colour=GOLD, pad=260, height=1400):
    """Cut-out with a light rim and a coloured back-glow. Bottom edge stays flat (the figure stands on the frame edge)."""
    im = Image.open(src).convert("RGBA")
    if im.height < height:
        im = im.resize((round(im.width * height / im.height), height), Image.LANCZOS)
    W, H = im.width + 2 * pad, im.height + pad
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = Image.new("L", (W, H), 0)
    a.paste(im.getchannel("A"), (pad, pad))
    fade = Image.linear_gradient("L").resize((W, H)).point(lambda v: 255 - int(v * .7))   # back-light: strong up top
    for r, s, c in ((120, 1.25, colour), (36, 1.1, colour), (5, 1.0, tuple(min(255, v + 60) for v in colour))):
        g = _glow(a, c, r, s)
        g.putalpha(ImageChops.multiply(g.getchannel("A"), fade))
        canvas = Image.alpha_composite(canvas, g)
    edge = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(5)), a)        # 2 px light rim just outside the figure
    rim_l = Image.new("RGBA", (W, H), (255, 244, 225, 0))
    rim_l.putalpha(edge.point(lambda v: int(v * .55)))
    canvas = Image.alpha_composite(canvas, rim_l)
    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body.paste(im, (pad, pad))
    canvas = Image.alpha_composite(canvas, body)
    canvas.save(out)
    return out


def neon(src: Path, out: Path, colour=GOLD, width=900, pad=140):
    im = Image.open(src).convert("RGBA")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    W, H = im.width + 2 * pad, im.height + 2 * pad
    a = Image.new("L", (W, H), 0)
    a.paste(im.getchannel("A"), (pad, pad))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for r, s in ((60, 1.4), (22, 2.0), (6, 2.4)):
        canvas = Image.alpha_composite(canvas, _glow(a, colour, r, s))
    core = Image.new("RGBA", (W, H), (255, 250, 238, 0))
    core.putalpha(a)
    canvas = Image.alpha_composite(canvas, core)
    canvas.save(out)
    return out


def plate(src: Path, out: Path, box=(640, 640), pad=70, radius=48):
    im = Image.open(src).convert("RGBA")
    im.thumbnail((box[0] - 2 * pad, box[1] - 2 * pad), Image.LANCZOS)
    S = 60
    canvas = Image.new("RGBA", (box[0] + 2 * S, box[1] + 2 * S), (0, 0, 0, 0))
    sh = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle((S, S + 18, S + box[0], S + box[1] + 18), radius, fill=150)
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shadow.putalpha(sh.filter(ImageFilter.GaussianBlur(26)))
    canvas = Image.alpha_composite(canvas, shadow)
    card = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle((S, S, S + box[0], S + box[1]), radius, fill=(244, 241, 235, 255))
    canvas = Image.alpha_composite(canvas, card)
    canvas.alpha_composite(im, (S + (box[0] - im.width) // 2, S + (box[1] - im.height) // 2))
    canvas.save(out)
    return out


if __name__ == "__main__":
    import sys
    ground(Path(sys.argv[1]))


def glowlogo(src: Path, out: Path, colour=GOLD, width=600, pad=140):
    """Full-colour logo (crests, multi-colour marks) over a coloured back-glow: keeps the detail a neon silhouette loses."""
    im = Image.open(src).convert("RGBA")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    W, H = im.width + 2 * pad, im.height + 2 * pad
    a = Image.new("L", (W, H), 0)
    a.paste(im.getchannel("A"), (pad, pad))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for r, s in ((70, 1.2), (24, 1.3)):
        canvas = Image.alpha_composite(canvas, _glow(a, colour, r, s))
    canvas.alpha_composite(im, (pad, pad))
    canvas.save(out)
    return out
