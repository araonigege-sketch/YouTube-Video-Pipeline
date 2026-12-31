#!/bin/bash
# drive_get.sh <id>=<name.mp4> ... : owner clips from Drive (link-shared) into media/pd, two at a time
cd "$(dirname "$0")/../media/pd"
printf '%s\n' "$@" | xargs -P 2 -I{} sh -c 'p="{}"; i=${p%%=*}; n=${p#*=}; [ -s "$n" ] || curl -sL -m 280 -o "$n.part" "https://drive.usercontent.google.com/download?id=$i&export=download&confirm=t" && mv "$n.part" "$n"; ffprobe -v error -select_streams v:0 -show_entries stream=width,height,avg_frame_rate:format=duration -of csv=p=0 "$n" | tr "\n" " "; echo "$n"'
