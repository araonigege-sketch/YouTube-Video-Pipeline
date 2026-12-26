Paste everything below the line into the same Claude Code session on your PC. It replaces both earlier lists.

---

My connection is slow today, so please change the YouTube download job for Google Drive folder
"By Design With Joe/ep12-carbon-ports". Let the clip that is downloading now finish, then stop the old list and use only this one:

- Skip any video that is already fully downloaded in the folder. Do not download d3a8Dsjl09Y or oJF2ZRAnrQI: they are no longer needed.
- Maximum 1080p, picture only, no sound. For a whole video:
  `yt-dlp -f "bv*[height<=1080][ext=mp4]/bv*[height<=1080]" --remux-video mp4 -o "<folder>/yt_%(id)s.%(ext)s" <url>`
- Where a time range is given, download only that part, by adding `--download-sections "*START-END"` (seconds). For the video with
  two ranges, use the option twice and name the files `yt_%(id)s_%(section_start)s.%(ext)s`. If a part fails or crawls, download
  the whole video with the command above instead.
- Work in a normal local folder and move each file into the Drive folder only when it is complete.
- One at a time, in this order. If one fails, retry once, then move on. All of these are cleared by me (standard licence is expected).
- Tell me when number 9 has finished uploading, then carry on with the rest.

1. https://www.youtube.com/watch?v=2OGCm36pgv4   105-335
2. https://www.youtube.com/watch?v=HDN0fY5AHCU   whole
3. https://www.youtube.com/watch?v=sOhnO_BDPFY   0-150
4. https://www.youtube.com/watch?v=l_E1WqOpUPo   205-345 and 495-610
5. https://www.youtube.com/watch?v=B6edmI3r-Yo   whole
6. https://www.youtube.com/watch?v=TIaJ4BM5ZXs   whole
7. https://www.youtube.com/watch?v=b0Hxwmrbpgg   0-75
8. https://www.youtube.com/watch?v=OaX3fZ6mnw0   0-60
9. https://www.youtube.com/watch?v=HG4IvMu08ZU   whole
10. https://www.youtube.com/watch?v=rH1zMfxL3jE   60-180
11. https://www.youtube.com/watch?v=sepaWPEe_CY   0-85
12. https://www.youtube.com/watch?v=FoVeseAxEQI   0-100
13. https://www.youtube.com/watch?v=vDSTyuvQvWg   whole
14. https://www.youtube.com/watch?v=HUdzt0DM02c   0-115
15. https://www.youtube.com/watch?v=DuyGVZa8ADw   whole
16. https://www.youtube.com/watch?v=ZaD0DcMSIDk   0-120
17. https://www.youtube.com/watch?v=HcJWHGtqpt8   whole
18. https://www.youtube.com/watch?v=Y7-d30filLE   20-94
