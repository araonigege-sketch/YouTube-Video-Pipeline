Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these 24 YouTube videos for my channel "By Design With Joe" (episode: China's ports) into my Google Drive
folder "By Design With Joe/ep11-port-empire". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the subfolder if needed.

1. Make sure yt-dlp and ffmpeg are installed and up to date (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg`
   if missing; `yt-dlp -U` to update).
2. For the first five, check the licence before downloading with `yt-dlp --print license <url>`: download only if it says
   "Creative Commons Attribution". Skip and report anything else. Rows A–N and N1–N5 are company films and short news
   moments I've cleared; their licence will say standard (or NA).
3. Download each one as MP4, best quality up to 1440p, named by its id:
   `yt-dlp -f "bv*[height<=1440]+ba[ext=m4a]/bv*[height<=1440]+ba/b" --merge-output-format mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
   For N1 only (an 88-minute hearing), take just three minutes: add `--download-sections "*1000-1180" --force-keyframes-at-cuts`.
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, wait until Drive has uploaded everything, then give me a table: id, title, licence, height, size, and any
   that were skipped or failed.

Creative Commons (check the licence):
https://www.youtube.com/watch?v=YCj5prVcxfQ
https://www.youtube.com/watch?v=GFlXs9i2OKo
https://www.youtube.com/watch?v=EugeYL-oVKA
https://www.youtube.com/watch?v=2xI8GSWzh-g
https://www.youtube.com/watch?v=7vHaI7x-L3M

Cleared by me, company and port films (standard licence is expected):
A https://www.youtube.com/watch?v=vdmzR1OmQgY
B https://www.youtube.com/watch?v=1B-kqKslQXY
C https://www.youtube.com/watch?v=OR5Q_eAxIlg
D https://www.youtube.com/watch?v=qEJkHRdidO4
E https://www.youtube.com/watch?v=Hx1gmPGKiPE
F https://www.youtube.com/watch?v=HXf7iw8Lbcg
G https://www.youtube.com/watch?v=x-G6cEuFDJM
H https://www.youtube.com/watch?v=vFJK-Y7VKr8
I https://www.youtube.com/watch?v=hBuO0zyiy0U
J https://www.youtube.com/watch?v=Di7NQrZ4zs4
K https://www.youtube.com/watch?v=LiX4cg98rXU
L https://www.youtube.com/watch?v=9bYdnv1BvjQ
M https://www.youtube.com/watch?v=F4o3zlGKTFw
N https://www.youtube.com/watch?v=GSpILkVBKkA

Cleared by me, news and public hearings (a few seconds of each will be used, framed):
N1 https://www.youtube.com/watch?v=TXsvwUPWOzs   (section 1000–1180 seconds only)
N2 https://www.youtube.com/watch?v=25dFB6DB_kU
N3 https://www.youtube.com/watch?v=2HWM0qVtwMc
N4 https://www.youtube.com/watch?v=N5NwE-joZAg
N5 https://www.youtube.com/watch?v=DJWdffS9YWQ
