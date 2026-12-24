# Belief Files — editing style

Narrated history-of-religion films. The owner writes the script and supplies the voiceover (Olumide, ElevenLabs).
(Channel name taken from the owner's Drive folder "Belief Files".) Reference build: `projects/christmas-date` (episode 1, 21:25,
the owner's verdict: "Brilliant first episode"). The engine and tools live there: `film/`, `tools/`, `README.md`.

## Keep from episode 1
- A new shot about every 3–4 s, each tied to the exact words it illustrates. No blank frames.
- Real museum art, manuscripts and maps in moving 3D light; dark parchment-and-gold look (Cinzel + IM Fell English).
- No anachronisms, no picture more than twice, no source credits on screen (they go in the description).
- Don't depict figures whose depiction is taboo in their own tradition.
- Never time-stretch the voice. Ends with the animated like & subscribe.

## Improvements agreed with the owner after episode 1 (2026-12-24) — apply from episode 2
1. **Repeat the props less.** Dial, medals, timeline ruler and brown tabletop came back too often. Each recurring prop: at most
   one chapter as the main device, plus one short callback. Every chapter gets its own setting, light and colour;
   write these in the shot plan before building anything.
2. **Bring people to life.** Two or three proper scenes per episode (a scribe copying, a bishop reading aloud) with
   movement, light and atmosphere, not only a camera moving over a still. Get the owner's OK before spending credits on them.
3. **Bigger moments.** Three or four standout shots per episode: the picture slows, the music drops, the reveal lands. The owner
   may mark the lines in the script; otherwise propose them with the shot plan.
4. **Simpler hard parts.** One clear diagram per argument, built up step by step on the same canvas, with a short
   "here's where we are" beat before moving on.
5. **Real music.** Kevin MacLeod (CC BY) first, instead of the code-made score: see Music.
6. **Finish faster, same final quality.** Check the whole film in motion at low resolution internally (not sent to the owner)
   before the one full render; repair only faulty seconds (`tools/patch.py`). Always deliver a single copy under 400 MB
   next to the full-quality master.
- After publishing: match the dips in the owner's retention graph to the shot and line on screen, and update this file.

## On-screen text — PROPOSED, awaiting the owner's OK
Episode 1 had text only on props (book pages, dial, ruler, map names) and almost no floating text. Proposal: sparing, about one every 20–30 s, 2–4 s on
screen, 1–6 words (quotes a little longer), never over a face, bottom captions zone clear. Four uses only:
1. **Name card** the first time a person matters: name, role and place, dates.
2. **Key date or number**, large and gold.
3. **Translation** beside a Latin, Greek or Hebrew source while it is on screen.
4. **Verdict** when a claim is settled: "Not proven", "Disputed", "Confirmed".
No burned-in subtitles; supply an .srt for YouTube captions instead. Never repeat the narration word for word.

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
