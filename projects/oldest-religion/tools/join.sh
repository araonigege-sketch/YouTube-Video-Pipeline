#!/bin/bash
# tools/join.sh <name> : joins the segments and adds audio/mix.wav
cd "$(dirname "$0")/.."; ls renders/seg/*.mp4 | grep -v tmp | sort -t/ -k3 -n | sed "s#renders/#file '#;s#\$#'#" > renders/parts.txt; ffmpeg -v error -y -f concat -safe 0 -i renders/parts.txt -i audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart renders/$1.mp4 && ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,nb_frames -of csv renders/$1.mp4
