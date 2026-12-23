#!/bin/bash
# tools/check.sh <part> [from] [to] [workers] : stills at 30% and 86% of every shot of a part -> build/sh/p<part>_*.jpg
cd "$(dirname "$0")/.."; P=$1; F=${2:-0}; Z=${3:-999}; W=${4:-2}; PY=/tmp/claude-0/s/573285870143/scratchpad/venv/bin/python; curl -s -o /dev/null localhost:8377/index.html || (cd film && nohup python3 -m http.server 8377 >/dev/null 2>&1 &); sleep .5
rm -rf build/s$P build/sh/p${P}_*; for i in $(seq 0 $((W-1))); do timeout 170 node tools/stills.mjs build/s$P .34 mid:$P:$F:$Z $i $W & done; wait
$PY - $P <<'Y'
import sys,glob; from PIL import Image,ImageDraw
P=sys.argv[1]; fs=sorted(glob.glob(f'build/s{P}/*.jpg')); w,h=420,236
for n in range(0,len(fs),56):
    q=fs[n:n+56]; S=Image.new('RGB',(8*w,-(-len(q)//8)*h)); d=ImageDraw.Draw(S)
    for i,f in enumerate(q): x,y=i%8*w,i//8*h; S.paste(Image.open(f).resize((w,h)),(x,y)); d.rectangle((x,y,x+36,y+13),fill=0); d.text((x+3,y),f[-8:-4],fill='white')
    S.save(f'build/sh/p{P}_{n//56}.jpg',quality=85)
print(len(fs))
Y
