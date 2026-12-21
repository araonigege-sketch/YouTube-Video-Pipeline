"""Soft cartoon SFX synthesised with numpy (no licences to track): pop, whoosh, ding, thud, stamp, scribble,
rise, type, coin, tear, click, sparkle. `render_track` lays a list of (time, name, gain_db) cues on one track."""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SR = 44100


def _env(n, a=0.004, r=0.08):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / r)
    return e


def _noise(n, seed):
    return np.random.default_rng(seed).normal(0, 1, n)


def _bandpass(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def pop(seed=0):
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 28) + 380
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * _env(n, 0.002, 0.03) * 0.8


def whoosh(seed=1, dur=0.42):
    """A soft air sweep. Owner 2026-12-21 (viewers heard static under the narration): the old version filtered noise in
    separate 1024-sample blocks and butted them together, leaving a crackle. Now windowed overlap-add (Hann, 75%
    overlap) with a smooth band that sweeps up to ~2 kHz and back: seamless, and no energy up where hiss lives."""
    n = int(dur * SR)
    fr, hop = 2048, 512
    x = _noise(n + fr, seed)
    win = np.hanning(fr)
    f = np.fft.rfftfreq(fr, 1 / SR)
    out = np.zeros(n + fr)
    norm = np.zeros(n + fr)
    for k in range(0, n, hop):
        p = min(1.0, k / n)
        c = 300 + 1500 * np.sin(np.pi * p)                     # centre of the band, Hz
        mask = np.exp(-0.5 * (np.log2(np.maximum(f, 1) / c) / 0.55) ** 2)   # smooth band ~1 octave wide
        seg = np.fft.irfft(np.fft.rfft(x[k:k + fr] * win) * mask, fr)
        out[k:k + fr] += seg * win
        norm[k:k + fr] += win ** 2
    out = out[:n] / np.maximum(norm[:n], 1e-6)
    t = np.arange(n) / n
    env = np.sin(np.pi * t) ** 1.6
    y = out * env
    return y / (np.abs(y).max() + 1e-9) * 0.4


def ding(seed=2):
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in
            ((1318.5, 1, .5), (2637, .35, .25), (3951, .18, .15), (1975.5, .25, .35)))
    return x * np.minimum(1, t / 0.002) * 0.35


def thud(seed=3):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    f = 140 * np.exp(-t * 14) + 55
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.07)
    click = _bandpass(_noise(n, seed), 800, 4000) * np.exp(-t / 0.008) * 0.25
    return (body + click) * 0.9


def stamp(seed=4):
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 10) + 60) / SR) * np.exp(-t / 0.05)
    slap = _bandpass(_noise(n, seed), 600, 6000) * np.exp(-t / 0.02) * 0.6
    return (body + slap) * 0.9


def scribble(seed=5, dur=0.32):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = _bandpass(_noise(n, seed), 1800, 7000)
    am = 0.55 + 0.45 * np.sin(2 * np.pi * 26 * t)
    env = np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.05)
    return x * am * env / (np.abs(x).max() + 1e-9) * 0.4


def rise(seed=6, dur=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 300 + 900 * (t / dur) ** 1.5
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 + np.sin(4 * np.pi * np.cumsum(f) / SR) * 0.1
    return x * np.sin(np.pi * t / dur) * 0.5


def type_(seed=7, dur=0.5):
    n = int(dur * SR)
    out = np.zeros(n)
    r = np.random.default_rng(seed)
    for k in np.arange(0, dur - 0.04, 0.055):
        i = int(k * SR)
        m = int(0.02 * SR)
        out[i:i + m] += _bandpass(r.normal(0, 1, m), 2000, 8000) * np.exp(-np.arange(m) / SR / 0.004) * 0.3
    return out


def coin(seed=8):
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    a = np.sin(2 * np.pi * 1975 * t) * np.exp(-t / 0.08) * (t < 0.08)
    b = np.sin(2 * np.pi * 2637 * t) * np.exp(-(t - 0.08).clip(0) / 0.25) * (t >= 0.08)
    return (a + b) * 0.3


def tear(seed=9, dur=0.45):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = _bandpass(_noise(n, seed), 1200, 9000)
    # (no crackle impulses: owner 2026-12-21, static under the narration)
    env = np.minimum(1, t / 0.03) * np.exp(-t / 0.3)
    return x * env / (np.abs(x).max() + 1e-9) * 0.6


def click(seed=10):
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2200 * t) * np.exp(-t / 0.006) * 0.4


def sparkle(seed=11):
    n = int(0.9 * SR)
    out = np.zeros(n)
    t = np.arange(n) / SR
    for k, f in enumerate((2093, 2637, 3136, 4186)):
        i = int(k * 0.07 * SR)
        tt = t[: n - i]
        out[i:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.18) * 0.18
    return out


BANK = {"pop": pop, "whoosh": whoosh, "ding": ding, "thud": thud, "stamp": stamp, "scribble": scribble,
        "rise": rise, "type": type_, "coin": coin, "tear": tear, "click": click, "sparkle": sparkle}
LEVEL = {"pop": -3, "whoosh": -4, "ding": -6, "thud": -2, "stamp": -1, "scribble": -6, "rise": -6, "type": -6,
         "coin": -5, "tear": -3, "click": -6, "sparkle": -7}


# Owner 2026-12-21: viewers complained of static while the narrator speaks. The pencil "scribble" was band-passed
# white noise chopped at 26 Hz (static by construction) and played ~100 times an episode, always under the voice.
# The pencil now writes silently; the cue still counts as a visual change.
SILENT = {"scribble"}


def render_track(cues, end: float, out: Path, base_db: float = -20) -> Path:
    n = int(end * SR) + SR
    buf = np.zeros(n)
    cache = {}
    last = {}
    for k, (t, name, gain) in enumerate(sorted(cues)):
        if name not in BANK or name in SILENT:
            continue
        # thin out machine-gun repeats of the same sound
        if name in last and t - last[name] < 0.09:      # also drops duplicates from scenes drawn across several clips
            continue
        last[name] = t
        if name not in cache:
            cache[name] = BANK[name]()
        x = cache[name] * 10 ** ((base_db + LEVEL[name] + gain) / 20)
        # tiny pitch/level variation so repeats don't sound identical
        r = np.random.default_rng(k)
        x = x * r.uniform(0.85, 1.0)
        i = int(t * SR)
        j = min(n, i + len(x))
        buf[i:j] += x[: j - i]
    buf = buf[: int(end * SR)]
    pcm = (np.clip(buf, -1, 1) * 32767).astype(np.int16)
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return out
