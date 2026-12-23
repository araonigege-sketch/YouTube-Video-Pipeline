import sys,re,yaml,json
from pathlib import Path
S=Path(__file__).resolve().parent; P=S.parent; sys.path.insert(0,str(P.parent.parent))
from pipeline.words import Words
w=Words.load(P/'words.json'); pg=yaml.safe_load((P/'pages.yaml').read_text())
rows=[]; prev=0.0; err=0
for part in 'abc':
    for ln in open(S/f'shots_{part}.txt'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        c=[x.strip() for x in ln.split(' | ')]; ph,src=c[0],c[1]; o=dict(x.split('=',1) for x in c[2:])
        if src.startswith('P:'): ph=pg[src[2:]]['at']
        try: t=0.0 if ph=='0' else w.T(ph,after=max(0,prev-1))
        except Exception as e: print('NOT FOUND',ph); err+=1; continue
        if t<prev or t-prev>25: print('ORDER?',ph,round(prev,1),'->',round(t,1)); err+=1
        prev=t; rows.append((t,ph,src,o))
rows.append((1360.97,'END','',{}))
if __name__=='__main__':
    Y=0
    for (t,ph,src,o),(t2,*_) in zip(rows,rows[1:]):
        d=t2-t; f='' if src[:2] in('P:',) else ('LONG' if d>4.7 else 'SHORT' if d<1.6 else '')
        Y+=src.startswith('Y:')
        if '-a' in sys.argv or f: print(f'{t:7.1f} {d:4.1f} {f:5} {ph} | {src}')
    print(len(rows)-1,'shots',Y,'owner-clip slots',err,'errors')
