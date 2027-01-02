"""tools/fresh.py : pictures and clips in this film that earlier Belief Files episodes already used (same museum or stock id). Aim: none, or a handful at most.
Run it on the wish list before fetching, and again after the shots are built (node tools/shots.mjs)."""
import json,glob,os
HERE=os.path.basename(os.getcwd()); EP=['christmas-date','oldest-religion','two-christmas-stories','islam-spread','life-after-death','judaism-spread','christianity-rome']  # add each new episode here
def ids(p):
    o={}
    for f in('art','clips'):
        q=f'../{p}/tools/{f}.tsv'
        if os.path.exists(q):
            for l in open(q):
                c=l.split()
                if len(c)>1 and c[0][0]!='#': o[c[0]]=(f,c[1])
    return o
def used(p):
    q=f'../{p}/build/shots.json'
    if not os.path.exists(q): return None
    return {str(u).rstrip('°').split('@')[0] for s in json.load(open(q)) for u in (s.get('use') or [])}
me=ids(HERE); U=used(HERE); seen={}
for p in EP:
    if p==HERE: continue
    for k,v in ids(p).items(): seen.setdefault(v,p)
M=[(k,v[1],seen[v]) for k,v in me.items() if v in seen and (U is None or k in U)]
print(len(M),'of',len([k for k in me if U is None or k in U]),'repeat an earlier episode'); [print(' ',k,i,'<-',p) for k,i,p in sorted(M)]
