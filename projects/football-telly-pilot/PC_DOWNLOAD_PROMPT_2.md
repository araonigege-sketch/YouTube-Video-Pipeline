Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download more club footage for my channel "Football Telly" (pilot: The Gambler Who Outsmarted Football) into my
Google Drive folder "Football Telly/pilot-footage" (the same folder as last time). Find where Google Drive for desktop
syncs on this PC (usually `G:\My Drive`).

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if
   missing) and run `yt-dlp -U` once so it's current.
2. Every video below is from the Official Brighton & Hove Albion FC channel. I've cleared them: a few seconds each,
   under commentary, with the source named. A standard YouTube licence is expected; download them anyway. Before each
   download, check with `yt-dlp --print channel <url>` that the channel is "Official Brighton & Hove Albion FC", and
   skip (and report) any that isn't.
3. Download each as video only (we don't use their sound), the HIGHEST quality available up to 4K (we cut people out
   of single frames, so resolution matters), named by its id:
   `yt-dlp -f "bv*[height<=2160]" -o "<folder>/yt_%(id)s.%(ext)s" <url>`
   (webm is fine; don't re-encode.)
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, height, size, and any that failed. Make sure the folder is still shared
   as "Anyone with the link can view".

https://www.youtube.com/watch?v=015fUVGPRLw
https://www.youtube.com/watch?v=pTp10ifVbS4
https://www.youtube.com/watch?v=iBn7OTFRiBM
https://www.youtube.com/watch?v=uAJEkPH98qM
https://www.youtube.com/watch?v=VNmwKMueD0k
https://www.youtube.com/watch?v=dYP9BVPDMtg
https://www.youtube.com/watch?v=OHze9yOnnZg
