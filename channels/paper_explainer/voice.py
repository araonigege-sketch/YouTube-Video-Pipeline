"""Narration for Football Telly episodes: ElevenLabs "Joe", one request per script part, with character timings.

    python -m channels.paper_explainer.voice projects/<slug> [--parts 1,2] [--force]

Respellings {"Written": "Spoken"} for words the voice mispronounces (found with the phoneme check), whole words only:
channels/paper_explainer/lexicon.json holds the channel-wide ones (e.g. Premier → "PREM-ee-uh": the English league, not the film
"premiere"; every reading is then checked by ear-model, premier_check.py, because a respelling only nudges the voice); an episode's vo/lexicon.json adds its own names and wins on a clash.
words.json keeps the written form, so anchors and on-screen text use the real spelling.

Pace (owner 2026-12-21, sample "B"): Joe reads ~11% faster than Matt did, and ElevenLabs' speed setting does nothing on
eleven_v4. So his own pauses are lengthened: +0.40 s at paragraph ends, +0.22 s at sentence ends, +0.06 s at other
breaths. Each pause is stretched from its own room tone (no digital silence), and speech is never time-stretched:
the owner heard a 5% speech stretch as grainy. Result ≈ 151 wpm instead of 159.

Audio tags ("[soft-spoken, low, gentle, even tone] …", eleven_v4) may stand in the part texts: they direct the read, are
never spoken, and are stripped from the word timings (strip_tags).

Reads vo/part{N}.txt; the raw take goes to vo/raw/part{N}.mp3 + .json, the paced part to vo/part{N}.wav and
vo/part{N}.json ({"alignments": {"alignment": …}}, character times moved with the pauses); then joins the parts
(vo/join.json, 0.7 s gaps) into words.json for the composer. episode.yaml `voice:` lists the vo/part{N}.wav files.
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
# No delivery tag (owner, 2026-12-24): back to Joe exactly as in the Italian, German and French episodes, which sent the script
# alone. Ep. 7 alone was read with a tag before every paragraph ("[deep, warm, understated, …]"). Leave this empty unless he asks.
TAG = ""
GAP = 0.7
LEGACY = [("Premier", "Premm-ee-uh")]   # respellings earlier takes were read with (replaced 2026-12-23: Joe turned about 1 in 7 into "premiere")
PACE = {"paragraph": 0.40, "sentence": 0.22, "breath": 0.06}   # seconds added to the voice's own pauses (owner: "B")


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
    ipa_on = False                                         # a name written in IPA ("/sɑ̃ ʒɛəˈmæn/") is one word, spaces and all
    spoken_ipa = [v for v in (lex or {}).values() if v.startswith("/")]
    text = "".join(ch)
    for i, c in enumerate(ch):
        if c == "/" and (ipa_on or any(text.startswith(v, i) for v in spoken_ipa)):
            ipa_on = not ipa_on
        if c.isspace() and not ipa_on:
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
        for written, spoken in [*(lex or {}).items(), *LEGACY]:   # whole words only ("Noo" must not touch "Noon")
            w["w"] = re.sub(rf"(?<![\w-]){re.escape(spoken)}(?![\w-])", written, w["w"])
    split = []                                             # one spoken word for several written ones ("Leeg-uhn" →
    for w in out:                                          # "Ligue 1"): share the word's time between them
        parts = w["w"].split(" ")
        if len(parts) == 1:
            split.append(w)
            continue
        tot = sum(len(x) for x in parts)
        t = w["s"]
        for x in parts:
            d = (w["e"] - w["s"]) * len(x) / tot
            split.append({"w": x, "s": round(t, 3), "e": round(t + d, 3)})
            t += d
    out = split
    for written, spoken in (lex or {}).items():            # respellings of several words ("Ligue 1" → "Ligue One"):
        sw, ww = spoken.split(), written.split()            # word by word, when both have as many words
        if len(sw) < 2 or len(sw) != len(ww):
            continue
        for i in range(len(out) - len(sw) + 1):
            if all(re.fullmatch(rf"[\"“‘(]?{re.escape(sw[k])}[^\w-]*", out[i + k]["w"]) for k in range(len(sw))):
                for k in range(len(sw)):
                    out[i + k]["w"] = out[i + k]["w"].replace(sw[k], ww[k], 1)
    return out


def _pauses(mp3: Path, al: dict) -> list:
    """The take's pauses [(start, end, extra)] — silences between words, classed by the word before them."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp3), "-af", "silencedetect=n=-42dB:d=0.12", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    sil = [(float(e) - float(d), float(e)) for e, d in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", log)]
    ch, st = al["characters"], al["character_start_times_seconds"]
    words, cur = [], None                    # [text, start, end, paragraph-after]
    for i, c in enumerate(ch):
        if c.isspace():
            if cur:
                words.append([*cur, False])
                cur = None
            if c == "\n" and words:
                words[-1][3] = True
            continue
        e = st[i + 1] if i + 1 < len(ch) else st[i]
        cur = (cur[0] + c, cur[1], e) if cur else (c, st[i], e)
    if cur:
        words.append([*cur, False])
    last = words[-1][2] if words else 0
    out = []
    for a, b in sil:
        if a < 0.05 or b > last - 0.02:      # leading / trailing silence: the part gap handles those
            continue
        before = [w for w in words if w[1] < b - 0.05]  # the word the pause follows (ElevenLabs often lets its
        if not before or not (a - 0.1 <= before[-1][2] <= b + 0.15):   # last letter run into the silence)
            continue                          # a silence inside a word (a stop consonant): leave it
        w = before[-1]
        txt = w[0].rstrip("”’\"'")
        x = PACE["paragraph"] if w[3] else PACE["sentence"] if txt.endswith((".", "?", "!")) else PACE["breath"]
        out.append((a, b, x))
    return out


