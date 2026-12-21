"""Audio gate for Football Telly mixes (owner 2026-12-21: viewers complained of static while the narrator speaks;
"make sure this fix is permanent").

    python -m channels.paper_explainer.audio_check <wav> [--voice <voice stem>]

Measures, in voiced frames, how far the noise floor between the harmonics of the voice sits below the voice peaks in
2–8 kHz (where static is heard). Published eps 1–4 measured ~26 dB (static audible); the fixed chain measures ~40 dB.
The composer calls `gate()` after every mix and refuses to continue below MIN_GAP.
"""
from __future__ import annotations

import subprocess
import sys

import numpy as np

MIN_GAP = 37.0       # dB; below this the grain under the narrator is audible on headphones
SR = 44100


def _load(path, a=None, d=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{a:.3f}", "-t", f"{d:.3f}"] if a is not None else []) + \
          ["-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32)


def floor_gap(x: np.ndarray, hop: int = 2048) -> float:
    fr = 4096
    n = (len(x) - fr) // hop
    if n < 10:
        return float("nan")
    F = np.fft.rfftfreq(fr, 1 / SR)
    w = np.hanning(fr)
    band, low = (F > 2000) & (F < 8000), (F > 100) & (F < 1000)
    o = []
    for k in range(n):
        X = 20 * np.log10(np.abs(np.fft.rfft(x[k * hop:k * hop + fr] * w)) + 1e-9)
        b = X[band]
        o.append((np.percentile(b, 97) - np.percentile(b, 15), X[low].max()))
    o = np.array(o)
    voiced = o[:, 1] > np.percentile(o[:, 1], 50)
    return float(np.median(o[voiced, 0]))


def measure(path, windows: int = 10, length: float = 30.0) -> list[float]:
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                               capture_output=True, text=True).stdout.strip())
    starts = np.linspace(dur * 0.05, max(dur * 0.05, dur * 0.95 - length), windows)
    return [floor_gap(_load(path, a, length)) for a in starts]


def gate(path, log=print) -> float:
    g = [v for v in measure(path) if v == v]
    med, worst = float(np.median(g)), float(min(g))
    log(f"audio check: noise under the voice {med:.1f} dB below it (worst window {worst:.1f} dB; minimum {MIN_GAP} dB)")
    if med < MIN_GAP:
        raise SystemExit(f"AUDIO CHECK FAILED: the mix has audible grain under the narration ({med:.1f} dB < {MIN_GAP} dB). "
                         "Do not render: see docs/owner-brief.md (audio, 2026-12-21).")
    return med


if __name__ == "__main__":
    gate(sys.argv[1])
