#!/bin/bash
# tools/mend.sh <frame> [last frame] : re-renders only the key-frame groups around one film frame, or a span inside one segment, and splices it into its segment (checks the frame count)
cd "$(dirname "$0")/.."; F=$1; P=1285; s=$((F/P)); k=$((F%P)); G=${2:-$F}; e=$((G%P)); [ $((G/P)) = $s ] || { echo "span crosses a segment"; exit 1; }; f=renders/seg/$s.mp4; T=build/mend/$F; mkdir -p $T
read a b < <(ffprobe -v error -select_streams v -show_entries packet=flags,pts_time -of csv=p=0 $f | sort -t, -k1 -n | awk -F, -v k=$k -v e=$e '{if($2~/K/){if(NR-1<=k)a=NR-1;else if(!b&&NR-1>e)b=NR-1}}END{print a, b?b:NR}')
n=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $f); echo "segment $s: frames $a..$((b-1)) of $n"
MAXR=${MAXR:-60M} node tools/render.mjs $((s*P+a)) $((s*P+b-1)) $T/new.mp4 | tail -1
L=$a; [ $b -lt $n ] && L=$a,$b; [ $a = 0 ] && L=$b; ffmpeg -v error -y -i $f -map 0:v -c copy -f segment -segment_frames $L -reset_timestamps 1 $T/p%d.mp4
i=1; [ $a = 0 ] && i=0; mv $T/new.mp4 $T/p$i.mp4; ls $T/p*.mp4 | sort -V | sed "s#.*/#file '#;s#\$#'#" > $T/l.txt; ffmpeg -v error -y -f concat -safe 0 -i $T/l.txt -c copy $T/seg.mp4
m=$(ffmpeg -v error -i $T/seg.mp4 -f framemd5 - | grep -vc '^#'); [ $m = $n ] && cp $f $T/old.mp4 && mv $T/seg.mp4 $f && echo "mended $F ($m frames)" || echo "NOT mended: $m of $n"
