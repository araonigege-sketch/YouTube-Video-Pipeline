Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these YouTube videos for my channel "Mr. Davos" (episode 6: air traffic controller) into my Google Drive
folder "Mr. Davos Footage/ep6-air-traffic-controller". Find where Google Drive for desktop syncs on this PC (usually
`G:\My Drive`); create the folders if needed.

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing;
   run `yt-dlp -U` once so it's current).
2. Before each download, check its licence with `yt-dlp --print license <url>`. Download only if it says
   "Creative Commons Attribution", except the videos in sections A and B below, which I've cleared (US government
   footage is public domain; the agency videos are used for a few seconds in a frame, with the agency named).
   Skip and report anything else.
3. Download each one as MP4, video only (we don't use their sound), best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]/bv*[height<=1080]" -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, licence, height, size, and any that were skipped or failed.
6. Make sure the folder is shared as "Anyone with the link can view" (my editing room fetches the files by link).

A. Cleared by me: FAA (US government, public domain; standard YouTube licence is expected)
https://www.youtube.com/watch?v=6R5mMb7y9Tg
https://www.youtube.com/watch?v=pnydcWyE7NU
https://www.youtube.com/watch?v=y6g7xCyp8YM
https://www.youtube.com/watch?v=Y8mPq5QwBls
https://www.youtube.com/watch?v=ryr3yp-i8Ys
https://www.youtube.com/watch?v=_uh_wrYPBQg
https://www.youtube.com/watch?v=IZBOzB-zVRg
https://www.youtube.com/watch?v=N7cl04EFgU0
https://www.youtube.com/watch?v=AZUO0iD46yI
https://www.youtube.com/watch?v=arGCG51zZAM
https://www.youtube.com/watch?v=3f1jvnac03I
https://www.youtube.com/watch?v=JcHP54W0w0Q
https://www.youtube.com/watch?v=-HVhc-KYLww
https://www.youtube.com/watch?v=bsULOq_g6o4
https://www.youtube.com/watch?v=mbrV4HBs5To
https://www.youtube.com/watch?v=Em23PYhuwQE
https://www.youtube.com/watch?v=Y5F67k03t5c
https://www.youtube.com/watch?v=hKM66J-QgcY
https://www.youtube.com/watch?v=br-1Z8qb4Wc
https://www.youtube.com/watch?v=THOFe7CnBHE
https://www.youtube.com/watch?v=-aq3CsL6lWo
https://www.youtube.com/watch?v=1O3iGACTfN8
https://www.youtube.com/watch?v=CZ7CM-NhcuU
https://www.youtube.com/watch?v=7uhibcu4GHE
https://www.youtube.com/watch?v=s5_hMrnuphc
https://www.youtube.com/watch?v=7NVixzJIW-E
https://www.youtube.com/watch?v=7E4-SlZKnYM
https://www.youtube.com/watch?v=6k8FUcHKZbU
https://www.youtube.com/watch?v=UrBNbEqJFlQ
https://www.youtube.com/watch?v=1D8-_p4f34I

B. Cleared by me: air navigation agencies' own recruitment films (boxed, agency named)
https://www.youtube.com/watch?v=qC_adpMf8KA
https://www.youtube.com/watch?v=Ox3bm7i_1WI
https://www.youtube.com/watch?v=vpifdzycgV0
https://www.youtube.com/watch?v=5QskA2Mw-dY
https://www.youtube.com/watch?v=LjNwcMn4PbM
https://www.youtube.com/watch?v=9yvawVuap3A

C. Creative Commons (check the licence)
https://www.youtube.com/watch?v=YSc7q7PD9uI
https://www.youtube.com/watch?v=NwebAkMWN8Y
https://www.youtube.com/watch?v=hkTYtV0axX4
https://www.youtube.com/watch?v=DmpDa6x105M
https://www.youtube.com/watch?v=y13qYuIpQrY
https://www.youtube.com/watch?v=jSoe17yj4_E
https://www.youtube.com/watch?v=Z9-yrFHJ12M
https://www.youtube.com/watch?v=Kssp00L-BsU
https://www.youtube.com/watch?v=XYipbjVhht0
https://www.youtube.com/watch?v=1R8AydYE5FM
https://www.youtube.com/watch?v=miP8jkt6qkA
https://www.youtube.com/watch?v=lVwy_K1Hkc0
https://www.youtube.com/watch?v=yi6rJAg_qN4
https://www.youtube.com/watch?v=va7cmkELTtY
https://www.youtube.com/watch?v=ivK6wdNgUmI
