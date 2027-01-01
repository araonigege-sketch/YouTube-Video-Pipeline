# By Design With Joe — editing style

**Channel:** By Design With Joe, a faceless documentary channel about **shipping and logistics** (ports, container
ships, freight, trucking, rail, air cargo, warehouses, supply chains and the people who run them).

**Blueprint:** the owner asked for the **exact Mr. Davos blueprint** (2026-11-24). This folder is a copy of
`channels/mr_davos`, and **every Mr. Davos rule below applies here unchanged**, including the episode 3 and episode 4
lessons. Where this file says "Mr. Davos" or quotes a Mr. Davos episode, read it as the standard this channel
follows. Keep the two style guides in step: when the owner adds a rule for Mr. Davos, ask whether it applies here too.

## Channel-specific decisions (owner, 2026-11-24)
- **The owner supplies the script for every episode.** Ep1 used the owner's recording; from ep2 Claude generates the voice with ElevenLabs (owner-brief). Claude never writes the script.
- **Two mid-video like & subscribe nudges** (owner, 2026-11-26), before the end card: a small pill pair bottom-right for 4.5 s, on a plain footage shot (keep text, news boxes and faces clear of that corner). Set them in edit.yaml `nudges:`; good moments are right after a payoff line, roughly a third and two-thirds through.
- **Clips already used by Mr. Davos may be reused on this channel.** The "no clip used in two different episodes"
  rule counts **By Design With Joe episodes only**: check with `python -m pipeline.broll ledger --channel by_design_with_joe`.
  Inside an episode, the "max twice, counted by shoot" rule still holds.
- **Episode 4 lessons are standing rules here from episode 1:**
  - Wherever the script reports news (a strike, a port closure, a ship grounding, a canal blockage, a bankruptcy, a
    recall) or cites an outlet ("Reuters reported…"), show a **boxed news reel or news screenshot/headline** from that
    outlet for a few seconds, never full-screen. Find these moments when reading the script; ask the owner for the
    reel or screenshot when this sandbox can't reach the source.
  - **Named people need excellent portraits.** If the best licensed photo of a named person (a shipping CEO, a
    founder, an official) isn't premium, **ask the owner early** for better ones instead of using it. Check every
    supplied portrait against a second known photo of the same person. Owner-supplied photos carry no credit.
- **Illustrations and the maths are drawn in CineCode's coloured pencils (owner, 2026-11-24).** This is the one
  visual difference from Mr. Davos. Graphs, charts, comparisons, maps, routes, sums and diagrams are drawn mark by
  mark in coloured pencil on warm cream paper (CineCode `dataviz` grammar: graphite-grain strokes, handwritten notes
  pinned to the marks, a pencil tip drawing each line), using **several pencil colours** (each concept keeps its
  colour through the episode). They still play through to their end state before the next shot (rule 8).
  Footage, text over footage, chapter cards and the like & subscribe prompt stay exactly as in Mr. Davos.
- **Pencil kit** (`pencil.py`, pages in `sketches.py`): `p_bars`, `p_sum`, `p_map` (world/US maps, routes that wrap the map edge,
  `swarm` of marks), `p_stand`, `p_teu`, `p_scale`, `p_lock`, `p_fit`, `p_bridge` (stage 1/2), `p_bakery`, `p_fill`, `p_loops`, `p_list`.
  The pencil texture uses one noise octave per layer: renders at about 6× real time (2 octaves was 8×; pre-made noise images were slower).
- **News moments:** footage shots take `box: "Outlet · date"` (framed window over a blurred copy + outlet tag); screenshots go on a
  framed `photo` page with the same `box:` tag. bbc.com is reachable for captures (`news_bbc_*.jpg`); most other outlets need hosts added.
- **Shipping & logistics sourcing notes:** a wrong vessel or vehicle is as bad as a wrong person. When the line names
  a specific ship type (container ship, tanker, bulk carrier, Ro-Ro, LNG carrier), port, canal, aircraft or truck,
  show that exact thing. Named ships, ports and events (e.g. a real grounding) need real footage or photos of them.
  Good premium sources: port and harbour aerials, container-terminal drone shots, ship-to-shore cranes, bridge and
  engine-room interiors, rail yards, highway trucking at golden hour, warehouse robotics. Public-domain government
  material (NOAA, US Coast Guard, US Army Corps of Engineers, MARAD, DOT, NASA imagery) fits source tier 1 below.

