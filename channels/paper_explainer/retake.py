"""Re-narrate single sentences of a take and splice them in, at the pauses around them.

    python -m channels.paper_explainer.retake projects/<slug> <part> "<sentence as written>" ["<sentence>" ...]

A retake of one slip costs that sentence's characters, not the whole part's. The new sentence is cut from its
own first sound to its last and placed where the old one was, with the same silence before and after it, its
level matched to the old reading. The cuts fall in the middle of the pauses around the sentence, joined with
8 ms blends, so no speech is ever cut. The spliced take is kept lossless as vo/raw/partN.flac (the first
original as partN.orig.mp3); voice.py then paces it like any other take (run it with --parts N afterwards).
"""
import base64
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

from .voice import direct, lexicon, respell, strip_tags, tts

SR = 44100


def _decode(path) -> np.ndarray:
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                                         "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()


def _silences(x: np.ndarray) -> list:
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", t.name],
                       input=x.tobytes(), check=True)
        log = subprocess.run(["ffmpeg", "-hide_banner", "-i", t.name, "-af", "silencedetect=n=-42dB:d=0.08",
                              "-f", "null", "-"], capture_output=True, text=True).stderr
    out = [(float(e) - float(d), float(e)) for e, d in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", log)]
    m = re.findall(r"silence_start: ([\d.]+)\s*$", log, re.M)        # a silence running to the end has no end line
    if m and (not out or float(m[-1]) > out[-1][1]):
        out.append((float(m[-1]), len(x) / SR))
    return out


def _tone(x: np.ndarray, n: int) -> np.ndarray:
    """n samples of room tone made from x (a quiet stretch), played back and forth."""
    rep = np.concatenate([x[::-1], x]) if len(x) else np.zeros(1, np.float32)
    return np.tile(rep, n // len(rep) + 1)[:n].astype(np.float32)


def _blend(a: np.ndarray, b: np.ndarray, n: int = int(0.008 * SR)) -> np.ndarray:
    n = min(n, len(a), len(b))
    w = np.linspace(0, 1, n, dtype=np.float32)
    return np.concatenate([a[:-n], a[-n:] * (1 - w) + b[:n] * w, b[n:]]) if n else np.concatenate([a, b])


def _from_take(take: Path, sentence: str, forms: list) -> tuple:
    """(audio, alignment) of one sentence cut from a longer reading (`take`.mp3 + .json), at the pauses around it: a
    sentence read in its paragraph keeps the paragraph's flow, one read alone comes out lower (2026-12-23)."""
    y, al = _decode(take.with_suffix(".mp3")), strip_tags(json.loads(take.with_suffix(".json").read_text()))
    ch, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    text = "".join(ch)
    s = next(x for x in forms if text.count(x) == 1)
    i0, i1 = text.index(s), text.index(s) + len(s)
    sil, D = _silences(y), len(y) / SR
    word = lambda i: next((k + 1 for k in range(i, -1, -1) if ch[k].isspace()), 0)          # start of the word holding i
    prev = next((k for k in range(i0 - 1, -1, -1) if ch[k].isalnum()), None)
    last = next(k for k in range(i1 - 1, i0, -1) if ch[k].isalnum())
    nxt = next((k for k in range(i1, len(ch)) if ch[k].isalnum()), None)
    longest = lambda c: max(c, key=lambda q: q[1] - q[0]) if c else None
    p0 = longest([q for q in sil if (st[word(prev)] - .3 if prev is not None else -1) <= q[1] <= st[i0] + .15])
    p1 = longest([q for q in sil if st[word(last)] - .3 <= q[0] and q[1] <= (st[nxt] if nxt is not None else D) + .15])
    a = max(p0[1] - .1, p0[0]) if p0 else 0.0
    b = min(p1[0] + .1, p1[1]) if p1 else D
    z = np.concatenate([np.zeros(int(.12 * SR), np.float32), y[int(a * SR):int(b * SR)], np.zeros(int(.12 * SR), np.float32)])
    mv = lambda v: round(v - a + .12, 4)
    return z, {"characters": ch[i0:i1], "character_start_times_seconds": [mv(v) for v in st[i0:i1]],
               "character_end_times_seconds": [mv(v) for v in en[i0:i1]]}, y


def _speech_level(x: np.ndarray) -> float:
    n = SR // 20
    r = np.sqrt(np.mean(x[:len(x) // n * n].reshape(-1, n) ** 2, axis=1))
    return float(np.sqrt(np.mean(r[r > r.max() * .1] ** 2)))


def retake(project: Path, part: int, sentence: str, take: Path | None = None) -> None:
    """`take`: use this recorded reading (path without suffix) instead of asking for a new one."""
    lex = lexicon(project)
    raw = project / "vo" / "raw"
    js, mp3, flac = raw / f"part{part}.json", raw / f"part{part}.mp3", raw / f"part{part}.flac"
    src = flac if flac.exists() else mp3
    rj = json.loads(js.read_text())
    tagged = rj.get("tagged") or "[" in "".join(rj["alignments"]["alignment"]["characters"])   # a directed take
    al = strip_tags(rj["alignments"]["alignment"])
    ch, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    text = "".join(ch)
    old_lex = {k: v for k, v in lex.items() if v in text}      # the respellings this take was read with
    legacy = {"Premier": "Premm-ee-uh", "Ligue 1": "Ligue One", "Téléfoot": "Tay-lay-foot"}                                 # respellings used by earlier takes
    olds = [respell(sentence, {k: v for k, v in legacy.items() if v in text})]
    for s in (sentence, respell(sentence, old_lex), respell(sentence, lex), *olds, respell(olds[0], old_lex)):
        if text.count(s) == 1:
            i0, i1 = text.index(s), text.index(s) + len(s)        # characters [i0, i1)
            break
    else:
        sys.exit(f"part{part}: sentence not found once in the take: {sentence!r}")
    x = _decode(src)
    sil = _silences(x)
    t_on, t_off = st[i0], st[i1 - 1]                            # first letter; the full stop (≈ the end of speech)
    # the pauses around the sentence: the longest silence between the previous sentence's last letter and this one's
    # first, and between this one's last letter and the next one's first (2026-12-22: taking "the first silence
    # after the full stop" could pick a pause one clause later, and the splice then dropped that clause)
    j = i0 - 1                                                  # the previous sentence's last letter (ElevenLabs
    while j >= 0 and not ch[j].isalnum():                       # times its full stop late, inside the pause)
        j -= 1
    e = i1 - 1
    while e > i0 and not ch[e].isalnum():                       # this sentence's last letter
        e -= 1
    while j > 0 and not ch[j - 1].isspace():                    # … and the starts of those words (letter times
        j -= 1                                                  # can lag the audio too)
    while e > i0 and not ch[e - 1].isspace():
        e -= 1
    t_off = st[e]
    k = i1
    while k < len(ch) and ch[k].isspace():
        k += 1
    nxt_on = st[k] if k < len(ch) else len(x) / SR
    longest = lambda c_: max(c_, key=lambda s_: s_[1] - s_[0]) if c_ else None
    p0 = longest([s_ for s_ in sil if (st[j] - 0.3 if j >= 0 else -1) <= s_[1] <= t_on + 0.15])
    p1 = longest([s_ for s_ in sil if t_off - 0.3 <= s_[0] and s_[1] <= nxt_on + 0.15])
    if p0 is not None:
        cut_a, old_on = (p0[0] + p0[1]) / 2, p0[1]
    elif i0 == 0:
        cut_a = old_on = 0.0
    else:
        sys.exit("no pause before the sentence")
    if p1 is None:
        if k < len(ch):
            sys.exit("no pause after the sentence")
        p1 = (len(x) / SR, len(x) / SR)
    cut_b, old_off = (p1[0] + p1[1]) / 2, p1[0]
    # the new reading
    if take:
        y, nal, whole = _from_take(Path(take), sentence, [sentence, respell(sentence, lex)])
        g = float(np.clip(_speech_level(x) / _speech_level(whole), 0.5, 2.0))       # reading to reading, never to the old
        low = 20 * np.log10(_speech_level(y) / _speech_level(whole))
        if low < -1.5:                                                               # a short, quiet sentence: lift it
            g *= 10 ** (min(-1.0 - low, 3.0) / 20)
        r = None                                                                    # sentence: that one may be too soft
    else:
        r = tts(direct(respell(sentence, lex)) if tagged else respell(sentence, lex))
    if r:
      with tempfile.NamedTemporaryFile(suffix=".mp3") as t:
        t.write(base64.b64decode(r["audio_base64"]))
        t.flush()
        y = _decode(t.name)
      nal = strip_tags(r["alignment"])
    while nal["characters"] and nal["characters"][0].isspace():            # the space after the tag
        nal = {**nal, **{k: nal[k][1:] for k in ("characters", "character_start_times_seconds", "character_end_times_seconds")}}
    ysil = _silences(y)
    on = ysil[0][1] if ysil and ysil[0][0] < 0.02 else 0.0
    off = ysil[-1][0] if ysil and ysil[-1][1] >= len(y) / SR - 0.02 else len(y) / SR
    rms = lambda z: float(np.sqrt(np.mean(z ** 2))) + 1e-9
    g = g if take else float(np.clip(rms(x[int(old_on * SR):int(old_off * SR)]) / rms(y[int(on * SR):int(off * SR)]), 0.7, 1.4))
    speech = y[int(on * SR):int(off * SR)] * g
    l1, l2 = int((old_on - cut_a) * SR), int((cut_b - old_off) * SR)
    quiet = x[int(old_off * SR):int(cut_b * SR)]                    # the old pause's own room tone
    seg = np.concatenate([_tone(quiet, l1), speech, _tone(quiet, l2)])
    a, b = int(cut_a * SR), int(cut_b * SR)
    z = _blend(_blend(x[:a], seg), x[b:]) if a else _blend(seg, x[b:])
    # alignment: the old sentence's characters give way to the new reading's, the rest moves by the change
    shift_new = cut_a + l1 / SR - on
    delta = len(seg) / SR - (b - a) / SR
    move = lambda v: round(v + delta, 4)                          # everything after the sentence
    al2 = {"characters": ch[:i0] + nal["characters"] + ch[i1:],
           "character_start_times_seconds": st[:i0] + [round(v + shift_new, 4) for v in nal["character_start_times_seconds"]]
           + [move(v) for v in st[i1:]],
           "character_end_times_seconds": en[:i0] + [round(v + shift_new, 4) for v in nal["character_end_times_seconds"]]
           + [move(v) for v in en[i1:]]}
    if not (raw / f"part{part}.orig.mp3").exists() and mp3.exists():
        shutil.copy(mp3, raw / f"part{part}.orig.mp3")
        shutil.copy(js, raw / f"part{part}.orig.json")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-c:a", "flac", "-sample_fmt", "s32", str(flac)], input=z.astype(np.float32).tobytes(), check=True)
    rj["alignments"] = {"alignment": al2}
    rj["tagged"] = tagged
    rj.setdefault("retakes", []).append(sentence)
    js.write_text(json.dumps(rj))
    if mp3.exists():
        mp3.unlink()
    print(f"part{part}: re-narrated {len(sentence)} chars at {cut_a:.2f}–{cut_b:.2f} s (gain {g:.2f}, {delta:+.2f} s)")


if __name__ == "__main__":
    proj, part = Path(sys.argv[1]), int(sys.argv[2])
    for s in sys.argv[3:]:
        retake(proj, part, s)
