"""The running order. Each scene: (scene function, first words, [more cuts inside it], sound on the cut or None).
`python3 story.py` writes edit.yaml. No zooms: every shot is the full picture with, at most, a gentle push or pull."""
from pathlib import Path

HERE = Path(__file__).parent
STORY = [q for k in range(1, 18) if (HERE / f"story{k}.txt").exists() for q in eval((HERE / f"story{k}.txt").read_text())]


def main():
    out = ["# The Rather Interesting Business Behind Football’s New Super-Stadiums — Football Telly ep. 11 (Serie A / Bundesliga benchmark). Written by story.py.",
           "range: [0, end]", "inserts:", '  - {after: "spend on its players.", file: intro.mp4}', "end_cta: 3.6", "outro: intro.mp4", "shots:"]
    q = lambda a: a if isinstance(a, (int, float)) else '"' + a + '"'
    for n, (fn, at, cuts, sfx) in enumerate(STORY):
        for k, a in enumerate([at] + cuts):
            cam = ("none", "push", "pull")[k % 3] if cuts else ("push", "none", "pull", "none")[n % 4]
            out.append(f"  - {{at: {q(a)}, scene: {fn}, cam: {cam}" + (f", sfx: {sfx}" if sfx and k == 0 else "") + "}")
    (HERE / "edit.yaml").write_text("\n".join(out) + "\n")
    print(len(out) - 7, "shots,", len(STORY), "scenes")


if __name__ == "__main__":
    main()
