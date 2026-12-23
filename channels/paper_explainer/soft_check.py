"""Find sentences that open too soft or low, almost whispered (owner, 2026-12-23: "That start was too low. No one speaks that way").

    python -m channels.paper_explainer.soft_check projects/<slug>

For every sentence, the pitch (semitones) and level (dB) of its first 2 s are compared with the part's own voice. The three
openings the owner heard on ep. 7 all fell in both at once (−2.7/−1.4, −2.5/−1.4, −1.8/−2.9): score = (pitch + level) / 1.9 below
−1.7 is flagged. Replace a flagged sentence from another full reading of its paragraph (retake.retake(..., take=...)).
Short sentences ("The catch?") read a little low by nature; anything the owner could take for a whisper must go.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly

from .audio_check import _load

LIMIT = -1.7


def _features(x):
    """Per 10 ms: level (dB, 80–4000 Hz), harmonicity and pitch (Hz)."""
    y, sr = resample_poly(np.asarray(x, float), 160, 441), 16000
    n, hop = int(.04 * sr), 160
    w = np.hanning(n)
    fr = np.lib.stride_tricks.sliding_window_view(y, n)[::hop] * w
    S = np.abs(np.fft.rfft(fr, 2048)) ** 2
    F = np.fft.rfftfreq(2048, 1 / sr)
    lv = 10 * np.log10(S[:, (F >= 80) & (F < 4000)].sum(1) + 1e-12)
    ac = np.fft.irfft(S * (F < 1500), axis=1)
    wa = np.fft.irfft(np.abs(np.fft.rfft(w, 2048)) ** 2)
    r = ac / (ac[:, :1] + 1e-12) / (wa / wa[0] + 1e-3)
    a, b = sr // 300, sr // 65
    k = r[:, a:b].argmax(1)
    return lv, r[np.arange(len(r)), a + k], sr / (a + k)


def openings(project: Path) -> list:
    """[(score, start in the narration, semitones, dB, sentence)]"""
    out = []
    words = json.loads((project / "words.json").read_text())
    for p in json.loads((project / "vo/join.json").read_text())["parts"]:
        lv, h, f0 = _features(_load(str(project / p["file"]), 0, p["dur"]))
        on = lv > np.percentile(lv, 97) - 28
        v = on & (h > .6)
        mp, ml = np.median(f0[v]), 10 * np.log10(np.mean(10 ** (lv[on] / 10)))
        cur = []
        for w in words:
            if not p["start"] - .01 <= w["s"] < p["start"] + p["dur"]:
                continue
            cur.append(w)
            if re.search(r"[.?!][”’\"]?$", w["w"]):
                a = cur[0]["s"] - p["start"]
                i, j = int(a * 100), int(min(a + 2, cur[-1]["e"] - p["start"]) * 100)
                vv, o = v[i:j], on[i:j]
                q = 12 * np.log2(np.median(f0[i:j][vv]) / mp) if vv.sum() > 3 else 0.0
                m = 10 * np.log10(np.mean(10 ** (lv[i:j][o] / 10))) - ml if o.any() else -20.0   # speech only, not its pauses
                out.append((float(min(q, 0) + min(m, 0)) / 1.9, cur[0]["s"], float(q), float(m), " ".join(x["w"] for x in cur)))
                cur = []
    return out


def check(project: Path, log=print) -> list:
    R = openings(Path(project))
    bad = sorted(r for r in R if r[0] < LIMIT)
    for s, t, q, m, text in bad:
        log(f"SOFT  {int(t // 60)}:{t % 60:04.1f} (narration time)  pitch {q:+.1f} st, level {m:+.1f} dB  {text[:70]}")
    log(f"soft openings: {len(bad)} of {len(R)} sentences" + (" — listen, and replace what sounds like a whisper" if bad else " (PASS)"))
    return bad


if __name__ == "__main__":
    check(Path(sys.argv[1]))
