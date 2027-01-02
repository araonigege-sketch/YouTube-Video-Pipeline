"""Script -> vo/raw/partN.in. No direction tags at all (owner, 2027-01-02); only the names in names.json are spelled as they should sound."""
import re,os,json
H=os.path.dirname(os.path.abspath(__file__));P=[x.strip() for x in open(H+'/../script.md').read().split('\n')[1:] if x.strip()];M=json.load(open(H+'/names.json'))
STARTS=[0,10,22,30,37,49,65,74,81,91,98,110,116,127];PARTS=[range(a,b) for a,b in zip(STARTS,STARTS[1:]+[len(P)])]
say=lambda s:re.sub(r'[A-Za-zë]+',lambda m:M.get(m.group(),m.group()),s)
if __name__=='__main__':
    for i,r in enumerate(PARTS,1):
        t='\n\n'.join(say(P[k]) for k in r);open(f'{H}/../vo/raw/part{i}.in','w').write(t);print(i,len(t),t[:50])
