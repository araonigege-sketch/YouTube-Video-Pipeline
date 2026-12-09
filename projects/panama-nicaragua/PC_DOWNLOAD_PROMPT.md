Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these YouTube videos for my channel "By Design With Joe" (episode: Panama vs Nicaragua canal) into my Google Drive
folder "By Design With Joe/ep7-panama-nicaragua". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the subfolder if needed.

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing).
2. Before each download, check its licence with `yt-dlp --print license <url>`. Download only if it says
   "Creative Commons Attribution", except rows A–H below, which I've cleared as US government / Panama Canal Authority footage.
   Skip and report anything else.
3. Download each one as MP4, best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --merge-output-format mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, licence, height, size, and any that were skipped or failed.

Creative Commons (check the licence):
https://www.youtube.com/watch?v=285D9n4dA04
https://www.youtube.com/watch?v=-5JNTIO6Ycw
https://www.youtube.com/watch?v=dg2W56BUja0
https://www.youtube.com/watch?v=pUlQjafJCHY
https://www.youtube.com/watch?v=ehbwaovTblw
https://www.youtube.com/watch?v=KQbxmZucn9Q
https://www.youtube.com/watch?v=VQVXQkPuy_0
https://www.youtube.com/watch?v=mkxtTGygwMk
https://www.youtube.com/watch?v=Hvfc0KGI5Ps
https://www.youtube.com/watch?v=V58j-xIeqDs
https://www.youtube.com/watch?v=6Xyr_wYHZxs
https://www.youtube.com/watch?v=U0WpN1zrvCQ
https://www.youtube.com/watch?v=Agc8Sm67REM
https://www.youtube.com/watch?v=pqAw34U0PwU
https://www.youtube.com/watch?v=X5-bJ7-jMUQ
https://www.youtube.com/watch?v=PqAgAC7e0qg
https://www.youtube.com/watch?v=M_p_v20gf-w
https://www.youtube.com/watch?v=HPRuV020EEo
https://www.youtube.com/watch?v=8MJiNpuOF6o
https://www.youtube.com/watch?v=WKc-vxjaiqY
https://www.youtube.com/watch?v=o-HM11UE8N0
https://www.youtube.com/watch?v=UZ971FEJ1kw
https://www.youtube.com/watch?v=r0Hjwka5hmA
https://www.youtube.com/watch?v=dIFPg-IyPyU
https://www.youtube.com/watch?v=TuKxeE5r8ho
https://www.youtube.com/watch?v=WHVMa5lMeaU
https://www.youtube.com/watch?v=JjuJy7ckeBU
https://www.youtube.com/watch?v=GGB7iV68YAk
https://www.youtube.com/watch?v=B18j6RylcgI
https://www.youtube.com/watch?v=aQWAOLLYYgQ
https://www.youtube.com/watch?v=jtdrmrnGinA
https://www.youtube.com/watch?v=JFjSRhNYKCo
https://www.youtube.com/watch?v=xpXE1dBgWd0

Cleared by me (US National Archives / Panama Canal Authority footage, standard licence is expected):
A https://www.youtube.com/watch?v=Dnfz8e0ij7U
B https://www.youtube.com/watch?v=rA9kPfDM2gs
C https://www.youtube.com/watch?v=M9RWxOaecX8
D https://www.youtube.com/watch?v=iT3G5qmX6EI
E https://www.youtube.com/watch?v=_gcisczyMB8
F https://www.youtube.com/watch?v=Jua1KhO-Awc
G https://www.youtube.com/watch?v=kWrLidIySO8
H https://www.youtube.com/watch?v=7BiUOB1lHCM
