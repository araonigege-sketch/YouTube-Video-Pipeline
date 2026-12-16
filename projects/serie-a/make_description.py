"""Write out/description.md: chapters (from the shot list), music and photo credits (from the records), logo note.

  python projects/serie-a/make_description.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from channels.paper_explainer.compose import Plan  # noqa: E402

CHAPTERS = [  # (first shot of the chapter, title)
    ("boardroom_open", "A Serie A match in Perth?"),
    ("old_trafford", "Manchester, 2003: when Italy ruled Europe"),
    ("host_assume", "The comeback on the pitch"),
    ("investor_catalogue", "Why investors are buying Italian clubs"),
    ("domestic_tv", "Serie A's most valuable business"),
    ("the_catch", "The catch"),
    ("limit", "The stadium problem"),
    ("take_years", "Debt, and the young players nobody plays"),
    ("top_question", "What getting back to the top looks like"),
]
# photos actually used in the episode (key -> where it appears)
USED_PHOTOS = ["oldtrafford", "ronaldo", "zidane", "maldini", "lakecomo", "juvestadium", "sansiro", "galliani"]


def ts(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def clean(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()


def main():
    pl = Plan(HERE)
    first = {}
    for s in pl.shots:
        first.setdefault(s["scene"], s["_t"])
    lines = [f"# {pl.ep['title']}", "", "## Chapters"]
    for scene, title in CHAPTERS:
        lines.append(f"{ts(0 if scene == 'boardroom_open' else first[scene])} {title}")
    lines += ["", "## Music"]
    for t in json.loads((HERE / "music.json").read_text())["tracks"]:
        lines.append(t["credit"])
    lines += ["", "## Photos"]
    media = HERE / "media" / "wiki"
    ov = json.loads((media / "credits_openverse.json").read_text()) if (media / "credits_openverse.json").exists() else {}
    cm = json.loads((media / "credits_commons.json").read_text()) if (media / "credits_commons.json").exists() else {}
    commons_names = {"sansiro": "Stadio_Meazza_2021_3.jpg", "zidane": "Zinedine_Zidane_by_Tasnim_03.jpg",
                     "galliani": "Adriano_Galliani_datisenato_2018.jpg", "lakecomo": "Sentiero_del_Viandante_DSC_6340_(14020554463).jpg",
                     "ronaldo": "12.12.2025_–_Cerimônia_de_lançamento_do_SBT_News_-_54980664160_(cropped2).jpg"}
    missing = []
    for k in USED_PHOTOS:
        if k in ov:
            v = ov[k]
            lic = f"CC {v['license'].upper()} {v['license_version']}" if v["license"] not in ("cc0", "pdm") else v["license"].upper()
            lines.append(f"{v['title']} — {v['creator']} ({lic}) {v['foreign_landing_url']}")
        elif commons_names.get(k) in cm:
            v = cm[commons_names[k]]
            lines.append(f"{commons_names[k].replace('_', ' ')} — {clean(v['artist'])} ({v['license']}) {v['page']}")
        else:
            missing.append(k)
    lines += ["", "Club, league, competition and company logos are trademarks of their owners, shown to identify them.",
              "Narration voice: ElevenLabs."]
    out = HERE / "out" / "description.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(out, "· photos without a credit record:", missing or "none")


if __name__ == "__main__":
    main()
