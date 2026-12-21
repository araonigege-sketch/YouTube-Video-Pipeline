"""Narration for Football Telly episodes: ElevenLabs "Joe", one request per script part, with character timings.

    python -m channels.paper_explainer.voice projects/<slug> [--parts 1,2] [--force]

Respellings {"Written": "Spoken"} for words the voice mispronounces (found with the phoneme check), whole words only:
channels/paper_explainer/lexicon.json holds the channel-wide ones (e.g. Premier → "Premm-ee-uh": the English league is
PREM-ee-uh, not the film "premiere"); an episode's vo/lexicon.json adds its own names and wins on a clash.
words.json keeps the written form, so anchors and on-screen text use the real spelling.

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

# Owner 2026-12-21: "Joe" from now on (copyright snag with "Matt"; eps 1–5 first published with Matt, ep. 5 remade with Joe).
VOICE = "RmTt3XX03TONdBWTdl4k"  # Joe (the owner's cloned voice)
CHANNEL_LEXICON = Path(__file__).with_name("lexicon.json")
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


def lexicon(project: Path) -> dict:
    lex = json.loads(CHANNEL_LEXICON.read_text()) if CHANNEL_LEXICON.exists() else {}
    own = project / "vo" / "lexicon.json"
    lex.update(json.loads(own.read_text()) if own.exists() else {})
    return lex


def respell(text: str, lex: dict) -> str:
    for written, spoken in lex.items():
        text = re.sub(rf"(?<![\w-]){re.escape(written)}(?![\w-])", spoken, text)
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--parts", default="")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    vo = Path(a.project) / "vo"
    lex = lexicon(Path(a.project))
    parts = sorted(vo.glob("part*.txt"), key=lambda f: int(re.findall(r"\d+", f.stem)[0]))
    want = {int(x) for x in a.parts.split(",") if x}
    for f in parts:
        n = int(re.findall(r"\d+", f.stem)[0])
        mp3, js = f.with_suffix(".mp3"), f.with_suffix(".json")
        if (want and n not in want) or (mp3.exists() and js.exists() and not a.force):
            continue
        print("generating", f.name, len(f.read_text()), "chars")
        text = respell(f.read_text().strip(), lex)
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
