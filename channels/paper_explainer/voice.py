"""Narration for Football Telly episodes: ElevenLabs "Matt", one request per script part, with character timings.

    python -m channels.paper_explainer.voice projects/<slug> [--parts 1,2] [--force]

Optional vo/lexicon.json {"Written": "Spoken"}: respellings sent to ElevenLabs for names it mispronounces (found with the
phoneme check); words.json keeps the written form, so anchors and on-screen text use the real spelling.

Reads vo/part{N}.txt, writes vo/part{N}.mp3 and vo/part{N}.json ({"alignments": {"alignment": …}} like the
owner's history items), then joins the parts (vo/join.json, 0.7 s gaps) into words.json for the composer.
The key comes from the environment / network proxy (ELEVENLABS_API_KEY); it is never written anywhere.
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

VOICE = "WxIiHu2hLtctw4CmSagk"  # Matt, as used for the owner's Serie A episode
MODEL = "eleven_v4"
SETTINGS = {"stability": 0.52}
GAP = 0.7


def tts(text: str) -> dict:
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_192"   # owner 2026-12-21: highest quality this plan allows (PCM needs Pro)
    body = json.dumps({"text": text, "model_id": MODEL, "voice_settings": SETTINGS}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json",
                                             "xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy")})
    for k in range(4):
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            print("  retry", k + 1, e, file=sys.stderr)
            time.sleep(5 * (k + 1))
    raise SystemExit("ElevenLabs request failed")


def duration(f: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                         capture_output=True, text=True).stdout
    return float(out.strip())


def words_of(al: dict, off: float, lex: dict | None = None) -> list:
    """Characters → words with start/end (ElevenLabs' end field can hold durations: use the next start instead)."""
    ch, st = al["characters"], al["character_start_times_seconds"]
    en = al["character_end_times_seconds"]
    out, cur = [], None
    for i, c in enumerate(ch):
        if c.isspace():
            if cur:
                out.append(cur)
                cur = None
            continue
        e = max(en[i], st[i]) if en[i] >= st[i] else st[i]
        if cur is None:
            cur = {"w": c, "s": st[i], "e": e}
        else:
            cur["w"] += c
            cur["e"] = max(cur["e"], e)
    if cur:
        out.append(cur)
    for w in out:
        w["s"], w["e"] = round(w["s"] + off, 3), round(w["e"] + off, 3)
        for written, spoken in (lex or {}).items():
            if spoken in w["w"]:
                w["w"] = w["w"].replace(spoken, written)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--parts", default="")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    vo = Path(a.project) / "vo"
    lex = json.loads((vo / "lexicon.json").read_text()) if (vo / "lexicon.json").exists() else {}
    parts = sorted(vo.glob("part*.txt"), key=lambda f: int(re.findall(r"\d+", f.stem)[0]))
    want = {int(x) for x in a.parts.split(",") if x}
    for f in parts:
        n = int(re.findall(r"\d+", f.stem)[0])
        mp3, js = f.with_suffix(".mp3"), f.with_suffix(".json")
        if (want and n not in want) or (mp3.exists() and js.exists() and not a.force):
            continue
        print("generating", f.name, len(f.read_text()), "chars")
        text = f.read_text().strip()
        for written, spoken in lex.items():
            text = text.replace(written, spoken)
        r = tts(text)
        mp3.write_bytes(base64.b64decode(r["audio_base64"]))
        js.write_text(json.dumps({"voice_id": VOICE, "model_id": MODEL, "settings": SETTINGS,
                                  "alignments": {"alignment": r.get("alignment"),
                                                 "normalized_alignment": r.get("normalized_alignment")}}))
    # join
    t, join, words = 0.0, [], []
    for f in parts:
        mp3, js = f.with_suffix(".mp3"), f.with_suffix(".json")
        if not mp3.exists():
            print("missing", mp3.name)
            return
        d = duration(mp3)
        join.append({"file": f"vo/{mp3.name}", "start": round(t, 3), "dur": round(d, 3)})
        words += words_of(json.loads(js.read_text())["alignments"]["alignment"], t, lex)
        t += d + GAP
    (vo / "join.json").write_text(json.dumps({"gap": GAP, "parts": join}, indent=1))
    (Path(a.project) / "words.json").write_text(json.dumps(words))
    print(f"{len(parts)} parts, {len(words)} words, {t - GAP:.2f} s")


if __name__ == "__main__":
    main()
