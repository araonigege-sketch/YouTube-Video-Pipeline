"""Write out/description.md: chapters (from the shot list), music and photo credits (from the records), logo note.

  python projects/club-money/make_description.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from channels.paper_explainer.compose import Plan  # noqa: E402

CHAPTERS = [  # (first shot of the chapter, title)
    ("doc_tv", "Wrexham, a documentary and a £33.3m turnover"),
    ("counter", "The simplest sale in football: a ticket"),
    ("rope", "Same match, ten times the price"),
    ("top20", "What matchday is really worth"),
    ("invention", "Selling a match to people who aren’t there"),
    ("twothings", "How the Premier League shares the money"),
    ("brent173", "Brentford: four pounds in every five from TV"),
    ("ucl_", "The Champions League effect"),
    ("celtic1", "Celtic, with and without Europe"),
    ("workhard", "Renting out a shirt"),
    ("layers", "The biggest business of all: sponsors"),
    ("another", "Football’s favourite myth: shirt sales"),
    ("kitdeal", "Inside Manchester United’s kit deal"),
    ("shutter", "Why Barcelona took back its shops"),
    ("emptyroom", "Selling the players you pay to watch"),
    ("scouting", "Brighton, Ecuador and a £100m midfielder"),
    ("catch", "The catch in selling talent"),
    ("matters", "There is no single model"),
    ("gardens", "Record revenue, and still a loss"),
    ("backwrx", "Back to Wrexham: what clubs really sell"),
]


def ts(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def clean(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def main():
    pl = Plan(HERE)
    first = {}
    for s in pl.shots:
        first.setdefault(s["scene"], s["_t"])
    lines = [f"# {pl.ep['title']}", "", "## Chapters"]
    for scene, title in CHAPTERS:
        lines.append(f"{ts(0 if scene == CHAPTERS[0][0] else first[scene])} {title}")
    lines += ["", "## Music"]
    seen = set()
    for t in json.loads((HERE / "music.json").read_text())["tracks"]:
        if t["credit"] not in seen:
            seen.add(t["credit"])
            lines.append(t["credit"])
    lines += ["", "## Photos"]
    media = HERE / "media" / "wiki"
    cm = json.loads((media / "credits_commons.json").read_text()) if (media / "credits_commons.json").exists() else {}
    from channels.paper_explainer import compose, kit          # the photos the built film actually shows
    compose.build(HERE, log=lambda *a: None)
    used = {k.split(" ")[0] for k in kit.FRAMING}             # every photo the build cropped and placed
    for name, v in cm.items():
        if v.get("key") in used and (media / f"{v['key']}.jpg").exists():
            name = {"flickr:luz": "Estádio da Luz", "flickr:racecourse": "The Racecourse Ground, Wrexham", "official:neves": "João Neves", "official:caicedo": "Moisés Caicedo"}.get(name, name)
            lines.append(f"{name.replace('_', ' ').removesuffix('.jpg')} — {clean(v['artist'])} ({v['license']}) {v['page']}")
    off = media / "credits_official.json"     # official club photos: {key: {"name", "credit", "url"}}
    for key, v in (json.loads(off.read_text()) if off.exists() else {}).items():
        if (key in used or key in kit.CREDITS) and (media / f"{key}.jpg").exists():
            lines.append(f"{v['name']} — {v['credit']} {v['url']}".rstrip())
    lines += ["", "Club, league, competition and company logos are trademarks of their owners, shown to identify them.",
              "Narration voice: ElevenLabs."]
    out = HERE / "out" / "description.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
