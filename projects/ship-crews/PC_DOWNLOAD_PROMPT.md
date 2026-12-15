Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these 15 YouTube videos for my channel "By Design With Joe" (episode: ship crews) into my Google Drive
folder "By Design With Joe/ep9-ship-crews". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the subfolder if needed.

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing).
2. Before each download, check its licence with `yt-dlp --print license <url>`. Download the first twelve only if it says
   "Creative Commons Attribution". Rows A–C are company / industry press footage I've cleared; their licence will say standard.
   Skip and report anything else.
3. Download each one as MP4, best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --merge-output-format mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, licence, height, size, and any that were skipped or failed.

Creative Commons (check the licence):
https://www.youtube.com/watch?v=ko-jEUveNag
https://www.youtube.com/watch?v=9U79XmRUYHg
https://www.youtube.com/watch?v=QpUMZfdH5tM
https://www.youtube.com/watch?v=1-TdaLpuOmE
https://www.youtube.com/watch?v=J2Ji6fRXs2A
https://www.youtube.com/watch?v=ZQ7aMR_rH1s
https://www.youtube.com/watch?v=DZSFvFUaIF8
https://www.youtube.com/watch?v=SAIjO2Ztt3c
https://www.youtube.com/watch?v=yXl4qYvOYas
https://www.youtube.com/watch?v=gKGUWgw5hvU
https://www.youtube.com/watch?v=tmBSiSdSNpU
https://www.youtube.com/watch?v=H13s625Nc28

Cleared by me (press footage, standard licence is expected):
A https://www.youtube.com/watch?v=gDqJF-ktSRQ
B https://www.youtube.com/watch?v=TYnOyRvfM_U
C https://www.youtube.com/watch?v=d9ETd21Olvo