## Owner review of ep2 (2026-11-27): standing rules from episode 3 on
- **Voice:** from ep2 on, Claude generates the voiceover with ElevenLabs (owner's choice of voice, see owner-brief), not the owner.
- **The audience is here for the ships and the sea.** Feed them the giants in their full cinematic beauty: aerials of
  huge container ships, open water, golden hour and night, storms. Whenever a line allows a big-ship or ocean shot,
  use one. This is a shipping channel, not a finance channel.
- **The hook is the best spectacle in the video.** The first 15–20 s get the most cinematic shots of the episode
  (giant ships, storms, the event itself); no lingering on everyday shots (a hand on a phone, a sofa). People skim
  the opening before they commit.
- **Pencil illustrations are a signature the owner loves (owner, 2026-11-30): use them where they add a premium detail footage can't (ep1's pages all qualify and stay).** CineCode can do more illustration styles and animation than the pages built so far; propose new ones when an idea calls for it.
- **Draw step by step, one pencil (owner, 2026-12-14, after ep8).** Viewers follow the pencil as it writes each figure; nothing may pop in. Give every row, step, bar and result its own cue, spoken in turn; leave out a result's `ra` so it is written right after its label (an `ra` equal to the label's `a` writes both at once). A page that repeats an earlier one (the same chain with a ring added, a sum carried over) redraws its old items one after another with numeric offsets (0.2, 1.0, 1.8 …), never all on the page's first phrase. `--check` flags any page where marks start within 0.6 s of each other; fix every one before rendering, and watch a page's first seconds in the 90 s test.
- **Pencil pages are earned, not filler.** Use one only where no footage can show the idea (a process, a mechanism, a
  sum that teaches: the ep1 canal lock, the ep2 salvage maths). Never two pencil pages back to back; never a page for
  a small detail. If a page can't make its point fast, use B-roll with on-screen text instead. Lists and rules
  (types of insurance) go on footage as text, not on paper; key terms get a definition card (below). Maps of real events give way to real photos or
  footage of the event when they exist.
- **Every shot must match its line exactly.** If the script names a document or object (a bill of lading, a marine
  insurance policy, a court), show that thing, or show nothing specific: no home-insurance form for a bill of lading.
  Courts: look for real cinematic courtroom or court-building footage before falling back to the gavel-on-desk cliché.
- **"Max twice" is a ceiling, not a target.** Use a clip once unless the second use truly fits; don't repeat
  handshakes, money stacks and other generic shots. Find a fresh fitting shot instead.
