"""The running order. Each scene: (scene function, first words, [more cuts inside it], sound on the cut or None).
`python3 story.py` writes edit.yaml: camera moves alternate none → push → pull so consecutive cuts of one scene join
without a jump (push ends at 1.045 where pull begins), and nothing ever crops the picture."""
from pathlib import Path

STORY = [
    # ---- 1. the hook
    ("sign_deal", 0, ["contract extension"], None),
    ("money_deal", "guaranteeing the club", ["£900 million,"], None),
    ("clause_hunt", "But buried inside", [], "whoosh"),
    ("lift_down", "If Manchester United", [], None),
    ("half_cheque", "Adidas can cut", [], None),
    ("terminate", "It can even", [], None),
    ("trophy_wall", "When United signed", [], None),
    ("formality", "That clause probably", [], None),
    ("arsenal_loss", "Then, on 20", [], "whoosh"),
    ("eleven_points", "leaving them with", [], None),
    ("xmas_table", "That result means", ["bottom of the"], None),
    ("ninety_years", "The first time in 90", [], None),
    ("record_revenue", "This was the same club", ["had reported the"], "whoosh"),
    ("torn_cheque", "Now, as painful", [], None),
    ("second_envelope", "there’s another agreement", ["that could make"], None),
    ("go_down", "Because the real", [], None),
    ("stay_down", "It’s whether they", [], None),
]

for _k in range(2, 11):
    _f = Path(__file__).with_name(f"story{_k}.txt")
    if _f.exists():
        STORY += eval(_f.read_text())


def main():
    out = ["# The Brutal Business of a Manchester United Relegation — Football Telly ep. 7. Written by story.py.",
           "# Hook → theme (after “…afford to stay down.”) → story → CTA (owner's script) → outro. No zooms (owner 2026-12-22).",
           "range: [0, end]", "inserts:", '  - {after: "could afford to stay down.", file: intro.mp4}', "end_cta: 3.6", "outro: intro.mp4", "shots:"]
    q = lambda a: a if isinstance(a, (int, float)) else '"' + a + '"'
    for fn, at, cuts, sfx in STORY:
        for k, a in enumerate([at] + cuts):
            cam = ("none", "push", "pull")[k % 3] if cuts else "push"
            out.append(f"  - {{at: {q(a)}, scene: {fn}, cam: {cam}" + (f", sfx: {sfx}" if sfx and k == 0 else "") + "}")
    Path(__file__).with_name("edit.yaml").write_text("\n".join(out) + "\n")
    print(len(out) - 8, "shots,", len(STORY), "scenes")


if __name__ == "__main__":
    main()
