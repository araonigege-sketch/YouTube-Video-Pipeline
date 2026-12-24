#!/usr/bin/env python3
"""tools/sources.py : SOURCES.md and DESCRIPTION.txt from the credit files, listing only what the film uses."""
import json,re
c=json.load(open('media/art2/credits.json')); w=json.load(open('media/art2/wcredits.json')); cl=json.load(open('media/clip/credits.json')); mu=json.load(open('music.json'))['tracks']
src=''.join(open(f,encoding='utf8').read() for f in [f'film/parts/p{i}.js' for i in range(1,9)]+['film/parts/common.js','film/kit.js','film/worlds.js','film/index.html'])
ids=set(re.findall(r"['\"`]([a-z][a-z0-9]+)(?:_[ab])?['\"`]",src)); A=sorted(k for k in ids if k in c); B=sorted(k for k in ids if k in w); C=sorted(k for k in ids if k in cl)
nm=lambda s:re.sub(r'\s+',' ',re.sub(r'(Unknown author)+','Unknown author',s)).replace('~commonswiki','').strip(' .,') or 'see file page'
fx={'bath2':'Wellcome Collection','isaup':'Wellcome Collection','opon2':'Brooklyn Museum'}
for k,v in fx.items():
    if k in w: w[k][1]=v
e=lambda s:str(s).replace('|','/').replace('\n',' ')
o=['# Sources: What Is the Oldest Religion in the World?','','No AI-generated pictures, video or music are used. The narration is the channel’s own cloned voice (Olumide, ElevenLabs V4).','','Pictures were cropped, tinted, relit and animated. Pictures under a CC BY-SA licence stay under that licence in their changed form.','','## Museum pictures','','| Id | Picture | Date | Collection | Licence |','|---|---|---|---|---|']
o+=[f'| {k} | {e(c[k][1])} | {e(c[k][2])} | {e(c[k][3])} | {c[k][4]} |' for k in A]
o+=['','## Wikimedia Commons pictures','','| Id | File | Author | Licence |','|---|---|---|---|']+[f'| {k} | [{e(w[k][0])}]({w[k][3].replace("(","%28").replace(")","%29")}) | {e(nm(w[k][1]))} | {w[k][2]} |' for k in B]
o+=['','## Video footage (Pixabay Content Licence)','','| Id | Author | Page |','|---|---|---|']+[f'| {k} | {e(cl[k][1])} | {cl[k][2]} |' for k in C]
o+=['','## Music (Kevin MacLeod, incompetech.com, CC BY 4.0)','']+[f"- {t['title']}: "+', '.join(f'{int(a//60)}:{int(a%60):02d}–{int(b//60)}:{int(b%60):02d}' for a,b in t['at']) for t in mu]
o+=['','## Document','','- UNESCO, *Masterpieces of the Oral and Intangible Heritage of Humanity: Proclamations 2001, 2003 and 2005*, page 46, “The Tradition of Vedic Chanting”: https://ich.unesco.org/doc/src/00010-EN.pdf (short extract shown as a quotation; the page’s photograph is blurred out)','','## Maps and made here','','- Satellite tone: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0','- Elevation: AWS Terrain Tiles (Mapzen/Tilezen and source agencies)','- Cuneiform, odù marks, figures, earth layers, day clock and sound effects: drawn or synthesised for this film','- Depth maps and cut-outs used to move the pictures: Depth Anything V2 Small (Apache-2.0), BiRefNet lite (MIT)']
open('SOURCES.md','w').write('\n'.join(o)+'\n')
CH=json.load(open('chapters.json')) if __import__('os').path.exists('chapters.json') else []
by={}
for k in B:
    if w[k][2].startswith('CC BY'): by.setdefault(w[k][2],set()).add(re.sub(r'^(John Hawks).*',r'\1 et al.',nm(w[k][1])))
d=['How old is religion? We start with the answer everyone gives, test it, then keep digging: through the Indus Valley, the first named author in history, stone pillars older than farming villages, and a cave where someone was buried with care about a hundred thousand years ago.','','CHAPTERS']+[f'{t} {n}' for t,n in CH]
d+=['','MUSIC','Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, https://creativecommons.org/licenses/by/4.0/',', '.join(f"“{t['title']}”" for t in mu)+'.','','PICTURES (Wikimedia Commons; cropped, tinted and animated)']+[f'{l}: '+', '.join(sorted(v,key=str.lower))+'.' for l,v in sorted(by.items())]
d+=['Pictures under a CC BY-SA licence stay under that licence in their changed form. Licences: https://creativecommons.org/licenses/','Other pictures: public domain and open-access (CC0) collections, including The Metropolitan Museum of Art and the Cleveland Museum of Art.','Document shown: UNESCO, “Masterpieces of the Oral and Intangible Heritage of Humanity” (2001, 2003, 2005), p. 46: https://ich.unesco.org/doc/src/00010-EN.pdf','Footage: Pixabay. Maps: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0; elevation from AWS Terrain Tiles.']
t='\n'.join(d)+'\n'; open('DESCRIPTION.txt','w').write(t); print(len(A),len(B),len(C),len(mu),'description',len(t),'chars (limit 5000)')
