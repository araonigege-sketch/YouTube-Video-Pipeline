#!/bin/bash
# tools/render.sh [workers] [segment numbers...] : renders the film as 1285-frame segments (skips finished ones; name segments to redo them)
cd "$(dirname "$0")/.."; K=${1:-4}; shift; N=$(python3 -c "import json;print(round(json.load(open('film/words.json'))['dur']*30))"); P=1285; M=$(( (N+P-1)/P )); mkdir -p renders/seg; for s in "$@"; do rm -f renders/seg/$s.mp4; done
one(){ s=$1; a=$((s*$3)); b=$((a+$3-1)); [ $b -ge $2 ] && b=$(($2-1)); f=renders/seg/$s; [ -s $f.mp4 ] && exit 0; for try in 1 2; do node tools/render.mjs $a $b $f.tmp.mp4 > $f.log 2>&1; grep -q '^done 0' $f.log && mv $f.tmp.mp4 $f.mp4 && echo "seg $s ok" && exit 0; done; echo "seg $s FAILED"; }; export -f one
seq 0 $((M-1)) | grep -vxE "${SKIP:-x}" | xargs -P $K -I{} bash -c "one {} $N $P"; echo finished $(ls renders/seg/*.mp4 | grep -vc tmp)/$M
