# Football Telly (folder: paper_explainer): style rules

## THE BENCHMARK: Serie A and Bundesliga (owner, 2026-12-24) — this section wins over everything below

Ep. 7 (Man Utd) drifted: fans commented that it had left the channel's identity, and it drew fewer views. The owner: go back to the
Serie A and Germany videos. "The fans love it and we shouldn't break the flow." What they recognise is **minimalism, the pencil and
the maps**. Measured in the finished films:

| | Serie A | Bundesliga | Ep. 7 (the drift) |
|---|---|---|---|
| Pencil writings | 88, one every ~10 s | 43, one every ~26 s | 7, one every ~128 s |
| Map scenes | 20 | 5 | 0 |
| Screen time on plain paper, desk, corkboard or map | ~43% | ~61% | none: full sets throughout |

**1. The clean frame.** Mix two kinds of frame, never only full sets:
- *Clean frames* (about half the film): cream paper, wooden desk or corkboard, with ONE idea on it (a stack of notes, a pie, two bars, a
  cheque, a ticket, a row of shields, one polaroid) and at least half the frame empty. This is where money, numbers and comparisons live.
- *Light scenes*: a plain wall and floor, or pale sky and skyline, with one to four people and one or two props. No furnished rooms by default.
- *Rich settings* like Lagos and Christmas (ep. 7) are welcome as an occasional highlight, drawn as cleanly as the rest.

