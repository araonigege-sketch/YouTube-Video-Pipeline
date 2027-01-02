cd "$(dirname "$0")/.."; rm -f renders/seg/*.mp4
for r in "1 0 267" "2 268 560" "3 561 800" "4 801 1068"; do set -- $r; MAXR=60M CRF=17 node tools/render.mjs $2 $3 renders/seg/$1.mp4 > build/r$1.log 2>&1 & done; wait; tail -qn1 build/r?.log
