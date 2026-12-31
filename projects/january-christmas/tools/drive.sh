#!/bin/sh
# drive.sh name=id ... : the owner's pictures from the Drive folder -> media/drive, copied to media/art2
cd "$(dirname "$0")/.."; for a in "$@"; do n=${a%%=*}; [ -s media/drive/$n ] || curl -sSL -A 'youtube-video-pipeline/1.0' -o media/drive/$n "https://drive.usercontent.google.com/download?id=${a#*=}&export=download&confirm=t"; case $n in *.jpg) cp media/drive/$n media/art2/$(echo ${n%.jpg}|tr -d -).jpg;; esac; done
