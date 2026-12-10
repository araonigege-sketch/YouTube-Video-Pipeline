# Football Telly sound (committed on purpose; owner, 2026-12-10)

Reuse these files in every Football Telly video. Do not regenerate them per episode.

- `theme_a.mp3`: THE channel theme (owner backed it on 2026-12-10). 8.1 s, 117 bpm, four bars of drive with accents
  at 0.07 / 0.81 / 1.81 / 2.81 / 3.81 s, then a clean ring-out. Plays ONLY twice per episode: straight after the hook,
  under the logo ident, and at the outro. Never on chapter cards.
- `theme_b.mp3`: alternative take (123 bpm, brighter arpeggio). Not in use.
- Both made with ElevenLabs Music (api.elevenlabs.io/v1/music, force_instrumental).

`../sfx2/`: ElevenLabs sound effects (v1/sound-generation): whoosh_a/b/c, paper_a/b, marker_a, shutter_a,
impact_a/b, riser_a, pop_a (quiet: loudness-normalise it), tick_a. Every effect needs a cause on screen; rotate the takes of a repeated sound.
Mix: bed at about −17 dB with side-chain ducking under the voice, effects 6 dB below their file level and up to
14 dB lower; master −14 LUFS, true peak −1.5 (see `channels/football_telly/look2.py`, `mix()`).
