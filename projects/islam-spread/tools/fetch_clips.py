"""Pixabay files one by one, waiting whenever the server asks (retry-after). fetch_clips.py th|mp4"""
import json,subprocess,sys,time,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]; V=json.load(open(R/'media/cand/v.json')); m=sys.argv[1]
if m=='th':
    Q='nativity;christmas;advent;wedding;hebrew;torah;quran;mosque;islamic;arabic;bible pages;old book;gold coins;incense;storm;dawn;sunrise;light rays;cave;tree roots;old tree;wheat;snow;assisi;italy;church;stained;footsteps;greek;crowd;clock;sand hour;smoke;fire sparks;ink;family;stable'.split(';'); T=R/'media/th/v'; T.mkdir(parents=True,exist_ok=True); L=[(x['th'],T/f"{x['id']}.jpg") for q in Q for x in [v for v in V if v['q'].startswith(q)][:7]]
else:
    T=R/'media/clip'; T.mkdir(exist_ok=True); D={str(v['id']):v for v in V}; ids=[l.split()[1] for l in open(R/'tools/clips.tsv') if l.strip()]; L=[(D[i]['u'],T/f'{i}.mp4') for i in ids if i in D]
for u,f in L:
    if f.exists(): continue
    for k in range(6):
        r=subprocess.run(['curl','-sSL','-m','200','-A','youtube-video-pipeline/1.0','-D','-','-o',str(f)+'.part',u],capture_output=True,text=True).stdout; c=re.findall(r'HTTP/\S+ (\d+)',r)[-1]
        if c=='200': Path(str(f)+'.part').rename(f); break
        w=int((re.findall(r'retry-after: (\d+)',r,re.I) or [60])[-1])+5; print(c,'wait',w,flush=True); time.sleep(w)
    time.sleep(.5)
print('done',len(L),flush=True)
