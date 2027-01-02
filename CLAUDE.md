# Video pipeline — operating guide for Claude

Several YouTube channels, each with its own look. One shared core, one folder per channel.
Hosted tools (vidIQ, OpenArt, ElevenLabs) make assets; Python + FFmpeg + HyperFrames
assemble them. Claude is the glue: it reads what a project needs, calls the tools, and
registers each result. **Read `docs/owner-brief.md` first**: it holds the owner's standing
instructions, channels and decisions from earlier sessions. The owner's standards apply to every channel:

- **Every shot must match its line.** Each shot is anchored to the words it illustrates.
- **Keep the screen changing.** Run `compose --check` and fix the retention warnings before rendering.
- **Best available source, always.** Highest-resolution footage and images; no anachronisms in history content.
- **Music per video, licence-checked:** follow `docs/music.md`. Record every track in `music.json`.
- **Never cover the host's face; always end with like & subscribe** (both automatic in the re-edit composer —
  see `docs/owner-brief.md`; carry the same rules into every other channel's composer).
- **New look = model it on the owner's sample video.** Break the sample down (cut rhythm, shot types,
  captions, colour, music) into a channel folder, render a short test, get approval before a full episode.

- **2.5 hours from script to delivery** (owner, 2026-12-23, after ep10 took 8 h 20 min: "not sustainable"; "the render has to be way faster",
  quality unchanged). **Flaws are fixed before the video is sent**, however small. One download list per episode, sent as early as possible. Say up front
  how long the rest will take (leaving out the owner's download time) and tell the owner at once if it slips.
- **Script check before the voice** (owner, 2026-12-29): fact-check every script as soon as it arrives (names, dates, figures, arithmetic, claims that
  conflict with a source) and send the owner one list of the issues, with sources and what could not be confirmed, BEFORE recording. Wait for the
  corrected script; never record first and flag at delivery. Sourcing and the download list can go ahead meanwhile. No issues: say so and record.
  The check also covers how it sounds to a first-time viewer (owner, 2027-01-01; ep15's bare "Okay, Joe, but that sounds damning." read like a mistake):
  when Joe voices the viewer's doubt, the line must be introduced and hold the whole question ("Now, you might be wondering, 'Okay, Joe, how could …?' Well, …").
  Flag any aside where it is unclear who is speaking, and list words the voice may mispronounce.
- **Pronunciation** (owner, 2027-01-02: viewers roasted "quay" read as "kway" in ep14; it must not happen again). Three steps, every episode:
  1. Before recording: `python -m pipeline.say_check <project> --script` lists the risky and the unusual words. Look up how each unusual one (names,
     ports, companies, foreign words, acronyms) is said; respell any the voice may miss in `pipeline/say.yaml` and add its sounds to `pipeline/say_check.yaml`.
  2. Recording runs the sound check by itself (`pipeline/say_check.py`): every risky word is matched against its right and wrong reading, and a wrong one
     stops the step. It finds ep14's four bad "quay"s and passes the good one. One good take proves nothing: the voice varies from take to take.
  3. Never build the edit on a voice that has not passed. Add every word a viewer or the owner reports to both files.
- **Definition cards in every By Design With Joe episode** (owner, 2027-01-01): 3–4 maritime terms on the cream dictionary page (`page: define`); rules in its STYLE.md, enforced by `--check`.
- **By Design With Joe render flow** (`pipeline/fastrender.py`, `pipeline/deliver.py`; the browser draws only the graphics, footage is never re-rendered,
  every shot is cached, so a fix costs only its own shot):
  1. As soon as edit.yaml, the photos and the music exist, even while downloads are missing: `compose <project> --ahead` in the background. Again after
     each round of changes (runs queue up; unchanged shots are skipped).
  2. Meanwhile the checks: `--check`, `compose --no-render`, `edge_flash`, `baked_dissolves`, `shot_edges` with every sheet looked at.
  3. `compose <project>` (full range), then `python -m pipeline.deliver <project>` → out/<slug>_share.mp4 (~210 MB). A full episode has no joined
     master (add `--master` if one is ever needed): check the delivery copy itself, fix the shots that are wrong, run step 3 again.
  Measured on ep10 (22:41, 4 CPUs): step 1 from nothing 35 min (sound 2½, graphics 16, delivery encode 17), step 3 after it 1½ min. The old way was
  85–95 min of render plus 20–22 min of export, and again for every full re-render. Picture compared with the delivered ep10: same frames, same colours.
  Never run other heavy jobs beside it, and look for leftover ffmpeg processes before timing anything.

## Two kinds of project

### A. Channel episodes (HyperFrames) — e.g. Joel's Notebook
`projects/<slug>/episode.yaml` names the channel; the channel's composer builds the video.

```
projects/<slug>/
  episode.yaml     title, channel, voice parts (+ script text per part), lexicon, strips, end anchor
  shots.yaml       the shot list as data: one entry per shot, `at:` = narration words where it starts
  custom.py        optional one-off pages for this episode (functions `name(c, t0, t1)`)
  words.json       word timings (from `align`)
  music.json       sectioned music with licence + credit per track
  ai/ vo/ music/   media
```
1. Voice: real narrator recordings into `vo/` with each part's script text, or generate TTS.
2. `python -m pipeline align <slug>` → words.json (PocketSphinx; paragraph-anchored fallback for loose reads).
3. Write `shots.yaml` (shot types and fields: `channels/<channel>/compose.py` docstring).
4. `python -m pipeline compose <slug> --check` → shot timings + retention warnings. Fix them.
5. Generate images and animations (prompt style and reference ids are in `channels/<channel>/channel.yaml`).
6. `python -m pipeline episode <slug> --until 90` → a test section; without `--until` → the full episode.
   Rendering this way runs at about 3–4 minutes per minute of video on 4 CPUs (every CPU is a HyperFrames worker; the
   'auto' setting used too few and took ~5–6). Run it in the background. Before any full render: check that every
   source exists and is a real file (the composer refuses non-image 'photos'), and render the opening 90 s first.

### B. Stock-footage documentaries (FFmpeg) — `styles/*.yaml`, `projects/<slug>/project.yaml`
1. `python -m pipeline new <slug> --style documentary --title "..."`, write `script.md`
   (one paragraph = one scene; `[stock: …]` / `[image: …]` / `[card: …]` hints).
2. `plan` → `render --draft` (free placeholders) → fulfil requests (`status --pending`) → `render`.

| request | tool | then |
|---|---|---|
| `voice` / `vidiq` | `vidiq_voiceover_generate(script, voiceId)` → poll `vidiq_job_poll` | `fetch <slug> voice_cNN <audioUrl>` |
| `visual` / `stock` | `vidiq_generate_broll(query, orientation=landscape)` | `fetch <slug> vis_… <mp4> --credit "<name> (Pexels)" --source-url <page>` |
| `visual` / `image` | OpenArt text2image 16:9 2k, prompt = `prompt_full` | `fetch <slug> vis_… <url> --provider openart` |
| `music` | `vidiq_generate_music` → poll | `fetch <slug> music_bed <wav url>` |

## Sources and gotchas
- Stock: only 720p+ files (vidIQ often returns 640×360; search again instead).
- Wikimedia Commons rate-limits this sandbox's shared IP: send a descriptive User-Agent, honour
  `retry-after`, and don't run downloads in parallel. Licence is in `extmetadata` (LicenseShortName/LicenseUrl).
- Archive.org: only items whose `licenseurl` is public domain / CC0 / CC BY. Old films cut every
  2–3 s: trim to single shots and crop corner credits.
- PixVerse image2video warps people after about 3–4 s; the plate type holds the last frame after that.
- jsdelivr is blocked: GSAP and fonts come from `node_modules` (`npm install` in the repo root).
- Word timing: `python -m pipeline.align.whisper_align <audio> <script.txt> <words.json>` (faster-whisper small.en, needs the
  Hugging Face CDN hosts, now allowed) is far tighter than PocketSphinx on long natural reads (sentence ends ~0.1 s).
- Wikimedia Commons often refuses this sandbox outright (429 on API and files; `thumb.wikimedia.org` is not allowed).
  For CC photos, search Openverse (`api.openverse.org`) and download from `live.staticflickr.com`.
- Pexels: some clips serve 720p under a 1080p filename; check heights after download (`pipeline.broll get` prints them).
- Flickr images (`live.staticflickr.com`) answer 429 to curl's default User-Agent: send a descriptive one (`youtube-video-pipeline/1.0 (...)`). CBP's public-domain photos: find them on Commons (titles carry the Flickr id), then fetch the 1024px rendition from www.flickr.com/photos/cbpphotos/<id>/. DVIDS refuses this sandbox (CloudFront block).
- Flickr search results (Openverse) link only the 1024 px file: `python -m pipeline.flickr <photo page> <out.jpg>` fetches the largest
  rendition (often the original). Openverse also finds Commons-hosted files' Flickr originals, which helps while Wikimedia 429s.
- Openverse's audio index (`/v1/audio/?q=...&source=wikimedia_audio`) confirms a Kevin MacLeod track's Commons licence when Commons itself refuses.
- API keys come from environment secrets (`ELEVENLABS_API_KEY`, `PIXABAY_API_KEY`); never ask for them in chat.
- YouTube footage: `python -m pipeline.yt search "<q>" [--cc]` / `get <slug> <url> [--from S --to E] [--allow "<why>"]` (yt-dlp).
  Only CC BY videos, public-domain government channels, company press footage or owner-cleared clips; standard-licence
  videos are refused without `--allow`. Needs www.youtube.com, youtube.com, i.ytimg.com and *.googlevideo.com allowed (owner adds them in Settings).
  From this cloud sandbox YouTube allows search and licence checks only; downloads are blocked (bot check). Pick
  clips + timestamps here, the owner downloads them on their computer into Drive, then fetch from Drive.
  Don't hand the owner a list to download by hand: write a paste-ready prompt for a Claude Code session on their PC
  (template: projects/container-ports/PC_DOWNLOAD_PROMPT.md) that checks each licence and downloads into Drive.
  Before a clip goes on the list, print its channel (`yt-dlp --print channel`): only the port's, company's or government's own channel counts as
  press footage. Ep12's first list had two films by an independent drone creator ("Report of Algeciras"); they were dropped, not used.
  Hosts a task needs are proposed through the environment approval prompt first; if that request fails (the service has
  rejected it twice), give the owner the list of hosts to add manually in Settings (owner, 2026-12-14).
  Ask only for clips the edit needs (plan the shot list first; no speculative extras).
- Google Drive connector downloads stop at 10 MB; for bigger owner files use `curl "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"` (link-shared files).
- Press footage: read the clip's end card before using it. Boskalis films forbid use in any other work, so never use them (2026-12-23).
- Beat-synced cuts: edit.yaml `beat_snap: 0.18` moves a cut onto a music beat within that window (pipeline/beats.py, librosa; `python -m pipeline.beats <project>`).
- Lemo-Opuscar (github.com/lemomo-ai/lemo-opuscar, clone read-only to /home/user/lemomo-ai/lemo-opuscar): 99 code-drawn film styles; follow a style's STYLE.md when building a new device (our films are ours, no credit needed; don't redistribute its docs).
- fal.ai: NOT used. The owner decided (2026-11-30) no AI-generated images or footage in any video.
- **By Design With Joe's voice comes from AI84 Pro** (owner, 2027-01-02; `tts:` in its channel.yaml, code in `pipeline/ai84.py`): the same Dan, same
  eleven_v4, same command below, every other rule unchanged. The key is a network secret for api.ai84.pro (the proxy adds it; never in files or chat).
  Neighbouring paragraphs are recorded together for flow; an episode takes ~24,000 credits; `GET /v1/credits` shows the balance and expiry, tell the owner
  when under two episodes are left. Word times come from our own aligner (`pipeline/align/exact.py`, ~0.03 s). Do not switch back to ElevenLabs without asking.
  AI84 also sells image generation and voice cloning: not used (no AI images).
- ElevenLabs voiceovers: `python -m pipeline.eleven <project> [--verify] [--redo N]` (voice + model in episode.yaml `tts:`). Word times come from ElevenLabs alignment, so no `align` step.

- Rijksmuseum pictures (Dutch and world history, prints, maps, 1940s photos): `python -m pipeline.rijks search|sheet|get`. Reads each image's own
  rights and refuses anything not public domain / CC0 (the catalogue record's CC0 covers the text, not the picture). It has never rate-limited us.
- US government films (Army, Coast Guard, Marshall Plan) on archive.org `gov.archives.arc.*` are public domain and ffmpeg can seek straight into the
  file URL: good 1940s–60s footage without downloading whole reels.
- When Commons refuses this sandbox, send the owner a PC prompt with short names and a credits.csv (template: projects/rotterdam-hub/PC_DOWNLOAD_PROMPT_2.md).
- Owner clips: after `tools/reel_scenes.py` (hard cuts) run `tools/find_dissolves.py`; many vlogs dissolve between shots. Then
  `plan/fit.py` (projects/rotterdam-hub/plan: shot list as short text rows → edit.yaml) shifts in-points inside one scene, and
  `tools/edge_flash.py <project>` catches stray first/last frames. Watch for burnt-in captions: shift past them.
  Before the full render also run `tools/baked_dissolves.py <project>` and look at each suspect: ep10 had 13 shots with a dissolve
  or a neighbouring scene's frame baked in after the other two checks passed. After changing a crop, look at the clip's LAST frame too.
  `tools/trim_dissolves.py <project> <ids>` right after the scene scan and `tools/first_last.py <project> <folder>` once shots are placed (first/middle/last
  frame of each, no render needed) find most half-faded or cut-into shots before any clip is built (ep14: about 30).
  Then `compose --no-render` and `tools/shot_edges.py <project> <folder>`: look at every sheet BEFORE the full render (ep10's scans missed a burnt-in
  subtitle, a name bar and half-faded dissolves). A late fix re-renders only its own shots (see the render flow above).
- 25 → 30 fps footage goes through `pipeline/retime.py` (`real: true`): motion-compensated, several times faster than ffmpeg's minterpolate, same colours.
  `speed:` 0.73–0.99 eases a shot that is a little longer than its scene (plan/fit.py sets it).

## Layout
- `pipeline/`: core: words.py (phrase→time), hf.py (HyperFrames builder + render), align/, mix.py,
  plus the stock-documentary engine (plan, timeline, render, captions).
- `channels/<name>/`: channel.yaml (look, rules, prompt style) + compose.py (page types).
- `styles/`: stock-documentary styles.
- `docs/`: policies (music).
- `legacy/`: the original Joel's Notebook and Reality of Being pipelines, kept for reference.
