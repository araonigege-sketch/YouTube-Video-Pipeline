"""Phoneme (IPA) transcription of speech, to check how a narrator actually pronounced a word.

Whisper writes what was meant ("Premier" whether it was said PREM-ee-ə or pri-MEER); this writes what was said.
Model: facebook/wav2vec2-xlsr-53-espeak-cv-ft (Apache 2.0) as an int8 ONNX export,
huggingface.co/allan-valin/wav2vec2phoneme-onnx, cached in ~/.cache/ipa (downloaded on first use).

  python -m pipeline.ipa <audio> [start end]
"""
from __future__ import annotations

import json
import subprocess
import sys
import urllib.request
from functools import lru_cache
from pathlib import Path

import numpy as np

CACHE = Path.home() / ".cache/ipa"
REPO = "https://huggingface.co/allan-valin/wav2vec2phoneme-onnx/resolve/main/"


@lru_cache(1)
def _model():
    import onnxruntime as ort
    CACHE.mkdir(parents=True, exist_ok=True)
    for f in ("model.int8.onnx", "vocab.json"):
        if not (CACHE / f).exists():
            urllib.request.urlretrieve(REPO + f, CACHE / f)
    v = json.loads((CACHE / "vocab.json").read_text())
    inv = {i: p for p, i in v["vocab"].items()}
    return ort.InferenceSession(str(CACHE / "model.int8.onnx")), inv, v["blank"]


def load(path, start=None, end=None) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error"]
    if start is not None:
        cmd += ["-ss", f"{start:.3f}", "-to", f"{end:.3f}"]
    cmd += ["-i", str(path), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


def ipa(x: np.ndarray) -> str:
    """Greedy CTC decode of a 16 kHz mono waveform into space-separated phones."""
    sess, inv, blank = _model()
    if len(x) < 1600:
        x = np.pad(x, (0, 1600 - len(x)))
    logits = sess.run(None, {"wav": x[None, :].astype(np.float32)})[0][0]
    ids = logits.argmax(-1)
    out, prev = [], None
    for i in ids:
        if i != prev and i != blank and inv.get(int(i), "") not in ("<s>", "</s>", "<pad>", "<unk>"):
            out.append(inv[int(i)])
        prev = i
    return " ".join(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    print(ipa(load(a[0], *(float(t) for t in a[1:3])) if len(a) >= 3 else load(a[0])))
