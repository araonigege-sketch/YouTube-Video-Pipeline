#!/usr/bin/env bash
# The owner's delivery copy: ~210 MB 1080p, 2-pass x264 slow, AAC 128k, faststart.
#   tools/share_copy.sh projects/<slug>/out/<master>.mp4 projects/<slug>/out/<slug>_share.mp4
set -euo pipefail
in=$1; out=$2; log=$(mktemp -d)/pass
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
kbps=$(python3 -c "print(int(210e6*8/$dur/1000 - 128))")
echo "duration ${dur}s -> video ${kbps}k"
ffmpeg -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${kbps}k -pass 1 -passlogfile "$log" -an -f null /dev/null
ffmpeg -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${kbps}k -pass 2 -passlogfile "$log" \
  -c:a aac -b:a 128k -movflags +faststart "$out"
ls -la "$out"
