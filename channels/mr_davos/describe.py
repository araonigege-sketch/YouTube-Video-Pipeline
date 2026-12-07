"""YouTube description credits for a Mr. Davos episode: music (CC BY lines) + footage creators, from the edit actually used.

  python -m channels.mr_davos.describe <project_dir>   → writes out/description.txt (title, chapters, credits, hashtags; under 5,000 characters)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml


def credits(P: Path) -> str:
    edit = yaml.safe_load((P / "edit.yaml").read_text())
    a, b = edit["range"]
    used = []
    for s in edit["shots"]:
        src = s.get("src") or ""
        if src.startswith("broll/"):
            cid = Path(src).stem
            if cid not in used:
                used.append(cid)
    cr = json.loads((P / "media/broll/credits.json").read_text())
    by_creator: dict[str, list[str]] = {}
    for cid in used:
        c = cr.get(cid)
        if c:
            by_creator.setdefault(c["credit"], []).append(c["page"])
    ep = yaml.safe_load((P / "episode.yaml").read_text())
    lines = [ep.get("title", ""), "", "CHAPTERS", "0:00 Intro"]
    from pipeline.words import Words
    W = Words.load(P / "words.json")
    for s in edit["shots"]:
        if s.get("page") == "chapter":
            t = int(W.T(s["at"]) - a)
            lines.append(f"{t // 60}:{t % 60:02d} {s['title'].capitalize() if s['title'].isupper() else s['title']}")
    lines += ["", "MUSIC"]
    if (P / "music.json").exists():
        tracks = [t for t in json.loads((P / "music.json").read_text())["tracks"] if t["end"] > a and t["start"] < b]
        macleod = list(dict.fromkeys(f'"{t["title"]}"' for t in tracks if "Kevin MacLeod" in t["credit"]))
        if macleod:                           # one line keeps the description under YouTube's 5,000 characters
            lines.append(f'{", ".join(macleod)} by Kevin MacLeod (incompetech.com), licensed under Creative Commons: '
                         'By Attribution 3.0 http://creativecommons.org/licenses/by/3.0/')
        for t in dict((t["title"], t) for t in tracks if "Kevin MacLeod" not in t["credit"]).values():
            lines.append(t["credit"])
    lines += ["", "FOOTAGE"]
    # Pexels and Pixabay need no attribution: creators on one line per site, without links
    for site in ("Pexels", "Pixabay"):
        names = sorted({w.replace(f" ({site})", "") for w in by_creator if w.endswith(f"({site})")}, key=str.lower)
        if names:
            lines.append(f"{site}: " + ", ".join(names))
    for who, pages in sorted(by_creator.items(), key=lambda kv: kv[0].lower()):
        if not (who.endswith("(Pexels)") or who.endswith("(Pixabay)")):
            lines.append(f"{who}: " + " ".join(pages))
    text = (P / "edit.yaml").read_text()
    yf = P / "media/yt/credits.json"
    if yf.exists():                           # CC BY YouTube videos: title, channel, short link
        yt = json.loads(yf.read_text())
        used_y = [Path(m).name for m in re.findall(r"yt/[\w.-]+\.mp4", text)]
        if used_y:
            lines += ["", "YOUTUBE (CC BY)"]
            for k in dict.fromkeys(used_y):
                if k in yt:
                    vid = yt[k]["url"].split("v=")[-1]
                    lines.append(f"“{yt[k]['title']}” by {yt[k]['channel']}: youtu.be/{vid}")
    nf = P / "media/nasa/nasa_meta.json"
    if nf.exists():
        meta = json.loads(nf.read_text())
        used_n = [Path(m).stem for m in re.findall(r"nasa/[\w.-]+\.mp4", text)]
        if used_n:
            lines += ["", "NASA FOOTAGE (public domain, courtesy of NASA)"]
            for k in dict.fromkeys(used_n):
                if k in meta:
                    lines.append(f"{meta[k]['title'].strip()} ({meta[k]['date']}): {meta[k]['page']}")
    wf = P / "media/news/news.json"
    if wf.exists():
        news = json.loads(wf.read_text())
        used_w = [Path(m).stem for m in re.findall(r"news/[\w.-]+\.mp4", text)]
        shots_w = [Path(m).stem for m in re.findall(r"news/[\w.-]+\.(?:png|jpg)", text)]
        if shots_w:                           # article screenshots: outlet and date on one line
            import datetime
            outs = [f"{news[k].get('outlet', news[k]['credit'])} ({datetime.date.fromisoformat(news[k]['date']).strftime('%-d %b %Y')})"
                    for k in dict.fromkeys(shots_w) if k in news]
            lines += ["", "NEWS (articles shown in a frame for reporting): " + "; ".join(outs)]
        if used_w:
            lines += ["", "NEWS EXCERPTS (a few seconds each, shown in a frame for commentary and reporting)"]
            for k in dict.fromkeys(used_w):
                if k in news:
                    t = news[k]["title"].replace(" - CBS News", "")
                    lines.append(f"{news[k]['credit']}, “{t}” ({news[k]['date']}): {news[k]['page']}")
    af = P / "media/archive/credits.json"
    if af.exists():
        arch = json.loads(af.read_text())
        # every archive image the edit references: photo pages, split backgrounds, portraits inside illustrations
        used_a = [Path(m).stem for m in re.findall(r"archive/[\w.-]+\.(?:jpg|jpeg|png)", (P / "edit.yaml").read_text())]
        if used_a:
            lines += ["", "PHOTOS"]
            commons: dict[str, list[str]] = {}
            for k in dict.fromkeys(used_a):
                if k not in arch:
                    continue
                m = re.match(r"(.+?) \(Wikimedia Commons\), (.+)$", arch[k]["credit"])
                if m:                         # grouped per photographer, so the credits fit YouTube's limit
                    who = m.group(1)
                    who = re.sub(r"https?://(?:www\.)?flickr\.com/photos/([^/]+)/?", r"\1 (Flickr)", who)
                    who = re.sub(r"^No machine-readable author provided\. (\w+) assumed.*$", r"\1", who)
                    if m.group(2) not in commons.setdefault(who, []):
                        commons[who].append(m.group(2))
                else:
                    lines.append(f"{arch[k]['title']}: {arch[k]['credit']} {arch[k]['page']}")
            if commons:
                lines.append("Wikimedia Commons, by photographer: " + "; ".join(
                    f"{w} ({', '.join(l)})" for w, l in sorted(commons.items(), key=lambda kv: kv[0].lower())))
    for extra in edit.get("credits_extra", []):
        lines.append(extra)
    if ep.get("hashtags"):
        lines += ["", " ".join(ep["hashtags"])]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    P = Path(sys.argv[1])
    out = P / "out" / "description.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text(credits(P))
    print(out.read_text())