def pace(raw: Path, al: dict, out: Path) -> tuple[dict, list]:
    """Lengthen the pauses of a take (see PACE), sample-exact; returns the alignment with its times moved to match.
    Each pause grows at its middle with its own room tone, played back and forth (a palindrome has no seams)."""
    import numpy as np
    sr = 44100
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(raw), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    cuts = _pauses(raw, al)
    pieces, cur, ins = [], 0, []            # ins: (time of the insertion point, seconds added)
    for g0, g1, ex in cuts:
        m = int(round((g0 + g1) / 2 * sr))
        n = int(round(ex * sr))
        K = max(64, min(m - int(g0 * sr) - int(0.02 * sr), int(0.12 * sr)))   # room tone just before the middle
        tone = x[m - K:m]
        rep = np.concatenate([tone[::-1], tone])
        fill = np.tile(rep, n // len(rep) + 1)[:n].copy()
        f = min(int(0.005 * sr), n // 2)                                    # 5 ms blend at the far seam
        if f:
            w = np.linspace(0, 1, f, dtype=np.float32)
            fill[-f:] = fill[-f:] * (1 - w) + x[m:m + f] * w
        pieces += [x[cur:m], fill]
        cur = m
        ins.append((m / sr, n / sr))
    pieces.append(x[cur:])
    y = np.concatenate(pieces).astype(np.float32)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-",
                    "-c:a", "pcm_s24le", str(out)], input=y.tobytes(), check=True)

    def mv(t: float) -> float:
        return t + sum(d for (p_, d) in ins if t >= p_)
    moved = dict(al)
    for key in ("character_start_times_seconds", "character_end_times_seconds"):
        moved[key] = [round(mv(v), 4) for v in al[key]]
    return moved, cuts


def strip_tags(al: dict) -> dict:
    """Drop [audio tags] from an alignment (they direct the read and are never spoken): the words, pauses, anchors and
    transcript check must only see the script. The characters after a tag keep their own times."""
    ch = al["characters"]
    keep, depth = [], 0
    for i, c in enumerate(ch):
        if c == "[":
            depth += 1
        elif c == "]" and depth:
            depth -= 1
            continue
        if not depth:
            keep.append(i)
    if len(keep) == len(ch):
        return al
    return {**al, **{k: [al[k][i] for i in keep] for k in
                     ("characters", "character_start_times_seconds", "character_end_times_seconds")}}


def lexicon(project: Path) -> dict:
    lex = json.loads(CHANNEL_LEXICON.read_text()) if CHANNEL_LEXICON.exists() else {}
    own = project / "vo" / "lexicon.json"
    for f in sorted((project / "vo").glob("part*.txt")):
        lex.update(scores(f.read_text()))
    lex.update(json.loads(own.read_text()) if own.exists() else {})
    return lex


_N = "nil one two three four five six seven eight nine".split()
_SCORE = re.compile(r"(?<![\d–.-])(\d)[–-](\d)(?![\d%–-]|\.\d| (?:years|months|weeks|days|times|per cent|million|billion))")


