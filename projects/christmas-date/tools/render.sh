#!/bin/bash
# tools/render.sh <workers> : renders the film in parallel parts, joins them, adds audio/mix.wav
cd "$(dirname "$0")/.."; N=2862; K=${1:-3}; P=$(( (N+K-1)/K )); 
for i in $(seq 0 $((K-1))); do a=$((i*P)); b=$((a+P-1)); [ $b -ge $N ] && b=$((N-1)); node tools/render.mjs $a $b renders/part$i.mp4 > renders/part$i.log 2>&1 & done; wait; grep -L '^done 0' renders/part*.log | grep . && { echo 'a part failed'; exit 1; }
for i in $(seq 0 $((K-1))); do echo "file 'part$i.mp4'"; done > renders/parts.txt
ffmpeg -v error -y -f concat -safe 0 -i renders/parts.txt -i audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart renders/christmas-date-test-v1.mp4 && ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,nb_frames -of csv renders/christmas-date-test-v1.mp4
