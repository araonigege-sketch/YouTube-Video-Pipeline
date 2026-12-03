Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these YouTube videos for my channel "By Design With Joe" (episode: container ports) into my Google Drive
folder "By Design With Joe/ep5-container-ports". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the subfolder if needed.

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing).
2. Before each download, check its licence with `yt-dlp --print license <url>`. Download only if it says
   "Creative Commons Attribution", except rows A–D below, which I've cleared as company/government footage.
   Skip and report anything else.
3. Download each one as MP4, best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --merge-output-format mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, licence, height, size, and any that were skipped or failed.

Creative Commons (check the licence):
https://www.youtube.com/watch?v=3xa7kN8MGRg
https://www.youtube.com/watch?v=kRPSq98Zesc
https://www.youtube.com/watch?v=fOmYKVjg8kw
https://www.youtube.com/watch?v=_EtRxZkJDok
https://www.youtube.com/watch?v=ANo6v524iOs
https://www.youtube.com/watch?v=6zuwLVOrkiM
https://www.youtube.com/watch?v=359Uc8JD1gY
https://www.youtube.com/watch?v=4IHHcRHIVvQ
https://www.youtube.com/watch?v=xsATVZWcnaU
https://www.youtube.com/watch?v=p__21zMEUPQ
https://www.youtube.com/watch?v=SOEZwrl43Lo
https://www.youtube.com/watch?v=QwVsPZy-0lY
https://www.youtube.com/watch?v=ys7r4xd1pwM
https://www.youtube.com/watch?v=z5RfvC0e8Io
https://www.youtube.com/watch?v=rrLDODnocVo
https://www.youtube.com/watch?v=6yDhV9ynFEE
https://www.youtube.com/watch?v=QQBcT0FqwFQ
https://www.youtube.com/watch?v=NiVlEZxBC6w
https://www.youtube.com/watch?v=1EIvHUegp4w
https://www.youtube.com/watch?v=ZJKibuwO5c8
https://www.youtube.com/watch?v=gySOIsao8jA
https://www.youtube.com/watch?v=9-2-3bS6_RM
https://www.youtube.com/watch?v=Vf8c1slHwpE
https://www.youtube.com/watch?v=wQbvLga36hI
https://www.youtube.com/watch?v=fzw-St4c5kY
https://www.youtube.com/watch?v=zgpEdHUUmd8
https://www.youtube.com/watch?v=gNU98H2cJIo
https://www.youtube.com/watch?v=b1hmqElS2gE
https://www.youtube.com/watch?v=rcuKON5iFzg
https://www.youtube.com/watch?v=qOyCFhK8KRg

Cleared by me (company press / US government footage, standard licence is expected):
A https://www.youtube.com/watch?v=pBewnay3cjQ
B https://www.youtube.com/watch?v=ID9ksGcj4To
C https://www.youtube.com/watch?v=uIIcQLWoPRc
D https://www.youtube.com/watch?v=eFRuWt6uSYw
