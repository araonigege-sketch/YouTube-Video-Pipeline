"""Join the 8 narration parts into one timeline -> film/words.json {off,len,dur,parts:[[w,s,e]..]}."""
import json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]; GAP=.55; off=[]; ln=[]; t=0
for n in range(1,9):
    f=sorted((R/'vo/raw').glob(f'*{n}*.mp3'))
    f=[x for x in f if x.stem.endswith(str(n))] or f
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f[0])]))
    off.append(round(t,3)); ln.append(round(d,3)); t+=d+(GAP if n<8 else 0)
P=[[[x['w'],round(x['s'],3),round(x['e'],3)] for x in json.load(open(R/f'words/{n}.json'))] for n in range(1,9)]
json.dump(dict(off=off,len=ln,dur=round(t+4.2,2),voice=round(t,3),parts=P),open(R/'film/words.json','w')); print(off,ln,t)
