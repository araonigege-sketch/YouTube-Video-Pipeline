Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these 21 YouTube videos for my channel "By Design With Joe" (episode: European ports) into my Google Drive
folder "By Design With Joe/ep12-carbon-ports". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the subfolder if needed.

1. Make sure yt-dlp and ffmpeg are installed and up to date (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg`
   if missing; `yt-dlp -U` to update).
2. For the first one, check the licence before downloading with `yt-dlp --print license <url>`: download only if it says
   "Creative Commons Attribution". Skip and report anything else. Rows A–N and N1–N6 are company, port and government films and
   short news moments I've cleared; their licence will say standard (or NA).
3. Download each one as MP4, best quality up to 1440p, named by its id:
   `yt-dlp -f "bv*[height<=1440]+ba[ext=m4a]/bv*[height<=1440]+ba/b" --merge-output-format mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time, in this order (no parallel downloads). If one fails, retry once, then move on.
5. When finished, wait until Drive has uploaded everything, then give me a table: id, title, licence, height, size, and any
   that were skipped or failed.

Creative Commons (check the licence):
https://www.youtube.com/watch?v=oxA2vc2KUOs

Cleared by me, company, port and government films (standard licence is expected):
A https://www.youtube.com/watch?v=JU3jKsjVSms
B https://www.youtube.com/watch?v=VgBuoPTp4to
C https://www.youtube.com/watch?v=goY3U2ZMKmU
D https://www.youtube.com/watch?v=d3a8Dsjl09Y
E https://www.youtube.com/watch?v=oJF2ZRAnrQI
F https://www.youtube.com/watch?v=TIaJ4BM5ZXs
G https://www.youtube.com/watch?v=B6edmI3r-Yo
H https://www.youtube.com/watch?v=vDSTyuvQvWg
I https://www.youtube.com/watch?v=sOhnO_BDPFY
J https://www.youtube.com/watch?v=l_E1WqOpUPo
K https://www.youtube.com/watch?v=FoVeseAxEQI
L https://www.youtube.com/watch?v=HUdzt0DM02c
M https://www.youtube.com/watch?v=DuyGVZa8ADw
N https://www.youtube.com/watch?v=b0Hxwmrbpgg

Cleared by me, news (a few seconds of each will be used, framed):
N1 https://www.youtube.com/watch?v=sepaWPEe_CY
N2 https://www.youtube.com/watch?v=OaX3fZ6mnw0
N3 https://www.youtube.com/watch?v=rH1zMfxL3jE
N4 https://www.youtube.com/watch?v=ZaD0DcMSIDk
N5 https://www.youtube.com/watch?v=HcJWHGtqpt8
N6 https://www.youtube.com/watch?v=Y7-d30filLE
