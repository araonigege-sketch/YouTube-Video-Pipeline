"""The Telly Ident: Football Telly's theme, played by real orchestral samples (VSCO 2 Community Edition, CC0).

  python -m channels.football_telly.ident [--vsco DIR] [--out DIR]

Writes three cues, 48 kHz stereo, into channels/football_telly/media/ (not committed: run this to rebuild them):
  ident_intro.wav   ~4.0 s  after the hook: the telly clicks on and hums, a snare and timpani roll builds, a rising
                            four-note brass figure (A4 D5 E5 → F#5) lands on a full D major chord at 2.00 s with a
                            sub impact, timpani, cymbal and a glockenspiel shimmer. The logo locks on that hit.
  ident_outro.wav   ~9.0 s  the figure twice under the end cards: first to D major (2.00 s), then through G and A
                            to a higher landing (D5 E5 F#5 → A5) on D major at 6.00 s, ringing out.
  ident_sting.wav   ~1.3 s  chapter stinger: a whoosh, the last two notes (E5 → F#5 chord) on 0.45 s.
The timings above are the HyperFrames sting's cue points (compose.py reads IDENT_* below).

The samples: github.com/sgossner/VSCO-2-CE (CC0 1.0, no credit needed). The blobless clone fetches only the files
the score uses. VSCO names its notes an octave low (its "C3" sounds as C4), so OCT corrects that.
"""
from __future__ import annotations

import argparse
import re
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np

SR = 48000
HERE = Path(__file__).parent
VSCO_URL = "https://github.com/sgossner/VSCO-2-CE"
DEFAULT_VSCO = Path("/tmp/vsco-2-ce")
OCT = 12                       # VSCO's octave numbers are one below scientific pitch
IDENT_INTRO_HIT = 2.00         # seconds into ident_intro.wav where the chord (and the logo) lands
IDENT_OUTRO_HITS = (2.00, 6.00)
IDENT_STING_HIT = 0.45

# instrument → (folder glob, filename regex capturing note and velocity layer, pan -1..1, release seconds)
INST = {
    "tpt":   ("Brass/Trumpet/sus", r"_sus_([A-G]#?\d)_v(\d)", 0.25, 0.25),
    "tpt_s": ("Brass/Trumpet/stac", r"_stac_([A-G]#?\d)_v(\d)", 0.25, 0.12),
    "hn":    ("Brass/F Horn/sus", r"_sus_([A-G]#?\d)_v(\d)", -0.35, 0.3),
    "hn_s":  ("Brass/F Horn/stac", r"_stac_([A-G]#?\d)_v(\d)", -0.35, 0.12),
    "tbn":   ("Brass/Tenor Trombone/sus", r"_sus_([A-G]#?\d)_v(\d)", 0.4, 0.3),
    "tbn_s": ("Brass/Tenor Trombone/stac", r"_stac_([A-G]#?\d)_v(\d)", 0.4, 0.12),
    "tuba":  ("Brass/Tuba/sus", r"_sus_([A-G]#?\d)_v(\d)", 0.1, 0.35),
    "vln":   ("Strings/Violin Section/susVib", r"_([A-G]#?\d)_v(\d)", -0.5, 0.5),
    "vla":   ("Strings/Viola Section/susvib", r"_([A-G]#?\d)_v(\d)", 0.3, 0.5),
    "vc":    ("Strings/Cello Section/susvib", r"_([A-G]#?\d)_v(\d)", 0.45, 0.5),
    "cb":    ("Strings/Solo Contrabass/SusVib", r"_([A-G]#?\d)_v(\d)", 0.2, 0.5),
    "glock": ("Percussion/Glock", r"_([A-G]#?\d)()\.wav", 0.15, 1.5),
}
NEED = ["Brass/Trumpet/sus", "Brass/Trumpet/stac", "Brass/F Horn/sus", "Brass/F Horn/stac", "Brass/Tenor Trombone/sus",
        "Brass/Tenor Trombone/stac", "Brass/Tuba/sus", "Strings/Violin Section/susVib", "Strings/Viola Section/susvib",
        "Strings/Cello Section/susvib", "Strings/Solo Contrabass/SusVib", "Percussion/Glock", "Percussion/Timpani",
        "Percussion/Snare2", "Percussion/BDrum", "Percussion/BellTree", "Miscellania Raw/Misc 1/cymb"]
NOTES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def midi(name: str) -> int:
    m = re.fullmatch(r"([A-G])(#?)(-?\d)", name)
    return NOTES[m[1]] + (1 if m[2] else 0) + 12 * (int(m[3]) + 1)


