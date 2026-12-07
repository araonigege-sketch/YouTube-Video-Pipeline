Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these YouTube videos for my channel "By Design With Joe" (episode: ship scrapping) into my Google Drive
folder "By Design With Joe/ep6-ship-scrapping". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the subfolder if needed.

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing).
2. Before each download, check its licence with `yt-dlp --print license <url>`. Download only if it says
   "Creative Commons Attribution" (the U.S. Navy videos are also public domain). Skip and report anything else.
3. Download each one as MP4, best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --merge-output-format mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, licence, height, size, and any that were skipped or failed.

Shipbreaking yards (Chattogram, Gadani, Alang):
https://www.youtube.com/watch?v=i_fGpmhLFMA
https://www.youtube.com/watch?v=dusuaWPgm6U
https://www.youtube.com/watch?v=vgX_9SI4a30
https://www.youtube.com/watch?v=nWFQJM0TYtU
https://www.youtube.com/watch?v=QkeQuBvC73c
https://www.youtube.com/watch?v=i5RFiliqoOs
https://www.youtube.com/watch?v=FIoEE9AN7H4
https://www.youtube.com/watch?v=E4h1oRkQdTc

Dry docks:
https://www.youtube.com/watch?v=1fiTzJ5ydaA
https://www.youtube.com/watch?v=jkjM9hRQ89A
https://www.youtube.com/watch?v=wNxdq754B-g
https://www.youtube.com/watch?v=9I10aFoQl3c
https://www.youtube.com/watch?v=Ov59U1ZX0p0
https://www.youtube.com/watch?v=XdkJNHNUXlA
https://www.youtube.com/watch?v=E-psh8vwRv8

Panama Canal, 2016 expansion:
https://www.youtube.com/watch?v=3dmvcy_TgHQ
https://www.youtube.com/watch?v=Hvfc0KGI5Ps
https://www.youtube.com/watch?v=M7I_aHae4tI
https://www.youtube.com/watch?v=VfpGcjPumFo

Ships, engines and steel:
https://www.youtube.com/watch?v=MZkuJ-oRXvA
https://www.youtube.com/watch?v=Eez99ERzxIQ
https://www.youtube.com/watch?v=TsHF2ctiwus
https://www.youtube.com/watch?v=H13s625Nc28
https://www.youtube.com/watch?v=tmBSiSdSNpU
https://www.youtube.com/watch?v=Z7JOzw2H0sg
https://www.youtube.com/watch?v=-jJA9d2kVUg
https://www.youtube.com/watch?v=A9L9O73FJl0
https://www.youtube.com/watch?v=vLKb1Zsm_ak
https://www.youtube.com/watch?v=cP7RPJ-3_ZY
