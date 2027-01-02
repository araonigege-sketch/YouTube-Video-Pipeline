#!/usr/bin/env python3
"""tools/srt.py <out.srt> : captions for YouTube from film/words.json, up to 2 lines of 42 characters, broken at punctuation."""
import json,sys,re
W=[x for p in json.load(open('film/words.json'))['parts'] for x in p]; G=[]; g=[]
for i,x in enumerate(W):
    g.append(x); t=' '.join(w[0] for w in g); nx=W[i+1] if i+1<len(W) else None
    end=bool(re.search(r'[.!?][”"’]?$',x[0])); soft=bool(re.search(r'[,;:]$',x[0])) and len(t)>38; long=nx and len(t)+1+len(nx[0])>80; gap=nx and nx[1]-x[2]>.9
    if nx is None or (end and len(t)>22) or soft or long or gap or (end and gap): G.append(g); g=[]
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); o=[]
for i,g in enumerate(G):
    t=' '.join(w[0] for w in g); a=g[0][1]; b=min(max(g[-1][2]+.35,a+1.0),G[i+1][0][1]-.04 if i+1<len(G) else 9e9)
    if len(t)>42:
        c=[m.start() for m in re.finditer(' ',t)]; k=min(c,key=lambda q:abs(q-len(t)/2)-(6 if t[q-1] in ',;:.' else 0)); t=t[:k]+'\n'+t[k+1:]
    o.append(f'{i+1}\n{f(a)} --> {f(b)}\n{t}\n')
open(sys.argv[1],'w',encoding='utf8').write('\n'.join(o)); L=[len(l) for x in o for l in x.split('\n')[2:]]; print(len(o),'captions, longest line',max(L))
