"""AI84 Pro voiceovers (owner, 2027-01-02: this channel's voice from now on). Same ElevenLabs voices and models, asynchronous jobs.

`python -m pipeline.eleven <project>` calls this when `tts.provider` is `ai84`; nothing else changes. The service takes no previous/next text, so
neighbouring paragraphs are recorded in one job (up to BLOCK characters, plus the paragraph before and after as unused context) and cut apart in
the pauses: the read flows, and one paragraph can still be replaced alone. It returns phrase times only; word times come from pipeline/align/exact.py.
The key is a network secret that the sandbox proxy adds to requests for api.ai84.pro: never put it in files."""
from __future__ import annotations

import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import requests

API = "https://api.ai84.pro"
BLOCK = 1500
SR = 44100
LEVEL = 10 ** (-23.7 / 20)          # average level of the ElevenLabs takes in ep14-15, so old and new paragraphs mix
HEAD = {"xi-api-key": "proxy-injected"}


def credits() -> dict:
    return requests.get(f"{API}/v1/credits", headers=HEAD, timeout=30).json()


def _job(text, voice, model, settings):
    """One recording → mp3 bytes. Waits out busy answers; a job that failed on their side is tried three times (failed jobs are refunded)."""
    body = dict(text=text, voice_id=voice, model_id=model, output_format="mp3_44100_192", language_code="en")
    if settings:
        body["voice_settings"] = settings
    why = ""
    for attempt in range(3):
        for wait in (5, 15, 30, 60, 0):
            r = requests.post(f"{API}/v2/text-to-speech/async", headers=HEAD, json=body, timeout=60)
            if r.status_code != 429 and r.status_code < 500:
                break
            time.sleep(max(wait, int(r.headers.get("Retry-After", 0) or 0)))
        if r.status_code != 201:
            raise SystemExit(f"AI84 {r.status_code}: {r.text[:300]}")
        job, end = r.json(), time.time() + 900
        while time.time() < end:
            time.sleep(3)
            try:
                r = requests.get(f"{API}/v2/text-to-speech/async/{job['job_id']}", headers=HEAD, timeout=30)
            except requests.RequestException:
                continue
            if r.status_code != 200:
                continue
            j = r.json()["job"]
            if j["status"] == "done":
                for _ in range(5):
                    a = requests.get(f"{API}/v1/task/{job['task_id']}/audio", headers=HEAD, timeout=120)
                    if a.status_code == 200 and len(a.content) > 1000:
                        return a.content, job.get("credit_cost", 0)
                    time.sleep(4)
                raise SystemExit(f"AI84: the finished audio of job {job['job_id']} could not be downloaded ({a.status_code})")
            if j["status"] == "failed":
                why = f"{j.get('errorMessageKey')}: {j.get('errorMessage')}"
                if j.get("errorCategory") == 1:
                    raise SystemExit(f"AI84 refused the text: {why}")
                break
        else:
            raise SystemExit(f"AI84: job {job['job_id']} is still running after 15 minutes; run the command again later")
        time.sleep(10)
    raise SystemExit(f"AI84 failed three times: {why}")


def _pcm(data: bytes, sr: int):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], input=data, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def _mp3(x):
    with tempfile.NamedTemporaryFile(suffix=".mp3") as f:    # a real file, not a pipe: only then is the encoder's start delay recorded, and removed again on reading
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "320k", f.name],
                       input=x.astype(np.float32).tobytes(), check=True)
        return Path(f.name).read_bytes()


def _alignment(text, times):
    """Word times in the shape ElevenLabs returns (one entry per character), which the rest of the pipeline reads."""
    chars, s, e = [], [], []
    for w, (a, b) in zip(text.split(), times):
        if chars:
            chars.append(" "), s.append(e[-1]), e.append(a)
        for k, c in enumerate(w):
            chars.append(c), s.append(a + (b - a) * k / len(w)), e.append(a + (b - a) * (k + 1) / len(w))
    return dict(characters=chars, character_start_times_seconds=s, character_end_times_seconds=e)


def blocks(paras, need):
    """Runs of neighbouring paragraphs to record, each up to BLOCK characters."""
    out = []
    for i in sorted(need):
        if out and out[-1][-1] == i - 1 and sum(len(paras[k]) for k in out[-1]) + len(paras[i]) <= BLOCK:
            out[-1].append(i)
        else:
            out.append([i])
    return out


def _cut(x, a, b):
    """The quietest 20 ms between sample positions a and b: where two paragraphs are separated."""
    n = SR // 50
    if b - a < 2 * n:
        return (a + b) // 2
    k = min(range(a, b - n, n // 2), key=lambda p: float(np.mean(x[p:p + n] ** 2)))
    return k + n // 2


def speak(paras, need, voice, model, settings=None, log=print):
    """Yield (paragraph index, mp3 bytes, alignment) for every index in `need`, block by block as they finish."""
    from pipeline.align.exact import _sphinx, word_times
    todo = blocks(paras, need)

    def record(run):
        idx = [i for i in range(run[0] - 1, run[-1] + 2) if 0 <= i < len(paras)]
        return run, idx, _job("\n\n".join(paras[i] for i in idx), voice, model, settings)

    with ThreadPoolExecutor(8) as ex:
        for run, idx, (data, cost) in ex.map(record, todo):
            x, x16 = _pcm(data, SR), _pcm(data, 16000)
            x = x * (LEVEL / float(np.sqrt(np.mean(x ** 2)) + 1e-9))          # the service is ~4 dB louder; same level as the earlier takes
            # paragraph borders first (sound matching over the whole block), then exact times inside each paragraph
            whole = _sphinx(x16, " ".join(paras[i] for i in idx))
            if whole is None:
                raise SystemExit(f"AI84 block p{run[0]:02d}-p{run[-1]:02d}: could not match the script to the sound")
            at, n = [0], 0
            for i in idx[:-1]:
                n += len(paras[i].split())
                at.append(_cut(x, int(whole[n - 1][1] * SR) - SR // 20, int(whole[n][0] * SR)))
            at.append(len(x))
            for i, a, b in zip(idx, at, at[1:]):
                if i not in run:
                    continue
                y = _trim(x[a:b])
                times, odd = word_times(_to16(y), paras[i])
                if odd:
                    log(f"  p{i:02d} check by ear: " + ", ".join(f"{paras[i].split()[k]} ({times[k][0]:.1f}s)" for k in odd[:6]))
                yield i, _mp3(y), _alignment(paras[i], times)
            log(f"  p{run[0]:02d}-p{run[-1]:02d} recorded ({cost} credits)")


def _trim(y, lead=0.03, tail=0.42):
    """Leave the edges the ElevenLabs takes had (median 0.03 s before, 0.42 s after), so the pace between paragraphs stays as it was."""
    n = SR // 100
    e = np.sqrt(np.mean(y[:len(y) // n * n].reshape(-1, n) ** 2, axis=1) + 1e-12)
    on = np.flatnonzero(e > np.percentile(e, 95) * 10 ** (-42 / 20))
    if not len(on):
        return y
    y = y[max(0, int(on[0] * n - lead * SR)):int((on[-1] + 1) * n + tail * SR)].copy()
    f = min(len(y) // 4, SR // 100)
    y[:f] *= np.linspace(0, 1, f)
    y[-f:] *= np.linspace(1, 0, f)
    quiet = int((on[-1] + 1) * n + tail * SR) - max(0, int(on[0] * n - lead * SR)) - len(y)
    return np.concatenate([y, np.zeros(max(0, quiet), np.float32)])


def _to16(y):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "16000", "-f", "s16le", "-"],
                         input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
