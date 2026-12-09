# Football Telly — level-up plan (after pilot v2, 2026-12-09)

Owner's verdict on pilot v2: about a 55–60 % match with Athletic Interest; the animation and style are far
behind, and the logo sting after the hook was flat (no theme sound). We go straight to the real episode,
so every fix below lands in the composer before the first full video. A new logo is coming from the owner.

Evidence: Como XtIA0Wkj2tY, Müller GsX9vhJLA-M and FIFA 3r53sRRsQck (vidIQ watch breakdowns + storyboard
frames, 2026-12-09) against our v2 frames. Side-by-side sheet: `gaps_compare.jpg` (sent to the owner).

## Where we are behind

| # | Gap | Athletic Interest | Pilot v2 |
|---|---|---|---|
| 1 | Motion | Constant 5–15 % push on every shot, 3–5° float/tilt on cut-outs and cards, 2.5D parallax (background, subject and text move at different speeds), snap entrances with overshoot and motion blur, scale punch (+8–10 %) with a sub hit on the stressed word, micro-shake on big reveals | A 4 % drift; every element fades and rises in the same soft way; one flat layer per page |
| 2 | Fill and light | People fill 80–100 % of the frame height, brightly lit, strong coloured rim that breathes | Smaller people, lots of empty black, dim |
| 3 | Words on people | Huge glowing keyword laid across the person, partly behind them (depth) | Words sit beside people, never on them |
| 4 | Groups | Lineups of 3–5 cut-outs in depth, sliding in one by one | One person at a time |
| 5 | Proof cards | Bright paper cards, slight 3D tilt, beside the people concerned; outline boxes drawn around the key phrase | Dark card on dark; marker sweep only |
| 6 | Data | Numbers as objects (3D money stacks, bars, pies with dashed rings), pill highlights sweeping in, counters | Tables and one chart |
| 7 | Maps | Glowing city/region outline drawn on the satellite, pulsing target rings, dashed routes, zoom-throughs | Satellite fly-in with a pin |
| 8 | Transitions | Hard cuts dominate, plus a branded diagonal shutter for chapters, whips for geography jumps, zoom-through on maps, glitch on internet items | Hard cuts only |
| 9 | Sound design | A physical SFX per visual verb (whoosh per slide, sub-boom per number, click per list item, paper for documents, shutter for photos, risers into reveals); music drops to silence before punchlines | Four synthesised noises (pop, whoosh, shutter, hit) reused everywhere; one music dip |
| 10 | Theme sting | Hook music stops dead; 3–4 s branded wipe + logo build on a short rhythmic motif ending on an impact; a longer version at the end with end cards | Logo with a shutter sound over the running bed |
| 11 | Pace | ~2.1–2.4 s average shot, 2–4 visual changes per sentence | 2.9 s, about one change per sentence |
| 12 | Texture | Animated heavy grain, drifting dust, vignette, light leaks on transitions | Static grain |

## Fixes (in build order)

1. **Motion system** (all pages): constant push 8–12 % per shot with an ease, 3-layer parallax, Y-tilt float on
   cut-outs and cards, snap entrances (`back.out`, motion blur while moving) and quick exits instead of fades,
   `punch:` markers in the edit (scale +8 %, sub hit, 2-frame shake) on stressed words.
2. **Fill and rim**: subjects at 85–100 % frame height cropped at the chest; brighter gold rim that pulses on punches.
3. **Word-on-person page**: 160–220 px glowing keyword across the subject, with the cut-out layered over part of it.
   Capitals rule stays (Proper nouns capitalised, sentence case otherwise).
4. **Lineup page**: 2–5 cut-outs in depth, staggered slide-in, each with an optional name tag.
5. **Proof cards v2**: light paper cards with 3D tilt beside the cut-out; drawn outline box around the key phrase;
   profile, tweet and headline variants.
6. **Data objects**: CSS-3D money stacks and bars that grow, pies with dashed rings, pill highlight sweeps,
   number punches with counters.
7. **Maps v2**: OSM boundary outline (Nominatim polygon) drawn in glowing gold on the satellite, pulsing target
   rings, dashed route lines, zoom-through into the next shot.
8. **Transitions**: branded diagonal gold/black shutter for chapters, whip for geography jumps, zoom-through on
   maps, short glitch for social posts; hard cuts stay the default.
9. **SFX library v2**: 20–30 recorded-quality sounds, each tied to a visual verb; `silence:` markers that cut the
   music for 0.5–1.5 s before a punchline; music stops dead before the sting.
10. **Theme sting** (below), intro and outro.
11. **Pace**: aim for ~2.2 s average, a new visual beat every 1–1.5 s inside long shots (`compose --check` warns).
12. **Texture**: animated grain plate, slow dust particles, light-leak flashes on transitions.

## Theme sting: "The Telly Ident" (our own; not modelled on their sound)

- 0.0 s: the hook music cuts dead; a beat of silence.
- The logo's telly switches on: a click and a short CRT hum while the gold line opens into the screen.
- A rising four-note brass figure (horns and trumpets over a tight snare/timpani roll), about 120 BPM;
  the fourth note lands with a sub impact as the logo locks.
- Tail: a bright bell/glockenspiel shimmer on the gold gleam, with a short stadium-crowd swell underneath. ~3.5–4 s.
- Outro: the same figure played twice, the second time resolving fully, under the end cards and like & subscribe (8–10 s).
- Chapter stinger: the last two notes plus a whoosh, under the diagonal shutter (~1 s).
  The same motif in all three makes it the channel's sound signature.

Production (proposed): composed note by note in code with real recorded orchestral samples from
VSCO 2 Community Edition (CC0), so the ident is original, licence-clean and owned outright; crowd and impact
layers from CC0 recordings. Alternatives: ElevenLabs music/sound effects (needs the owner's OK: ElevenLabs is
currently voice-only) or vidIQ generated music (allowed by docs/music.md, less control over timing).

## Needed from the owner
- The new logo: SVG or transparent PNG, ideally the mark and the wordmark as separate layers (so they animate separately).
- The episode script.
- Go-ahead on the sound route for the ident and the SFX library.
