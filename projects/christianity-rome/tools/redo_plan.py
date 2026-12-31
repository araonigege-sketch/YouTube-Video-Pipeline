"""tools/redo_plan.py <before.json> <after.json> [keys to leave for later] : frames whose text changed, as one line per segment "seg first last first last ..." (gaps under 8 s are joined) -> build/redo_plan.txt"""
import json,sys
A,B=(json.load(open(f)) for f in sys.argv[1:3]);skip=set(sys.argv[3:]);P=1285;N=round(json.load(open('film/words.json'))['dur']*30)
T=lambda S:{(json.dumps(t,sort_keys=True)):t for s in S for t in s.get('tx') or []}
a,b=T(A),T(B);F=set()
for k,t in list(a.items())+list(b.items()):
    if (k in a and k in b) and t.get('kind') in('quote','num'): continue
    F|=set(range(max(0,int((t['t0']-.2)*30)),min(N,int((t['t1']+1)*30))))
for s in B:
    if s['use'] and s['use'][0].split('@')[0] in skip: F-=set(range(int(s['a']*30)-15,int(s['b']*30)+15))
out={}
for f in sorted(F):
    q=out.setdefault(f//P,[])
    if q and f-q[-1][1]<=240: q[-1][1]=f
    else: q.append([f,f])
tot=sum(e-s+1 for q in out.values() for s,e in q)
open('build/redo_plan.txt','w').write(''.join(f"{k} "+' '.join(f'{s} {e}' for s,e in q)+'\n' for k,q in out.items()));print(len(F),'frames needed,',tot,'to draw in',len(out),'segments,',sum(map(len,out.values())),'pieces')
