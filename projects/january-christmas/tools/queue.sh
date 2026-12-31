#!/bin/bash
# tools/queue.sh [workers] : renders the segments named in build/queue.txt (one number per line) as they are added; stop it with: touch build/queue.stop
cd "$(dirname "$0")/.."; K=${1:-3}; P=1285; N=51227; touch build/queue.txt; rm -f build/queue.stop
w(){ while [ ! -e build/queue.stop ]; do s=$(flock build/queue.lock bash -c 'x=$(head -1 build/queue.txt); [ -n "$x" ] && sed -i 1d build/queue.txt; echo $x'); [ -z "$s" ] && { sleep 5; continue; }
 a=$((s*P)); b=$((a+P-1)); [ $b -ge $N ] && b=$((N-1)); f=renders/seg/$s; node tools/render.mjs $a $b $f.tmp.mp4 > $f.log 2>&1; grep -q '^done 0' $f.log && mv $f.tmp.mp4 $f.mp4 && echo "seg $s ok $(date +%T)" >> build/queue.log || echo "seg $s FAILED" >> build/queue.log; done; }
for i in $(seq $K); do w & done; wait