def scores(text: str) -> dict:
    """Football scores the British way (owner 2026-12-23): 3–2 is "three-two", never "three to two"; 0 is "nil"."""
    return {m[0]: f"{_N[int(m[1])]}-{_N[int(m[2])]}" for m in _SCORE.finditer(text)}


def direct(text: str) -> str:
    """The channel's delivery tag (none since 2026-12-24) before every paragraph that has none of its own."""
    if not TAG:
        return text.strip()
    return "\n\n".join(p if p.lstrip().startswith("[") else f"{TAG} {p}" for p in re.split(r"\n\s*\n", text.strip()))


def respell(text: str, lex: dict) -> str:
    for written, spoken in lex.items():
        text = re.sub(rf"(?<![\w-]){re.escape(written)}(?![\w-])", spoken, text)
    return text


def spelled(text: str, lex: dict) -> list:
    """Written forms that are not read as they look (U-17, 2–1, WSL, 1.33bn): a transcript comes back spelled the same whichever
    way they are said, so each must be HEARD (phoneme check) before a narration is passed (owner, 2026-12-31: "U seventeen")."""
    t = re.findall(r"[^\s“”\"(),;:?!]+", text)
    t = {re.sub(r"[.’']s?$", "", x) for x in t if re.search(r"[A-Za-z]-?\d|\d-?[A-Za-z]|\d[–/-]\d|[A-Z]{2,}|[/&+]", x)}
    return sorted(x for x in t if x not in lex)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--parts", default="")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--repace", action="store_true", help="re-apply PACE to the raw takes (no new TTS)")
    a = ap.parse_args()
    vo = Path(a.project) / "vo"
    lex = lexicon(Path(a.project))
    parts = sorted(vo.glob("part*.txt"), key=lambda f: int(re.findall(r"\d+", f.stem)[0]))
    want = {int(x) for x in a.parts.split(",") if x}
    for f in parts:
        n = int(re.findall(r"\d+", f.stem)[0])
        rawd = vo / "raw"
        rawd.mkdir(exist_ok=True)
        rmp3, rjs = rawd / f"{f.stem}.mp3", rawd / f"{f.stem}.json"
        if (rawd / f"{f.stem}.flac").exists():          # a take with sentences re-narrated by retake.py (lossless)
            rmp3 = rawd / f"{f.stem}.flac"
        wav, js = f.with_suffix(".wav"), f.with_suffix(".json")
        if not (want and n not in want) and (a.force or not rmp3.exists()):
            print("generating", f.name, len(f.read_text()), "chars")
            text = direct(respell(f.read_text().strip(), lex))
            r = tts(text)
            if rmp3.suffix == ".flac":                     # a whole new take replaces the spliced one
                rmp3.unlink()
                rmp3 = rmp3.with_suffix(".mp3")
            rmp3.write_bytes(base64.b64decode(r["audio_base64"]))
            rjs.write_text(json.dumps({"voice_id": VOICE, "model_id": MODEL, "settings": SETTINGS,
                                       "alignments": {"alignment": r.get("alignment"),
                                                      "normalized_alignment": r.get("normalized_alignment")}}))
        if rmp3.exists() and (a.force or a.repace or not wav.exists() or (want and n in want)):
            rj = json.loads(rjs.read_text())
            al, cuts = pace(rmp3, strip_tags(rj["alignments"]["alignment"]), wav)
            js.write_text(json.dumps({**rj, "pace": PACE, "alignments": {"alignment": al}}))
            print(f"  paced {f.stem}: {len(cuts)} pauses, +{sum(c[2] for c in cuts):.1f} s")
    # join
    t, join, words = 0.0, [], []
    for f in parts:
        js = f.with_suffix(".json")
        mp3 = f.with_suffix(".wav") if f.with_suffix(".wav").exists() else f.with_suffix(".mp3")   # eps before pacing: mp3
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
    todo = spelled(" ".join(f.read_text() for f in parts), lex)
    if todo:
        print("LISTEN to each of these (a transcript cannot tell how they were said):", ", ".join(todo))
    from .soft_check import check as soft            # openings too low or soft (owner, 2026-12-23)
    soft(Path(a.project))
    from .premier_check import check                 # locked pronunciation: a narration with a wrong "Premier" fails here
    if check(Path(a.project)):
        sys.exit(1)


if __name__ == "__main__":
    main()
