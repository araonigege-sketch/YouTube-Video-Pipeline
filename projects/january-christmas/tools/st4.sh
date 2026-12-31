#!/bin/sh
# st4.sh <outdir> <scale> <list|mid:part[:from:to]> : stills with three browsers side by side
for i in 0 1 2; do timeout ${LIM:-110} node tools/stills.mjs "$1" "$2" "$3" $i 3 & done; wait
