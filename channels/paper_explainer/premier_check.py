"""Standing pronunciation gate: every "Premier" in the paced parts must be PREM-ee-uh (stress on the FIRST syllable, open
"e"), never "premiere"/"pruh-MEE-uh" (owner, locked 2026-12-21, slipped 2026-12-23 when the voice direction changed: the
respelling was sent, but a respelling only nudges the voice, and a transcript spells both readings the same).

  python -m channels.paper_explainer.premier_check <project_dir>     exit 1 when any reading fails or can't be judged

Phonemes come from a wav2vec2 model (PHONEMES_DIR: vocab.json + model_int8.onnx); each word is heard with its neighbours
so its edges are never cut. The stress is read from the first vowel (ɛ/e = PREM, ə/ɚ/ɪ = "pruh-") and from the length and
loudness of syllable one against syllable two."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

D = Path(os.environ.get("PHONEMES_DIR", Path(__file__).with_name("cache") / "phonemes"))
HF = "https://huggingface.co/onnx-community/wav2vec2-lv-60-espeak-cv-ft-ONNX/resolve/main/"
GOOD, WEAK = set("ɛeæa"), set("əɚɪʌiuɜɐ")
_S = {}


def _model():
    if not _S:
        import onnxruntime as ort
        D.mkdir(parents=True, exist_ok=True)
        for name, rel in (("vocab.json", "vocab.json"), ("model_int8.onnx", "onnx/model_int8.onnx")):
            if not (D / name).exists():               # first use in a fresh container: fetched once (~300 MB)
                subprocess.run(["curl", "-sfL", "-o", str(D / name), HF + rel], check=True)
        _S["voc"] = {v: k for k, v in json.load(open(D / "vocab.json")).items()}
        _S["m"] = ort.InferenceSession(str(D / "model_int8.onnx"), providers=["CPUExecutionProvider"])
    return _S["m"], _S["voc"]


def frames(path, a, b):
    """[(phoneme, time)] heard between a and b, and the 16 kHz audio."""
    m, voc = _model()
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", str(path), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    z = (x - x.mean()) / (x.std() + 1e-7)
    ids = m.run(None, {m.get_inputs()[0].name: z[None, :]})[0][0].argmax(-1)
    step, out, prev = len(x) / 16000 / len(ids), [], -1
    for k, i in enumerate(ids):
        s = voc.get(int(i))
        if i != prev and s not in ("<pad>", "<s>", "</s>", "<unk>"):
            out.append((s, a + k * step))
        prev = i
    return out, x


def judge(path, s, e, pad=0.45):
    """(verdict, phonemes, first vowel, loudness of syllable 1 minus syllable 2 in dB) for a "Premier" spoken from s to e."""
    a = max(0, s - pad)
    ph, x = frames(path, a, e + pad)
    txt = " ".join(p for p, _ in ph)
    best = None
    for k in range(1, len(ph) - 2):                   # p ɹ V m …: the "p" is required ("from the Premier" also has ɹ V m)
        if ph[k - 1][0][0] in "pb" and ph[k][0][0] in "ɹr" and ph[k + 2][0][0] == "m" and abs(ph[k][1] - s) < .4:
            best = k
            break
    if best is None:
        return "UNCLEAR", txt, "", 0.0
    v, tv, tm = ph[best + 1][0], ph[best + 1][1], ph[best + 2][1]
    rms = lambda t0, d: 20 * np.log10(np.sqrt((x[max(0, int((t0 - a) * 16000)):int((t0 + d - a) * 16000)] ** 2).mean()) + 1e-9)
    ti = ph[best + 3][1] if best + 3 < len(ph) else tm + .07
    d = rms(tv, .07) - rms(ti, .07)
    return ("ok" if v[0] in GOOD else "WRONG"), txt, v, d


def occurrences(P: Path, stem=r"prem(?!iu|ise|at)"):
    from channels.paper_explainer.voice import words_of
    for f in sorted((P / "vo").glob("part*.json"), key=lambda q: int(re.findall(r"\d+", q.stem)[0])):
        for w in words_of(json.loads(f.read_text())["alignments"]["alignment"], 0):
            if re.match(stem, re.sub(r"[^a-z]", "", w["w"].lower())):
                yield f, w


def check(P: Path) -> int:
    """Print every reading; the number that are wrong or can't be judged (voice.py stops on any)."""
    bad = n = 0
    for f, w in occurrences(P):
        n += 1
        v, txt, vow, d = judge(f.with_suffix(".wav"), w["s"], w["e"])
        bad += v != "ok"
        print(f"{v:8} {f.stem:7} {w['s']:7.2f}  first vowel {vow or '?':3} stress {d:+5.1f} dB   {txt}")
    want = sum(len(re.findall(r"\bPremier\b", f.read_text())) for f in (P / "vo").glob("part*.txt"))
    if n != want:                                     # a reading the check didn't find is not a pass
        print(f"Premier check: {n} readings found, the script has {want}")
        bad += 1
    print(f"Premier check: PASS ({n} of {want})" if not bad else f"Premier check: {bad} to fix (python -m channels.paper_explainer.retake <project> <part> \"<sentence>\")")
    return bad


def main():
    sys.exit(1 if check(Path(sys.argv[1])) else 0)


if __name__ == "__main__":
    main()
