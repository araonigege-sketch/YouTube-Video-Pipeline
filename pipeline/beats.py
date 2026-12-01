"""Music beats (librosa) so cuts can land on the music.

The edit stays anchored to the narration: a cut only moves when a beat of the music bed is within a small window
of where the words put it (edit.yaml `beat_snap: 0.18`, seconds). It may move earlier by up to that window and
later by at most `LATE` (a cut that arrives after the word it illustrates reads as late).

  python -m pipeline.beats <project>      print each track's tempo and the cut moves the current edit would get
"""
from __future__ import annotations

import json
import sys
from bisect import bisect_left
from pathlib import Path

LATE = 0.10


def track_beats(path: Path, cache_dir: Path) -> dict:
    """{tempo, beats: [s], strong: [s]} for one audio file (cached by name + size)."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    cf = cache_dir / f"{path.stem}.{path.stat().st_size}.json"
    if cf.exists():
        return json.loads(cf.read_text())
    import librosa
    import numpy as np
    y, sr = librosa.load(str(path), sr=22050, mono=True)
    env = librosa.onset.onset_strength(y=y, sr=sr)
    tempo, frames = librosa.beat.beat_track(onset_envelope=env, sr=sr)
    times = librosa.frames_to_time(frames, sr=sr)
    # strong beats: the bar position (of 4) whose beats carry the most onset energy
    strength = env[frames] if len(frames) else np.array([])
    phase = max(range(4), key=lambda k: float(strength[k::4].mean()) if len(strength[k::4]) else 0.0) if len(frames) >= 8 else 0
    d = {"tempo": float(np.atleast_1d(tempo)[0]), "beats": [round(float(t), 3) for t in times],
         "strong": [round(float(t), 3) for t in times[phase::4]]}
    cf.write_text(json.dumps(d))
    return d


def timeline(P: Path, a: float = 0.0, b: float = 1e9) -> list[float]:
    """Beat times of the music bed on the episode clock (music.json sections: start/end/offset)."""
    mj = P / "music.json"
    if not mj.exists():
        return []
    out = []
    for t in json.loads(mj.read_text())["tracks"]:
        if t["end"] <= a or t["start"] >= b:
            continue
        bt = track_beats(P / t["file"], P / "build/beats")
        off = float(t.get("offset", 0))
        # skip the first 1.5 s (fade-in) and the last 3.5 s (crossfade) of each section
        out += [t["start"] + x - off for x in bt["beats"] if t["start"] + 1.5 <= t["start"] + x - off <= t["end"] - 3.5]
    return sorted(out)


def snap(t: float, beats: list[float], win: float) -> float:
    """Nearest beat within the window (earlier by up to `win`, later by up to LATE); else t."""
    if not beats:
        return t
    i = bisect_left(beats, t)
    near = [b for b in beats[max(0, i - 1):i + 1] if -win <= b - t <= LATE]
    return min(near, key=lambda b: abs(b - t)) if near else t


def main(argv=None):
    import yaml
    argv = argv or sys.argv[1:]
    P = Path(argv[0])
    for t in json.loads((P / "music.json").read_text())["tracks"]:
        bt = track_beats(P / t["file"], P / "build/beats")
        print(f"{t['title']:28s} {bt['tempo']:6.1f} bpm  {len(bt['beats'])} beats")
    edit = yaml.safe_load((P / "edit.yaml").read_text())
    print(f"beat_snap: {edit.get('beat_snap', 'off')}")


if __name__ == "__main__":
    main()
