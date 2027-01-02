"""Voiceover for an episode (ElevenLabs voices): stitched into vo/vo.wav + words.json.

The service is `tts.provider` in episode.yaml, else in the channel's channel.yaml: `ai84` (By Design With Joe, owner 2027-01-02; pipeline/ai84.py)
or `elevenlabs` (one request per paragraph, as described below).

  python -m pipeline.eleven <project_dir> [--voice ID] [--model eleven_v4] [--redo 12,14] [--gap 0.45]

Reads vo/vo.txt (paragraphs separated by blank lines). Each paragraph is generated with the paragraphs around it as
`previous_text` / `next_text` so the read flows, and cached in vo/parts/pNN.{mp3,json} keyed by a hash of its text and
settings: editing one paragraph (or `--redo N`) regenerates only that one (a paragraph whose own words did not change keeps its
take even when its neighbours changed or it moved). Words the voice mispronounces are respelled from pipeline/say.yaml. Word times come from ElevenLabs' own
character alignment, so no transcription is needed; `--verify` also runs Whisper and lists words it heard differently
(spot numbers and names read wrongly).
The API key is injected by the sandbox proxy (ELEVENLABS_API_KEY secret); never put it in files.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

import numpy as np
import requests

API = "https://api.elevenlabs.io/v1"
SR = 44100


def _key():
    return os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")


def tts(text, voice, model, prev=None, nxt=None, settings=None):
    body = {"text": text, "model_id": model}
    if prev:
        body["previous_text"] = prev
    if nxt:
        body["next_text"] = nxt
    if settings:
        body["voice_settings"] = settings
    r = requests.post(f"{API}/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_192",
                      headers={"xi-api-key": _key()}, json=body, timeout=300)
    if r.status_code != 200:
        raise SystemExit(f"ElevenLabs {r.status_code}: {r.text[:400]}")
    return r.json()


def words_from_alignment(al, offset):
    """Characters + start/end times → [{w, s, e}] split on whitespace."""
    out, cur, s, e = [], "", None, None
    for ch, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            if cur.strip():
                out.append({"w": cur, "s": round(offset + s, 3), "e": round(offset + e, 3)})
            cur, s = "", None
            continue
        if s is None:
            s = a
        cur, e = cur + ch, b
    if cur.strip():
        out.append({"w": cur, "s": round(offset + s, 3), "e": round(offset + e, 3)})
    return out


def respell(text, say):
    """What the voice reads: whole words from `say` replaced, capitals kept ("Quay" → "Key")."""
    for a, b in say.items():
        text = re.sub(rf"\b{re.escape(a)}\b", lambda m: b[:1].upper() + b[1:] if m.group()[:1].isupper() else b, text, flags=re.I)
    return text


def decode(mp3: Path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0


def build(P: Path, voice, model, gap=0.45, lead=0.25, redo=(), settings=None, say=None, provider="elevenlabs"):
    """`say` (episode.yaml tts.say): {script word: respelling the voice reads}, on top of pipeline/say.yaml. words.json keeps the script's spelling."""
    import yaml
    say = {**yaml.safe_load((Path(__file__).parent / "say.yaml").read_text()), **(say or {})}
    paras = [re.sub(r"\s+", " ", p).strip() for p in (P / "vo/vo.txt").read_text().split("\n\n") if p.strip()]
    parts = P / "vo/parts"
    parts.mkdir(parents=True, exist_ok=True)
    cfg, takes = [voice, model, settings], {}                # every take on disk, by the words it actually speaks
    for js in sorted(parts.glob("p*.json")):
        m = json.loads(js.read_text())
        if js.with_suffix(".mp3").exists() and m.get("cfg", cfg) == cfg:
            takes.setdefault("".join(m["alignment"]["characters"]), []).append((js.stem, m, js.with_suffix(".mp3").read_bytes()))
    new = {}
    if provider == "ai84":
        from pipeline import ai84
        spoken_all = [respell(x, say) for x in paras]
        left = {k: len(v) for k, v in takes.items()}
        need = []
        for i, x in enumerate(spoken_all):
            if i not in redo and left.get(x, 0) > 0:
                left[x] -= 1
            else:
                need.append(i)
        for i, mp3_, al in ai84.speak(spoken_all, need, voice, model, settings):
            new[i] = (mp3_, al)                              # also kept on disk at once: a broken run does not pay twice
            (parts / f"pnew{i:03d}.mp3").write_bytes(mp3_)
            (parts / f"pnew{i:03d}.json").write_text(json.dumps({"cfg": cfg, "alignment": al}))
    out = [np.zeros(int(lead * SR), np.float32)]
    t, words, used = lead, [], 0
    for i, text in enumerate(paras):
        prev = " ".join(paras[max(0, i - 2):i])[-1000:] or None
        nxt = paras[i + 1][:500] if i + 1 < len(paras) else None
        spoken = respell(text, say)
        key = hashlib.sha1(json.dumps([spoken, prev, nxt, voice, model, settings]).encode()).hexdigest()[:12]
        mp3, js = parts / f"p{i:02d}.mp3", parts / f"p{i:02d}.json"
        old = takes.get(spoken, []) if i not in redo and i not in new else []
        if old:
            _, meta, audio = old.pop(next((n for n, x in enumerate(old) if x[0] == js.stem), 0))
            mp3.write_bytes(audio)
            meta = {**meta, "key": key, "text": text}
            js.write_text(json.dumps(meta))
        else:
            if i in new:
                audio, al = new[i]
            else:
                d = tts(spoken, voice, model, prev, nxt, settings)
                audio, al = base64.b64decode(d["audio_base64"]), d["alignment"]
            mp3.write_bytes(audio)
            meta = {"key": key, "cfg": cfg, "provider": provider, "text": text, "alignment": al}
            js.write_text(json.dumps(meta))
            used += len(text)
            print(f"  p{i:02d} generated ({len(text)} chars)")
        x = decode(mp3)
        ws = words_from_alignment(meta["alignment"], t)
        if spoken != text:
            if len(ws) != len(text.split()):
                raise SystemExit(f"p{i:02d}: a respelling changed the number of words; keep it one word")
            for x_, w in zip(ws, text.split()):
                x_["w"] = w
        words += ws
        pad = gap + meta.get("pad", 0)                       # `pad`: extra silence, so a replaced paragraph can move the rest by whole frames
        out += [x, np.zeros(int(pad * SR), np.float32)]
        t += len(x) / SR + pad
    for js in parts.glob("p*.json"):                         # takes left over from a longer script
        if not js.stem[1:].isdigit() or int(js.stem[1:]) >= len(paras):
            js.unlink(); js.with_suffix(".mp3").unlink(missing_ok=True)
    y = np.concatenate(out)
    pcm = (np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-c:a", "pcm_s16le", str(P / "vo/vo.wav")], input=pcm, check=True)
    from pipeline.align.whisper_align import map_to_script
    (P / "words.raw.json").write_text(json.dumps(words, indent=0))
    mapped = map_to_script((P / "vo/vo.txt").read_text(), words)
    (P / "words.json").write_text(json.dumps(mapped, indent=0))
    print(f"vo.wav {len(y) / SR:.2f}s, {len(paras)} paragraphs, {len(mapped)} words, {used} characters billed")
    return paras


def verify(P: Path):
    """Whisper the finished read and list words it heard differently from the script (by paragraph)."""
    from pipeline.align.whisper_align import transcribe, norm
    heard = transcribe(str(P / "vo/vo.wav"), "small.en")
    script = json.loads((P / "words.json").read_text())
    hn = [norm(w["w"]) for w in heard]
    issues = []
    for w in script:
        near = [hn[k] for k, h in enumerate(heard) if abs(h["s"] - w["s"]) < 0.6]
        if norm(w["w"]) and norm(w["w"]) not in near and not any(norm(w["w"]) in n or n in norm(w["w"]) for n in near if n):
            issues.append((w["s"], w["w"], near))
    for s, w, near in issues:
        print(f"  {int(s // 60)}:{s % 60:05.2f}  script {w!r}  heard {near}")
    print(f"{len(issues)} word(s) to listen to")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--voice", default=None)
    ap.add_argument("--model", default=None)
    ap.add_argument("--gap", type=float, default=0.45)
    ap.add_argument("--redo", default="")
    ap.add_argument("--verify", action="store_true")
    a = ap.parse_args()
    P = Path(a.project)
    import yaml
    ep = yaml.safe_load((P / "episode.yaml").read_text())
    ch = Path(__file__).resolve().parent.parent / "channels" / str(ep.get("channel")) / "channel.yaml"
    tv = {**((yaml.safe_load(ch.read_text()) or {}).get("tts", {}) if ch.exists() else {}), **ep.get("tts", {})}
    build(P, a.voice or tv["voice"], a.model or tv.get("model", "eleven_v4"), a.gap,
          redo={int(x) for x in a.redo.split(",") if x}, settings=tv.get("settings"), say=tv.get("say"), provider=tv.get("provider", "elevenlabs"))
    if a.verify:
        verify(P)
    from pipeline import say_check                           # always: viewers noticed "quay" read as "kway" in ep14
    print("pronunciation, by sound:")
    if say_check.check(P):
        raise SystemExit("fix the words above before building on this voice: respell them in pipeline/say.yaml, or --redo their paragraph")
