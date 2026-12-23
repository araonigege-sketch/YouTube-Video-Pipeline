# The date of Christmas

Opening test (part 1 of 8, 95 s, 1920x1080, 30 fps). Status: sent to the owner for approval; the other parts are not built.

- `film/film.js`: the film. Every frame is a function of narration time; shots and cue times are in `SH`.
- `vo/part1..8.txt`: script as recorded (audio tags removed). `words.json`: word timings for part 1. `vo/check.txt`: recording against script.
- `SOURCES.md`: art, licences and which pages are reconstructions.

Not in git: narration, images, terrain, audio and renders. Put the eight ElevenLabs recordings at `vo/raw/part1..8.mp3`, then from this folder:

    pip install pillow numpy scipy scikit-image
    tools/fetch.sh
    python3 tools/pages.py && python3 tools/paint.py && python3 tools/cuts.py
    python3 tools/relief.py; python3 tools/relief.py _italy; python3 tools/relief.py _judea
    python3 tools/sound.py
    (cd film && python3 -m http.server 8377) &
    tools/render.sh 3

The render takes about 8 minutes on 4 CPUs. `tools/stills.mjs` renders single frames for checking.
