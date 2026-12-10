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
   Rendering runs at about 3 minutes per minute of video on 4 CPUs (every CPU is a HyperFrames worker; the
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
  Hosts a task needs are proposed through the environment approval prompt, not listed for the owner.
- Google Drive connector downloads stop at 10 MB; for bigger owner files use `curl "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"` (link-shared files).
- Beat-synced cuts: edit.yaml `beat_snap: 0.18` moves a cut onto a music beat within that window (pipeline/beats.py, librosa; `python -m pipeline.beats <project>`).
- Lemo-Opuscar (github.com/lemomo-ai/lemo-opuscar, clone read-only to /home/user/lemomo-ai/lemo-opuscar): 99 code-drawn film styles; follow a style's STYLE.md when building a new device (our films are ours, no credit needed; don't redistribute its docs).
- Satellite maps: Football Telly's `sat` page (channels/football_telly/sat.py) stitches EOX Sentinel-2 cloudless 2017 tiles
  (tiles.maps.eox.at, CC BY 4.0; the 2018+ years are non-commercial, don't use them) and repairs EOX's flat fill rectangles.
  Geocode with nominatim.openstreetmap.org (one request per second, descriptive User-Agent).
- News sources: skysports.com article pages fetch fine (JSON-LD has headline + datePublished). racingpost.com articles and
  thehendonmob.com search answer 406/403 to this sandbox; quote their headlines from search results instead.
- Channel sound is committed (owner, 2026-12-10): `channels/<channel>/media/theme/` and `sfx2/` are tracked despite the media rule; reuse them, never regenerate per video (Football Telly: theme/README.md).
- fal.ai: NOT used. The owner decided (2026-11-30) no AI-generated images or footage in any video.
- ElevenLabs voiceovers: `python -m pipeline.eleven <project> [--verify] [--redo N]` (voice + model in episode.yaml `tts:`). Word times come from ElevenLabs alignment, so no `align` step.

## Layout
- `pipeline/`: core: words.py (phrase→time), hf.py (HyperFrames builder + render), align/, mix.py,
  plus the stock-documentary engine (plan, timeline, render, captions).
- `channels/<name>/`: channel.yaml (look, rules, prompt style) + compose.py (page types).
- `styles/`: stock-documentary styles.
- `docs/`: policies (music).
- `legacy/`: the original Joel's Notebook and Reality of Being pipelines, kept for reference.
