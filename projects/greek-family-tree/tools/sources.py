#!/usr/bin/env python3
"""tools/sources.py : SOURCES.md and DESCRIPTION.txt from the credit files, listing only what the film uses."""
import json,re
import urllib.parse
c=json.load(open('media/art2/credits.json')); w=json.load(open('media/art2/lcredits.json')); cl=json.load(open('media/clip/credits.json')); mu=json.load(open('music.json'))['tracks']
FIX={'bethgreek':'Israel Government Press Office','milank':'Unknown author','meletius':'Unknown author','betharm3':'Unknown author','gregtomb':'Camillo Rusconi; photograph Rsuessbr','nave':'Wknight94','armwater3':'Jürg Vollmer / Maiakinfo'}
for l in open('media/drive/credits2.txt',encoding='utf8'): # the owner's Drive pictures
    a=[x.strip() for x in l.split(' | ')]
    if len(a)<4: continue
    k=re.sub(r'[-.]|jpg$','',a[0].rsplit('.',1)[0]); w[k]=[urllib.parse.unquote(a[1].split('File:')[-1]).replace('_',' '),FIX.get(k,a[2]),a[3],a[1]]
U=set() # exactly what is on screen
for x in json.load(open('build/shots.json')): U|={re.sub('[°@+].*$','',str(q)) for q in ([x['use']] if isinstance(x['use'],str) else x['use'])}
src=''.join(open(f'film/parts/p{i}.js',encoding='utf8').read() for i in range(1,13))+open('film/hook.js',encoding='utf8').read()+open('film/cal.js',encoding='utf8').read()
ids=U|set(re.findall(r"['\"`]([a-z][A-Za-z0-9]+)['\"`]",src))|({'bull'} if 'bullbull' in U else set()); A=sorted(k for k in ids if k in c and k not in w); B=sorted(k for k in ids if k in w); C=sorted(k for k in ids if k in cl)
nm=lambda s:re.sub(r'\s+',' ',re.sub(r'(Unknown author)+','Unknown author',s)).replace('~commonswiki','').replace(' (User:Rolfmueller)','').replace(' (talk)','').replace('No machine-readable author provided. Moongateclimber assumed (based on copyright claims)','Moongateclimber').strip(' .,') or 'see file page'
fx={'bath2':'Wellcome Collection','isaup':'Wellcome Collection','opon2':'Brooklyn Museum'}
e=lambda s:str(s).replace('|','/').replace('\n',' ')
o=['# Sources: Why Do Some Christians Celebrate Christmas in January?','','No AI-generated pictures, video or music are used. The narration is the channel’s own cloned voice (Olumide, ElevenLabs V4).','','Pictures were cropped, tinted, relit and animated. Pictures under a CC BY-SA licence stay under that licence in their changed form.','','## Museum pictures','','| Id | Picture | Date | Collection | Licence |','|---|---|---|---|---|']
o+=[f'| {k} | {e(c[k][1])} | {e(c[k][2])} | {e(c[k][3])} | {c[k][4]} |' for k in A]
o+=['','## Wikimedia Commons and Library of Congress pictures','','| Id | File | Author | Licence | Page |','|---|---|---|---|---|']+[f'| {k} | {e(w[k][0])} | {e(nm(w[k][1]))} | {w[k][2]} | {w[k][3]} |' for k in B]
o+=['','## Video footage (Pexels Licence and Pixabay Content Licence)','','| Id | Author | Page |','|---|---|---|']+[f'| {k} | {e(cl[k][1])} | {cl[k][2]} |' for k in C]
o+=['','## Music (Kevin MacLeod, incompetech.com, CC BY 4.0)','']+[f"- {t['title']}: "+', '.join(f'{int(a//60)}:{int(a%60):02d}–{int(b//60)}:{int(b%60):02d}' for a,b in t['at']) for t in mu]
BK=['Inter gravissimas, bull of Pope Gregory XIII, 24 February 1582', 'Lunario novo, secondo la nuova riforma, Rome, 1582', 'The Gentleman’s Magazine, January 1753 (the Glastonbury thorn)', 'Pan-Orthodox Congress of Constantinople, 1923 (the Revised Julian calendar)', 'Holy Synod of the Orthodox Church of Ukraine, decision on the calendar, 2023', 'Romans 14:5–6']
o+=['','## Documents and books shown or named','']+['- '+x for x in BK]+['','## Maps and made here','','- Satellite tone: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0','- Elevation: AWS Terrain Tiles (Mapzen/Tilezen and source agencies)','- The calendar machine, charts, timelines, map borders and sound effects: drawn or synthesised for this film','- Depth maps and cut-outs used to move the pictures: Depth Anything V2 Small (Apache-2.0), BiRefNet lite (MIT)']
open('SOURCES.md','w').write('\n'.join(o)+'\n')
def who(k):
    n=re.sub(r'^(User|Creator):|No machine-readable author provided\. | assumed \(based on copyright claims\)| from [A-Z].*$','',nm(w[k][1]))
    if 'Fabien Dany' in n: n='Fabien Dany, www.fabiendany.com'
    return 'photo “'+re.sub(r'\.\w+$','',w[k][0])[:60]+'”' if n=='see file page' else n
CC=list(dict.fromkeys(f'{who(k)} ({w[k][2]})' for k in B if w[k][2].startswith('CC BY')))
CH=json.load(open('chapters.json')) if __import__('os').path.exists('chapters.json') else []
d=['Every winter one church in Bethlehem celebrates Christmas three times: on 25 December, 7 January and 19 January. Did somebody get the date wrong? We open up the calendar itself: Julius Caesar’s eleven-minute mistake, the pope who deleted ten days, the hawthorn tree that refused to switch, Russia’s October Revolution in November, a third calendar almost nobody mentions, Egypt and Ethiopia’s thirteen months, and the Armenian feast that follows a different idea altogether.','','CHAPTERS']+[f'{t} {n}' for t,n in CH]
d+=['','SOURCES SHOWN OR NAMED']+BK+['','BIBLE','Scripture quotations are from the Berean Standard Bible (BSB), which is in the public domain.']
d+=['','MUSIC','Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, https://creativecommons.org/licenses/by/4.0/',', '.join(f"“{t['title']}”" for t in mu)+'.','','PICTURES AND MAPS','Pictures: public domain and open-access (CC0) works from The Metropolitan Museum of Art, the Cleveland Museum of Art, the Art Institute of Chicago and other open collections, cropped, tinted and animated.','Wikimedia Commons pictures needing credit: '+'; '.join(CC)+'.','Footage: Pexels and Pixabay. Map borders are approximate. Maps: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0; elevation from AWS Terrain Tiles.','No AI-generated pictures, video or music are used.']
t='\n'.join(d)+'\n'; open('DESCRIPTION.txt','w').write(t); print(len(A),len(B),len(C),len(mu),'description',len(t),'chars (limit 5000)')
