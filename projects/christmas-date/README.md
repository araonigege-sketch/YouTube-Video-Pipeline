# The date of Christmas

The full film: 8 parts, 21 min 25 s, 1920x1080, 30 fps. The opening test was approved by the owner; the other parts follow its look.

- `film/film.js`: the film. Every frame is a function of narration time; shots and cue times are in `SH`.
- `film/kit.js`: the camera kit (pictures with depth, tabletop scenes, dial, map flights). `film/parts/common.js`: shared props. `film/parts/p2..p8.js`: the shots, each tied to the words it illustrates.
- `film/words.json`: word timings of all parts and where each part starts (`tools/timeline.py`).
- `tools/art.tsv`, `tools/crops.txt`: museum pictures and crops. `DESCRIPTION.txt`: chapters and credits for YouTube.
- `vo/part1..8.txt`: script as recorded (audio tags removed). `words.json`: word timings for part 1. `vo/check.txt`: recording against script.
- `SOURCES.md`: art, licences and which pages are reconstructions.

Not in git: narration, images, terrain, audio and renders. Put the eight ElevenLabs recordings at `vo/raw/part1..8.mp3`, then from this folder:

    pip install pillow numpy scipy scikit-image
    tools/fetch.sh
    python3 tools/pages.py && python3 tools/paint.py && python3 tools/cuts.py
    python3 tools/relief.py; python3 tools/relief.py _italy; python3 tools/relief.py _judea
    python3 tools/fetch_art.py; python3 tools/art.py art 0 1; python3 tools/art.py cut 0 1; python3 tools/art.py coin 0 1
    python3 tools/paper.py article.pdf   # the open-access PDF of Schmidt 2026
    (cd film && python3 -m http.server 8377) &
    node tools/shots.mjs && python3 tools/sound.py   # score and effects, then tools/mix.py (levels: MUSIC, FX)
    tools/render.sh 4 && tools/join.sh christmas-date

The render takes about two hours on 4 CPUs and picks up where it stopped. `tools/render.sh 4 12 13` redoes segments 12 and 13. `python3 tools/patch.py 7 303.6-308` re-renders only those seconds of segment 7 and splices them in. `python3 tools/mix.py` changes only the sound levels. `tools/check.sh 5` makes contact sheets of part 5. The depth and cut-out models go in `build/models/` (Depth Anything V2 Small, BiRefNet lite). `tools/stills.mjs` renders single frames for checking.
