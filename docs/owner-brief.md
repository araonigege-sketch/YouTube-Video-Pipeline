# Owner brief — read before any new work

Standing instructions from the channel owner (Olumide Akinlaja, GitHub `araonigege-sketch`).
Update this file whenever the owner gives new standing instructions.

## Channels
| Channel | Style | Voice | Status |
|---|---|---|---|
| Joel's Notebook | Illustrated motion comic (history): graphic-novel plates + notebook pages, maps, relay graphics. `channels/joels_notebook/` | Milly (real narrator, recordings supplied by the owner) | Ported; Silk Road episode rebuilt as the reference (`projects/silk-road`). Live episode: https://youtu.be/-Ad9sfLDGGA |
| Reality of Being | Footage + stat cards + US maps (ATC pilot, 3:20) | ElevenLabs TTS | Legacy pipeline in `legacy/reality-of-being`; not ported yet |
| Talking-head re-edits | Owner's already-edited talking-head videos (several niches, **different hosts**). Keep the voiceover and host footage; replace the weak B-roll with better, line-matched footage; add captions, text callouts, lower thirds, graphics, maps, music and SFX. Source videos have no burned-in text. | The host's own voice | Starting: owner uploads videos + scripts to Google Drive and can give a **reference video per host** — each host gets their own look |
| ↳ Nora Hart (home fixes) | Look: `channels/home_howto` (bright, white cards, lemon accent, Outfit, word-highlight captions) — **approved** on the garbage-disposal test. Split screens are restyled as **two rounded panels on a clean background** (Nora left, new B-roll right). **No OpenArt / AI imagery for this host** — real footage, original close-ups and code-drawn diagrams only. | Her own recording | Garbage disposal: **delivered** 2026-11-04 (`projects/garbage-disposal-smell`). Grout without bleach: **delivered** 2026-11-09 (`projects/grout-without-bleach`) |
| Mr. Davos | Premium faceless documentary. Modelled on Millionaire Problems ("The Economics of Owning…"). ~65–70% cinematic B-roll (Pexels via vidIQ first, Pixabay only when as good, news/archives when needed), cuts every 3–4 s, no clip more than twice, no subtitles, sparse premium on-screen text, no whooshes or SFX, CineCode multi-colour illustrations played through uninterrupted, Kevin MacLeod music first (vidIQ fallback), like & subscribe end prompt. Full rules: `channels/mr_davos/STYLE.md` | Owner supplies script + voiceover for every episode | Style set 2026-11-19; **test section approved** ("excellent"). Ep1 "How Hard Is It to Actually Become an Airline Pilot?" (`projects/airline-pilot`, 13:58): owner asked for real airline pilots on "two people walk past in dark uniforms" — found in pe12903808 at 4.0–6.6 s (also the ending callback). Ep1 approved and merged. Ep2 "What Does It Take to Be a Deep-Sea Fisherman?" (`projects/deep-sea-fisherman`, 11:57): 190 shots, 67% footage, new illustrations gear / loop / waterfall; music Impact Prelude, Earth Prelude, Impact Andante, Ossuary 5 - Rest, Impact Lento, Lasting Hope (don't reuse in the next few episodes). Ep3 "So You Want to Be a Border Patrol Agent" (`projects/border-patrol-agent`, 12:07): authentic CBP public-domain photos (CBP Flickr, fetched with a descriptive User-Agent; DVIDS blocks this sandbox) alongside Pexels; new `org` illustration; music Western Streets, Mirage, Impact Allegretto, Lost Frontier, Serpentine Trek, Impact Moderato, Deep Haze, Finding the Balance. v2 delivered (CBP/DVIDS footage, 21,471 line re-recorded). **v3 on hold until the owner greenlights it**: plan in `projects/border-patrol-agent/V3_PLAN.md`. Standing decisions from the ep3 review (premium bar, sources, text placement, full-screen photos, news footage boxed and sparing): `channels/mr_davos/STYLE.md`. Ep4 "How Hard Is It to Actually Become a CEO?" (`projects/ceo`, 12:51) **approved as premium** 2026-11-23. Two misses to fix in every future episode: a boxed news reel or screenshot wherever the script reports news or quotes an outlet (missed at ~8:44, Huang/CNBC), and ask the owner for better portraits when the licensed ones are weak (the Jobs photo). Owner-supplied photos need no credit. Episodes 1–4 are all merged into `main` (2026-11-24); new work starts from `main`. |
| Belief Files | History of religion: museum art, manuscripts and maps in moving 3D light, built with Three.js. **No AI-generated pictures, video or music.** Rules and agreed improvements: `channels/belief_files/STYLE.md` | Olumide (ElevenLabs), recordings and scripts supplied by the owner | Ep1 on the date of Jesus’s birth (`projects/christmas-date`, 21:25) **delivered**, owner: "Brilliant first episode" (2026-12-24). From ep2: Kevin MacLeod music, fewer repeated props, living scenes. On-screen text style approved. Narration always in ElevenLabs V4 with every word checked, Yoruba tones included. Ep2 "What Is the Oldest Religion in the World?" (`projects/oldest-religion`, 23:53) delivered 2026-12-24; owner: "a supremely excellent and a prestige documentary". Revision the same day: context cards for every unfamiliar name, the real UNESCO page on screen, 18 whispery sentences re-recorded, library clip once only. Owner wants the under-400 MB copy, not the master. Ep3 "Why Do Matthew and Luke Tell Different Christmas Stories?" built in `projects/two-christmas-stories` (2026-12-25); Owner: "another elegant episode". Ep4 "How Did Islam Spread So Fast?" built in `projects/islam-spread` (2026-12-25), maps as the main device; start the next episode from that folder. Notes for every new episode: maps must show both ends of a journey and hold them, no nudity even in art, fresh pictures and footage where possible, Pexels through vidIQ search approved (details at the end of STYLE.md). |
| Others | To come. **Every channel gets its own distinct look.** | | |

## How the owner wants videos made
- **Every channel has its own look.** For a new channel or format the owner usually sends a **sample video to model it on**.
  Break it down (cut rhythm, average shot length, shot types, captions, colour/texture, graphics, music
  mood and level, sound effects), build a channel folder from it, render a short test, and get approval
  before making a full episode.
- **Visual quality decides the result.** Always use the best images and footage available, and make each one
  **match the narration exactly** (no generic filler, no anachronisms in history).
- **Keep the screen changing** to hold retention and avoid boredom: about one new shot every 5–6 s, with
  something new appearing at least every ~3 s on graphic pages. Fix every `compose --check` warning.
- **Never cover the host's face while they narrate.** Instruction cards go on the B-roll side of a split screen,
  or as a compact card beside a full-frame host. (Enforced in `pipeline/reedit/compose.py::protect_host`;
  big centred cards over the host stop the build.) Owner feedback, 2026-11-04: it happened twice on the
  garbage-disposal video.
- **Thumbnails: the owner makes them himself from now on (2026-11-09). Do not make thumbnails** unless asked.
  Earlier Nora style, for reference only: Nora on the right, chest-up, calm closed-mouth "trust me" look at camera; 1–3 words in
  heavy condensed yellow (#FFE11A, Anton) with a thick black outline + drop shadow; the problem object on the left
  with a thick yellow curved arrow; optional white-divider split. Built from her real footage (cut-out via MediaPipe,
  expression picked by face blendshapes), template `channels/home_howto/thumbnail_template.html`.
- **Every video ends with a like & subscribe prompt** (animated like/subscribe buttons). Added automatically on
  the host's own "subscribe" line, or in the last seconds if they don't say it (`end_cta` in the channel file).
  Joel's Notebook's end card needs its own in-style version when the next episode is built.
- **Use maps and visual elements** (timelines, stat cards, diagrams) wherever they help viewers follow and keep watching.
- **Voice:** either a real narrator the owner supplies (Milly for Joel's Notebook) or TTS. The vidIQ "George"
  voice (`JBFqnCBsd6RMkjVDRZzb`, "Warm, Captivating Storyteller") was approved as "perfect" for TTS narration.
  ElevenLabs is available (key in env `ELEVENLABS_API_KEY`).
- **Scripts:** the owner usually writes them; Claude may write some, decided channel by channel.
- **Music:** chosen per video to suit the voice, pace and mood (sectioned by mood). Must be free to use with
  no copyright risk: follow `docs/music.md` (Wikimedia Commons first, licence verified on the file page).
  If the right free track can't be obtained, leave music out rather than use something doubtful.
- **Sources available:** Wikimedia Commons, Pixabay (`PIXABAY_API_KEY`), Internet Archive, Pexels (via vidIQ),
  Library of Congress, OpenArt (images/video), vidIQ (voice, music, b-roll, research). The owner can grant
  access to a collection of free short movie clips: ask for it when needed, and check each clip's licence.

## Practicalities
- API keys live in the environment's secrets, never in chat or in the repository.
- Code lives on GitHub. Media (images, recordings, renders) is not committed: back it up before a session ends.
  Silk Road media: the owner's kit page (private link held by the owner) has the illustrations, PixVerse clips and Milly's recordings.
- The cloud sandbox blocks some hosts (YouTube, jsdelivr); Wikimedia rate-limits it. Use vidIQ
  `video_watch` to analyse a YouTube sample when the file can't be downloaded.
- Credits: vidIQ voice 14/1000 chars, music 25/track, b-roll 1/search, video_watch 25; OpenArt Seedream 4.5
  image2image 15, Kling 3 Omni image 10, PixVerse V6 image2video 70. Mention costs before big spends.

## Added 2026-12-28 (owner's review of Belief Files episode 5; applies to every channel)
- **Anything written or revealed on screen is finished, readable and held for at least a second before the picture changes** (handwriting, dates, cards, highlights, totals). Check it automatically and look at the last frame before each cut.
- **No stock-actor judges, gavels or other staged footage** that looks like a school play. The owner has banned it with other editors too.
- Title cards stay modest (about 40% of the screen wide at most). Screenshots of studies and papers may stay large.

## Belief Files, episode 6 (delivered 2026-12-29)
"Why Didn't Judaism Spread Like Christianity and Islam?", 28:27, `projects/judaism-spread`. Built from episode 5's project; start episode 7 from this one. Lessons are in `channels/belief_files/STYLE.md`.
Owner's verdict on episode 6: "our best yet in terms of editing quality". One change for later episodes: context texts leave the ivory cards for a clean lower third on the left, and nothing sits in the upper left.

## Belief Files, episode 7 (first version 2026-12-30 not accepted: too many labels; version 2 delivered 2026-12-31)
"How Did Christianity Conquer the Roman Empire?", 33:12, `projects/christianity-rome`. First episode in the lower-third text style. Built from episode 6's project; start episode 8 from this one.
Lessons are in `channels/belief_files/STYLE.md`.

## Added 2026-12-31 (owner's review of Belief Files episode 7)
- **On-screen labels: bottom left corner, short, and only for vital context.** Fewer is better (details in `channels/belief_files/STYLE.md`). The next Belief Files video must follow this; episode 7 is fixed after it.
- **Speed: rendering should take 2.5 hours at most**, without lowering quality. Compress once, use all four cores, check everything in stills first (`tools/prof.mjs` measures where the time goes).
- **Give the owner a picture list at the start of each episode**; the files come back through a Drive folder.
  Measured 2026-12-31 with four sections at once: 5.7 frames a second before, about 7 with the faster encoder setting now in `tools/render.mjs` (short test, start-up included). Compressing the under-400 MB copy still adds 35-48 minutes.
  The under-400 MB copy of a 33-minute film gets only 1.3 Mbit/s and is visibly softer than the master (similarity .91-.94, against .96 at 7-10 Mbit/s). Owner decided 2026-12-31: **keep under 400 MB**; do not offer a larger copy again.
- Episode 7 version 2: the owner changed the order and had it fixed first. 60 of 73 labels removed; 64 Met pictures replaced by full-size originals (`tools/met_full.py`, host images2.metmuseum.org now allowed) and 8 by the owner's Drive files (`PICTURES.md`). Use both steps at the START of every episode. Run the seam checks one after another, never all at once.
- `tools/sources.py` in episodes 4 and 5 missed credits for pictures with capital letters in their short name; fixed, names sent to the owner.
- Episode 8 FINISHED and delivered 2026-12-31 (18:12, 381 MB, link valid to 2027-01-07; never re-render unless the owner asks; start episode 9 from this project). Started 2026-12-31: `projects/january-christmas` ("Why Do Some Christians Celebrate Christmas in January?", about 18 min). Picture list sent. Script error found and corrected with the owner's approval (2026-12-31): the clock "loses" eleven minutes a day, not "gains" (a too-long year makes the calendar lag). The approved wording is in the narration and in `script.md`.
- Owner, 2026-12-31, on the opening: "let's make the intro more interactive and engaging. If it's too slow, we may lose too many people in the first 30 seconds." Standing rule for every episode: see "The first 30 seconds" in `channels/belief_files/STYLE.md`.
- Owner, 2027-01-02, after episode 8: "we need to move to the next level ... Our texts are still basic and not up to the prestige look I want." Benchmark for the look: "Where Is The Indo-European Homeland?" (Para Bellum, youtube TWN6fe_YSVY). Narration from episode 9 on: **no direction tags, only pronunciation of names**. A look test is in `projects/belief-look` (text cut into stone, gold on purple vellum, names on the land, name behind the figure, refined gold label): **waiting for the owner's approval**; do not use it in an episode before that. The owner says episode 9 is one of the most important videos, where the editing matters as much as the script.

## Belief Files, episode 9 (script received 2027-01-02)
"The Entire Family Tree of Greek Mythology", about 5,100 words, `projects/greek-family-tree`. Owner: "this one will benefit greatly from a creative editing process. Because people need to be able to follow those process without getting lost."
Feedback on the look test: quotations were fine as before; labels must start at the margin; the missing gold line is an improvement; keep the map rules (both ends connected and visible). See "Look from episode 9" in `channels/belief_files/STYLE.md`.
Concept: the whole family painted round one Greek vase, with faces from real vases. Script points: `projects/greek-family-tree/SCRIPT-NOTES.md`; the owner said "Yes to both" on 2027-01-02 to (1) the four corrected lines and (2) deleting the leftover render pieces of episodes 7 and 8 (both done). Pictures: `PICTURES.md` there; ask for files under 10 MB each, the Drive connector cannot fetch larger ones.
Status 2027-01-02: fully rendered (33:01, 47 sections, 532 shots), seams and pictures checked; the under-400 MB copy was being made at 17:10 UTC. DELIVERY: pending (replace this line with the date and link expiry). Start episode 10 from this project, never re-render episode 9 unless the owner asks.
