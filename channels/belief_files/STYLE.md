# Belief Files — editing style

Narrated history-of-religion films. The owner writes the script and supplies the voiceover (Olumide, ElevenLabs).
(Channel name taken from the owner's Drive folder "Belief Files".) Reference build: `projects/christmas-date` (episode 1, 21:25,
the owner's verdict: "Brilliant first episode"). The engine and tools live there: `film/`, `tools/`, `README.md`.

## Keep from episode 1
- A new shot about every 3–4 s, each tied to the exact words it illustrates. No blank frames.
- Real museum art, manuscripts and maps in moving 3D light; dark parchment-and-gold look (Cinzel + IM Fell English).
- Stock clips of one place (libraries, shelves, candles): **once per episode**. The owner noticed the library clip used three times.
- No anachronisms, no picture more than twice, no source credits on screen (they go in the description).
- Don't depict figures whose depiction is taboo in their own tradition.
- Never time-stretch the voice. Ends with the animated like & subscribe.

- **No AI-generated pictures, video or music on this channel** (owner, 2026-12-24). Applies to stock too: on Pixabay use only
  `isAiGenerated` = false and check each clip by eye. The one exception is the Olumide narration, which the owner asks for.

## Improvements agreed with the owner after episode 1 (2026-12-24) — apply from episode 2
1. **Repeat the props less.** Dial, medals, timeline ruler and brown tabletop came back too often. Each recurring prop: at most
   one chapter as the main device, plus one short callback. Every chapter gets its own setting, light and colour;
   write these in the shot plan before building anything.
2. **Bring people to life, without AI.** Two or three proper scenes per episode with movement, light and atmosphere: real filmed
   footage (fire, hands, clay, places), real objects in 3D, shadow play and hand-built animation.
3. **Bigger moments.** Three or four standout shots per episode: the picture slows, the music drops, the reveal lands. The owner
   may mark the lines in the script; otherwise propose them with the shot plan.
4. **Simpler hard parts.** One clear diagram per argument, built up step by step on the same canvas, with a short
   "here's where we are" beat before moving on.
5. **Real music.** Kevin MacLeod (CC BY) first, instead of the code-made score: see Music.
6. **Finish faster, same final quality.** Check the whole film in motion at low resolution internally (not sent to the owner)
   before the one full render; repair only faulty seconds (`tools/patch.py`). Always deliver a single copy under 400 MB
   next to the full-quality master.
- After publishing: match the dips in the owner's retention graph to the shot and line on screen, and update this file.

## On-screen text (style approved 2026-12-24: "The text style looks great. We use them when the video calls for them")
Episode 1 had almost no floating text. Use it only where the moment calls for it: sparing, at most about one every 20–30 s, 2–4 s on
screen, 1–6 words (quotes a little longer), never over a face, bottom captions zone clear. Uses:
1. **Name card** the first time a person matters: name, role and place, dates.
2. **Key date or number**, large and gold.
3. **Translation** beside a Latin, Greek or Hebrew source while it is on screen.
4. **Verdict** when a claim is settled: "Not proven", "Disputed", "Confirmed".
5. **Context the viewer would miss** (owner, after episode 2: "The essence of texts on screen is to add contexts and additional information that
   viewers might miss or find a bit complex"). Every unfamiliar name gets a card as it is spoken, with a plain meaning of up to six words:
   each scripture (Rigveda, Samaveda…), each people and place, each technical word (Bhakti, fitrah, Animism), each species (Homo naledi).
   Where names matter this much, the "one every 20–30 s" limit does not apply.
6. **Name of every religion, large, the moment its passage starts** (Judaism, Buddhism, Jainism, Shinto, Islam…), with one line of context. Hold it at least 2.5 s: let it carry over the cut (`H2` in `p7.js`).
7. **The real document** when the script cites one: get the publisher's own PDF, show the page, and run a marker over the exact words quoted
   (`doc()` in `projects/oldest-religion/film/parts/p2.js`, `tools/undoc.py`). Blur pictures on the page that belong to someone else.
No burned-in subtitles; supply an .srt for YouTube captions instead. Never repeat the narration word for word.

## Narration (owner's rules, 2026-12-24; direction dropped 2027-01-02)
- **Always ElevenLabs `eleven_v4`** (never turbo or another version), voice "Olumide". The script's words are never changed.
- **No direction at all, from episode 9 on.** Owner: "the narrator is too excitable and tends to laugh a lot ... let it just generate the scripts on
  ElevenLabs V4 without guiding how it says it ... We can only guide regarding how to say names correctly." No square-bracket tags of any kind
  (episode 8 carried 160 of them, many "amused", "playful", "bright"). Only a name or foreign word may be respelt or put in IPA so it is said correctly.
- The checks stay, as checks: if a passage comes out whispered, laughing, or with a wrong word, record that passage again (new seed); never add a direction.
- **Check every word** before building: `tools/check_vo.py` (Scribe vs script, stray sounds, gaps), then read back the joined file.
- **Yoruba words are written as they must sound.** (No tag since 2027-01-02: spelling and IPA only.) Score
  tones with `tools/yoscore.py` (accent = high, grave = low, unmarked = mid). If a word still slips into English melody, write it in IPA with tone
  and stress marks between slashes, e.g. `/bàbàˈláwō/`, in a short take of the whole sentence. ElevenLabs' own timings can be seconds off
  in IPA takes: `tools/assemble.py` uses Scribe's timings, stops on a mismatch, and joins only in silences. Transcribe the finished file end to end.
- V4 costs about 0.44 credits per character (a 24-minute script ≈ 12,000 including tags).

- **Whispered lines** in episodes 2 to 8 came from soft directions. Still run `tools/whisper_scan.py` on the finished narration: it flags sentences that are
  quieter or breathier than their neighbours. To replace single sentences without moving anything else: `tools/fix_takes.py` -> `fix_pick.py` -> `fix_apply.py`.

## Music
- Policy: `docs/music.md`. Kevin MacLeod, one track per mood section, 3–4 s crossfades, credit line in the description.
- Get tracks from **incompetech.com** (allowed since 2026-12-24). Catalogue with mood, tempo and instruments for 1,443 pieces:
  `https://incompetech.com/music/royalty-free/pieces.json`; files: `/music/royalty-free/mp3-royaltyfree/<filename>` (320 kbps).
  His FAQ states the licence and credit: `Title Kevin MacLeod (incompetech.com) Licensed under Creative Commons: By Attribution 4.0`.
- Starting shortlist, unused in earlier projects (picked from his descriptions, not yet judged by ear):
  sacred or old church: Virtutes Instrumenti, Virtutes Vocis (from 11th-century sacred music), Rites, Night Vigil;
  ancient world: Temple of the Manes, Mystery Bazaar, Lord of the Land, Angevin; investigation: Oppressive Gloom, Intrepid, Plaint;
  big reveal: The Pyre, Long Road Ahead, Tempting Secrets; reflection and close: Heart of Nowhere, The Parting, Frozen Star.
- Levels the owner asked for: music about 24 dB under the voice, effects about 28 dB under. Master −14 LUFS.
- Don't reuse tracks from recent episodes of any channel (`projects/*/music.json`).

## Method from episode 2 (`projects/oldest-religion`) — start the next episode from this folder
- Shots are data in `film/parts/p1–p8.js`; building blocks: `art` (picture in relief light), `relic` (cut-out object on a lit table), `strata`
  (the dig), `cave` (shadow play on rock with filmed firelight), `scene` (silhouettes over footage), `clay`, `land`, `doors`, `day`, `clip`.
- Order that worked: stills of every shot (`tools/check.sh`) → fix → the whole film at quarter size (`S=.25` on `tools/render.mjs`) →
  `tools/motion.py` (jumps, dark stretches, freezes) → one full render (`tools/render.sh 4`) → `tools/motion.py renders/seg`, `tools/verify.sh`.
- Music: `tools/fetch_music.py`, then cues with start times and gains in `tools/score.py` (it writes `music.json`). Effects are synthesised in `tools/sound.py`.
- Credits: `tools/sources.py` writes SOURCES.md and DESCRIPTION.txt from what the film really uses. Captions file: `tools/srt.py`.
- Cut-outs: run one BiRefNet job at a time and never next to a render (memory). Check every mask by eye; it failed on seals and on gaps under arms.
- Wikimedia pictures: download the 1,280–2,000 px version from `thumb.wikimedia.org` (allowed since 2026-12-24), one at a time.
- Look for: gold text over bright pages (dim the page), soft close-ups (keep zoom ≤ about 1.4 on 1,000 px pictures), labels that collide on maps.
- After the low-resolution pass also list near-black stretches (a line should never start on an almost empty frame) and look at the maps at full size: the
  satellite mosaic has hard tone steps over northern India (`tools/seams.py` removes them). Use only the 2016 Sentinel-2 cloudless layer (CC BY); later years are non-commercial.
- Delivery: `tools/join.sh <name>` (master) then `tools/small.sh <name>` (two-pass copy under 400 MB).

## Added in episode 3 (`projects/two-christmas-stories`) — start the next episode from this folder
- `film/parts/common.js`: `two` (two pictures side by side), `doc` (real page with a marker), `medal`, `tree`, `stage` (figures from one set), `ghost` (fade a figure as one piece).
- **Every card must be readable.** `node tools/cards.mjs` lists cards that are up too briefly; `film.js` brings a card up earlier in its shot, or holds it over the
  cut. A name must never stay up over a picture of someone else: add it to the `NO` list in `film.js`, and look at `node tools/over.mjs` times.
- `tools/more.py` searches Cleveland and Chicago for open pictures; `node tools/shots.mjs` counts how often each picture is used (limit two; recurring sets excepted).
- `tools/big.sh "t1,t2"` shows a few frames large; `tools/peek.py key,key` shows pictures by key.

## Owner's notes after episode 3 (2026-12-25) — apply to every new episode
1. **Maps: both ends of a journey must be seen, and stay up.** Use `land(k, cam, {routes:[[points,colour]], labs:[...]})` in `film/kit.js`: the camera frames every
   named place and both ends of each route for the whole shot, the line arrives early and holds at least 1.5 s, and names come up in time to be read. Give a journey map
   3 s or more (start it earlier with the last argument of `S`). `node tools/maps.mjs` must print `ok` for every map. Use a map tile wider than the route
   (`lvw` covers Egypt to Galilee) so the edge of the map never shows. Add new ones in `tools/land.py`.
2. **No nudity, even in art.** No bare bodies, breasts or buttocks, no unclothed infants or cherubs, in paintings, prints, statues or embroidery. Choose clothed or swaddled
   versions first; crop only when nothing is left at either end of the pan. Subjects to watch: Massacre of the Innocents, Adam and Eve, Bathsheba, Eve, the Christ child, baby Moses,
   putti around prophets, sibyls, Greek and Roman statues. Run `tools/modest.py`, look at every sheet before the full render.
3. **New pictures and footage in each episode when possible.** A few repeats are fine, not a habit: `tools/fresh.py` lists them.
4. **Footage: Pexels as well as Pixabay.** Search with vidIQ `vidiq_find_broll` (1 credit, 4 clips, orientation `landscape`; the owner approved the searches), then
   `python -m pipeline.broll pexels ...` to register, compare and fetch. Look at the preview first, 1080p or better only. Credit the photographers in the description.
   The channel's no-AI rule stands: vidIQ is only for searching stock, never for generating.

## Added in episode 4 (`projects/islam-spread`) — start the next episode from this folder
- **Territory maps:** `power(cam,{yr,byz,sas,labs,routes})` grows or shrinks an empire by year with a glowing front; `belief(cam,{p})` lights one dot per million believers
  (`tools/dots.py`, `film/dots.json`). Territories are built by `tools/realm.py`. For a slow change (a few years) fix `yr` or the front glows too strongly.
- **Living places:** `town` (windows light up as people convert), `harbour`, `gate`, `ring` (shadows on a fire-lit wall), `tl` (timeline with spans), `geo` (geometric pattern for scripture).
- **Faith subjects:** no picture of Muhammad, his family or companions; no figures for the prophets in a passage on Muslim belief. A scripture page is never labelled with a verse it does not
  show: put the verse on the pattern background, with its number.
- Date every painting from its file page before captioning it (the "1258" siege of Baghdad was painted in the 1430s). African bronzes and carvings are often unclothed: check them.
- Captions that name a picture (small text low in the frame) leave with that picture; `film.js` does this by itself. Look for brand names in stock footage.
- Wikimedia: ask for the 1,920 px version; when it answers 429 with `retry-after: 1`, that size is refused for the file, so ask for the original. Honour 600 s waits.
- Render only what is ready: `SKIP='34|35' tools/render.sh 4`.
- Map edges: every map lies on the wide world sheet `land_bg` (kit.js), so no picture may show the end of a map. Check with `tools/edges.mjs` after moving a camera on a map near the border of its own sheet.
- Stock clips: view four frames across the stretch used, not only the first (a bare-chested swimmer drifted into a sailing clip in episode 4).
- True colours: `tools/art.py` tints one-ink prints and old photographs only. Silver, steel and pale parchment score as "grey" too: add them to its exception list. Objects with fine threads (scales) stay whole photographs, never cut-outs.
- **One-frame faults:** after rendering, run `tools/flash.py` on every segment and look at each frame it names (a title that blinks, a map triangle drawn wrongly for 1/30 s). `tools/mend.sh <frame>` re-renders only the key-frame group around it.
- **Script questions come first:** check every fact, quotation and count in the script against its source before recording, and send the owner all doubts in one message then, never after the render.
- **Delivery:** the owner cannot reliably download large files from the chat. Always put the under-400 MB film in the owner's vidIQ library (`vidiq_video_upload`, free) and give that link, tested by downloading it back.

## Owner's notes after episode 4 (2026-12-27) — apply from episode 5
Keep what episode 2 did (real artefacts, documents and footage that match the story; that is what earns scholars' respect) AND bring back what episode 1 had:
1. **The hook is hand-made.** The first 30–60 s stay with one object or scene and move through it without a break, as the Calendar of 354 did in episode 1. No run of similar maps or stock clips there.
2. **Maps move and carry things.** Low flights over raised land (`fly`/`drawMap` in `projects/christmas-date/film`), routes that draw themselves, and cards or cut-outs standing on the actual place.
   The rule about both ends of a journey still holds: fly, then settle.
3. **Bespoke animations at the key ideas:** the calendar dial with its sweeping hand ("or did they work it out?", 1:06), the scales, the chariot race (8:22). Invent the equivalent for each story.
   **Never repeat a prop as a habit:** each new episode gets new props that come from its own subject.
4. **The pen** writes ancient words, names and key phrases (`pen`, `write` in the episode 1 kit).
5. **Pace:** average shot about 3.5 s (episode 4 drifted to 4.4 s).
6. **Dates go on the ruler, always** (owner approved the new ruler 2026-12-27: "this new ruler is what you use for all the moments"), never on a thin line over black. Ivory and brass ruler lying on a clean raised map
   of the story's own region, daylight sky. Kit: `looks/ruler/ruler.js` (`makeRuler(K,kit)`), map builder `looks/ruler/iraq.py`, cut-outs `looks/ruler/cut.py`, worked example `looks/ruler/p8_example.patch` (episode 4, 15:20).
   Real places or objects from each date stand on the map as paper cut-outs, brass pins mark the exact years, an enamel strip measures the span, a "century" date is shaded as a whole century. New cut-outs for every ruler moment.
7. **Text:** finish approved ("The on-screen texts are nice", 2026-12-28), keep it: same lettering, engraved gold for names, dates and big words, larger second line,
   ivory museum card with a brass edge for definitions and context notes only (`looks/text.html`).
8. **No clutter: the owner's most important condition.** One text at a time: either gold words or a card, never both. A card holds a title and at most two short lines. No text when the picture or the
   narration already says it. Text never covers a face, a key object or the caption zone. On the ruler, cards come up one by one; in the closing wide view keep only what the line needs
   (the episode 4 example, with three cards and two monuments, is the upper limit: drop the notes already read). Look at every text frame at phone size before the full render.

## Owner's notes after episode 5 (2026-12-28) — standing rules
1. **Finish the writing before the picture changes.** A word written with the pen, a date or card on the ruler, a line in a book, a highlight in a document: each must be complete, wholly in frame, and then
   stay for at least 1 second (longer for longer text) before the next picture starts to come in. "The essence is to write them completely before moving the screen, else the whole purpose is defeated."
   Start writing a little before the word is spoken and move the next cut later if needed. Every shot type that writes something returns `done(a,b)` = `[[name, time it is complete], ...]`; `film.js` measures the hold and
   `node tools/shots.mjs` prints `!!` and fails for anything under 1 s. It must be clean before any render. New shot types that write must return `done` too.
   Then look at a still of the last frame before the cut of every such shot (`tools/stills.mjs`, next shot's start minus 0.03 s), never only the middle of the shot.
2. **Check the last frames of drawn objects** (books, ledgers, pages): in episode 5 a text-alignment setting left over from the totals pushed the earlier lines off the page. Set every canvas setting at the start of a draw.
3. **Ivory title cards: at most about 40% of the screen wide.** `node tools/cardsizes.mjs` lists them, largest first. Break a long title over two lines and lower `px`. Screenshots of studies and papers are not cards: they stay large.
   Never let a card touch a face at any moment of a moving clip.
4. **Banned: stock actors playing judges, gavels and any staged footage** that looks "like something from a school play". Use the real place (the Tucson courthouse for the Tucson judges' study), a real document, or period art.
   Read each clip's four frames asking "would anyone believe this is real?"
5. **No stutter in footage.** Clips filmed at 24 or 25 fps are conformed to one real frame per film frame by `tools/clips.py` (`settb=1/30,setpts=N,fps=30`; without `settb` the old beat comes back). Prove it: `tools/repeats.py` must print
   0 clips (a clip with repeats baked into its file goes in `BAKED`). Never trust the command alone, measure the frames.
6. **After any partial redraw run `tools/splices.py`:** it compares both edges of every redrawn stretch. Replacing one clip or relic with a picture shifts the alternating zoom of everything after it: pass `{sk:1}` to the new `A(...)`.

## Working notes from episode 6 (2026-12-29)
1. **Pictures, fastest first:** Rijksmuseum (`tools/rijks.py`, search in Dutch), Library of Congress (`tools/locsearch.py`, `tools/fetch_loc.py`), Met, AIC and Cleveland (`tools/fetch_art.py`), then Wikimedia (`tools/fetch_wart.py`).
   Wikimedia refuses original files to programs: ask only for its standard thumbnail widths (960, 1280, 1920), one at a time, 20 s apart, and let refused ones come round again. Start those downloads first, on day one.
2. **Look at both ends of every picture move** (`tools/shotstills.py`): a title can be right and the picture wrong (a museum plaque, a floor plan, a bare infant at the top edge of a royal portrait).
   Tall engravings lose heads: start on the listeners and rise to the speaker's face.
3. **Moving props never jump.** A prop that goes from one job to the next needs a lifted glide of about half a second. `tools/motion.py` finds the jumps; its "jump" lines are worth opening every time.
4. **Numbers on one screen must agree with each other:** if two are exact, the third is exact too.
5. **Render from a queue** (`tools/queue.sh 3`): sections start as soon as their pictures are in, so the render runs while the last pictures are still arriving.
6. **Flicker in stock footage counts as stutter.** Time-lapses and auto-exposure clips pulse every few frames; `tools/motion.py` shows it as a run of small jumps in one shot. Replace the clip, and look at a sheet of the whole clip before using it (someone may walk past the lens).
7. **A name belongs to one picture.** If its fade runs past the cut it lands on the next picture's faces: check the frame just after the cut.

## The hook benchmark (owner, 2026-12-29)
The owner called episode 6's opening "immaculate", the best the channel has had. Measure every new hook against `projects/judaism-spread/film/hook.js`. Why it worked:
1. **One object tells the whole story.** A buried mosaic floor holds every character; the brush uncovers each one as the voice names them.
2. **The object comes from the episode's own evidence** (the synagogue mosaic found under a soldier's garden), so the hook pays off later in the film.
3. **The viewer is made to wait for a reveal** (a face appearing under sand), and nothing is shown before its word.
4. **It changes with the story** (the king gains his crown, the sand returns) and comes back for the ending.
Do not reuse the mosaic, sand or brush: repeat the method with a new object from the next script.

## On-screen text from episode 7 (owner's review of episode 6, 2026-12-29; replaces the ivory cards)
1. **No more ivory cards** for definitions and context. They now sit in the **lower third on the left**: a thin gold line, the term in engraved gold, its meaning in ivory, on a soft dark corner (`kind:'lower'` in `film/kit.js`). Nothing below y 890, so YouTube's captions stay clear.
2. **Never the upper left.** Names and other gold texts go to the middle left when that side of the picture is empty (`mid:1`), otherwise to the lower third in a larger size.
3. No text may touch a face, hands or the thing being talked about: check a still of every text at its fullest.
4. Unchanged: ruler dates, screenshots of papers, big number moments, quotations.
5. `node tools/texts.mjs` lists every text with its shot, times and place. `LT=1 node tools/stills.mjs ...` shows episode 6 in the new style; without it episode 6 draws as delivered.
Status: **approved by the owner for episode 7 onwards** (2026-12-29); episode 6 stays as delivered. When copying this project for episode 7, set `LT` to true in `film/kit.js`. Everything else about the videos stays the same.

## Lessons from episode 7 (`projects/christianity-rome`, 2026-12-30)
1. **Start the hard downloads on day one, and give every slot a museum fallback.** Wikimedia refused for hours; about 65 slots went to Met and Cleveland pieces instead (their large files arrive at once). A swap means the label must be rewritten too: check that the words still name what is on screen.
2. **Look at every late arrival at both ends of its move.** Tall statues arrive headless in a wide frame: start `y` near .15 for a standing figure and .25 for a seated one.
3. **Check both leaves of a diptych, and every relief, for bare figures** before using the whole object; crop to the clothed half.
4. **A place name in a label must match the building shown** (today's St Peter's is not Constantine's: say "the later church on the same site").
5. **Name labels sit on a picture of that person, or on an object that carries the name** (Symmachus: the ivory inscribed SYMMACHORVM, framed on the inscription, not on the priestess).
6. The hook is a new object again: a root that grows through a carved Roman stone (`film/hook.js`), returning during the later chapters and at the end. Do not reuse the stone, root or ivy.
7. **Picture drift is counted, so an inserted picture flips the drift of every later one.** `kit.art` alternates direction for each `A()` that moves sideways by .015 or less. Give an added picture a sideways move above .015, or `{sk:1}`, before redoing part of an already rendered section; otherwise the redo jumps. `tools/joints.py` measures the step at every section boundary.
8. **A crossfade that ends exactly on a frame used to blink the old picture back for one frame** (fixed in `film/film.js`). Always run `tools/flash.py <all sections>` on the finished sections: the small preview stills did not show it.
9. **Labels never start before their own shot** (fixed in `film/film.js`). A label may carry over to the next shot only while it still names what is shown, and never over a face.
10. **Glows on a map sit on real places**, never on random points that fall in the sea (see the list `PL` in part 10).
11. **Look through every archway and window in place footage** for cars, scooters and visitors. When a line is about people, prefer a work of art (Rembrandt's Prodigal Son replaced a gateway with traffic behind it).
12. **A long label must fit at both ends of the camera move**: check the first, middle and last frame of each animated shot that carries words.

## Labels, corrected (owner, 2026-12-31, after episode 7; overrides anything above that says otherwise)
1. **Bottom left corner**, ending about 94% of the way down (`LB=1018` in `film/kit.js`). Three-quarters down looked awkward. The old "nothing below y 890" no longer applies to labels.
2. **Narrow**: lines wrap at 620 px (`LWMAX`), so a label rarely meets YouTube's centred captions.
3. **Only vital context.** "They are meant to be used when they provide vital and essential contexts. Not always." At most one per two minutes on average. A label must pass all three: the voice does not say it; the viewer would miss the point without it; the meaning is seven words or fewer.
4. **Never a label that only names a museum object**, however interesting. Exceptions: a real document being cited, or a picture that means nothing unexplained (a slave collar).
5. A person the voice introduces ("a senator named Symmachus") gets no label.
6. Unchanged: ruler dates, quotations, big numbers, screenshots of papers, and a religion's name when its passage starts.
7. `python3 tools/labels.py` checks count, length and overlap with the narration. It must pass before rendering.

## Picture list at the start of every episode (owner, 2026-12-31)
1. Right after the shot plan, before downloading anything, give the owner a **picture list** (`PICTURES.md`): only items the museums' open collections cannot supply, mostly from Wikimedia Commons. One line each: file name to save it as, the exact Commons page, what it shows, the time it is needed, minimum width (1,920 px or the original), licence, and how badly it is needed.
2. The owner passes the list to another room, which saves the files in **Belief Files / Episode N pictures** in Drive, keeping the file names.
3. Collect them: list the folder with the Drive connector (`parentId = '<folder id>'`), then download each by link with `https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t` (tested 2026-12-31; needs "anyone with the link", which the Belief Files folder has). Do not pull pictures through the connector: it returns them as text.
4. Check width, licence and content of each file before use. Keep building meanwhile: never wait on the list.

## The first 30 seconds (owner, 2026-12-31, episode 8)
"If it's too slow, we may lose too many people in the first 30 seconds."
1. **Something new about every two seconds** for the first 30 seconds: a new place, a new move or a new fact, never only a slow camera on one object, however handsome.
2. **The hand-made object must do something readable within the first second and a half.** A long blur at the start tells the viewer nothing. No slow fade from black (0.16 s at most).
3. **Leave the object and come back.** Episode 8: the calendar machine stops on a date, a door opens, the camera flies through it into the real Bethlehem, twice.
4. **Give the viewer a question to answer before the voice does.** Episode 8: the drum stops on a plate reading WHICH DATE? for just over a second, then clicks to the third date.
5. The sound follows the picture exactly: `tools/clicks.mjs` reads every click, bell and door from the machine's own motion for `tools/sound.py`.

## Lessons from episode 8 (the calendar machine)
1. The object is a brass calendar engine with two date drums, four doors and four bells (`film/hook.js`), and its smaller pieces: tapes, month sheets, thermometers, clocks, wheel (`film/cal.js`). Do not reuse them as another episode's object.
2. Each library clip once in the film. `tools/shots.mjs` lists how often every picture and clip appears: read that list before the stills, not after.
3. Check what a downloaded picture really shows before labelling or using it: two "Armenian Christmas" pictures were an April parade.
4. Spinning drums cost about ten times a normal frame to draw. Start the render with the opening section first and let the others run beside it.
5. Drop repeated footage frames (`BAKED` in `tools/clips.py`) as soon as `tools/repeats.py` names a clip.
6. The downloaded clip files can be deleted once their frames are made, provided every address is in `media/cand` or `credits.json`: that frees the space the render needs.
7. Old photographs and prints have a paper edge. `tools/borders.py` reads the check stills and lists pictures whose border comes into view as the camera moves: run it with the still checks, before rendering.
8. A light that changes (a dimmed icon, a plate that lights up) eases over about a third of a second. A change in one frame reads as a flicker.
9. Marker lines never run through words. When a caption is wider than its marker, the lines open and leave the words clear (`tapes` in `film/cal.js`).

## Look from episode 9 (owner, 2027-01-02, after the look test)
1. **Scripture and other quotations stay exactly as in episode 8.** The purple vellum of the look test is not used for quotations. Only the overall look is being raised.
2. **Lower-left labels start at the left margin** (`LX=48` in `film/kit.js`), flush, with **no gold line**. The old x=132 left room for the line and looked indented. Term in lit gold leaf (`type.low`), meaning in ivory beneath.
   Every other label rule stays (bottom about 94% down, 620 px, vital context only).
3. **Maps: nothing of the earlier progress is lost.** Both ends, both names and the whole route stay on screen for the whole shot; frame as close as that allows; `node tools/maps.mjs` must say ok. Raised lettering may be added but never at the cost of this.
4. **Complicated subjects need one constant map of where we are.** Episode 9: the family vase (`film/vase.js`, `film/tree.js`): each person has one fixed place, generations run downwards, a double line is a couple, the branch being told is lit and all others step back,
   and the picture returns to the whole vase between chapters. Silhouettes stand for people with no genuine ancient portrait; a real ancient figure is only used for the person the museum names.

## Lessons from episode 9 (`projects/greek-family-tree`, the family vase)
- **One object carries the whole story.** The family is painted round one vase (`film/tree.js` places, `film/vase.js` the pot, `film/fam.js` the shots `T` on the vase and `B` for a small group). Each person has one fixed place; the told branch is lit, the rest dimmed; every chapter ends by pulling back to the whole. Use this whenever a script has many people, peoples or books to keep apart.
- **Two shots in a row on the same object are one camera journey** (0.75 to 1.5 s, only the light changes), never a dissolve. Anything else is a clean cut (`film/film.js`).
- Faces come from real ancient pieces, and only for a person the museum names. Everyone else is a plain silhouette.
- `tools/names.mjs` finds names cut by the frame, `tools/maps.mjs` checks that maps arrive and hold, and the events in `build/shots.json` show names that go up less than a second before the cut. Run all three before the render.
- **Check every museum picture's real title before labelling it** (`tools/mpmeta.py`, then list title beside line). A Babylonian god list nearly went out as the "Song of Kumarbi".
- **Look at the owner's Drive folder again just before the render, and turn every page of the listing.** The first look showed 5 of 31 files. The connector refuses files over 10 MB: ask for copies under 10 MB.
- `tools/render.mjs` loads the film when a piece starts. Edit parts while it renders, then stop only the running pieces that hold the old shots: `render.sh` starts them again by itself.
- **Look at every real clip large, brightened and at its lightest moment, before the render: is anything modern in it?** Small sheets hid town lights and a power pole under the lightning, scaffolding, a visitor, hotels on Crete, an ear tag and a zither printed with numbers. `CROP` in `tools/clips.py` keeps such things out of the frame; otherwise replace the clip.
- `tools/gaps.mjs` finds names on the vase that nearly touch ("LIGHTNINGBRIGHTNESS" got as far as a finished section). Run it with the other checks before the render.
- Background commands stop after two hours at most. A 33-minute film takes longer than that to draw: start `render.sh` again when it stops (it keeps the finished sections).
- Nudity check: small sheets are not enough. Before the render, view every artwork shot at 800 px wide or more and zoom on figures. In Ep9 a last look found comic-actor figurines with crude costume parts, bare spirits, an unclothed child and an unclothed rider that the sheets had hidden.
- Run `tools/stall.py` after the render: a section can end on one to three nearly frozen frames (a hitch in a moving picture). Mend with `tools/mend.sh <frame>`; `tools/mend.sh <first> <last>` redraws one short span instead of a whole section.
- A cut-out whose picture ends inside the frame smears downwards. Look at the widest moment of each statue shot, not only the middle.
