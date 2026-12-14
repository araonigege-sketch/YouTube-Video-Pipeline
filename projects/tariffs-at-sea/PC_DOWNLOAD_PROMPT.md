Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these 5 YouTube videos for my channel "By Design With Joe" (episode: tariffs at sea) into my Google Drive
folder "By Design With Joe/ep8-tariffs-at-sea". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the subfolder if needed.

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing).
2. Before each download, check its licence with `yt-dlp --print license <url>`. Download only if it says
   "Creative Commons Attribution", except row A, which I've cleared as Port of Los Angeles press footage.
   Skip and report anything else.
3. Download each one as MP4, best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --merge-output-format mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
   For row A, download only the first 4 minutes by adding `--download-sections "*00:00-04:00"`.
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, licence, height, size, and any that were skipped or failed.

Creative Commons (check the licence):
https://www.youtube.com/watch?v=sNd4nTmhjmg
https://www.youtube.com/watch?v=wc5cvCABlAQ
https://www.youtube.com/watch?v=3I38QyTR4fc
https://www.youtube.com/watch?v=t6VGQ5Au460

Cleared by me (Port of Los Angeles press footage, standard licence is expected):
A https://www.youtube.com/watch?v=AhFlsiZhvX0
