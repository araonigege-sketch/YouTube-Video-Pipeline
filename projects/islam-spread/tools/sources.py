#!/usr/bin/env python3
"""tools/sources.py : SOURCES.md and DESCRIPTION.txt from the credit files, listing only what the film uses."""
import json,re
c=json.load(open('media/art2/credits.json')); w=json.load(open('media/art2/wcredits.json')); [w.pop(k,0) for k in []]; [c.pop(k,0) for k in w]; cl=json.load(open('media/clip/credits.json')); mu=json.load(open('music.json'))['tracks']
src=''.join(open(f,encoding='utf8').read() for f in [f'film/parts/p{i}.js' for i in range(1,15)]+['film/kit.js','film/worlds.js'])
ids=set(re.findall(r"['\"`]([a-z][A-Za-z0-9]+)(?:_[ab])?['\"`]",src)); A=sorted(k for k in ids if k in c); B=sorted(k for k in ids if k in w); C=sorted(k for k in ids if k in cl)
nm=lambda s:re.sub(r'\s+',' ',re.sub(r'(Unknown author)+','Unknown author',s)).replace('~commonswiki','').strip(' .,') or 'see file page'
fx={'bath2':'Wellcome Collection','isaup':'Wellcome Collection','opon2':'Brooklyn Museum'}
for k,v in fx.items():
    if k in w: w[k][1]=v
e=lambda s:str(s).replace('|','/').replace('\n',' ')
o=['# Sources: How Did Islam Spread So Fast?','','No AI-generated pictures, video or music are used. The narration is the channel’s own cloned voice (Olumide, ElevenLabs V4).','','Pictures were cropped, tinted, relit and animated. Pictures under a CC BY-SA licence stay under that licence in their changed form.','','## Museum pictures','','| Id | Picture | Date | Collection | Licence |','|---|---|---|---|---|']
o+=[f'| {k} | {e(c[k][1])} | {e(c[k][2])} | {e(c[k][3])} | {c[k][4]} |' for k in A]
o+=['','## Wikimedia Commons pictures','','| Id | File | Author | Licence | Page |','|---|---|---|---|---|']+[f'| {k} | {e(w[k][0])} | {e(nm(w[k][1]))} | {w[k][2]} | {w[k][3]} |' for k in B]
o+=['','## Video footage (Pexels Licence and Pixabay Content Licence)','','| Id | Author | Page |','|---|---|---|']+[f'| {k} | {e(cl[k][1])} | {cl[k][2]} |' for k in C]
o+=['','## Music (Kevin MacLeod, incompetech.com, CC BY 4.0)','']+[f"- {t['title']}: "+', '.join(f'{int(a//60)}:{int(a%60):02d}–{int(b//60)}:{int(b%60):02d}' for a,b in t['at']) for t in mu]
BK=['PERF 558, a receipt in Greek and Arabic, 25 April 643 (Austrian National Library, Vienna)','Īšōʿyahb III, Liber epistularum, ed. and tr. Rubens Duval, 1904–1905 (letter to Simeon of Rev-Ardashir)','Chronique de Jean, évêque de Nikiou, tr. Hermann Zotenberg, 1883','The Imperial Gazetteer of India, vol. 26, Atlas, 1909 (religions, census of 1901)','Fred M. Donner, Muhammad and the Believers, 2010','Richard W. Bulliet, Conversion to Islam in the Medieval Period, 1979','Richard M. Eaton, The Rise of Islam and the Bengal Frontier, 1204–1760, 1993','Pew Research Center, How the Global Religious Landscape Changed From 2010 to 2020, June 2025']
o+=['','## Documents and books shown or named','']+['- '+x for x in BK]+['','## Maps and made here','','- Satellite tone: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0','- Elevation: AWS Terrain Tiles (Mapzen/Tilezen and source agencies)','- Shadow scenes, charts, timelines, map borders, geometric pattern and sound effects: drawn or synthesised for this film','- Depth maps and cut-outs used to move the pictures: Depth Anything V2 Small (Apache-2.0), BiRefNet lite (MIT)']
open('SOURCES.md','w').write('\n'.join(o)+'\n')
CH=json.load(open('chapters.json')) if __import__('os').path.exists('chapters.json') else []
d=['A century after Muhammad died, Muslim armies ruled from Spain to the edge of India. Most of the people they ruled were not Muslim. We follow two stories that usually get blended into one, the spread of Muslim power and the spread of Muslim belief, from a receipt for sixty-five sheep to the ports of Indonesia.','','CHAPTERS']+[f'{t} {n}' for t,n in CH]
d+=['','SOURCES SHOWN OR NAMED']+BK
d+=['','MUSIC','Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, https://creativecommons.org/licenses/by/4.0/',', '.join(f"“{t['title']}”" for t in mu)+'.','','PICTURES AND MAPS','Pictures: public domain and open-access (CC0) works from The Metropolitan Museum of Art, the Cleveland Museum of Art, the Art Institute of Chicago and other open collections, cropped, tinted and animated.','Wikimedia Commons pictures needing credit: '+'; '.join(f'{nm(w[k][1])} ({w[k][2]})' for k in B if w[k][2].startswith('CC BY'))+'.','Footage: Pexels and Pixabay. Map borders are approximate. Maps: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0; elevation from AWS Terrain Tiles.','No AI-generated pictures, video or music are used.']
t='\n'.join(d)+'\n'; open('DESCRIPTION.txt','w').write(t); print(len(A),len(B),len(C),len(mu),'description',len(t),'chars (limit 5000)')