def fetch(vsco: Path, need=None):
    """Blobless clone of VSCO 2 CE, then check out only the folders the score (or `need`) uses."""
    if not (vsco / ".git").exists():
        subprocess.run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout", VSCO_URL, str(vsco)], check=True)
    names = subprocess.run(["git", "-C", str(vsco), "ls-tree", "-r", "--name-only", "HEAD"], capture_output=True,
                           text=True, check=True).stdout.splitlines()
    want = [n for n in names if any(n.startswith(p) for p in (need or NEED)) and not (vsco / n).exists()]
    for i in range(0, len(want), 200):
        subprocess.run(["git", "-C", str(vsco), "checkout", "HEAD", "--", *want[i:i + 200]], check=True)


@lru_cache(None)
def wav(path: str) -> np.ndarray:
    """A sample as float32 stereo at SR, with leading silence trimmed (attack starts 4 ms in)."""
    import librosa
    y, _ = librosa.load(path, sr=SR, mono=False)
    y = np.atleast_2d(y)
    if y.shape[0] == 1:
        y = np.vstack([y, y])
    env = np.abs(y).max(0)
    i = int(np.argmax(env > env.max() * 0.02))
    return y[:, max(0, i - int(0.004 * SR)):].astype(np.float32)


class Score:
    def __init__(self, vsco: Path, length: float):
        self.v = vsco
        self.mix = np.zeros((2, int(length * SR)), np.float32)

    def _pick(self, inst, note, vel):
        folder, rx, _, _ = INST[inst]
        best = None
        for f in (self.v / folder).glob("*.wav"):
            m = re.search(rx, f.name)
            if not m:
                continue
            d = abs(midi(m[1]) + OCT - note)
            lay = int(m[2] or 1)
            score = (d, abs(lay - vel), "rr2" in f.name)
            if best is None or score < best[0]:
                best = (score, f, midi(m[1]) + OCT)
        return best[1], best[2]

    def put(self, y, t, gain=1.0, pan=0.0):
        a = int(t * SR)
        y = y[:, : self.mix.shape[1] - a]
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        self.mix[0, a:a + y.shape[1]] += y[0] * gain * l * 1.41
        self.mix[1, a:a + y.shape[1]] += y[1] * gain * r * 1.41

    def note(self, inst, name, t, dur, gain=1.0, vel=3, swell=0.0):
        """Play `name` (scientific pitch, e.g. "F#5") on `inst` at t for dur seconds (then its release)."""
        import librosa
        target = midi(name)
        f, have = self._pick(inst, target, vel)
        y = wav(str(f))
        st = target - have
        if st:
            y = librosa.resample(y, orig_sr=SR * 2 ** (st / 12), target_sr=SR).astype(np.float32)
        rel = INST[inst][3]
        n = min(y.shape[1], int((dur + rel) * SR))
        y = y[:, :n].copy()
        env = np.ones(n, np.float32)
        r = min(int(rel * SR), n)
        env[n - r:] *= np.linspace(1, 0, r) ** 2
        if swell:
            s = min(int(swell * SR), n)
            env[:s] *= np.linspace(0.15, 1, s) ** 1.5
        self.put(y * env, t, gain, INST[inst][2])

    def hit(self, rel_glob, t, gain=1.0, pan=0.0, dur=None, fade=0.3, shift=0):
        """A one-shot sample (first match of rel_glob), optionally retuned by `shift` semitones."""
        import librosa
        f = sorted((self.v).glob(rel_glob))[0]
        y = wav(str(f))
        if shift:
            y = librosa.resample(y, orig_sr=SR * 2 ** (shift / 12), target_sr=SR).astype(np.float32)
        if dur:
            n = min(y.shape[1], int(dur * SR))
            y = y[:, :n].copy()
            r = min(int(fade * SR), n)
            y[:, n - r:] *= np.linspace(1, 0, r) ** 2
        self.put(y, t, gain, pan)

    def chord(self, voicing: dict, t, dur, gain=1.0, vel=3, swell=0.0):
        for inst, names in voicing.items():
            for nm in names.split():
                self.note(inst, nm, t, dur, gain, vel, swell)

    # ---- synthesised sounds (no samples exist for these) ----
    def click(self, t, gain=0.5):
        n = int(0.09 * SR)
        k = np.arange(n) / SR
        rng = np.random.default_rng(7)
        y = rng.standard_normal(n) * np.exp(-k * 160) * 0.6 + np.sin(2 * np.pi * 70 * k) * np.exp(-k * 45)
        self.put(np.vstack([y, y]).astype(np.float32), t, gain)

    def hum(self, t, dur, gain=0.06):
        n = int(dur * SR)
        k = np.arange(n) / SR
        y = sum(np.sin(2 * np.pi * 50 * h * k) / h for h in (1, 2, 3, 5)) + 0.15 * np.sin(2 * np.pi * 15734 * k)
        env = np.minimum(1, k / 0.05) * np.minimum(1, (dur - k) / 0.35).clip(0)
        self.put(np.vstack([y * env, y * env]).astype(np.float32), t, gain)

    def sub(self, t, gain=0.9, dur=1.1):
        n = int(dur * SR)
        k = np.arange(n) / SR
        f = 34 + 30 * np.exp(-k * 6)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-k * 3.2) * np.minimum(1, k / 0.004)
        self.put(np.vstack([y, y]).astype(np.float32), t, gain)

    def whoosh(self, t, dur, gain=0.35, rise=True):
        from scipy.signal import butter, sosfilt
        n = int(dur * SR)
        rng = np.random.default_rng(3)
        x = rng.standard_normal((2, n))
        y = np.zeros_like(x)
        steps = 24
        for i in range(steps):
            a, b = i * n // steps, (i + 1) * n // steps
            fr = (i + 0.5) / steps
            fc = 300 * (12 ** (fr if rise else 1 - fr))
            sos = butter(2, [fc * 0.6, min(fc * 1.8, SR / 2 - 100)], "bandpass", fs=SR, output="sos")
            y[:, a:b] = sosfilt(sos, x[:, max(0, a - 2000):b])[:, -(b - a):]
        k = np.linspace(0, 1, n)
        env = (np.sin(np.pi * k ** (0.7 if rise else 1.4))) ** 2
        self.put((y * env).astype(np.float32), t, gain)

    def render(self, wet=0.22, rt=1.9) -> np.ndarray:
        """Hall reverb (convolution with a decaying stereo noise tail), then peak to -1 dBFS."""
        from scipy.signal import fftconvolve
        n = int(rt * SR)
        k = np.arange(n) / SR
        rng = np.random.default_rng(11)
        ir = rng.standard_normal((2, n)) * np.exp(-k * 6.9 / rt)
        ir[:, : int(0.012 * SR)] = 0
        ir /= np.abs(ir).sum(1, keepdims=True) ** 0.5 * 9
        dry = self.mix
        rev = np.vstack([fftconvolve(dry[c], ir[c])[: dry.shape[1]] for c in (0, 1)])
        y = dry + wet * rev / max(1e-9, np.abs(rev).max()) * np.abs(dry).max()
        y = np.tanh(y / np.abs(y).max() * 1.3) / np.tanh(1.3)
        return (y * 10 ** (-1 / 20)).astype(np.float32)


