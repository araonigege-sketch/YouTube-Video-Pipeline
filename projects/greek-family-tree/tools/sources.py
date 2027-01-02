#!/usr/bin/env python3
"""tools/sources.py : SOURCES.md and DESCRIPTION.txt from the credit files, listing only what the film uses."""
import json,re,os
cl=json.load(open('media/clip/credits.json')); mu=json.load(open('music.json'))['tracks']; mp=json.load(open('tools/mp.json')); use={x.split()[0]:x.split()[1] for x in open('tools/use.tsv') if x.strip()}
# not from a museum's own open-access site: file, author, licence, page
W={k:v for k,v in json.load(open('tools/drive.json')).items()}
def met(s):
    if s in mp: return mp[s]
    j=json.load(open(f'media/met/{s}.json')); return [j['title'],j['artistDisplayName'],j['objectDate'],'The Met '+j['accessionNumber'],'CC0',j['objectURL']]
U=set() # exactly what is on screen
for x in json.load(open('build/shots.json')): U|={re.sub('[°@+].*$','',str(q)) for q in ([x['use']] if isinstance(x['use'],str) else x['use'])}
src=''.join(open(f'film/parts/p{i}.js',encoding='utf8').read() for i in range(1,15)); ids=U|set(re.findall(r"['\"`]([a-z][A-Za-z0-9]+)['\"`]",src))
P={use[k] for k in ids if k in use}; A=sorted(p for p in P if p not in W); B=sorted(p for p in P if p in W); C=sorted(k for k in U if k in cl)
F=sorted({x.split()[1].split('_')[0] for x in open('tools/faces.txt') if x.strip()}-P)
e=lambda s:str(s).replace('|','/').replace('\n',' ')
row=lambda k:f"| {e(met(k)[0])} | {e(met(k)[1])} | {e(met(k)[2])} | {e(met(k)[3])} | {met(k)[4]} | {met(k)[5]} |"
H=['| Work | Artist | Date | Collection | Licence | Page |','|---|---|---|---|---|---|']
o=['# Sources: The Entire Family Tree of Greek Mythology','','No AI-generated pictures, video or music are used. The narration is the channel’s own cloned voice (Olumide, ElevenLabs V4).','','Pictures were cropped, tinted, relit and animated. Pictures under a CC BY-SA licence stay under that licence in their changed form.','','## Museum pictures shown','']+H+[row(k) for k in A]
o+=['','## Vase and sculpture photographs used for the portraits on the family vase','']+H+[row(k) for k in F]
o+=['','## Wikimedia Commons pictures','','| File | Author | Licence | Page |','|---|---|---|---|']+[f'| {W[k][0]} | {W[k][1]} | {W[k][2]} | {W[k][3]} |' for k in B]
o+=['','## Video footage (Pexels Licence)','','| Id | Author | Page |','|---|---|---|']+[f'| {k} | {e(cl[k][1])} | {cl[k][2]} |' for k in C]
o+=['','## Music (Kevin MacLeod, incompetech.com, CC BY 4.0)','']+[f"- {t['title']}: "+', '.join(f'{int(a//60)}:{int(a%60):02d}–{int(b//60)}:{int(b%60):02d}' for a,b in (t['at'] if isinstance(t['at'][0],list) else [t['at']])) for t in mu]
BK=['Hesiod, Theogony','Homer, Iliad and Odyssey','The Homeric Hymn to Demeter','Apollodorus, Library','The Derveni papyrus','The Song of Kumarbi (Hittite)','Plato, Symposium','Herodotus, Histories, Book 2']
o+=['','## Ancient works shown or named','']+['- '+x for x in BK]+['','## Maps and made here','','- Satellite tone: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0','- Elevation: AWS Terrain Tiles (Mapzen/Tilezen and source agencies)','- The family vase, its silhouettes, the painted scenes, the paper chart and the sound effects: drawn or synthesised for this film','- Depth maps and cut-outs used to move the pictures: Depth Anything V2 Small (Apache-2.0), BiRefNet lite (MIT)']
open('SOURCES.md','w').write('\n'.join(o)+'\n')
CC=[f'{W[k][0]}, {W[k][1]} ({W[k][2]})' for k in B if W[k][2].startswith('CC BY')]
CH=json.load(open('chapters.json'))
d=['Perseus was Heracles’ half-brother. He was also his great-grandfather. How? This is the whole family tree of Greek mythology, built one branch at a time on a single painted vase: Chaos, Earth and Sky, the Titans, Zeus and the twelve Olympians, Night and her dark children, the monsters, Prometheus and Pandora, the heroes, Thebes, the house of Atreus, and Troy. And at the very bottom, the names the Greeks added themselves.','','There was never one official version. We follow Hesiod’s Theogony first and say so when the ancient poets disagree.','','CHAPTERS']+[f'{t} {n}' for t,n in CH]
d+=['','ANCIENT WORKS SHOWN OR NAMED']+BK
d+=['','MUSIC','Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, https://creativecommons.org/licenses/by/4.0/',', '.join(f"“{t['title']}”" for t in mu)+'.','','PICTURES AND MAPS','Pictures: public domain and open-access (CC0) works from The Metropolitan Museum of Art and the Cleveland Museum of Art, cropped, tinted and animated.','Wikimedia Commons pictures needing credit: '+'; '.join(CC)+'.','Footage: Pexels. Maps: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0; elevation from AWS Terrain Tiles.','No AI-generated pictures, video or music are used.']
t='\n'.join(d)+'\n'; open('DESCRIPTION.txt','w').write(t); print(len(A),len(B),len(F),len(C),len(mu),'description',len(t),'chars (limit 5000)')
