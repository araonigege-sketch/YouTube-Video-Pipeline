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
| Football Telly (folder `channels/paper_explainer`) | Animated 2D football-business documentary, staged like an animated film (boardrooms, pitches, living rooms, press conferences) on cream paper: code-drawn rigged characters dressed by role, real crests/logos, maps, a red–blue pencil for figures, sparse SFX, calm motion. Modelled on LITTLE BIT BETTER's sample, then pushed further by the owner's pilot notes. Full rules (including the 2026-12-16 decisions): `channels/paper_explainer/STYLE.md` | Owner's ElevenLabs "Joe" from 2026-12-21 ("Matt" for eps 1–4 and the first cut of ep. 5): `python -m channels.paper_explainer.voice projects/<slug>` (eleven_v4, stability 0.52, one request per script part, then a transcription check of every number and name) | Pilot v1 2026-12-15 ("really nice… in some aspects better than the reference"). **Pilot v2 2026-12-16** (`projects/serie-a-pilot`, 89 s: hook → brand intro → story to "…back to the top" → CTA → outro): 27 staged shots, 23 SFX. Thumbnails: owner uses realistic photos; a Vox-style cut-out photo layer is under discussion. Channel docs and title bank are in the owner's Drive folder "Football Telly". Pilot v2 approved in principle ("really nice"; theme belongs after the hook). **Full episode 1** "Serie A's Insane Plan to Get Back to the Top" (`projects/serie-a`, 16:21, 297 shots, 9 ElevenLabs parts, theme after "…a night in Manchester.", 8 CC BY 3.0 Kevin MacLeod tracks by section, 8 CC photos credited in `out/description.md`). **Episode 2** "Why American Soccer Can't Decide What It Wants to Be" (`projects/american-soccer`, script from the owner's Google Doc, ~16:50, 287 shots, narration generated with Matt, theme after "…American soccer almost disappeared."). **Episode 3** "The German Bundesliga Is Insanely Well Designed" (`projects/bundesliga`, 19:24, 308 shots, KirchMedia respelled "Keersh-Media"; owner: "Brilliant video again"). **Episode 4** "Why Real Madrid and Barcelona Operate Like Two Completely Different Businesses" (`projects/madrid-barca`, ~22:33, 370 shots; respellings Joan→"Zhoo-ahn", 2-0→"two-nil", Mbappé/Dembélé, amortisation→US spelling; first episode with face-aware photo framing; the script's own CTA wording kept). **Episode 5** "Why Private Equity Is Obsessed With European Football" (`projects/private-equity`, ~16:30, 266 shots; first published with Matt (Boehly respelled "Bolee"), **remade with Joe 2026-12-21** (~14:42; "Bolee" dropped: Joe says "Bully" for it and Boehly right as written; Premier → "Premm-ee-uh"); Stamford Bridge and Todd Boehly are official Chelsea photos (img.chelseafc.com, added by the owner); Mark Walter stays a drawn character (owner's choice: no verifiable photo); Strasbourg crest from the club's site; Commons and Openverse throttled this sandbox all day, so TD Garden and the Metropolitano are drawn). **Episode 6** "Ligue 1’s Worst Nightmare Just Came True (And It’s Their Own Fault)" (`projects/ligue1`, 16:30, 300 shots, Joe at pace B; respellings al-Khelaïfi→"al-Keh-lye-fee", DAZN→"Da-Zone", Ligue 1→"Leeg-uhn" (channel-wide; owner 2026-12-22: it is said "Ligue Un", never "League 1"), Téléfoot→"Tay-Lay-Foot"; owner: Mbappé and Neymar must be real photos, never drawn — Balkan Photos' Dec 2018 PSG photos on Flickr, CC; al-Khelaïfi from psg.fr; Labrune and de Tavernost drawn (no usable photo; Commons upload host throttled all day), Canal+/Mediapro/Téléfoot as brand-colour name plates for the same reason; hosts added: media.psg.fr, ligue1.com, s3.eu-west-3.amazonaws.com (Ligue 1 article photos), res.cloudinary.com, m.media-amazon.com, static-assets.bamgrid.com, lfp.fr and club sites). **Ep6 v2 (2026-12-22)** restaged with zoomed "camera angles" (`frame:`/`to:`); owner: blurred, mismatched, badly framed — "The zooms messed everything up. Massively. Our older episodes were brilliant. This got 5 times worse while trying to improve." Ep. 6 is let go (no re-render). **For future episodes: the older episodes' style, no zooms** (the composer now refuses `frame:`/`to:`; see STYLE.md). "Leeg-uhn" came out as "Leegun", not "Ligue Un": before narrating a new respelling, send the owner a short test clip and get it approved. Image hosts for an episode go to the owner before staging; the owner adds them — always as a plain list, one host per line in a code block, ready to copy and paste (owner, 2026-12-22). Owner's Drive folder "Football Telly" holds the theme clip, the title bank and the publishing schedule. |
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
- **Football Telly narration (owner, 2026-12-21, replaces "Matt" of 2026-12-17):** always generate it with the owner's
  ElevenLabs voice **"Joe"** (`RmTt3XX03TONdBWTdl4k`, cloned, American English); "Matt" is no longer used (copyright
  snag). Ep. 5 was remade with Joe (done; the owner does not want it again). **Eps 1–4 were remade with Joe at pace B**
  (owner, 2026-12-21, reversing "don't re-upload old episodes" because of the copyright snag; delivered 2026-12-22:
  ep. 1 15:29, ep. 2 15:58, ep. 3 18:35, ep. 4 21:30; Matt versions kept as `projects/<slug>/work/<slug>_matt.mp4`
  and `work/vo_matt/`. Ep. 3: Kind drawn (Commons throttled), uncropped Bellingham original, Lahm photo framed on
  the team; respellings Schalke→"Shahl-kuh", Bernabéu→"Berna-bay-oo", Nou→"Noo" in the channel lexicon). Check every non-English word or name (German,
  French, Spanish club, place and person names, terms like *eingetragene Vereine*) is pronounced properly before
  building the episode, and respell or re-take where it isn't (phoneme check on each test clip and on the real take).
  **"Premier" (the English league) is PREM-ee-uh, never "premiere" like a film event** (owner, 2026-12-21): left alone
  Joe says "prem-YEER"; the channel-wide respelling list `channels/paper_explainer/lexicon.json` sends it as
  "PREM-ee-uh". **It slipped once (owner, 2026-12-23, ep. 7: 3 of 12 came out "premiere") because a respelling only nudges
  the voice**: the spelling was sent, the new calm direction shifted the stress, and only the new names had been checked.
  So `premier_check.py` now hears every "Premier" against the script's count, and voice.py fails on any wrong or missed one.
  **Any change of voice, tag or model means re-checking every locked pronunciation, not only new names.** Add every word that needs a respelling for any episode there; one-off names go in the episode's
  `vo/lexicon.json`. Joe says Boehly, Atlético, L’Équipe, LaLiga, Ligue 1, Paris Saint-Germain correctly as written.
  **Owner, 2026-12-22: "The new directed voice for Joe sounds better than the original that wasn't guided"**: keep pace B and the respelling lexicon for every episode. Keep "PREM-ee-uh" for USL Premier too. Joe drops or Frenchifies the "1" of "Ligue 1" ("Ligue un", "Ligue"): the channel lexicon sends "Leeg-uhn" (the owner wants the French "Ligue Un"; one spoken word can stand for several written ones and maps back by character share). Fix a slip in one sentence with `python -m channels.paper_explainer.retake projects/<slug> <part> "<sentence>"` (re-narrates only that sentence and splices it at the pauses around it, then re-pace with `voice --parts N`): far cheaper than a whole part.
  **Pace "B" (owner, 2026-12-21):** Joe reads ~11% faster than Matt (161 vs 144 words a minute) and ElevenLabs' speed
  setting does nothing on eleven_v4 (owner: v4 only). voice.py lengthens his own pauses (+0.40 s paragraph, +0.22 s
  sentence, +0.06 s breath, sample-exact, from the pause's own room tone) → ~151 wpm. **Never time-stretch the speech**:
  the owner heard a 5% stretch (sample C) as grainy and distorted. Times that depend on the read are anchored to words,
  so a new take retimes itself: `range: [0, end]`, the theme `after: "<hook's last words>"`, and music sections
  `from: "<phrase>"` in music.json (ep. 5's first Joe cut had Matt-timed music sections; that is why).
- **Network access (owner, 2026-12-17):** when a source site is blocked, don't call update_environment (it has been
  failing); give the owner the exact hostnames and he adds them to the environment himself. Club sites often serve
  their photos from a separate image host: www.fcbarcelona.com serves its own (/photo-resources/…?width=1600), but
  Real Madrid's come from publish.realmadrid.com and LaLiga's from assets.laliga.com (ask for those hosts too).
- **Mid-video CTA wording (owner, 2026-12-17):** "By the way, if you're enjoying this and would love to see more stories
  about the money behind the game, subscribe to Football Telly." (replaces the abrupt "If you want more stories like this
  one… It genuinely helps.")
- **Football Telly photos (owner, 2026-12-17):** source the relevant real photos for every episode: Wikimedia
  Commons, and the clubs' official websites and social media pages (owner-approved). Don't settle for drawn
  stand-ins when a real person or place is named; credit each photo in the description.
- **Image sources ahead of time (owner, 2026-12-21):** at the start of every episode, before any image work, check the
  environment's allowed hosts (get_environment) and give the owner the list of extra hosts the episode needs (club and
  league sites AND their separate image hosts, e.g. publish.realmadrid.com, assets.laliga.com). He adds them; then source
  and frame the photos before rendering. Over 80 sources are already allowed; he is happy to add more.
- **Audio quality is as essential as video (owner, 2026-12-21; viewers complained of static while the narrator
  speaks).** Measured cause: our mix, not ElevenLabs. Joining the voice parts went through a hidden 16-bit step without
  dither inside the ffmpeg graph, and the adaptive loudness filter then lifted it: the noise floor under the voice was
  ~26 dB below the voice (raw ElevenLabs: ~35 dB). Fixed in `compose.mix_audio` (ep. 4 remixed: ~40 dB, 14 dB cleaner):
  float all the way through and one dithered 16-bit step at the end; per-part FFT noise reduction (eleven_v4 is grainier
  than older ElevenLabs models) with its 25 ms delay compensated; one fixed voice gain instead of adaptive loudness;
  noise-based SFX removed from under the voice (pencil scribble silent; whoosh rebuilt without its crackle); narration
  requested at mp3_44100_192 (PCM needs ElevenLabs Pro); final AAC 320 kbps. Also fixed: voice parts are placed at the
  exact starts their word timings use (the old join drifted ~45 ms per part, 0.35 s by the end of ep. 4).
  Enforced (owner 2026-12-21: "make sure this fix is permanent"): `compose.mix_audio` ends with
  `channels/paper_explainer/audio_check.gate`, which stops the build if the gap is below 37 dB (the published ep. 4
  mix fails at 25.5 dB; the fixed one passes at 39.5 dB). Run it on the final MP4 too. Older episodes stay as they
  are (live; re-uploading would lose their progress).
- **Photo framing (owner feedback 2026-12-18, after ep. 3):** heads in the cut-out photos were always cut off. People
  must have proper headroom: the whole head inside the window with space above it. `kit.photo` now frames on the
  detected faces (crown ~10% below the top edge) and `compose --check` warns on any photo without that room: use
  the uncropped original (Commons "(cropped)" versions are usually too tight) or a wider shot.
- **Typography (owner, 2026-12-18):** smart/curly quotes and apostrophes (‘ ’ “ ”) for all texts in the videos. The
  composer converts every on-screen text when it writes the page (`channels/paper_explainer/typo.py`).
- **Frame checks before every render (owner feedback 2026-12-16, Football Telly ep. 1):** pencil writing must stay
  inside the place it belongs to, no character or element may be cut off by half or a third at the frame edge, and
  writing must be readable on its background (ink colour chosen for the surface). Football Telly runs
  `python -m channels.paper_explainer.qa projects/<slug>`; carry the same checks into every other channel.
  Since 2026-12-21 QA also fails any item that shows before its entrance. Until then a stamp sat on screen
  at 2.4× size from the start of its shot until it stamped down: ep. 2–4 have this (e.g. ep. 4's €0 FEE tag,
  ~9 s), so they were left as published. The composer now hides every non-pop entrance until its moment.
  Characters that walk or pop in had the same fault (they stood in place, then vanished and came back in):
  fixed in `rig.enter` the same day. Audio mix work files and QA frames live in `projects/<slug>/work/`, outside
  `build/` (the renderer packages all of `build/` and refuses more than 2 GB).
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
- The cloud sandbox blocks some hosts (YouTube, jsdelivr, incompetech); Wikimedia rate-limits it. Use vidIQ
  `video_watch` to analyse a YouTube sample when the file can't be downloaded.
- Credits: vidIQ voice 14/1000 chars, music 25/track, b-roll 1/search, video_watch 25; OpenArt Seedream 4.5
  image2image 15, Kling 3 Omni image 10, PixVerse V6 image2video 70. Mention costs before big spends.
- **Ep. 7, Man Utd relegation (`projects/man-utd-relegation`, started 2026-12-23).** Owner: Serie A (ep. 1) is the closest
  to the storytelling he wants, to be improved significantly in staging, scene setting and acting; no garbled or
  mismatched frames, viewers must not miss a detail. Joe "seems to be stressing everything too much": wants calm, warm,
  seamless. Settings stay as picked; only audio tags may be added. Measured on the same script, Joe makes 30–60% more pitch
  accents than Matt with less loud/soft contrast.
- **WITHDRAWN 2026-12-24 (see the last entry): no delivery tag any more.** Joe's direction, used for ep. 7 only (owner, 2026-12-23: "Let's go with 2"): voice.py puts the tag
  `[low, warm, understated, calm and even]` before every paragraph (acted, never spoken; stripped from the timings).
  The owner heard one whispered phrase in the sample: "soft-spoken" in a tag does that at paragraph starts, so never use it.
  Keep each request ≤ ~800 characters (longer ones drift back to heavy stressing). After narrating, compare two reads word
  by word for phrases that lose their voice; take a replacement sentence from a full in-context read (a sentence
  re-narrated alone comes out ~20 Hz lower). Ep. 7 result: 4.8 pitch accents per 10 s (Matt 4.9, Joe untagged 6.4).
- **Football scores are read the British way (owner, 2026-12-23): 3–2 is "three-two", never "three to two"**; 0 is "nil".
  voice.py respells every digit–digit score automatically (`scores`), on this and all later videos.
- **Ep. 7 production notes (2026-12-23):** photo captions now shrink to fit their card (`kit._caption_size`); keep them to
  about 20 characters so they stay large ("Denis Law, 2011"). Look at every photo scene again once the real photo is in:
  placeholders hide caption and headroom faults. Wikimedia may answer 429 with a 10-minute `retry-after`: queue the photos
  first thing, one at a time, and wait as told.
- **Ep. 7 delivered 2026-12-23** (14:56, frame check 0 flags, sound 38.6 dB, no zooms); awaiting the owner's notes. Commons
  full-size files are refused for hours at a time: ask for the standard thumbnail sizes (500px) as its own error page says.
  American soccer (ep. 2) still has two "premiere" slips (≈1:31, ≈1:57), left alone unless the owner asks.
- **Owner's notes on ep. 7 (2026-12-23), standing for every later episode.** "The staging and acting are massive improvements"
  (loved: Christmas living room, Lagos, the wages shop). To fix, and to keep in mind from now on:
  1. **No sentence may open too soft or low** ("still feel like a whisper… No one speaks that way"): heard at 3:02 "Compared with
     the Premier League", 5:49 "Because the football authority could move", 13:33 "And here's perhaps the strangest part".
  2. **Colour: subjects first.** The older episodes' palette lets characters stand out, visible and dominant. A set must never swallow
     or blur the characters, props or texts: keep walls and floors light and quiet behind them. Lagos is the model of a rich set that pops.
  3. **No clutter; breathing room.** Fewer and smaller text cards. Never put on screen what the picture already shows or the narrator
     has already said ("trust the viewers": RESULTS ELSEWHERE / DOWN REGARDLESS at 1:44 were needless). Essential figures only, staged
     so the eye takes them in at once; the pencil can write a figure instead of a big card.
- American soccer (ep. 2): owner says leave it as it is (2026-12-23).
- **Ep. 7 revised version delivered 2026-12-23** (14:57): soft openings re-recorded, backgrounds quietened, about 45 repeated cards removed; frame
  check 0 flags, sound 38.9 dB. The rules are in `channels/paper_explainer/STYLE.md` (colour, breathing room, voice openings). Awaiting the owner's view.
- **Ep. 7 is live and viewers did not take to it (owner, 2026-12-24).** Comments: it drifted from the channel's identity; the pencil barely
  showed; the maps were gone; fewer views. **Serie A and Bundesliga are the benchmark again**: minimal, uncluttered, pencil, maps. Improve only
  the few spots where cards cover faces, "but that's it". Settings like Lagos and Christmas are fine if clean and in the same interface.
  Measured rules: top of `channels/paper_explainer/STYLE.md`.
- **Voice (owner, 2026-12-24): back to Joe as in the Italian, German and French episodes** (no delivery tag; everything else was the same).
  Verified: voice.py now sends the identical request to the German episode's. Names and foreign words are still guided every time
  (Premier as locked; German, Turkish, Spanish, Italian and other names): "Those are standards."
- **Ep. 7 v3 (2026-12-24): the owner took the Man Utd video down and asked for a rebuild "to match the established style and beat it where
  possible".** Narration re-made with Joe, no delivery tag (INEOS respelled "INN-ee-oss"); all 260 shots restaged on clean paper, desk,
  corkboard, light scenes and maps: 271 pencil writings, 11 maps, no zooms, no covered faces (frame QA: one false alarm, the ½ beside the
  torn note). Lagos and the Christmas sofa are kept as the two rich settings, cleaned up. Review also looks at the MIDDLE of every shot
  (not only its end): that is where empty openings and moving items crossing the pencil show up.
  **v3 delivered 2026-12-24** (15:07, sound 39.0 dB), awaiting the owner's view. After rendering, run
  `python3 -m channels.paper_explainer.blank_check <film>`: it lists every stretch where the page sits empty. Fix the scene and re-render only
  that stretch (cut at the section's keyframes, join by stream copy).
- **Owner's notes on ep. 7 v3 (2026-12-24): the pencil was used far too often** ("That's the only issue here… What makes the pencil so great is because
  we only bring it up sparingly. When we use it too many times, it becomes ordinary and loses the magic"), also for things that needed no text, and
  the normal printed lettering had vanished. "It is the combination of both systems that make our videos great… We need that consistent branding."
  Everything else is good: narration, staging, maps. Workflow, counts and limits: section 2 of `channels/paper_explainer/STYLE.md`
  (pencil = THE figure of the scene, about every 20–30 s; printed = names, places, headings, terms, second-rank figures; otherwise no text).
  v4: 279 pencil writings became 37, with about 115 printed texts, the rest deleted; the narration is unchanged.
  **v4 delivered 2026-12-24** (15:07, sound 38.8 dB, frame QA 0 flags, no empty stretches), awaiting the owner's view.
- **Ep. 8, Turkish football (`projects/turkish-football`, "Turkish Football Is Completely Out of Control", started 2026-12-26).**
  **Names follow their real origin, not the country of the story** (owner: "names like Salah and Sané are not Turkish. So check the origin of
  names to know how to direct Joe"). For every name: find the person's own language, look up the documented pronunciation, respell toward it, and check
  what Joe says against it. Ep. 8: Sané "Sah-nay" (the owner’s ruling, 2026-12-26: S, not the German Z), Salah Arabic "Sah-laah", Leão Portuguese "Lee-aow", Vinčić Slovene "Vinchitch",
  Osimhen Nigerian "Oh-sim-hen", Napoli Italian "Nah-poh-lee", Gündoğdu Turkish "Gündohdu" (silent ğ); Joe says Galatasaray, Fenerbahçe, Beşiktaş,
  Trabzonspor, Yıldırım, Koca ("Koja"), Ankaragücü, Meler, Asensio, Ederson, Marseille and beIN correctly as written.
  Staged 2026-12-26: 266 shots, 34 pencil writings, 142 printed texts, 12 maps, frame QA 0 flags, sound 38.1 dB. Real photos for eleven people;
  Aziz Yıldırım and Faruk Koca are shown by name only (no usable photo reached; `media/wiki/yildirim.jpg` / `koca.jpg` are picked up if added).
  **Delivered 2026-12-26** (17:12, sound 37.9 dB, frame QA 0 flags, no empty stretches), awaiting the owner's view. Lesson: the first render had ten shots
  that opened on an empty page for 1–2 s. Put the first item on the page within ~0.1 s of the shot's start, whatever word it illustrates.
- **Ep. 9, the Premier League’s business model (`projects/premier-league-model`, "The Premier League’s Business Model Is So Good It Feels Like Cheating",
  started 2026-12-26).** 254 shots, 30 pencil writings, 81 printed texts, 14 maps, frame QA 0 flags. "Premier League Plus" and "Ligue Un Plus" as said.
  Real photos: Elliot Anderson, Morgan Rogers, Richard Masters (premierleague.com appointment news page), Kieran Maguire (University of Liverpool
  staff page), Leicester’s 2016 trophy lift. Logos of IMG, NBC and
  StarHub come from the companies’ own pages (inline SVGs in the page source, often easier than an image host); TNT Sports refuses automated visits, so it is a text sign.
  Lesson: a row of club badges must match the season being talked about (the November 2024 vote first showed
  the 2025–26 clubs). Where a badge is missing, use the plain coloured shields.
  **Delivered 2026-12-28** (16:22, sound 38.4 dB, no empty stretches), awaiting the owner's view. Before a render: at least 9 GB free disk (three parallel
  parts need about 2 GB each); clear `work/mix` and old build copies first.
  **Owner's note (2026-12-28): nothing to change in this film**, but remember for continuity: an amount on the channel's cheque is always written by the
  CineCode pencil, in the upper box. Ep. 9 broke this twice (the opening cheque: empty box, sum pencilled below it; the last scene, 16:04: £117 MILLION
  printed on the AMOUNT line, box empty). Rule: item 15 of `channels/paper_explainer/STYLE.md`.
- **Subscribe moments show the channel's name (owner, 2026-12-30):** whenever the narrator says "subscribe to Football Telly", the words FOOTBALL TELLY
  are on screen together with the SUBSCRIBE button. The shared end card (`endcard.py`) now carries the name too.
- **The channel's cheque, both places (owner, 2026-12-30):** the pencil writes the figure in the upper box as it is said, then the same amount in words goes on
  the AMOUNT line. "That's the standard practice." `bench.cheque(..., write_t=…, words="…")` does both.
- **Ep. 10, "2026 Was a Crazy Year for the Business of Football" (`projects/football-2026`, started 2026-12-30).** Joe stays for now; a new voice comes in the
  New Year. 478 shots, about 55 pencil writings (one every 36 s), 250 printed texts, 22 maps. Real photos: Ferran Torres, Spain's trophy lift, MetLife Stadium,
  Jeff Bezos, Eduardo Saverin, John Textor, Gianni Infantino, Lassana Diarra, Anfield, Camp Nou; Amit Bhatia is a drawn card (no usable photo reached).
  Lessons: `move()`/`slide()` take OFFSETS from the item's home, never page positions (two items slid off the page); a newspaper's masthead uses `bench.mast()`
  (sized by width); a music track does not loop, so a section must be shorter than its track; review the MIDDLE of every shot as well as its end.
  **Delivered 2026-12-30** (33:16, sound 38.5 dB, frame QA 0 flags, no empty stretches), awaiting the owner's view. The owner supplied the National League,
  Kingdom Holding and Gotham FC logos by hand while Wikimedia was throttling: for one or two missing logos, asking the owner is the quickest way.
  Films over 400 MiB can't be sent in the chat (this one was 439): make the sending copy with x264 `-preset medium -crf 18 -tune animation`, audio copied
  (354 MiB, picture 99.4–99.8% the same), and check its size before sending.
  **Owner's notes on ep. 10 (2026-12-31, "Brilliant video"), standing rules from now on:**
  - **Music:** nine of our ten films open on the same track ("Investigations"), and all ten share the same eight tracks. Every new film opens on a track no earlier film
    opened with, and most of its other sections are new too. Look for new tracks (docs/music.md) BEFORE staging.
  - **Cheque words** are written as on a real cheque, not as spoken: $1.33 billion = "One billion, three hundred and thirty million dollars", never "one point three three
    billion"; $4.2 billion = "Four billion, two hundred million dollars".
  - **No usable photo of someone:** show the NAME alone, on a paper clip / card or beside the club's badge (as with Andres Gerber), never a stock character. A drawn
    character only if it really looks like the person, and never in a row with real photos of others: it announces the missing picture.
  - **A few "moment" scenes per film** (the Lagos fan and Christmas in the Man Utd film; here the plane to Abu Dhabi at 18:08 and the arrival in Thun): small, clean human or
    place scenes between the figures, no clutter. About one every 3–4 minutes, planned at the storyboard. The agreed style stays.
  - **Vary the props.** Ep. 10 used 42 calendars, 47 cash bundles, 26 sacks and 27 cups. Count them at the storyboard and find a different picture for repeats.
  - **Shoes:** a foot pointing left was drawn wrongly (flat, with a spike) since the first film, so pairs did not match. Fixed in `rig._shoe` 2026-12-31.
  - **"U-17" was said "U seventeen" (31:46).** The transcript spells both readings "U-17", so the word check passed it. `lexicon.json` now has U-15 … U-23 as
    "Under-…", and voice.py lists every abbreviation, score and letter-number form: each one must be HEARD (phoneme check) before the narration is passed.
  - **v2 (2026-12-31):** "Under-17" re-read, three cheques reworded, a real photo of Amit Bhatia (supplied by the owner from Bhatia's Instagram). Only the four shots were
    rendered and laid over the finished film frame-exactly; the new sentence filled exactly the old one's time, so nothing else moved. This is the quick way to
    correct a finished film: about 50 minutes instead of over two hours.
- **Ep. 11, super-stadiums (`projects/super-stadiums`, 2027-01-01).** First episode made under the ep. 10 comments: ten music
  tracks never used before; cheque with the figure pencilled in the box and the amount in words on the line; companies
  without a usable logo (Legends Global, Sixth Street) shown as a name on a paper clip; five or six quiet "moment" scenes;
  new props (hourglass, telescope, dominoes, cake, bucket, stopwatch) instead of repeating old ones; FOOTBALL TELLY over the
  SUBSCRIBE button in the call to action. Money cards keep the unit lower-case (£15m), via `printed()`. When people leave a
  scene one by one, place the first to go nearest the exit, so nobody walks across another face: frame QA looks at only two
  moments per shot, so look at middle frames too.
- **Ep. 12, how football clubs make money (`projects/club-money`, 2027-01-01).** 276 shots, 36 pencil writings (one every 28 s), 92 printed texts, 16 maps, eleven
  music tracks never used before. The script had no subscribe line, so the usual one was added (part 18, after "…a story for another time."); the film runs 16:51.
  New respellings: Celtic "Seltic", Moisés "Moy-SESS". No Independiente del Valle logo: map pin + printed name.
  **Photos:** Wikimedia now refuses automated downloads here ("does not comply with our robot policy"): do not retry. Flickr CC BY photos (found through Openverse)
  and the clubs' official player pages (PSG, Chelsea) worked.
  **Review:** render the end AND middle frame of every shot on contact sheets (about 30 s for the whole film) before the frame QA; the middle frames caught what the QA
  did not (a key across a face, name cards arriving after their footers, a television over a window).
  **Owner, 2027-01-02: Adidas and Paris Saint-Germain were said wrongly in ep. 12** ("AY-dee-dass", "San JER-mun"). Both came from respellings in
  vo/lexicon.json ("AH-dee-dass", "San-Zhermann") that were not listened to inside the finished paragraphs. **Standing rule:** before ANY render, send the owner a short
  clip of Joe saying every club, brand, person and place name the channel has no approved reading for, famous ones included, in its real sentence, and wait for the OK.
  When in doubt, ask. eleven_v4 follows IPA written between slashes in the text (e.g. /ˈædiˌdæs/): steadier than respellings. Check each mention in the final take, not a test line.
  Readings sent for approval: Adidas A /ˈædiˌdæs/ or B /əˈdiːdəs/; Paris Saint-Germain A "Paris /sɑ̃ ʒɛəˈmæn/" or B /paˈʁi sɛ̃ ʒɛʁˈmɛ̃/. The chosen ones go in the channel lexicon.
  **Owner's choices (2027-01-02): Adidas = "uh-DEE-duss"; Paris Saint-Germain = "Paris san zhuh-MAN"** (both in the channel lexicon, for all films). Same day: João Neves was wrong too
  ("zhan NEV-ez"): a Portuguese name, João = "zhoo-OW" (nasal), Neves = "NEH-vesh". **Every foreign name is looked up in its own language before Joe reads it** (as already
  asked with Salah and Sané), and `name_check.py` now stops any build while a name is missing from `names_ok.json`; a name goes in there only after the owner has heard it.
  **João Neves: the owner chose the English commentators' reading, "zhwow NEV-iss"** (ep. 12 lexicon, names_ok.json); the film's other foreign names were approved as read.
  **v2 (2027-01-02), the quick repair:** each approved reading was laid into the old paced part at the old sentence's first sound, and the pause after it took up the
  difference, so no other word moved; only eight shots changed. Rendered from keyframe to keyframe (600–634.7, 634.7–699.2, 720–763.7 s: 9 minutes) and joined without
  re-encoding the rest. Compare the built index.html before and after to see which shots changed.