D_MAJOR = {"tpt": "A4 D5 F#5", "hn": "D4 F#4 A4", "tbn": "F#3 A3", "tuba": "D2", "vc": "D3", "cb": "D2"}
G_MAJOR = {"hn": "D4 G4 B4", "tbn": "G3 B3", "tuba": "G1", "vla": "D4", "vc": "G2", "cb": "G1"}
A_MAJOR = {"hn": "C#4 E4 A4", "tbn": "A3 E3", "tuba": "A1", "vla": "E4", "vc": "A2", "cb": "A1"}


def figure(s: Score, notes: str, land: float, gain=0.9):
    """The Telly figure: three triplet pickups into the landing note (trumpet over horn, staccato)."""
    beat = 0.5 / 3
    for i, nm in enumerate(notes.split()):
        t = land - beat * (3 - i)
        s.note("tpt_s", nm, t, 0.14, gain, vel=3)
        lower = midi(nm) - 12
        s.note("hn_s", _name(lower), t, 0.14, gain * 0.6, vel=3)
        s.hit("Percussion/Snare2-HitSN*v3*", t, 0.25 * gain, 0.1)


def _name(m: int) -> str:
    n = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][m % 12]
    return f"{n}{m // 12 - 1}"


def landing(s: Score, t, dur, top="F#5", gain=1.0, big=True):
    v = dict(D_MAJOR)
    v["tpt"] = " ".join(sorted({"A4", "D5", top}, key=midi))
    s.chord(v, t, dur, gain * 0.8, vel=3)
    s.note("tpt_s", top, t, 0.12, gain, vel=3)
    s.hit("Percussion/Timpani/Timpani3_Hit_v4_rr1*", t, 0.9 * gain, shift=1)       # C#2 drum tuned to D2
    s.hit("Percussion/BDrumNewhit_v7_rr1*", t, 0.8 * gain)
    s.sub(t, 0.7 * gain)
    if big:
        s.hit("Miscellania Raw/Misc 1/cymb_timp.wav", t, 0.35 * gain, dur=dur + 1.2, fade=0.9)
        for i, nm in enumerate("D6 F#6 A6 D7 F#7".split()):          # shimmer: a fast D major glockenspiel run
            s.note("glock", nm, t + 0.03 + i * 0.045, dur + 0.6 - i * 0.1, 0.22 * gain)
        s.hit("Percussion/BellTree_Stroke1*", t + 0.05, 0.3 * gain, -0.3)


