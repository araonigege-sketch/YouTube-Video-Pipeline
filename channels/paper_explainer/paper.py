"""Cream paper background: soft mottling, fine grain, sparse specks and fibres, gentle vignette (cached PNG)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter


def texture(cache: Path, w: int = 1920, h: int = 1080, seed: int = 7) -> Path:
    cache.mkdir(parents=True, exist_ok=True)
    out = cache / f"paper_{w}x{h}_{seed}.png"
    if out.exists():
        return out
    r = np.random.default_rng(seed)
    base = np.array([242, 234, 211], dtype=np.float32)          # #F2EAD3
    img = np.ones((h, w, 3), np.float32) * base
    # low-frequency mottling
    low = Image.fromarray((r.random((h // 24, w // 24)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    low = np.asarray(low.filter(ImageFilter.GaussianBlur(30)), np.float32) / 255 - 0.5
    img += low[..., None] * np.array([10, 10, 12])
    # fine grain
    g = r.normal(0, 1, (h, w)).astype(np.float32)
    img += g[..., None] * 3.2
    # fibres: short faint strokes
    fib = Image.new("L", (w, h), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(fib)
    for _ in range(900):
        x, y = r.integers(0, w), r.integers(0, h)
        a = r.uniform(0, np.pi)
        L = r.uniform(6, 22)
        d.line([(x, y), (x + L * np.cos(a), y + L * np.sin(a))], fill=int(r.uniform(30, 70)), width=1)
    fib = np.asarray(fib.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    img -= fib[..., None] * np.array([40, 40, 30])
    # specks
    sp = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(sp)
    for _ in range(420):
        x, y = r.integers(0, w), r.integers(0, h)
        rad = r.choice([0.6, 0.8, 1.0, 1.3, 1.8], p=[.35, .3, .2, .1, .05])
        d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=int(r.uniform(90, 200)))
    sp = np.asarray(sp, np.float32) / 255
    img = img * (1 - sp[..., None] * 0.55) + sp[..., None] * 0.55 * np.array([110, 100, 80])
    # vignette
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2
    img *= (1 - 0.07 * np.clip(v, 0, 2))[..., None]
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(out)
    return out
