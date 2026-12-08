Paste everything below the line into the same Claude Code session on your PC (after the footage downloads, or in a new one).

---

Download four publication logos for my channel "Football Telly" into my Google Drive folder
"Football Telly/pilot-footage/logos" (create it). They're shown beside the exact headlines we quote, crediting the source.

For each, use the English Wikipedia file page, take the ORIGINAL file (SVG if it is one; otherwise the largest PNG),
and save it with the name given. Send a descriptive User-Agent (e.g. `football-telly/1.0 (logo for news citation)`),
one request at a time, and wait if Wikipedia answers 429.

| save as | Wikipedia file | note |
|---|---|---|
| sky_sports.svg | the CURRENT Sky Sports logo (2020 onwards), from https://en.wikipedia.org/wiki/Sky_Sports (infobox) | not the 2007 one |
| racing_post.svg | https://en.wikipedia.org/wiki/File:Racing_Post_logo.svg | |
| pokergo.png | https://en.wikipedia.org/wiki/File:PokerGO_logo.png | |
| sunday_times.svg | The Sunday Times masthead/logo, from https://en.wikipedia.org/wiki/The_Sunday_Times (infobox) | not the News UK logo |

If an SVG is available, also save a 2000 px wide PNG render next to it (same name, .png), e.g. with
`pip install cairosvg` then `cairosvg in.svg -o out.png -W 2000`.

When finished, list the files with their sizes and the exact Wikipedia file each came from. Make sure the folder is shared
as "Anyone with the link can view".