def roll(s: Score, t0, t1, gain=0.6, shift=0):
    """Snare and timpani roll (the C2 drum, tuned to D2 plus `shift`) from t0 up to the hit at t1."""
    s.hit("Percussion/Snare2-rollSN*", t0, gain * 0.5, dur=t1 - t0, fade=0.05)
    s.hit("Percussion/Timpani/Rolls/Timpani2_Roll_v5*", t0, gain, dur=t1 - t0 + 0.05, fade=0.08, shift=2 + shift)


def intro(v: Path) -> np.ndarray:
    s = Score(v, 4.2)
    h = IDENT_INTRO_HIT
    s.click(0.0)
    s.hum(0.02, 1.95)
    roll(s, 0.35, h)
    s.chord({"vc": "D3", "cb": "D2"}, 0.6, h - 0.6 + 1.2, 0.35, vel=2, swell=1.2)
    figure(s, "A4 D5 E5", h)
    landing(s, h, 1.35, "F#5")
    return s.render()


def outro(v: Path) -> np.ndarray:
    s = Score(v, 9.2)
    h1, h2 = IDENT_OUTRO_HITS
    s.chord({"vln": "A4 D5", "vla": "F#4", "vc": "D3", "cb": "D2"}, 0.0, 1.9, 0.35, vel=2, swell=1.5)
    roll(s, 0.9, h1, 0.45)
    figure(s, "A4 D5 E5", h1)
    landing(s, h1, 1.3, "F#5", 0.85, big=False)
    s.chord(G_MAJOR, 3.5, 1.0, 0.55, vel=2, swell=0.3)
    s.chord({"vln": "B4 D5"}, 3.5, 1.0, 0.3, vel=2, swell=0.3)
    s.chord(A_MAJOR, 4.5, 1.0, 0.6, vel=3, swell=0.2)
    s.chord({"vln": "C#5 E5"}, 4.5, 1.0, 0.32, vel=2, swell=0.2)
    roll(s, 4.4, h2, 0.6, shift=-5)                   # on A, the dominant
    figure(s, "D5 E5 F#5", h2)
    landing(s, h2, 2.0, "A5", 1.0)
    s.chord({"vln": "A4 D5 F#5", "vla": "A4"}, h2, 2.2, 0.35, vel=2)
    return s.render(wet=0.26, rt=2.3)


def sting(v: Path) -> np.ndarray:
    s = Score(v, 1.4)
    h = IDENT_STING_HIT
    s.whoosh(0.0, h + 0.1, 0.45)
    s.note("tpt_s", "E5", h - 0.5 / 3, 0.14, 0.9)
    s.note("hn_s", "E4", h - 0.5 / 3, 0.14, 0.55)
    landing(s, h, 0.5, "F#5", 0.9, big=False)
    s.hit("Miscellania Raw/Misc 1/cymb_timp.wav", h, 0.25, dur=0.9, fade=0.6)
    return s.render(wet=0.2, rt=1.4)


def save(y: np.ndarray, path: Path):
    import soundfile as sf
    path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(path), y.T, SR, subtype="PCM_24")
    print(f"{path}  {y.shape[1] / SR:.2f}s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vsco", type=Path, default=DEFAULT_VSCO)
    ap.add_argument("--out", type=Path, default=HERE / "media")
    a = ap.parse_args()
    fetch(a.vsco)
    for name, fn in (("intro", intro), ("outro", outro), ("sting", sting)):
        save(fn(a.vsco), a.out / f"ident_{name}.wav")


if __name__ == "__main__":
    main()
