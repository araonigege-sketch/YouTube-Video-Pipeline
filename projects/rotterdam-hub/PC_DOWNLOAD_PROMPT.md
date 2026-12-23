Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these 22 YouTube videos for my channel "By Design With Joe" (episode: Rotterdam) into my Google Drive
folder "By Design With Joe/ep10-rotterdam". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the subfolder if needed.

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing).
2. Before each download, check its licence with `yt-dlp --print license <url>`. Download the first fifteen only if it says
   "Creative Commons Attribution". Rows A–G are company films I've cleared; their licence will say standard (or NA).
   Skip and report anything else.
3. Download each one as MP4, best quality up to 1440p, named by its id:
   `yt-dlp -f "bv*[height<=1440]+ba[ext=m4a]/bv*[height<=1440]+ba/b" --merge-output-format mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
   For the two long ones marked (long), use `height<=1080` instead of 1440.
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, wait until Drive has uploaded everything, then give me a table: id, title, licence, height, size, and any
   that were skipped or failed.

Creative Commons (check the licence):
https://www.youtube.com/watch?v=csNCAz2OJiA  (long)
https://www.youtube.com/watch?v=qDwUA7gYpWs  (long)
https://www.youtube.com/watch?v=zgpEdHUUmd8
https://www.youtube.com/watch?v=mn0cA7B9uBg
https://www.youtube.com/watch?v=imS8cU4yvd0
https://www.youtube.com/watch?v=WHNOzMssfGA
https://www.youtube.com/watch?v=S9TRMr1ACK8
https://www.youtube.com/watch?v=1LHf34gRbc8
https://www.youtube.com/watch?v=KBaziA_tTpE
https://www.youtube.com/watch?v=mO-lKk3Lsn4
https://www.youtube.com/watch?v=yU1MYCDVygs
https://www.youtube.com/watch?v=ptLfo8-d-RY
https://www.youtube.com/watch?v=vlsO_LgLe54
https://www.youtube.com/watch?v=UTL97XFGbL4
https://www.youtube.com/watch?v=WANkh3JAPNk

Cleared by me (company films, standard licence is expected):
A https://www.youtube.com/watch?v=u5Ut94mQVto
B https://www.youtube.com/watch?v=qI1MXIsg-KM
C https://www.youtube.com/watch?v=uLf0m3ucV3M
D https://www.youtube.com/watch?v=Tw526rXhF_I
E https://www.youtube.com/watch?v=B_JczjihVxs
F https://www.youtube.com/watch?v=M6qNTKxrCmU
G https://www.youtube.com/watch?v=WJDu8AF3P2A
