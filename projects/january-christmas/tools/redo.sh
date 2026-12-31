#!/bin/bash
# tools/redo.sh <first> <last> : re-renders the key-frame groups that hold film frames first..last (one segment) and splices them in; frame count checked
cd "$(dirname "$0")/.."; F=$1; P=1285; s=$((F/P)); k=$((F%P)); q=$((k+$2-F)); [ $q -ge $P ] && q=$((P-1)); f=renders/seg/$s.mp4; T=build/mend/$F-$2; rm -rf $T; mkdir -p $T
read a b < <(ffprobe -v error -select_streams v -show_entries packet=flags,pts_time -of csv=p=0 $f | sort -t, -k1 -n | awk -F, -v k=$k -v q=$q '{if($2~/K/){if(NR-1<=k)a=NR-1;else if(NR-1>q&&!b)b=NR-1}}END{print a, b?b:NR}')
n=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $f)
MAXR=${MAXR:-60M} node tools/render.mjs $((s*P+a)) $((s*P+b-1)) $T/new.mp4 > $T/log 2>&1
c="ffmpeg -nostdin -v error -y"; : > $T/l.txt
[ $a -gt 0 ] && $c -i $f -map 0:v -c copy -frames:v $a $T/p0.mp4 && echo "file 'p0.mp4'" >> $T/l.txt
echo "file 'new.mp4'" >> $T/l.txt
if [ $b -lt $n ]; then L=$b; $c -i $f -map 0:v -c copy -f segment -segment_frames $L -reset_timestamps 1 $T/t%d.mp4; echo "file 't1.mp4'" >> $T/l.txt; fi
$c -f concat -safe 0 -i $T/l.txt -c copy $T/seg.mp4
m=$(ffmpeg -nostdin -v error -i $T/seg.mp4 -f framemd5 - | grep -vc '^#'); if [ "$m" = "$n" ]; then mv $T/seg.mp4 $f; rm -f $T/*.mp4; echo "redone $F-$2 in segment $s: frames $a..$((b-1)) ($m)"; else echo "NOT redone $F-$2: $m of $n"; fi
