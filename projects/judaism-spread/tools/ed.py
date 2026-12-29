"""Small text edits to film files: from ed import ed; ed('parts/p5.js',(old,new),...)"""
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'film'
def ed(f,*P):
    s=(R/f).read_text()
    for a,b in P:
        if a not in s: print('MISSING',f,a[:70]);continue
        s=s.replace(a,b)
    (R/f).write_text(s)
