"""Write out/description.md: chapters (from the shot list), music and photo credits (from the records), logo note.

  python projects/american-soccer/make_description.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from channels.paper_explainer.compose import Plan  # noqa: E402

CHAPTERS = [  # (first shot of the chapter, title)
    ("design_desk", "Designing the perfect league"),
    ("vereine", "What a German club is: 50+1"),
    ("in_the_stands", "€12 tickets and full stadiums"),
    ("when_winning", "When everything goes wrong: relegation"),
    ("not_healthy", "The licence, the money and the sharing"),
    ("half_equation", "Academies: from Euro 2000 to Wirtz and Bellingham"),
    ("pe_vote", "The investor deal the fans stopped"),
    ("simply_copy", "The problems: Bayern, money from abroad, the exceptions"),
    ("kartellamt", "50+1 under review, and what Germany got right"),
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
    used = set(re.findall(r'PH\("(\w+)"\)', "".join(f.read_text() for f in HERE.glob("sc*.py"))))
    for name, v in cm.items():
        if v.get("key") in used and (media / f"{v['key']}.jpg").exists():
            lines.append(f"{name.replace('_', ' ')} — {clean(v['artist'])} ({v['license']}) {v['page']}")
    lines += ["", "Club, league, competition and company logos are trademarks of their owners, shown to identify them.",
              "Narration voice: ElevenLabs."]
    out = HERE / "out" / "description.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
