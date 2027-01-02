# Handoff: making By Design With Joe episodes in the exact house style

This guide is for an AI agent (Antigravity, Claude Code, Cursor or any other) or a person taking over
**By Design With Joe** episode production. It gives the reading order, the setup, the full workflow as run on
episodes 1–9, and the lessons learned. The style isn't kept in one place: it lives in this repository's code
(the composer, the pencil kit, the description builder) and in its rule files. **Clone the repository; a document
on its own can't reproduce the look.**

Branch: `by-design-with-joe`. Reference episode: **ep9, `projects/ship-crews`** (the latest and most complete).

---

## 1. Read these, in this order, before touching anything

| # | File | What it holds |
|---|---|---|
| 1 | `docs/HANDOFF.md` (this file) | Setup, the end-to-end workflow, the tool equivalents, lessons |
| 2 | `CLAUDE.md` | The repository's operating guide: commands, sources and gotchas (named for Claude, but it applies to any agent) |
| 3 | `docs/owner-brief.md`, the **By Design With Joe** row | Every owner decision, episode by episode, with dates. The owner's word overrides everything else |
| 4 | `channels/by_design_with_joe/STYLE.md` | The editing style: the rules, the reasons behind them, the devices, the owner's reviews |
| 5 | `channels/by_design_with_joe/channel.yaml` | Palette, grade, camera motion, retention limits, audio levels |
| 6 | `channels/by_design_with_joe/compose.py` (docstring) | The edit.yaml format: shot, page and text types |
| 7 | `docs/music.md` | Music policy and licences |
| 8 | `projects/ship-crews/edit.yaml` | A finished 19-minute edit (398 shots) to copy patterns from |

Where the files disagree, the newest dated owner decision in `docs/owner-brief.md` wins.

---

## 2. Setup

**Machine:** Linux or macOS (Windows through WSL2). At least 4 CPU cores and about 15 GB free disk per episode: ~3 GB of
footage and ~5 GB of rendered shots in the project's `build/`.

```bash
git clone -b by-design-with-joe https://github.com/araonigege-sketch/YouTube-Video-Pipeline.git
```

```bash
cd YouTube-Video-Pipeline && pip install -r requirements.txt faster-whisper && npm install
```

- **System:** Python 3.11+, Node 22, FFmpeg 6+, Chromium (HyperFrames renders through it: `npx -y hyperframes@0.9.7`).
- **Fonts:** Inter in `/usr/share/fonts/opentype/inter/` (`Inter-*.otf`, `InterDisplay-*.otf`). The path is set by
  `FONT_DIR` in `channels/by_design_with_joe/compose.py`; change it on another OS. The pencil fonts (Caveat, IBM Plex
  Mono) come from `node_modules`.
- **Secrets (environment variables, never in files or chat):** `ELEVENLABS_API_KEY` (voice) and `PIXABAY_API_KEY` (B-roll).
  A Pexels API key helps if the agent has no vidIQ access (see §4).
