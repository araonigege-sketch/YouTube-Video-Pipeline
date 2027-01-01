"""Write out/description.md: chapters (from the shot list), music and photo credits (from the records), logo note.

  python projects/super-stadiums/make_description.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from channels.paper_explainer.compose import Plan  # noqa: E402

CHAPTERS = [  # (first shot of the chapter, title)
    ("signed", "The stadium with an NFL pitch under the grass"),
    ("attract", "A building that earns on 25 days and costs on 365"),
    ("accounts", "Tottenham: more from everything else than from matches"),
    ("new_rules", "Why a concert can help pay for a squad"),
    ("barca24", "Barcelona sells 475 seats that aren’t built yet"),
    ("how_many", "Not how many people, but which people"),
    ("unveil", "A 30-year licence to sit down"),
    ("future", "The timing problem: a very large mortgage"),
    ("site_photo", "Tottenham and the value of borrowing early"),
    ("waterfront", "Everton’s expensive wait, Real Madrid’s American partner"),
    ("assumption", "The Bernabéu goes quiet"),
    ("surprise", "Even in silence, it more than doubled"),
    ("not_noise", "Barcelona’s problem: time"),
    ("no_guarantee", "Who gets the good seats?"),
    ("affordable", "A balance sheet you have to live inside"),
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
            lines.append(f"{name.replace('_', ' ')} — {clean(v['artist'])} ({v['license']}) {v['page']}")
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
