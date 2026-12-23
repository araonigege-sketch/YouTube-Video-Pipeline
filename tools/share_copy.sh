#!/usr/bin/env bash
# The owner's delivery copy: ~210 MB 1080p, 2-pass x264 slow, AAC 192k at -0.6 dB (AAC overshoots: the peak stays under -1 dB), faststart.
#   tools/share_copy.sh projects/<slug>/out/<master>.mp4 projects/<slug>/out/<slug>_share.mp4 [clip.mp4@<master frame> ...]
# Optional patches replace the master's picture from that frame for the clip's length (sound untouched), so a late fix to a
# few shots needs no 80-minute re-render: a rebuilt build/base/sNNN.mp4 at its shot's f0 when no text or drawing is on it,
# else a short range render (a copy of the project with a small `range:`) at range start × 30. Compare a few frames first.
set -euo pipefail
in=$1; out=$2; shift 2; log=$(mktemp -d)/pass
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
kbps=$(python3 -c "print(int(210e6*8/$dur/1000 - 192))")
echo "duration ${dur}s -> video ${kbps}k, $# patch(es)"
src=(-i "$in"); map=(-map 0:v:0); fc=""; prev="[0:v]"; n=0
for p in "$@"; do
  n=$((n + 1)); src+=(-i "${p%@*}")
  fc+="[$n:v]setpts=PTS-STARTPTS+${p##*@}/30/TB[p$n];${prev}[p$n]overlay=eof_action=pass:repeatlast=0:format=yuv420[v$n];"
  prev="[v$n]"
done
[ $n -gt 0 ] && map=(-filter_complex "${fc%;}" -map "[v$n]")
enc=(-c:v libx264 -preset slow -b:v "${kbps}k" -passlogfile "$log")
ffmpeg -nostdin -v error -y "${src[@]}" "${map[@]}" "${enc[@]}" -pass 1 -an -f null /dev/null
ffmpeg -nostdin -v error -y "${src[@]}" "${map[@]}" -map 0:a:0 "${enc[@]}" -pass 2 -af volume=-0.6dB -c:a aac -b:a 192k -movflags +faststart "$out"
ls -la "$out"
