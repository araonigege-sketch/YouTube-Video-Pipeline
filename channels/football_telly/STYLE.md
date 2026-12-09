# Football Telly — house style

Sports-business explainers in the manner of the owner's reference channel (Athletic Interest), but in Football
Telly's own colours so it never reads as a copy. Owner's brief, 2026-12-08.

## What the picture is made of
- **Graphics carry the story; footage supports it.** Most of the screen time is a warm, grainy near-black stage
  with one idea on it: a giant number, a cut-out person, a glowing lowercase keyword, a map, a ledger, a list.
- **Something new every 1.5–2 s.** A page lands, then a word, number or tick lands inside it on the narration.
  Every landing has a small sound (pop, whoosh, shutter, low hit — made from scratch in the composer).
- **Club footage in the box.** Match or interview clips sit in the premium box: rounded corners, thin brass
  stroke that draws itself on, soft glow, deep shadow, source tag above the corner. Short (2–4 s), always
  under commentary, never with the clip's own sound.
- **Footage order:** the club's own channel first (official YouTube, website, socials); FIFA / UEFA / league only
  when the club has nothing; broadcasters only with the owner's clearance. Flag anything that is not club footage.
- **Full-frame stock** (Pexels, 1080p) only for mood (cities, cards, chips), graded warm, with a glowing word on it.
- **No continuous subtitles.** Keywords only, lowercase, Sora ExtraBold with a gold glow. Bottom-centre stays clear.

## Colour and type
| role | value |
|---|---|
| stage | `#0D0B09` warm near-black, moving grain, vignette |
| text | `#F3EAD7` cream |
| accent | `#D9A845` brass gold (from the logo), highlight `#F2CB72` |
| money in / good | `#4FBF73` pitch green |
| crossed out / bad | `#E0533D` (strikes and crosses only) |
| type | Sora 400–800 (keywords, numbers), Roboto Slab 700–800 (documents, cards) |

The reference channel's orange/red accent is deliberately replaced by the logo's brass gold.

## Devices (composer page types)
number roll-up · map with pin · box (clip) · boxphoto · flip (year turns) · pair (before/after with arrow) ·
ledger (bought / sold / profit) · strike (word crossed out) · years (timeline bar) · grid (odds wall) ·
sting (logo ident, TV power-on) · silhouette · icons (crossed out) · dossier · stat card · tv (the logo's
retro telly playing a clip) · list (ticked beside a cut-out) · triple (the same face three times) · cards.
Field reference: `compose.py` docstring.

## People
- Cut-outs from real photos or frames of club footage only (`python -m channels.football_telly.cutout`).
  No AI images. A wrong person is worse than no person: if a portrait is weak, ask the owner.

## Voice and music
- Narration: Just Pretend (llBfzmG1FrMXvEvhzbRI) on ElevenLabs, with `tts.say` respellings for names, **Eleven v4 only** (`tts:` in episode.yaml), each take tuned for emotion,
  weight and pronunciation. Pilot used the owner's own read.
- Music per `docs/music.md`, recorded in `music.json`; ducked under the voice, dipped at the ident.
- Ends with like & subscribe when the narration asks for it.
