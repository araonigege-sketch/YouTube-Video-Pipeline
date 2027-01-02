"""Listen to the finished narration for mispronounced words (owner, 2027-01-02, after viewers roasted ep14's "kway" for "quay").

  python -m pipeline.say_check <project>      run it after every recording, before anything else is built on it

For each word in say_check.yaml that the script uses, the sound is matched against the right and the wrong reading; the closer one wins.
Then it lists the script's unusual words (not in the pronunciation dictionary): look each one up BEFORE recording, and if the voice may
get it wrong, add it to say.yaml (respelling) and say_check.yaml (sounds). Exit code 1 = something is read wrongly."""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).parent


def _clean(w):
    return re.sub(r"[^a-z']", "", w.lower().replace("’", "'")).removesuffix("'s").strip("'")


def _score(d, pcm, words):
    """Fit of these words to the sound in log units per the whole stretch (higher = closer), or None when they do not fit at all."""
    try:
        d.set_align_text(" ".join(words))
        d.start_utt()
        d.process_raw(pcm, full_utt=True)
        d.end_utt()
        seg = list(d.seg())
        got = [re.sub(r"\(\d+\)", "", s.word) for s in seg if s.word[0] not in "<["]
        return sum(math.log(max(s.ascore, 1e-300)) for s in seg) if got == words else None
    except Exception:                                        # noqa: BLE001
        return None


def judge(x16, words, k, rule):
    """(fit of the best right reading) - (fit of the best wrong one) for words[k]; > 0 = said correctly. Tried on the word with its
    neighbours, with one of them, and alone; the median of what could be measured counts."""
    from pipeline.align import align_lib as L
    got = []
    for a, b in ((k - 1, k + 2), (k - 1, k + 1), (k, k + 2), (k, k + 1)):
        if a < 0 or b > len(words):
            continue
        for pad in (0.04, 0.12):
            i, j = int(max(0, words[a]["s"] - pad) * 16000), int((words[b - 1]["e"] + pad) * 16000)
            pcm = (np.clip(np.concatenate([x16[i:j], np.zeros(3200, np.float32)]), -1, 1) * 32767).astype(np.int16).tobytes()
            ctx = [[v for v in (re.sub(r"[^a-z']", "", s.lower()) for s in L.spoken(words[n]["w"])) if v and L.lookup(v)] for n in range(a, b)]
            best = {}
            for side in ("right", "wrong"):
                for n, ph in enumerate(rule[side].split(" / ")):
                    name = f"zz{side}{'abcdef'[n]}{re.sub('[^a-z]', '', _clean(words[k]['w']))}"
                    if not L.lookup(name):
                        L.d.add_word(name, ph, True)
                    s = _score(L.d, pcm, [v for m, c in enumerate(ctx) for v in ([name] if a + m == k else c)])
                    if s is not None:
                        best[side] = max(best.get(side, -1e18), s)
            if len(best) == 2:
                got.append(best["right"] - best["wrong"])
            elif best:                                       # only one of the two readings fits the sound at all
                got.append(99.0 if "right" in best else -99.0)
    return float(np.median(got)) if got else None


def check(P: Path, log=print) -> int:
    import subprocess

    from pipeline.align import align_lib as L
    rules = yaml.safe_load((HERE / "say_check.yaml").read_text())
    words = json.loads((P / "words.json").read_text())
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(P / "vo/vo.wav"), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    bad = n = 0
    for k, w in enumerate(words):
        rule = rules.get(_clean(w["w"]))
        if not rule:
            continue
        n += 1
        m = judge(x, words, k, rule)
        said = "could not be judged, listen" if m is None else "ok" if m > 5 else "WRONG" if m < -5 else "unclear, check its sounds or record it again"
        bad += said != "ok"
        log(f"  {int(w['s'] // 60)}:{w['s'] % 60:05.2f}  {w['w']:<14} {said}" + ("" if m is None else f"  ({m:+.3f})"))
    odd = unusual(" ".join(w["w"] for w in words), rules)
    log(f"{n} risky word(s) heard, {bad} to fix; {len(odd)} unusual word(s) to look up: {', '.join(odd)}")
    return bad


def unusual(text, rules=()):
    from pipeline.align import align_lib as L
    out = {}
    for t in re.split(r"[\s\-–—/]+", text):
        c = _clean(t)
        if len(c) > 2 and not L.lookup(c) and c not in rules and not re.search(r"\d", t):
            out.setdefault(c, re.sub(r"^\W+|\W+$", "", t))
    return list(out.values())


if __name__ == "__main__":
    P = Path(sys.argv[1])
    if "--script" in sys.argv:                               # before recording: which words need looking up
        rules = yaml.safe_load((HERE / "say_check.yaml").read_text())
        text = (P / "vo/vo.txt").read_text()
        print("risky, checked by sound afterwards:", ", ".join(sorted({_clean(t) for t in text.split()} & set(rules))) or "none")
        print("look up:", ", ".join(unusual(text, rules)) or "none")
        sys.exit(0)
    sys.exit(1 if check(P) else 0)
