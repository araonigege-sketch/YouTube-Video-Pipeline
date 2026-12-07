Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these YouTube videos for my channel "Mr. Davos" (episode 7: F1 driver) into my Google Drive folder
"Mr. Davos Footage/ep7-f1-driver". Find where Google Drive for desktop syncs on this PC (usually `G:\My Drive`);
create the folders if needed.

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing;
   run `yt-dlp -U` once so it's current).
2. Before each download, check its licence with `yt-dlp --print license <url>`. Download only if it says
   "Creative Commons Attribution". Skip and report anything else.
3. Download each one as MP4, video only (we don't use their sound), best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]/bv*[height<=1080]" -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, licence, height, size, and any that were skipped or failed.
6. Make sure the folder is shared as "Anyone with the link can view" (my editing room fetches the files by link).

Creative Commons Attribution (check the licence)
https://www.youtube.com/watch?v=AyCUXtNwYWU
https://www.youtube.com/watch?v=lZK_0Nz0sYs
https://www.youtube.com/watch?v=isoF2KLy5L4
https://www.youtube.com/watch?v=T569IhunN80
https://www.youtube.com/watch?v=jgd9IkPIeuQ
https://www.youtube.com/watch?v=vrsrEy6v6O0
https://www.youtube.com/watch?v=LB64FXLFORU
https://www.youtube.com/watch?v=2uhsQUhHghs
https://www.youtube.com/watch?v=iOn7r9FSFqo
https://www.youtube.com/watch?v=H8GJ0RZXaZ0
https://www.youtube.com/watch?v=U_uX3b7t_hI
https://www.youtube.com/watch?v=Ta5I9UHUBjM
https://www.youtube.com/watch?v=8JnQydD57zw
