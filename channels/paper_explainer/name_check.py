"""No film is built while it holds a name the owner has not approved by ear (owner, 2027-01-02, after Adidas, Paris Saint-Germain
and João Neves were all said wrongly in ep. 12).

    python3 -m channels.paper_explainer.name_check projects/<slug>

Lists every club, brand, person and place name in the narration that is not in names_ok.json. For each one: find the language the name
comes from, direct Joe with IPA between slashes (lexicon.json), listen in the finished paragraph, send the owner the clip, and add the
name here with its origin ONLY after the OK. Names are matched as single words; names_ok.json = {"Name": "how it is said, and origin"}.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

OK = Path(__file__).with_name("names_ok.json")


def pending(project: Path) -> dict:
    ok = json.loads(OK.read_text()) if OK.exists() else {}
    text = "\n".join(f.read_text() for f in sorted((Path(project) / "vo").glob("part*.txt")))
    every = "\n".join(f.read_text() for f in Path(project).resolve().parent.glob("*/vo/part*.txt"))     # all films: the ordinary words
    lower = {w for w in re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", every) if w[0].islower()} | {"welcome", "lovely", "except", "add"}
    found = Counter()
    for m in re.finditer(r"[^\W\d_]+(?:-[^\W\d_]+)*", text):
        w = m[0]
        if w[0].isupper() and len(w) > 1 and w.lower() not in lower and w not in ok and not w.isupper():
            found[w] += 1
    return dict(found)


def check(project: Path) -> bool:
    """True when a name still waits for the owner's ear."""
    p = pending(project)
    if p:
        print("NAMES NOT APPROVED BY THE OWNER — send a clip and wait for the OK before building:", ", ".join(p))
    return bool(p)


if __name__ == "__main__":
    sys.exit(1 if check(Path(sys.argv[1])) else 0)
