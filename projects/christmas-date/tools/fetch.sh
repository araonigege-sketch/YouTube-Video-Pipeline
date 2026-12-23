#!/bin/bash
# Downloads the public-domain/CC0 art, terrain, fonts and three.js that git does not hold. Needs curl, unzip, npm, python (pillow with JPEG 2000).
set -e; cd "$(dirname "$0")/.."; mkdir -p media/plates film/img film/fonts film/lib build; UA="youtube-video-pipeline/1.0"
get(){ [ -s "$2" ] || curl -sfL -A "$UA" -o "$2" "$1"; }
get https://archive.org/download/bub_gb_M45GAQAAIAAJ/bub_gb_M45GAQAAIAAJ_jp2.zip build/cal.zip
for p in 119 120 122 125 126 131 141 142 144 146 147; do unzip -qoj build/cal.zip "*_0$p.jp2" -d build; python3 -c "from PIL import Image;Image.open('build/bub_gb_M45GAQAAIAAJ_0$p.jp2').convert('L').save('media/plates/$p.png')"; done
C=https://openaccess-cdn.clevelandart.org
get $C/1939.448/1939.448_print.jpg media/plates/nativity.jpg; get $C/1942.152.11.a/1942.152.11.a_print.jpg media/plates/gospel.jpg; get $C/1942.1511/1942.1511_print.jpg film/img/luke.jpg; get $C/1986.180/1986.180_print.jpg build/gem.jpg
python3 -c "from PIL import Image;Image.open('build/gem.jpg').convert('RGB').crop((770,2020,1770,2900)).save('media/plates/gem.png')"
npm i --silent --no-save --prefix build three @fontsource/cinzel @fontsource/im-fell-english @fontsource/im-fell-english-sc
cp build/node_modules/three/build/three.{module,core}.js film/lib/; F=build/node_modules/@fontsource; cp $F/cinzel/files/cinzel-latin-{400,600}-normal.woff2 $F/im-fell-english/files/im-fell-english-latin-400-normal.woff2 $F/im-fell-english-sc/files/im-fell-english-sc-latin-400-normal.woff2 film/fonts/
python3 tools/fetch_terrain.py terrain; python3 tools/fetch_terrain.py terrain_italy 6.5 39.8 16.5 47 8 9; python3 tools/fetch_terrain.py terrain_judea 33 30 37.6 34 9 10
