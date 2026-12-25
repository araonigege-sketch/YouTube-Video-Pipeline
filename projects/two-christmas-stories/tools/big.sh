#!/bin/bash
# tools/big.sh "t1,t2,…" : a few frames at 960 px -> build/cs/big.jpg
cd "$(dirname "$0")/.."; rm -rf build/big; node tools/stills.mjs build/big .5 "$1" | grep -v '^{\|avg\|Canvas2D'; /tmp/claude-0/s/573285870143/scratchpad/venv/bin/python - <<'Y'
import glob; from PIL import Image
f=sorted(glob.glob('build/big/*.jpg')); C=2 if len(f)<=4 else 3; w=960 if C==2 else 640; h=w*9//16; S=Image.new('RGB',(C*w,-(-len(f)//C)*h))
for i,p in enumerate(f): S.paste(Image.open(p).resize((w,h)),(i%C*w,i//C*h))
S.save('build/cs/big.jpg',quality=88)
Y
