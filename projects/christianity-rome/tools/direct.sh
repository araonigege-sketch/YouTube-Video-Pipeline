#!/bin/bash
# tools/direct.sh <name> [MB] : the under-400 MB copy straight from the segments and audio/mix.wav, no big master in between (saves 2-3 GB and a step); same settings as small.sh
cd "$(dirname "$0")/.."; ls renders/seg/*.mp4 | grep -v tmp | sort -t/ -k3 -n | sed "s#renders/#file '#;s#\$#'#" > renders/parts.txt; mkdir -p build/p2; O=renders/$1-under400MB.mp4
D=$(python3 -c "import json;print(json.load(open('film/words.json'))['dur'])"); B=$(python3 -c "print(int((${2:-385}*8e6/$D-262e3)*.985))"); echo "video bitrate $B"
ffmpeg -nostdin -v error -y -i audio/mix.wav -c:a aac -b:a 256k build/p2/audio.m4a
X="-c:v libx264 -preset slow -tune film -b:v $B -maxrate 9M -bufsize 18M -g 120 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -passlogfile build/p2/$1"; I="-f concat -safe 0 -i renders/parts.txt"
ffmpeg -nostdin -v error -stats_period 30 -progress build/p2/progress1 -y $I -map 0:v $X -pass 1 -f null /dev/null && ffmpeg -nostdin -v error -stats_period 30 -progress build/p2/progress -y $I -i build/p2/audio.m4a -map 0:v -map 1:a $X -pass 2 -c:a copy -shortest -movflags +faststart $O && ls -la $O && echo small done
