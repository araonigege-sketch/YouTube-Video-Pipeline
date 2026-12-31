"""One-off: give second uses their own clip. Rows: phrase prefix | old source | new source [| options]"""
from pathlib import Path
import sys
S=Path(__file__).parent; M=[l.rstrip('\n').split(' | ') for l in open(sys.argv[1]) if ' | ' in l]
T={p:open(S/f'shots_{p}.txt').read().split('\n') for p in 'abc'}
for m in M:
    hit=[(p,i) for p in 'abc' for i,l in enumerate(T[p]) if (c:=l.split(' | '))[0].startswith(m[0]) and len(c)>1 and c[1]==m[1]]
    if len(hit)!=1: print('??',len(hit),m); continue
    p,i=hit[0]; T[p][i]=' | '.join([T[p][i].split(' | ')[0]]+m[2:])
for p in 'abc': open(S/f'shots_{p}.txt','w').write('\n'.join(T[p]))
