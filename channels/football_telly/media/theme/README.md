# Football Telly sound (committed on purpose; owner, 2026-12-10)

Reuse these files in every Football Telly video. Do not regenerate them per episode.

- `theme_short.mp3`: **the cut to use** (owner, 2026-12-10: the theme must not run past 3-4 s, or viewers drift).
  3.65 s: two bars of theme_a, then a jump on the beat to its final hit (2.02 s) and ring-out, faded out by 3.65 s.
  Hits at 0.03 / 0.53 / 1.04 / 1.54 / 2.02 s: the ident lands the TV, screen flash, FOOTBALL, TELLY and the gold
  line on them (`look2.py`, `ident()`). Plays ONLY twice per episode: straight after the hook, under the logo ident,
  and at the outro. Never on chapter cards. Leave about 3.7 s of silence in the voice for it.
- `theme_a.mp3`: the full take theme_short is cut from (8.1 s, 120 bpm feel, final hit at 4.05 s, ring-out to ~6 s).
  Too long for an episode; keep it as the source.
- `theme_b.mp3`: alternative take (123 bpm, brighter arpeggio). Not in use.
- Both made with ElevenLabs Music (api.elevenlabs.io/v1/music, force_instrumental).

`../sfx2/`: ElevenLabs sound effects (v1/sound-generation): whoosh_a/b/c, paper_a/b, marker_a, shutter_a,
impact_a/b, riser_a, pop_a (quiet: loudness-normalise it), tick_a. Every effect needs a cause on screen; rotate the takes of a repeated sound.
Mix: bed at about −17 dB with side-chain ducking under the voice, effects 6 dB below their file level and up to
14 dB lower; master −14 LUFS, true peak −1.5 (see `channels/football_telly/look2.py`, `mix()`).
