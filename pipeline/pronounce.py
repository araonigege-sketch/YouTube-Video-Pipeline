"""Pronunciation bench for an ElevenLabs voice: say each candidate spelling in a sentence, cut the name out with
ElevenLabs' own character timings, and print what was actually said in IPA (pipeline/ipa.py).

  python -m pipeline.pronounce <voice_id> <tests.yaml> <out_dir> [--model eleven_v4]

tests.yaml:  - {name: "Premier League", carrier: "Next up: the {} title race.", try: ["Premier League", "Premmier League"],
                want: "p ɹ ɛ m"}       # the IPA you expect at the start (shown beside each result, not enforced)
Pick the spelling whose IPA matches, then put it in the episode's tts.say.
"""
from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path

import yaml

from pipeline.eleven import tts
from pipeline.ipa import ipa, load


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("voice")
    ap.add_argument("tests")
    ap.add_argument("out")
    ap.add_argument("--model", default="eleven_v4")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for t in yaml.safe_load(Path(a.tests).read_text()):
        print(f"\n{t['name']}   want ≈ {t.get('want', '?')}")
        for k, spell in enumerate(t["try"]):
            text = t["carrier"].format(spell)
            f = out / f"{''.join(c for c in t['name'] if c.isalnum())}_{k}.mp3"
            js = f.with_suffix(".json")
            if js.exists() and json.loads(js.read_text())["text"] == text:
                al = json.loads(js.read_text())["alignment"]
            else:
                d = tts(text, a.voice, a.model)
                f.write_bytes(base64.b64decode(d["audio_base64"]))
                al = d["alignment"]
                js.write_text(json.dumps({"text": text, "alignment": al}))
            i0 = text.index(spell)
            i1 = i0 + len(spell) - 1
            s = al["character_start_times_seconds"][i0]
            e = al["character_end_times_seconds"][i1]
            print(f"  {spell!r:34} {ipa(load(f, max(0, s - 0.03), e + 0.05))}")


if __name__ == "__main__":
    main()