**2. Two kinds of lettering, always together: PRINTED for the ordinary, the PENCIL for the moment.** (owner, 2026-12-24, on ep. 7 v3:
"You used the pencil too many times… What makes the pencil so great is because we only bring it up sparingly… It is the combination of
both systems that make our videos great.") Counted in the finished films:

| | Length | Pencil writings | Printed cards |
|---|---|---|---|
| Serie A | 929 s | 88 (every ~10 s, the most we ever used) | 169 |
| Bundesliga | 1115 s | 43 (every ~26 s) | 255 |
| Ligue 1 | 991 s | 33 (every ~30 s) | 54 |
| American soccer | 958 s | 48 (every ~20 s) | 260 |
| Man Utd v3 (rejected) | 908 s | 279 (every ~3 s) | 0 |
| Man Utd v4 | 908 s | 37 (every ~24 s) | about 115 |

For every text, ask in this order:
1. *Does the viewer need it?* If the picture shows it or the narrator has just said it, leave it out. Most scenes need no text, or one.
   Never label a visible object (boxes, a ticket, a bank, a shirt) or caption a feeling ("still here", "painless", "worth more").
2. *Is it THE figure of the scene* (the sum, the percentage, the count, the key date), an amount filled in on a cheque or receipt, or a rare
   dry verdict ("stay down?", "only twice", "someone pays")? Then the **pencil**: one writing per scene, 1–3 words, 130–200 px, red for the painful
   one. Aim for one every 20–30 s over the film, never three within 9 s.
3. *Everything else is printed* (`printed()` in the kit, `c.text`): names and places, chart headings ("LIGUE 1 CLUB REVENUES"), what a pencilled
   figure means (£375m + OWED FOR TRANSFERS), terms (COVENANTS), qualifiers (NOT A FORECAST, RECORD), bar labels, and every second-rank figure.
   36–52 px; teal tag by default, red for bad news, mustard pill for a condition or date, white card for a neutral fact, plain on charts.

- **The signature pairing is a printed label plus one pencilled figure.** In a comparison the ordinary number is printed and the one that matters is
  pencilled (£90M, £80M, then a red £40m).
- A figure is pencilled once. When it comes back later it is printed (£125m, then "£125M MINIMUM").
- When a text goes, centre what is left; do not leave the picture on one side beside a hole.
- The pencil itself is seen: it comes in, rides the writing edge for ~0.6 s and leaves. The writing stays until the cut.

**3. The maps, exactly as used there.** Real geography (geo.py) on cream paper, thin teal coastlines, the country in the story filled
(green, mustard, pale blue), everything else sand. Then one action: a pin drops, arcs fly out, a dotted route grows, SOLD tags land, money
bags travel. One printed label at most; a pencil figure in open sea only when it is the figure of the scene. Any place, distance, foreign owner, broadcaster territory, transfer or
"abroad" in the script is a map. At least 4 map scenes per episode; a story in one city still has fans, owners and rivals elsewhere.

**4. The one thing to improve: nothing may cover a face.** The benchmark films have ~10 such spots (Serie A: LEGA SERIE A on the board member,
0:02; Bundesliga: ANYONE CAN BUY SHARES over two buyers, 1:50; the TOP FLIGHT? bubbles, 5:56). QA now flags FACE COVERED. Thought bubbles
sit clear above the hair, cards go in the empty side of the frame.

`compose --check` warns when the pencil is missing OR overused, when printed text is missing, and when the maps go missing; QA fails a covered face. Do not "improve" the look beyond this unless the owner asks.

Animated 2D explainer for money, business and self-improvement topics. Modelled on the owner's sample,
LITTLE BIT BETTER, "Once You Learn To Copy, You'll Never Lack Money Again [PART #4]"
(https://youtu.be/KJSSvOY1UOk, 12:31). Broken down on 2026-12-15 from vidIQ `video_watch`, the transcript
and YouTube's frames at 25/50/75 %.

We copy the **genre and the craft**, never the sample's own characters, host or drawings. Our cast,
palette values and props are our own designs.

## What the sample does

| | Sample |
|---|---|
| Format | Faceless narrated explainer, about 12.5 min. Cold open on the thesis ("The fastest way to get rich is to copy"), no logo intro. |
| Arc | Hook with a famous person's result ($154M) → "I know why you clicked" → parable (two gas stations) → the person's story → why people don't do it (2 reasons) → a myth corrected → personal story (a friend's channel) → everyday analogy (barber) → practical steps → reflective question → "share it" sign-off. |
| Cut rhythm | A new composition every 2–4 s (about 3 s on average). Longest holds 6–8 s, only while the host talks to camera. Mostly hard cuts; some camera pans, objects dropping in, page peels and wipes. |
| Look | Cream parchment background with fine grain and speckles. Characters in one deep teal (outline and solid fill). Accents used sparingly: soft yellow, warm brown, money green, muted red/pink, mostly on props. Flat colour, at most a soft shadow. |
| Characters | Vector puppets: big heads, blocky torsos, long thin stick legs, floating hands. Minimal faces (dot eyes, small mouth), but clear expressions. Real people (Buffett, Pabrai, Walton) are drawn as recognisable caricatures in the same teal. |
| Animation | Snappy, rigid puppet motion: pose swaps, arm waves, head nods, blinks, scale bounces, pop-ins. Timed for comedy, not physics. |
| Graphics | Visual metaphors for abstract ideas (ego = crown, cloning = CTRL+C keys, mastery = puzzle, money piles, light bulbs, gears, calendars, phone UI mock-ups). Close-ups for reactions and emphasis. |
| Text | No subtitles. Sparse keyword pop-ups for numbers and key terms ($650,000, 31%, CTRL C): bold rounded sans-serif caps, centred above the subject, quick pop or drop with a bounce. |
| Host | A recurring narrator avatar who addresses the viewer directly ("I have been there", "Let me show you"). |
| Voice | Male, warm, confident, conversational, slightly wry; brisk, even pace. |
| Music | Light, upbeat acoustic/quirky bed, low under the voice. |
| SFX | Light pops, whooshes and dings on spawns, transitions and text pops. |
| Ending | "Thanks for watching… share it with a friend… have a nice day", with a friendly wave. No like & subscribe. |

## Our version: same genre, done better

1. **Code-drawn, rigged characters (SVG in HyperFrames), not AI images or AI animation.** The style is
   geometric enough to draw in code. Each character is a rig: head, torso, upper/lower arms, hands,
   legs, face parts (eyes, brows, mouth shapes), with named poses and gestures (`idle`, `wave`, `point`,
   `shrug`, `think`, `walk`, `celebrate`, `facepalm`). Benefits: the same character in every shot, real
   limb motion with no warping, sharp at 4K, and every move can land on a narration word.
2. **Every shot matches its line** (owner rule). Shots are anchored to words in `words.json`, like the
   other channels. Keyword pops land on the word itself.
3. **Retention:** a new composition every 2–4 s, and something moving or appearing at least every 2 s
   inside a shot. Holds over 6 s only for host-to-camera beats, and those still get a gesture or a pop.
   `compose --check` enforces this.
4. **A prop and icon library** drawn in the same line style (money stack, coin, crown, book, magnifier,
   light bulb, gears, puzzle, phone, laptop, keyboard keys, calendar, chart, gas station, shop, house,
   briefcase, trophy), so metaphors are fast to build and always on-style.
5. **Real people** are real photos (taped polaroids, credited), never drawn when a usable photo exists (owner).
6. **Sound:** a light, licence-checked acoustic bed (`docs/music.md`) and a small set of soft pop,
   whoosh and ding SFX, kept quiet. This channel uses SFX; Mr. Davos does not. Don't mix the two.
7. **Ending:** the owner's rule, a like & subscribe prompt drawn in this style, with the host waving.
   A "share it with a friend" line can stay in the script.
   **The channel name is on screen (owner, 2026-12-30, standing rule):** when the narrator says "subscribe to Football Telly", FOOTBALL TELLY appears as
   he says the name, together with the SUBSCRIBE button (episodes 2, 3, 4 and 6 did this: a printed pill above the button; 7, 8 and 9 forgot it).

## Palette (our values)

| role | hex | use |
|---|---|---|
| paper | `#F2EAD3` | background, with grain and speckle texture |
| ink | `#165A5C` | all characters, line work, main text |
| ink-soft | `#3E7F80` | secondary fills, far objects |
| mustard | `#E3B14B` | highlights, light bulbs, key numbers |
| money | `#5C9A57` | money, growth, success |
| brick | `#C75D4D` | warnings, losses, awnings, a few props |
| blush | `#E9A99A` | cheeks, warm details |
| wood | `#9C6B45` | furniture, books, floors |

Teal does most of the work. At most two accent colours in one shot.

**Backgrounds serve the characters (owner, ep7, 2026-12-23).** People, props and figures must be the strongest things in the frame:
- Walls, floors, stands and skies are pale and low in saturation (cream, sand, pale sage, pale sky blue). Dark wood, dark grey or
  saturated brick behind people is out; a warm wall is allowed when the people clearly stand off it (the Christmas living room).
- Crowds are soft tints on a sand stand, never full-strength dots. Repeated wall logos (press wall) sit at about 30% opacity.
- A place may have its own colour when that is what the place looks like and the people still pop (the Lagos street).
- Test: squint at the frame at thumbnail size. If a face, hand or figure sinks into what is behind it, change the background.

## Breathing room (owner, ep7: "a cluttered scene is not aesthetically pleasing… trust the viewers")

- A card or label earns its place only if it gives a figure, date, name or term the picture cannot show. If the narrator says it
  and the scene acts it, there is no card.
- One key figure per beat, small enough to leave empty space around it. Several figures at once: print them and pencil only the one that matters, on open
  sky or wall, with no box, instead of stacking cards.
- Prefer putting the words on a thing in the scene (a sign over a booth, a line in a document, a scoreboard, a calendar that changes).
- When a card is removed, replace its beat with something acted (a prop moves, a person reacts), not with another card.
- Nothing written on a hoarding or board may sit behind a head: place the words in a gap or leave the board blank.

## Voice openings

- No sentence may start soft or whispered. Run `soft_check.py` on the narration and retake what it flags before building the audio.

## Type

Bold rounded sans-serif caps for pops and numbers (font to be picked during the test from the fonts
bundled locally or via `@fontsource`). Ink on paper, or paper on a mustard/ink pill. No captions.

## Host (to be approved by the owner)

Our own design, unlike the sample's host: a different silhouette, hair and outfit, in the same teal line
style. Several options will be sketched in the test for the owner to pick from.

## Voice

The owner's ElevenLabs voice "Joe", exactly as in the Italian, German and French episodes (owner, 2026-12-24): `eleven_v4`, stability
0.52, no delivery tag, pace B, 0.7 s between parts (`voice.py`). Only pronunciation is guided:

1. Before narrating, list every name and foreign word in the script (people, clubs, places, sponsors, terms: German, Turkish, Spanish,
   Italian, French…) and find how it is really said.
2. Read the list with Joe, check it, and respell what he gets wrong (`lexicon.json` for the channel, `vo/lexicon.json` for one episode).
   Any new respelling of a name goes to the owner as a short clip first.
3. After narrating, check them again in the real take and re-read single sentences with `retake.py`.
4. Locked: "Premier" = PREM-ee-uh (`premier_check.py` stops the build), "Ligue 1" = Ligue Un, scores "three-two" and "nil".


## Owner decisions after the pilot (2026-12-16) — these override anything above

**Channel:** Football Telly — football business and economics. Prestige, not entertainment.

1. **Direct it like an animated film.** Every beat is *staged*: a place (boardroom, street, pitch, living room,
   press conference) and people doing something. A viewer with the sound off must follow the story. Clean
   paper frames carry the figures and comparisons (see THE BENCHMARK at the top). Keep continuity of sets and cast across shots.
2. **Maps are a signature.** The owner loves them: use real geography (geo.py) whenever places matter.
3. **Logos are in.** Club crests, league, stadium, broadcaster and brand logos on kits, signs, screens and
   cards, so every party is instantly recognisable (`logos/`, sources in `logos/SOURCES.md`). Use them
   unaltered and period-correct (no modern crest in a 1990s scene).
4. **Costume by role and personality** (`cast.py`): players in full kit (shirt with crest, shorts, socks,
   boots); executives in suits with trousers, shoes, tie, pocket square; investors sharper still; fans in
   scarves; the host in sweater and chinos. Limbs are outlined cloth/skin, not sticks.
5. **Small marks only.** No big red X stamps over the art. "Not this one" = a thin strike + a small red chip.
6. **Sound discipline.** SFX only on a cut into a new sequence (`sfx:` in edit.yaml) and on key highlights
   chosen per scene; nothing is automatic. Pilot v1 had 112 cues; v2 has 23. Music bed at -31 LUFS
   (≈15 dB under the voice before ducking), SFX at -21 dB.
7. **Calm motion.** Gentle overshoot (back.out ≤ 1.5), no bouncy drops for text; pencil and draw-ons for emphasis.
8. **Brand clips.** The channel intro (`brand/intro.mp4`, 3.5 s with its own music, from the owner's Drive
   folder "Football Telly") goes straight after the hook (`inserts:` in edit.yaml); the outro (same clip)
   after the like & subscribe card (`outro:`). The music bed dips out under both.
9. **The pencil** (CineCode dataviz grammar): a red–blue pencil writes key figures and notes in Caveat
   handwriting (`c.handwrite`): amounts on a cheque, distances, dates, "~10%". Use it for money moments and
   numbers, not for every label.

## Owner decisions for full episodes (2026-12-16, after pilot v2)

10. **Theme placement:** the channel theme (same clip opens and closes) goes after the *hook*, never mid-paragraph —
    at the end of the hook's cliffhanger line (Serie A: after "…go back to a night in Manchester."), so the first
    30 s are uninterrupted. `inserts:` in edit.yaml takes the narration time.
11. **Photo cut-outs (Vox-style), owner's treatment:** taped polaroid with a caption strip (`kit.photo`). Real people,
    venues and events. Creative Commons or licensed only (official club sites/socials allowed when reachable),
    credited per episode in the description (`make_description.py` builds it from the credit records).
    **Look at every photo before using it**: search results can show the wrong person or an unfitting moment
    (the Serie A run rejected a statue of Zidane's 2006 head-butt, an injured Ronaldo, and an Inter celebration
    tagged "Galliani").
    **Headroom (owner 2026-12-18):** never cut a head off. Framing is face-aware (crown ~10% below the window's top);
    prefer uncropped originals, and fix every `photo … headroom` warning from `--check` before rendering.
13. **Curly quotes everywhere on screen (owner 2026-12-18):** ‘ ’ “ ” — converted automatically at build time.
12. **Numbers are the script's numbers.** Never put invented figures on screen (prices, bids, rankings); use
    relative marks (€ → €€€) when the script gives none. Period-correct visuals (no modern crests in 1990s scenes).
13. **Music by section:** one licence-verified track per mood section, crossfaded; dipped under the theme clips.
14. **Long sentences:** cut into several clips of the same scene (consecutive edit entries with the same `scene:`);
    the scene is drawn as one window so beats carry across the cut. Limits: shots ≤ 6 s, something new every ≤ 3 s.

## Owner feedback after episode 1 (2026-12-16) — check every episode before rendering

15. **Pencil writing stays in its place.** Text written inside a card, cheque field, note or board must stay
    inside it: pass `box=(x0, y0, x1, y1)` to `c.handwrite` and it shrinks/moves the text to fit. Everything is
    clamped to the frame (50 px margin) automatically, and so are `text()` labels.
    **Cheques (owner, 2026-12-28, standing rule for continuity):** whenever an amount of money goes on the channel's cheque, the CineCode
    **pencil writes it (Caveat handwriting), in the box at the upper right**, as the narrator says it. Never printed or stamped lettering, never on
    the AMOUNT line instead of the box, never a cheque with an empty box and the sum written elsewhere on the page. Use the `cheque(...)` helper with a
    `write_t`; the box already prints the currency sign, so write "117 million". It counts as one of the film's pencil writings; if the figure was
    already pencilled earlier, the cheque is the exception and is still filled in by pencil.
    **Then the amount in words goes on the AMOUNT line** (owner, 2026-12-30: "That's the standard practice"): right after the figure, "three hundred and
    twenty million euros", in the same handwriting, smaller and softer (INK2), without a second pencil, as on the Serie A cheque (`sc1.cheque_amount`).
    Both fields are filled on every cheque that carries an amount; a cheque whose amount the script does not give keeps both empty.
16. **Nothing half off-screen.** Characters and props must be whole in frame (feet included for full figures),
    unless the cut-off is deliberate: a waist-up close-up, a crane/hook/sign coming in from the edge — mark those
    with `item(..., bleed=True)` so QA knows.
17. **The ink must be readable on what it is written on.** Every shot carries `sh.surface` (set by `bg()`:
    paper, sky, wall, wood, cork, night, dark…). `handwrite` checks the contrast (≥ 3:1) and swaps the ink if it
    would be swallowed (red → darker red, teal → cream on dark). On a card lying on a desk pass `surface="cream"`;
    over a busy picture, crowd, pitch or **map with coastlines** pass `surface="busy"`/`"map"` (or `note=True`)
    and the writing gets a taped paper note behind it. Ep. 1 lesson: "13,700 km" and "quietly ironic" were
    written in red straight across map coastlines — put map writing in open sea or on a note.
18. **Run the frame QA before every render:**
    `python -m channels.paper_explainer.qa projects/<slug>` (after `compose --preview 1`). It samples the end of
    every shot twice and flags OFF-SCREEN (element 3–93 % visible), OUT-OF-PLACE (writing overlapping another
    element) and CONTRAST (writing/label on a background that swallows it). Report: `work/qa/report.txt`,
    marked frames: `work/qa/flags.jpg`. It also reads the page itself for EARLY (an item showing in its
    start state before its entrance) and LATE (an item entering in the last 0.25 s of its scene, or after it: re-check
    after every new narration take, since a faster read shortens every shot). Fix to 0 flags, then still look at a contact sheet of every pencil
    writing (crop with surroundings) — QA only catches what it was taught.

## Audio (owner, 2026-12-21: "quality audio is as essential as quality videos")
- No static under the narrator. The mix is float end to end with one dithered 16-bit step at the very end; the voice
  is cleaned per part (light FFT noise reduction, delay compensated), gets one fixed gain (no adaptive loudness riding
  the gain through sentences) and a gentle limiter; final AAC 320 kbps. Target: voice-to-noise-floor gap (2–8 kHz)
  ≥ 37 dB in the final mix (published eps 1–4 measured ~26 dB; the remixed ep. 4 measures 40 dB).
- No noise-based sounds under the voice: the pencil writes silently; whooshes are smooth and band-limited.
- Narration from ElevenLabs at the best format the plan allows (mp3_44100_192; pcm_44100 needs Pro).

## No zooms — the older episodes' style is the standard (owner, 2026-12-22)
- Ep. 6 v2 tried "camera coverage" by zooming into the set (`frame:`/`to:`, up to 2.2×). Owner: "Several frames were
  out of focus. And the angles were mismatched and badly framed… The zooms messed everything up. Massively. Our older
  episodes were brilliant. This got 5 times worse while trying to improve."
- So: every shot is a full wide view of its staged scene, as in episodes 1–4, with only the gentle `cam:` push/pull.
  The composer refuses `frame:`/`to:`. Variety comes from changing scenes, sets and acting, never from zooming in.
- Mix acted scenes with clean paper frames as eps 1 and 3 did (THE BENCHMARK, top). The "every beat a full set" reading of this rule
  is what made ep. 7 lose the channel's look.
- Check frames at full size (not thumbnails) before rendering: blur and bad crops do not show in a contact sheet.
- Small marks only: a thin strike and a small red chip, never a big red X stamp.
- Places stay true: Paris scenes use `stage.paris_street()` (Eiffel Tower, Haussmann façades), never the Milan skyline.