- **No AI-generated images or footage (owner, 2026-11-30; replaces the 2026-11-27 fal.ai backup rule).** Only real footage, archive/public-domain photos and news sources. Where nothing real exists, use a pencil page or text on footage.
- **Places are shown as they are today, through their cities, ports and people at work (owner, 2026-11-30, after ep3).** When the script names a country, region or continent in a business story, show its modern side: skylines, ports, railways, markets, offices (for Africa: Lagos, Johannesburg, Cape Town, Kigali, Nairobi, Abidjan, Durban and the ports MSC/AGL actually run). Never stand in for a place with wildlife, forests, savannah, villages or poverty imagery: ep3 put a baobab avenue on "And in Africa" during a €5.7 billion logistics deal, which reads as a stereotype and can be taken as racist. If no fitting footage exists, draw it (a pencil map of the region with the ports, routes or offices the line names), never a scenic placeholder. Also never use a map that shows the wrong region (ep3 had an old map reading "India" on "Africa now"). Before the full render, list every place name in the script and check the shot under each one.
- **B-roll must fit its line far more closely (owner, 2026-11-30, after ep3).** Ep3 used 132 of its 170 clips twice and padded long lines with generic port and city clips. The cause was a filler step: long shots were split automatically and filled from a section pool, preferring clips that still had a use left. That step is retired. Every cut is chosen by hand for the words under it.
  - **One use per clip is the norm.** A second use needs `reuse: <why it fits this line too>` on the shot. `compose --check` warns on any second use without it. Need more cuts in a long line? Search for more clips that fit; don't recycle.
  - **Named things get the real thing.** When a line names a building, company, port, ship, place or person (MSC's Geneva headquarters, a terminal, a vessel), search for that exact subject first: Openverse, Commons categories, Flickr, the company's press/media pages, news photos, or ask the owner. Generic footage is only for generic lines. Ep3 showed generic Geneva on "headquarters to Geneva" without searching for the building.
  - **Before the full render, review the shot list line by line** (the words, then what the clip shows) and replace every shot that only roughly fits.
- **YouTube as a source (owner, 2026-11-30):** `python -m pipeline.yt` (yt-dlp). Use it for the real thing a line names: Creative Commons videos, public-domain government footage (NOAA, Navy, Coast Guard), company/port press footage, and boxed news moments of a few seconds (flag each one to the owner). Never standard-licence footage without a recorded permission (`--allow`).
- **No photo credits on screen (owner, 2026-12-01).** Top creators don't show them; every photo and clip is credited in the description instead (describe.py reads media/archive/credits.json and media/broll/credits.json). A shot can still carry `credit:` if a licence ever demands it on screen.
- **No source labels on footage (owner, 2026-12-14).** Boxed footage (archive film, CC BY YouTube, company/government press, news reels) takes `box: true`: the framed window, no text tag. The tags competed with captions and overlay text; every clip is credited in the description. A short outlet/date tag stays only on cited news or source *screenshots* (photo pages), where it is the citation. `--check` flags any footage shot with a text `box:`.
- **Ask only for the footage the edit needs (owner, 2026-12-14).** Owner downloads are the slowest step: plan the shot list first, then put in the PC download prompt only the clips assigned to specific lines (no speculative extras; a spare only where a named thing has no other source).
- **Shipping B-roll may be reused across episodes, sparingly (owner, 2026-12-14).** Only shipping clips (ships, ports, cranes, containers at sea), only when Pexels/Pixabay have nothing new and suitable, only a few per episode, and reshaped each time (different in-point, crop or reframe, speed, direction of move) so it doesn't read as the same shot. Everything else stays new per episode.
- **Archives mean video too (owner, 2026-12-01).** For history and real events, look for archive *footage* first (Internet Archive public-domain/CC BY films, Wikimedia Commons video, government footage, licence-checked YouTube via `pipeline.yt`), then photos. B-roll alone is not enough for historical stories.
- **New devices (ep4):** the investigation board (`page: illus, name: p_case`, channels/by_design_with_joe/case.py) for 'who/what/where' puzzles, built from real evidence photos and frames in greyscale with one red accent, after Lemo-Opuscar's Visual Investigation style; it can return later in the episode with `known: true`. Cuts snap to the music's beats when a beat is within `beat_snap` seconds of the words (pipeline/beats.py, librosa). More Lemo-Opuscar styles to draw on for history: engraving, archive light table, newsreel, map explainer (its docs may be followed for our own films, commercial use included, no credit needed).
- **The close:** end on a cinematic ship carrying goods across open water (dusk or night if it's the most cinematic).

## Mr. Davos blueprint (applies in full)

Faceless, narrated, premium documentary look. Modelled on three Millionaire Problems videos
("The Economics of Owning a Casino / an Airport / an Offshore Oil Rig", broken down with vidIQ
`video_watch` on 2026-11-19), adjusted by the owner's own rules. **Where they differ, the owner's rules win.**

The owner supplies the **script and voiceover** for every episode. The edit is built to fit them.

### Owner's rules (non-negotiable)
1. **B-roll is cinematic and premium, or it isn't used.** Long shots, aerials, drone flyovers, skylines,
   slow push-ins, golden-hour exteriors, anything that looks like a film. It must still match its line.
   Rather fewer clips than one weak one.
2. **Sources:** Pexels first (searched via vidIQ `generate_broll`, then upgraded to the 1080p/1440p/4K
   rendition with `pipeline/reedit/pexels.py`). Pixabay only when the clip is genuinely as good. News and
   public archives when the story needs real events, people or institutions.
3. **Change the B-roll every 3–4 s**, unless there is a strong reason to hold (a reveal, a breath, a
   sweeping establishing shot).
4. **No clip more than twice** in an episode. Keep a clip ledger across episodes, too.
5. **Up to ~70% cinematic B-roll** for episode 1. The final ratio gets decided after it.
6. **On-screen text: clean and premium, never cluttered.** Highlight only important concepts and numbers.
   **No subtitles.**
7. **No distracting whooshes** or swish SFX on transitions or text.
8. **Illustrations drawn with CineCode**, using its richer multi-colour palettes. Illustrations are
   fewer here than in finance, used where they explain something footage can't. **Never cut away
   in the middle of an illustration.** It plays through to its end state before the next shot.
9. **Music:** Kevin MacLeod (CC BY, via Internet Archive / Wikimedia Commons) when a premium-sounding bed
   exists. Otherwise vidIQ `generate_music`. Licence and credit recorded per `docs/music.md`.

### Look (from the references)
- **Cuts:** ~95% hard cuts. No decorative transitions, glitches, lens flares or wipes.
  Only exception: a soft dissolve between archival stills.
- **Rhythm:** wide aerial or skyline establishing shot, then mid or detail shots, then the next wide.
  Pair sweeping scale shots with tight macro inserts for contrast.
- **Grade:** crisp, natural contrast, slightly rich saturation. Warm golden-hour highlights on land and cool teal on water.
  Light edge vignette. No added film grain or letterboxing. Lift news and archival clips' contrast so
  they sit with the stock.
- **Holds:** 4–6 s on wide establishing shots at section starts. 5–7 s on full-screen graphics so they read.

### On-screen text
- One clean sans family (Inter-style), bold or heavy for key words, regular for supporting labels.
- **White** for labels and **one accent colour for key numbers**. The references use yellow-gold (`#FACC15`).
  Mr. Davos' exact accent gets set in the test render.
- Short: 1–6 words per text moment. Every 15–25 s at most, only on numbers, key terms and names.
- Placement: centred for big numbers and years (over slightly darkened B-roll), lower-left for labels.
- Motion: a short fade with a slight upward slide or scale (about 12–16 frames). No typewriter or bouncing effects.

### Signature devices to use
- **Chapter cards:** full-frame near-black (`#0B0B0B`–`#181818`), bold uppercase white title with a subtle
  tracking-in. A brief music dip just before the card.
- **Big centred number** over darkened B-roll for the episode's headline figures.
- **Split screen:** footage on the left half and a black panel on the right that builds a short stacked list
  (costs, steps, comparisons) line by line.
- **Definition card, 3–4 per episode (owner, 2027-01-01; they had been dropped from ep10 to ep15, "bring it back"):** `page: define`, a cream page that
  reads like an entry in a maritime dictionary: the term in bold black, its pronunciation and word class, a line, then the definition.
  Pick the terms while planning the shots: real shipping jargon the narration uses and a newcomer would not know (draught, berth, transshipment,
  general average, deadweight), spread through the episode, never in the opening hook and not next to a pencil page. Put the card on the words that
  introduce the term and hold it 3.5–6 s so it can be read. The definition is one or two plain sentences (8–18 words), checked against a
  source (IMO, a port authority, a maritime dictionary), and must agree with the narration. `--check` warns when a full episode has fewer than 3 or more than 4,
  when a card is too short to read, or when it lacks the pronunciation.
- **CineCode illustrations** for mechanisms, flows, maps and comparisons, in multi-colour on a consistent
  canvas. They animate fully before cutting away.

### Structure
- **Cold open:** straight into the premise on a cinematic hero shot in the first 3 seconds. No logo bumper.
- Body split into chapters (chapter cards as above).
- End on a strong final image and the closing line, then the **like & subscribe end prompt** (owner's
  standing rule, confirmed for this channel 2026-11-19), styled to match: clean, white and accent, no SFX.

### Audio
- Voiceover upfront, dry and clear.
- Music: ambient, cinematic, minimal pulse; no lead melody over the voice. Sectioned by mood,
  crossfaded 3–4 s apart, about 16–20 dB under the voice and ducked while it speaks.
- Music drops to near-silence for 0.5–1 s before big chapter turns, then comes back.
- Master at −14 LUFS.

### Decided 2026-11-19
- Accent: yellow-gold `#FACC15` with an Inter-style sans, to be confirmed on the first test render.
- The soft low hits the references use under chapter cards and numbers stay **off**.
- B-roll share: about 65–70%.

### Built devices (copied into channels/by_design_with_joe)
Text over footage: `big` (headline number), `label` (lower-left key term), `questions` (stack that steps back),
`chips` (list spoken item by item), `quote`. Pages: `chapter`, `roadmap` (numbered tiles = the chapters), `define`
(cream dictionary card), `split` (footage left, black list right), `photo` (framed archive photo over its own blur,
credit line), `illus` → `cockpit`, `ladder` (re-enter with `lit:`), `hours` (gap, optional month-by-month fill),
`bars`, `timeline`. Illustrations play to their end state: never cut inside one.

### Sourcing notes (learned on ep1)
- Shots are previewed on contact sheets (`python -m pipeline.broll sheet`) before download; every in-point is checked
  on a mid-frame sheet of the built base before the full render.
- Some Pexels clips serve 720p video under an `hd_1920_1080` filename: always check the downloaded height.
- Split-screen backgrounds need a clip at least as long as the page (the builder now holds the last frame instead
  of drifting, but a frozen frame is not premium).

### Lessons from ep3 (owner feedback, 2026-11-20)
- **Check the voiceover against the script before building.** Run `python -m pipeline.align.vo_diff <project>` after
  alignment and report every real mismatch to the owner (numbers first: they also appear on screen). Never let the
  aligner paper over a spoken number that differs from the script.
- **"Never more than twice" counts the footage, not the file.** Clips from the same Pexels shoot (same person, same
  horse, same town, same aerial run) read as the same footage: count them together. Photos follow the same rule.
- **A wrong person is worse than no person.** When the line describes a specific role (an agent, a pilot, a fisherman),
  never cut to a civilian stand-in. Use real footage of that role (public-domain government video, licensed clips),
  a real photo, an illustration, or a neutral establishing shot instead.

### Standing decisions (owner, 2026-11-23): the premium bar
The airline-pilot episode (80%+ retention, approved untouched) is the standard. People come for the information but
only stay if the visuals match. **If a shot doesn't match its line and doesn't look like a premium choice, it doesn't go in.**

**Visuals**
- The opening minutes decide retention: no placeholder landscapes there. Lead with the real subject.
- Every shot must show the thing being said: a real border wall for "the US-Mexico border", a real coastline patrol for
  "coastlines", a burning vehicle (ideally with responders) for "an SUV caught fire", stranded people for "people
  stranded in the desert", seniors/veterans for "retirement". Generic open ground, paths and skies are not acceptable stand-ins.
- Introduce people with a look-alike: "Meet Jordan, 26, warehouse worker" shows someone who fits. (Missed with Daniel in ep2.)
- Banned: generic gavel/judge stock for courts. Use cinematic courthouse or courtroom shots instead.
- Pages that hold a while (split screens, long illustrations next to footage) need the most interesting footage, not filler.
- Archive photos run **full-screen** (2048 px CBP/Flickr renditions), slow push, attribution on the image's lower edge.
  The small framed box is only for share-alike photos and images too small to fill the frame.
- No clip used in two different episodes (check `python -m pipeline.broll ledger --channel by_design_with_joe`; Mr. Davos clips may be reused here), except a few reshaped shipping B-rolls when nothing new fits (owner, 2026-12-14; see above). Inside an episode, "max twice"
  counts the shoot, not the file; photos count too.

**Sources, in order**
1. Public-domain government footage and photos (DVIDS reels the owner downloads into Drive; CBP and other agency Flickr).
2. The owner's Movie Clips folder in Drive (film B-roll; picture only, never their audio; skip anything under 720p).
3. Pexels / Pixabay for scenery and objects. Never as a stand-in for a specific role.
4. News reels and news footage: **sparingly, inside a framed box** (not full-screen), credited.

**On-screen text**
- Clean and sparse. Nothing in the bottom-centre caption zone: viewers' subtitles live there.
  No sentence-style lines along the bottom; key concepts only, lower-left labels or upper third.
- Curly apostrophes and quotes everywhere (automatic in the composer).

**Process**
- Run `python -m pipeline.align.vo_diff` after alignment and report every spoken-vs-script mismatch before building.
- Review in-point contact sheets for meaning, not just framing, before rendering.

### Lessons from ep4 (CEO, 2026-11-23)
- Named people: when Wikimedia/Flickr rate-limit this sandbox (429 + retry-after 600 for hours), ask the owner early;
  they will supply portraits. Owner-supplied photos carry no on-screen credit (source unknown) and are listed as such.
- Check every supplied portrait against a second known photo of the same person before using it. If one doesn't clearly
  match, ask the owner instead of silently dropping it (ep4: a Furner photo looked different; the owner confirmed it).
- Owner-supplied photos need no credit, on screen or in the description (owner, 2026-11-23).
- One good two-shot can serve twice: full frame for the handover, then `scale:` + `origin:` to open cropped on one face.
- Portraits inside illustrations (versus cards) get their credit line on the card; describe.py lists them too.
- New pages: `doors` (three routes, re-entered per chapter), `dots` (n people, one chosen), `versus` (two cards + photo reveal).

### Owner review of ep4 (2026-11-23): approved as premium, two misses to fix in every future episode
- **News moments get news visuals.** When the script reports a news event (a scandal, a resignation, a firing, a recall)
  or cites an outlet ("CNBC reported…"), show a news reel or a news screenshot/headline from that outlet. Put it **in a
  framed box**, not full-screen, for a few seconds. Ep4 missed this at ~8:44 (Huang resigning, "CNBC reported that the
  board had decided he had to go"): generic B-roll ran where a boxed CNBC clip or headline belonged. Plan these moments
  when reading the script, and ask the owner for the reel or screenshot if this sandbox can't reach the source.
- **Weak portrait of a famous person → ask the owner.** The ep4 Steve Jobs photo (Flickr, dim stage shot) was not good
  enough. If the best licensed photo of a named person isn't premium, ask the owner early for better ones instead of using it.
