#!/usr/bin/env python3
"""tools/sources.py : SOURCES.md and DESCRIPTION.txt from the credit files, listing only what the film uses."""
import json,re
c=json.load(open('media/art2/credits.json')); w={}; cl=json.load(open('media/clip/credits.json')); mu=json.load(open('music.json'))['tracks']
src=''.join(open(f,encoding='utf8').read() for f in [f'film/parts/p{i}.js' for i in range(1,12)]+['film/parts/common.js','film/kit.js','film/worlds.js','film/index.html'])
ids=set(re.findall(r"['\"`]([a-z][a-z0-9]+)(?:_[ab])?['\"`]",src)); A=sorted(k for k in ids if k in c); B=sorted(k for k in ids if k in w); C=sorted(k for k in ids if k in cl)
nm=lambda s:re.sub(r'\s+',' ',re.sub(r'(Unknown author)+','Unknown author',s)).replace('~commonswiki','').strip(' .,') or 'see file page'
fx={'bath2':'Wellcome Collection','isaup':'Wellcome Collection','opon2':'Brooklyn Museum'}
for k,v in fx.items():
    if k in w: w[k][1]=v
e=lambda s:str(s).replace('|','/').replace('\n',' ')
o=['# Sources: Why Do Matthew and Luke Tell Different Christmas Stories?','','No AI-generated pictures, video or music are used. The narration is the channel’s own cloned voice (Olumide, ElevenLabs V4).','','Pictures were cropped, tinted, relit and animated. Pictures under a CC BY-SA licence stay under that licence in their changed form.','','## Museum pictures','','| Id | Picture | Date | Collection | Licence |','|---|---|---|---|---|']
o+=[f'| {k} | {e(c[k][1])} | {e(c[k][2])} | {e(c[k][3])} | {c[k][4]} |' for k in A]
o+=['','## Video footage (Pixabay Content Licence)','','| Id | Author | Page |','|---|---|---|']+[f'| {k} | {e(cl[k][1])} | {cl[k][2]} |' for k in C]
o+=['','## Music (Kevin MacLeod, incompetech.com, CC BY 4.0)','']+[f"- {t['title']}: "+', '.join(f'{int(a//60)}:{int(a%60):02d}–{int(b//60)}:{int(b%60):02d}' for a,b in t['at']) for t in mu]
BK=['The New Testament in the Original Greek, Westcott and Hort, 1881 (Matthew 1, Luke 1, 2, 10 and 22)','The Old Testament in Greek according to the Septuagint, H. B. Swete, vol. 3, 1894 (Isaiah 7)','Biblia Hebraica, Rudolf Kittel, 1906 (Isaiah 7)','The Works of Flavius Josephus, tr. William Whiston (Jewish Antiquities 18)','Eusebius, Church History 1.7, tr. A. C. McGiffert, 1890 (Julius Africanus on the two family trees)','Adolf Deissmann, Light from the Ancient East, tr. L. R. M. Strachan (the AD 104 census order from Egypt and the Priene calendar inscription)']
NLT='Scripture quotations are taken from the Holy Bible, New Living Translation, copyright © 1996, 2004, 2015 by Tyndale House Foundation. Used by permission of Tyndale House Publishers, Carol Stream, Illinois 60188. All rights reserved.'
o+=['','## Books shown on screen (public-domain scans, archive.org)','']+['- '+x for x in BK]+['','## Bible text','',NLT,'','## Maps and made here','','- Satellite tone: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0','- Elevation: AWS Terrain Tiles (Mapzen/Tilezen and source agencies)','- Manger, shadow scenes, family tree, timelines, geometric pattern and sound effects: drawn or synthesised for this film','- Depth maps and cut-outs used to move the pictures: Depth Anything V2 Small (Apache-2.0), BiRefNet lite (MIT)']
open('SOURCES.md','w').write('\n'.join(o)+'\n')
CH=json.load(open('chapters.json')) if __import__('os').path.exists('chapters.json') else []
d=['Herod died in 4 BC. The census of Quirinius was in AD 6. The New Testament links the birth of Jesus to both. We take Matthew and Luke apart, read each one on its own, and look at the journeys, the family trees, the stable that nobody mentions, and what each writer is telling us about Jesus.','','CHAPTERS']+[f'{t} {n}' for t,n in CH]
d+=['','BIBLE TEXT',NLT,'','BOOKS SHOWN']+BK
d+=['','MUSIC','Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, https://creativecommons.org/licenses/by/4.0/',', '.join(f"“{t['title']}”" for t in mu)+'.','','PICTURES AND MAPS','Pictures: public domain and open-access (CC0) works from The Metropolitan Museum of Art, the Cleveland Museum of Art, the Art Institute of Chicago and other open collections, cropped, tinted and animated.','Footage: Pixabay. Maps: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data 2016), CC BY 4.0; elevation from AWS Terrain Tiles.','No AI-generated pictures, video or music are used.']
t='\n'.join(d)+'\n'; open('DESCRIPTION.txt','w').write(t); print(len(A),len(B),len(C),len(mu),'description',len(t),'chars (limit 5000)')
