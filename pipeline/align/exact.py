"""Word times for a recording whose exact words are known (the voice service gives none, or only phrases).

PocketSphinx matches the script's sounds to the audio; Whisper, given the same text, is the cross-check and the fallback for a word where the
two differ by more than 0.35 s. Measured on 50 words that follow a pause (2027-01-02): half within 0.02 s of the real onset, 95% within 0.04 s;
ElevenLabs' own times: 0.06 s and 0.21-0.26 s."""
from __future__ import annotations

import re

import threading


import numpy as np

_lock, _whisper, _lib = threading.Lock(), None, None
_G2P = [(a, b) for a, b in (x.split("=") for x in (
    "tion=SH AH N,sch=SH,ch=CH,sh=SH,th=TH,ph=F,ck=K,qu=K W,ng=NG,ee=IY,ea=IY,oo=UW,ou=AW,ai=EY,ay=EY,oa=OW,a=AA,b=B,c=K,d=D,e=EH,f=F,g=G,"
    "h=HH,i=IH,j=JH,k=K,l=L,m=M,n=N,o=OW,p=P,q=K,r=R,s=S,t=T,u=UW,v=V,w=W,x=K S,y=IY,z=Z").split(","))]


def _phones(word):
    out, i = [], 0
    while i < len(word):
        a, b = next(((a, b) for a, b in _G2P if word.startswith(a, i)), (word[i], ""))
        out += b.split()
        i += len(a)
    return " ".join(out) or "AH"


def _sphinx(x16, text):
    global _lib
    if _lib is None:
        from pipeline.align import align_lib as _lib
    words, own = [], []
    for k, t in enumerate(text.split()):
        t = re.sub(r"(\d)(st|nd|rd|th)\b", r"\1", t)
        t = re.sub(r"(\d+)\.(\d+)", lambda m: m[1] + "-point-" + "-".join(_lib.ONES[int(c)] for c in m[2]), t)
        for w in _lib.spoken(t):
            for v in _lib.n2w(int(w)) if w.isdigit() and len(w) < 10 else [w]:
                v = re.sub(r"[^a-z']", "", v.lower()).strip("'")
                if v:
                    if not _lib.lookup(v):
                        _lib.d.add_word(v, _phones(v), True)
                    words.append(v)
                    own.append(k)
    d, pcm = _lib.d, np.concatenate([x16, np.zeros(4800, np.float32)])
    try:
        d.set_align_text(" ".join(words))
        d.start_utt()
        d.process_raw((np.clip(pcm, -1, 1) * 32767).astype(np.int16).tobytes(), full_utt=True)
        d.end_utt()
        seg = [(re.sub(r"\(\d+\)", "", s.word), s.start_frame / 100, (s.end_frame + 1) / 100) for s in d.seg() if s.word[0] not in "<["]
    except Exception:                                        # noqa: BLE001  the sounds could not be matched: the caller falls back
        return None
    if [s[0] for s in seg] != words:
        return None
    out = [None] * len(text.split())
    for (_, a, b), k in zip(seg, own):
        out[k] = [a, b] if out[k] is None else [out[k][0], b]
    return out


def _whisper_forced(x16, text):
    global _whisper
    from faster_whisper import WhisperModel
    from faster_whisper.audio import pad_or_trim
    from faster_whisper.tokenizer import Tokenizer
    if len(x16) > 29.5 * 16000:
        return None
    if _whisper is None:
        _whisper = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
    m, toks = _whisper, text.split()
    tk = Tokenizer(m.hf_tokenizer, False)
    f = m.feature_extractor(x16)
    got = m.find_alignment(tk, [tk.encode(" " + " ".join(toks))], m.encode(pad_or_trim(f)), min(f.shape[-1], 3000))[0]
    out, buf, s = [], "", None
    for w in got:
        t = re.sub(r"\s", "", w["word"])
        if not t:
            continue
        s = w["start"] if s is None else s
        buf += t
        while len(out) < len(toks) and len(buf) >= len(toks[len(out)]):
            buf = buf[len(toks[len(out)]):]
            out.append([s, w["end"]])
            s = w["start"] if buf else None
    return out if len(out) == len(toks) else None


def word_times(x16: np.ndarray, text: str):
    """→ ([[start, end] per script word], [indexes of words the two methods place differently])."""
    with _lock:
        a, b = _sphinx(x16, text), _whisper_forced(x16, text)
    if a is None and b is None:
        raise SystemExit(f"no word times for: {text[:80]}…")
    a, b = a or [None] * len(b), b or [None] * len(a)
    out, odd = [], []
    for k, (p, q) in enumerate(zip(a, b)):
        if p and q and abs(p[0] - q[0]) > 0.35:
            odd.append(k)
            out.append(q)
        else:
            out.append(list(p or q or [out[-1][1] if out else 0.0] * 2))
    for k in range(1, len(out)):                             # times never run backwards
        out[k][0] = max(out[k][0], out[k - 1][0] + 0.01)
        out[k][1] = max(out[k][1], out[k][0] + 0.02)
    return [[float(s), float(e)] for s, e in out], odd
