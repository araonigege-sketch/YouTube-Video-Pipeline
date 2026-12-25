#!/bin/bash
# tools/small.sh <name> [MB] : two-pass 1080p copy of renders/<name>.mp4 under the given size (default 385 MB), audio copied from the master (a fresh 192k AAC encode added +3 dB peaks)
cd "$(dirname "$0")/.."; M=renders/$1.mp4; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $M); B=$(python3 -c "print(int((${2:-385}*8e6/$D-262e3)*.985))"); mkdir -p build/p2; echo "video bitrate $B"
X="-c:v libx264 -preset slow -tune film -b:v $B -maxrate 9M -bufsize 18M -g 120 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -passlogfile build/p2/$1"
ffmpeg -nostdin -v error -y -i $M -map 0:v $X -pass 1 -f null /dev/null && ffmpeg -nostdin -v error -stats_period 30 -progress build/p2/progress -y -i $M -map 0:v -map 0:a $X -pass 2 -c:a copy -movflags +faststart renders/$1-under400MB.mp4 && ls -la renders/$1-under400MB.mp4 && echo small done