- **Network:** api.elevenlabs.io, api.pexels.com / videos.pexels.com, pixabay.com, huggingface.co and its CDN (Whisper
  model), archive.org, api.openverse.org, live.staticflickr.com, commons.wikimedia.org / upload.wikimedia.org,
  www.youtube.com (licence checks), drive.usercontent.google.com (the owner's footage).

**Smoke test:** `python -m channels.by_design_with_joe.compose projects/ship-crews --check` should print 398 shots and
0 warnings. It needs only the committed words.json and edit.yaml, not the media.

---

## 3. The episode workflow (as run for ep9)

The owner sends a Google Doc script. **Never write or change the script.** If a fact looks wrong, tell the owner; they
fact-check and rewrite (they did on ep8).

### 3.1 Project and voice
1. Create `projects/<slug>/episode.yaml` (copy ep9's): `title`, `hashtags` (the three best), `channel: by_design_with_joe`,
   `script_doc`, `tts: {voice: XA3P1cj7XJexe6Zq0ATX, voice_name: "Dan - Friendly, Relaxed & Real", model: eleven_v4}` (voice service: AI84 Pro, set in the channel's channel.yaml),
   `voice: [{file: vo/vo.wav, text: vo/vo.txt}]`.
2. Put the script text in `vo/vo.txt`: one paragraph per block, blank lines between, curly apostrophes as in the Doc.
3. `python -m pipeline.eleven projects/<slug> --verify` sends one request per paragraph (cached) and writes `vo/vo.wav`
   and `words.json`. Check the words Whisper flags (numbers, names); for a misread, run `--redo N` on that paragraph.

### 3.2 Plan before sourcing
Read the script line by line and list:
- **named things** (ships, ports, companies, buildings, people, events, documents): each needs the real thing;
- **news moments** (a report, an outlet cited): a framed news reel or screenshot;
- **places**: shown through their modern cities and ports, never scenery or wildlife;
- **mechanisms, sums, comparisons, maps** that footage can't show: these become pencil pages, and only these;
- **jargon**: `define` cards, 3–4 per episode (required; see STYLE.md);
- the chapters (the script's section turns): `chapter` cards.

Then write the shot list (which clip goes under which words) **before** asking the owner for anything.

### 3.3 Sourcing (best available, always; no AI imagery at all)
- **Pexels first, Pixabay second** for generic shipping, ports and ocean (`python -m pipeline.broll ...`, see its docstring):
  1080p+ only, judged on a contact sheet (`broll sheet`), downloaded with `broll get` (it records credits).
  Check the cross-episode ledger: `python -m pipeline.broll ledger --channel by_design_with_joe`. A few shipping clips may
  be reused from earlier episodes when nothing new fits, but reshape each one (in-point, crop, speed, move).
- **Owner downloads** for named ships, crews and events: CC BY YouTube videos, company press films, public-domain
  government footage. YouTube blocks downloads from cloud sandboxes, so write a paste-ready prompt for an agent on the
  owner's PC (template: `projects/ship-crews/PC_DOWNLOAD_PROMPT.md`). That agent checks each licence and downloads into
  Drive at "By Design With Joe/<episode>". **Ask only for the clips the shot list uses.** Then fetch from Drive:
  `curl -L "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t" -o media/pd/yt_<id>.mp4`.
- **Photos:** Openverse / Flickr / Commons / Library of Congress / company press pages, licence recorded in
  `media/archive/credits.json` (`{stem: {title, credit, page}}`). CC BY-SA photos go on `bg: stage`.
- **Reels:** run `python tools/reel_scenes.py projects/<slug>/media/pd/<reel>.mp4 sheet.jpg` on every long owner
  reel. It writes the reel's shots to `media/pd/shots.json` (`--check` uses them) and makes a contact sheet to pick
  in-points from.
- **Music:** Kevin MacLeod tracks (CC BY), a different track for each mood section, none used before on this channel.
  Record them in `music.json`; copy ep9's format, which includes section, start/end, licence and credit.

### 3.4 Edit
Write `projects/<slug>/edit.yaml` (format: compose.py docstring; patterns: ep9). Key fields:
- `at:` a phrase from the narration where the shot starts. It resolves to the first match after the previous shot, so
  pick a phrase that's unique nearby (ep9: "Same crew" matched "same crew of 22" 19 s later; "Same crew. Twelve" fixed it).
- `src`, `from` (in-point), `speed`, `move` (push/pull/left/right/none), `crop: [x,y,w,h]`, `box: true` (framed window
  for low-res archive or press footage, no text tag), `reuse: "<why>"` on a second use, `quick: true` under 1.6 s,
  `hold: "<why>"` over 4.6 s.
- Pages: `chapter`, `define`, `photo`, `split`, `illus` with `name: p_bars | p_sum | p_map | p_list | p_chain | ...`
  (`channels/by_design_with_joe/sketches.py`, `illus.py`, `ports.py`, `case.py`).
- `text:` sparse overlays: `big` (a number), `label`, `chips`, `questions`, `quote`.
- `nudges: [phrase, phrase]` (about a third and two-thirds through, on plain footage), `beat_snap: 0.18`.
- `credits_extra:` for the description (CC BY YouTube creators, press footage, sources).

Then loop until clean:
1. `python -m channels.by_design_with_joe.compose projects/<slug> --check` must show **0 warnings** (shot length, reuse,
   scene-cut crossings, pencil marks within 0.6 s of each other, text boxes on footage).
2. `python tools/review_sheet.py projects/<slug> /tmp/rv`: look at **every** sheet and ask whether each frame shows
   its words. Fix wrong people on named lines, title cards, subtitles, clocks, channel badges, black frames and
   generic filler. Burned-in captions at the bottom are cut with `crop: [0.08, 0, 0.84, 0.84]`.

### 3.5 Render and check
1. Set `range: [0, 90]` and render a 90-second test: `python -m channels.by_design_with_joe.compose projects/<slug>`.
   Watch the first seconds of each pencil page: marks must draw **one after another**, never pop in together.
2. Set `range: [0, <voice length>]` and run `... compose projects/<slug> --ahead` in the background while the checks are made
   (graphics, sound and most of the delivery encode). Then the same command without `--ahead`: it does only what changed since.
3. A full episode has no joined master; the checks are done on the delivery copy below: its duration matches the voice,
   loudness is about −14.6 LUFS (`ffmpeg -i x.mp4 -af ebur128 -f null -`), and frames sampled across the video look right.

### 3.6 Deliver (every time, without being asked)
1. `python -m pipeline.deliver projects/<slug>`: out/<slug>_share.mp4, a ~210 MB 1080p copy. Fix any flaw first, then send.
2. `python -m channels.by_design_with_joe.describe projects/<slug>` writes `out/description.txt`: title, CHAPTERS
   (0:00 Intro + each chapter card), credits, three hashtags. It must stay **under 5,000 characters**.
3. Send the owner both files, with a short plain note on what's in the episode and anything that couldn't be sourced.
4. Add the episode's notes to the By Design With Joe row of `docs/owner-brief.md`, then commit and push.
5. **Cleanup:** delete `build/fast`, `build/deliver`, `build/clips` and `build/base` once the owner has the copy and is happy. Keep the episode's footage until the owner's
   review is in, then delete `media/pd/*.mp4` and `media/broll/*.mp4` (credits.json and shots.json stay).

---

## 4. Tool equivalents (the previous agent's tools → yours)

| Used before | What it did | Equivalent elsewhere |
|---|---|---|
| vidIQ MCP `vidiq_find_broll` | Pexels video search, 4 per query | Pexels API (`https://api.pexels.com/videos/search`, key header `Authorization`); register results with `python -m pipeline.broll pexels <slug> <tag> <mp4_url> "<photographer>"` |
| Google Drive connector | Read the script Doc, list the owner's footage | Export the Doc as text (File → Download → .txt) or the Drive API; footage through the curl link in §3.3 |
| SendUserFile | Sent the share copy and description to the owner's phone | Whatever reaches the owner: a Drive upload, a shared link |
| ElevenLabs via proxy | Key injected automatically | `ELEVENLABS_API_KEY` in the environment |
| Claude's scratchpad scripts | Ad hoc helpers | The reusable ones now live in `tools/` |

---

## 5. The style, condensed (the full version is in STYLE.md)

**Picture**
- Premium cinematic B-roll that **matches its line exactly**: the named ship, port, role or document, or nothing
  specific. Around 80% footage, the rest pencil pages, photos and cards.
- The hook (first 15–20 s) gets the episode's best spectacle. The close ends on a cinematic ship at sea.
- Hard cuts only, no SFX, no whooshes, no subtitles. Shots last 1.6–4.6 s (pages are exempt). Rhythm: wide, then mid and detail, then wide.
- One use per clip; a second needs `reuse:`; never three. Uses count by shoot, not by file.
- Grade, push and pan are applied automatically from channel.yaml.
- **No AI-generated images or footage, ever.** No source labels or credits on screen: everything is credited in the description.
- Places appear as they are today (cities, ports, people at work), never scenic or stereotyped stand-ins.

**Text and devices**
- Inter, white, with one accent `#FACC15` for key numbers. 1–6 words, sparse, nothing in the bottom-centre caption zone.
- Chapter cards (near-black, bold uppercase), definition cards (cream), framed photos.
- Pencil pages in CineCode's coloured pencils on cream paper. **One pencil, one cue per mark, drawn step by step**:
  each bar, row and result gets its own spoken cue at least 0.6 s apart, and a result has no `ra`, so it's written right after
  its label. Pages are earned, never back to back, and always play to their end before the cut.
- Two like & subscribe nudges mid-video (bottom-right, 4.5 s) plus the end card. Both are automatic from `nudges:` and `end_cta`.

**Sound**
- Dan's voice upfront. Music sections (one MacLeod track per mood), crossfaded, ducked under speech, dipped into chapter
  cards. Master at −14 LUFS. All automatic from channel.yaml and music.json.

---

## 6. Lessons that cost time (don't repeat them)

- **An in-point 0.05 s before a reel's segment start lands in the previous segment.** On ep9 that put the wrong
  engineer, with a name caption, on "was Roque Mendoza". Keep `from` at least 0.1 s inside the segment and check every
  named line on the review sheet.
- **Owner reels often have burned-in subtitles, name captions, clocks or "subscribe" badges** (vlogs, company films). Crop them
  out; check the frames from both ends of the shot.
- **Phrases match the first occurrence after the previous shot.** Pick unique phrases, and `--check` the timings.
- **Several pencil marks on one phrase draw at the same time** (ep8's complaint). `--check` flags it; fix every flag.
- **The description builder** groups Kevin MacLeod tracks by licence version (3.0 and 4.0). Keep `license` in music.json accurate.
- **Wikimedia often rate-limits** (429). Use Openverse to find the file and Flickr for the original; see CLAUDE.md for the
  fallbacks for each host.
- Pexels sometimes serves 720p under a 1080p filename: check heights after download.
- The render needs ~7 GB of temporary cache: clear old build folders first or it fails with the disk full (ep4).

---

## 7. Working with the owner

- Deliver without being asked; report plainly what's in the episode and what couldn't be sourced.
- Ask for footage only once the shot list is planned, and only for clips the edit uses.
- If a network host is blocked, give the owner the list of hosts to allow; don't work around blocks.
- Never ask for API keys in chat; they go in environment variables.
- Every new owner decision goes into `docs/owner-brief.md` with its date, and into STYLE.md if it's a style rule.

---

## 8. Not in this repository

- **Media:** footage, photos, voice and music are gitignored (too large). The owner's downloaded reels are in Google Drive
  under "By Design With Joe/<episode>"; Pexels and Pixabay clips can be fetched again from their ids in `media/broll/credits.json`.
  ep9's footage stays here until the owner's review is in.
- **Conversation history:** every decision from it is in `docs/owner-brief.md` and STYLE.md. Nothing else is needed.
- **Episode-specific helper scripts** (ep9's shorthand shot-list builder and its fitter) were throwaway; `edit.yaml` is
  the source of truth.

## Paste-ready first message for a new agent

> You're taking over production of the YouTube channel "By Design With Joe" in this repository (branch
> `by-design-with-joe`). Read `docs/HANDOFF.md` first and follow its reading order (CLAUDE.md, docs/owner-brief.md,
> channels/by_design_with_joe/STYLE.md, channel.yaml, the compose.py docstring, docs/music.md, projects/ship-crews/edit.yaml).
> Then run the smoke test in §2 and tell me what's missing from this machine. Don't start an episode until I send the script.
