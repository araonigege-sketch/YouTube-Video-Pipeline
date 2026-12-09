"""Football Telly sound library v2: one physical sound per visual verb (LEVEL_UP.md 9), each with 2-3 variants
so repeats never sound copied. Real percussion from VSCO 2 CE (CC0) plus sounds synthesised here.

  python -m channels.football_telly.sfx [--vsco DIR]      -> channels/football_telly/media/sfx/<kind>_<n>.wav

kind      verb                                      source
pop       a word, tag or item appears               claves / conga tap, soft
click     a list row, a tick on a table             claves, short and high
whoosh    something slides or flies in              synthesised air sweep, panned across
swish     a fast whip                               synthesised, short
shutter   a photo or a card lands                   synthesised camera shutter
paper     a document or headline slides in          synthesised paper slide
hit       a big number or reveal lands              tuned timpani + bass drum + sub
sub       a punch on a stressed word                sub drop + soft bass drum
tick      a counter running                         ratchet, short
ding      a highlight, a box drawn round a phrase   glockenspiel D + triangle
coin      money objects stacking                    sleigh bell + high glock
riser     into a reveal or a zoom-through           synthesised noise + rising tone (ends ~0.7 s in)
glitch    social posts, internet things             synthesised digital burst
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from channels.football_telly import ident as I

SR = I.SR
OUT = I.HERE / "media" / "sfx"
NEED = ["Percussion/Claves", "Percussion/Conga-Tap", "Percussion/Ratchet", "Percussion/Sleighbells", "Percussion/Triangle3",
        "Percussion/Glock", "Percussion/Timpani", "Percussion/BDrum"]
KINDS = ("pop", "click", "whoosh", "swish", "shutter", "paper", "hit", "sub", "tick", "ding", "coin", "riser", "glitch")
GAIN_DB = {"pop": 0, "click": -2, "whoosh": -3, "swish": -2, "shutter": -2, "paper": -3, "hit": 2, "sub": -3, "tick": -6,
           "ding": -4, "coin": -4, "riser": -4, "glitch": -11}       # relative to channel.yaml sfx_db


def _noise(n, seed):
    return np.random.default_rng(seed).standard_normal((2, n))


def _bandsweep(x, f0, f1, q=1.6):
    from scipy.signal import butter, sosfilt
    n = x.shape[1]
    y = np.zeros_like(x)
    steps = 32
    for i in range(steps):
        a, b = i * n // steps, (i + 1) * n // steps
        fc = f0 * (f1 / f0) ** ((i + 0.5) / steps)
        sos = butter(2, [max(30, fc / q), min(fc * q, SR / 2 - 200)], "bandpass", fs=SR, output="sos")
        y[:, a:b] = sosfilt(sos, x[:, max(0, a - 3000):b])[:, -(b - a):]
    return y


def _pan_sweep(y, p0=-0.7, p1=0.7):
    n = y.shape[1]
    p = np.linspace(p0, p1, n)
    return np.vstack([y[0] * np.cos((p + 1) * np.pi / 4), y[1] * np.sin((p + 1) * np.pi / 4)]) * 1.41


def whoosh(seed, dur=0.5, f0=350, f1=4200):
    n = int(dur * SR)
    k = np.linspace(0, 1, n)
    y = _bandsweep(_noise(n, seed), f0, f1) * np.sin(np.pi * k ** 0.8) ** 2
    return _pan_sweep(y, -0.8 + 0.3 * (seed % 2), 0.8 - 0.3 * (seed % 2))


def shutter(seed):
    n = int(0.2 * SR)
    t = np.arange(n) / SR
    x = _noise(n, seed)
    from scipy.signal import butter, sosfilt
    x = sosfilt(butter(2, 1500, "highpass", fs=SR, output="sos"), x)
    env = np.exp(-((t - 0.004) / 0.004) ** 2) + 0.75 * np.exp(-((t - 0.075 - 0.01 * seed) / 0.005) ** 2) + 0.1 * (t < 0.08)
    body = np.sin(2 * np.pi * 180 * t) * np.exp(-t * 60) * 0.25
    return x * env + body


def paper(seed):
    n = int(0.38 * SR)
    k = np.linspace(0, 1, n)
    rng = np.random.default_rng(seed)
    rustle = np.convolve(np.abs(rng.standard_normal(n)), np.ones(400) / 400, "same")
    y = _bandsweep(_noise(n, seed + 9), 1200, 5200, 2.2) * (rustle / rustle.max()) * np.sin(np.pi * k) ** 1.2
    return _pan_sweep(y, -0.3, 0.3)


def riser(seed):
    n = int(0.85 * SR)
    t = np.arange(n) / SR
    k = t / t[-1]
    y = _bandsweep(_noise(n, seed), 300, 7000, 1.4) * k ** 2.2
    tone = np.sin(2 * np.pi * np.cumsum(220 * 2 ** (2 * k)) / SR) * k ** 3 * 0.25
    y = y + tone
    y[:, int(0.75 * n):] *= np.linspace(1, 0, n - int(0.75 * n)) ** 2
    return y


def glitch(seed):
    rng = np.random.default_rng(seed)
    n = int(0.26 * SR)
    y = np.zeros((2, n))
    pos = 0
    while pos < n:
        L = int(rng.uniform(0.012, 0.045) * SR)
        f = rng.choice([180, 440, 880, 1760, 3520])
        seg = np.sign(np.sin(2 * np.pi * f * np.arange(L) / SR)) * rng.uniform(0.2, 0.6)
        seg = np.round(seg * 6) / 6
        y[rng.integers(0, 2), pos:pos + L] = seg[: n - pos]
        pos += L + int(rng.uniform(0, 0.02) * SR)
    return y


def _one(score: I.Score, fn):
    fn(score)
    y = score.mix.copy()
    return y


def build(vsco: Path, out: Path = OUT):
    I.fetch(vsco, NEED)
    out.mkdir(parents=True, exist_ok=True)
    made = {}

    def sampled(kind, k, length, fn, wet=0.12):
        s = I.Score(vsco, length)
        fn(s)
        y = s.render(wet=wet, rt=0.9)
        made[(kind, k)] = y

    for k in range(3):
        sampled("pop", k, 0.5, lambda s, k=k: s.hit(["Percussion/Claves1_Hit_v2_rr1*", "Percussion/Conga-Tap1_v1_rr2*",
                                                      "Percussion/Claves1_Hit_v1_rr2*"][k], 0, 0.8, (k - 1) * 0.3, dur=0.4, fade=0.2))
        sampled("click", k, 0.25, lambda s, k=k: s.hit(f"Percussion/Claves1_Hit_v{3 - k % 2}_rr{1 + k % 2}*", 0, 0.7, 0, dur=0.2,
                                                       fade=0.1, shift=5 + k))
        sampled("hit", k, 1.6, lambda s, k=k: (s.hit("Percussion/Timpani/Timpani3_Hit_v4_rr*", 0, 1.0, 0, shift=1 - k),
                                               s.hit(f"Percussion/BDrumNewhit_v{7 - k}_rr1*", 0, 0.9), s.sub(0, 0.6)), wet=0.18)
        sampled("sub", k, 1.0, lambda s, k=k: (s.sub(0, 0.9, 0.8), s.hit(f"Percussion/BDrumNewhit_v{4 + k}_rr2*", 0, 0.5, dur=0.6)))
        sampled("tick", k, 0.6, lambda s, k=k: s.hit("Percussion/Ratchet1-Fast*", 0, 0.6, 0, dur=0.5, fade=0.15, shift=k * 2))
        sampled("ding", k, 1.4, lambda s, k=k: (s.note("glock", ["D6", "A6", "F#6"][k], 0, 0.6, 0.8),
                                                s.hit(f"Percussion/Triangle3-Hit_v1_rr{1 + k % 2}*", 0.0, 0.25, 0.3, dur=1.2, fade=0.6)))
        sampled("coin", k, 0.9, lambda s, k=k: (s.hit("Percussion/Sleighbells_Hit*", 0, 0.5, -0.2, dur=0.6, fade=0.3, shift=k),
                                                s.note("glock", ["A6", "D7", "F#6"][k], 0.01, 0.2, 0.35)))
        made[("whoosh", k)] = whoosh(k + 1)
        made[("swish", k)] = whoosh(k + 21, 0.22, 600, 6000)
        made[("shutter", k)] = shutter(k)
        made[("paper", k)] = paper(k + 3)
        made[("riser", k)] = riser(k + 7)
        made[("glitch", k)] = glitch(k + 13)
    import soundfile as sf
    for (kind, k), y in made.items():
        y = np.atleast_2d(y)
        if y.shape[0] == 1:
            y = np.vstack([y, y])
        y = y / max(1e-9, np.abs(y).max()) * 10 ** (-1 / 20)
        sf.write(str(out / f"{kind}_{k}.wav"), y.T.astype(np.float32), SR, subtype="PCM_24")
    print(f"{len(made)} sounds in {out}")


def files(out: Path = OUT) -> dict[str, list[Path]]:
    got = {k: sorted(out.glob(f"{k}_*.wav")) for k in KINDS}
    missing = [k for k, v in got.items() if not v]
    if missing:
        raise SystemExit(f"sound library incomplete ({', '.join(missing)}): run python -m channels.football_telly.sfx")
    return got


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--vsco", type=Path, default=I.DEFAULT_VSCO)
    build(ap.parse_args().vsco)
