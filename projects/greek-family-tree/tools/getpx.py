"""download the chosen Pexels clips, four at a time -> media/clip/<id>.mp4"""
import json,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('media/cand/px.json'));T=Path('media/clip');T.mkdir(exist_ok=True)
def g(i):
    f=T/f'{i}.mp4'
    if f.exists():return
    r=subprocess.run(['curl','-sSL','-f','-m','100','-A','youtube-video-pipeline/1.0','-o',str(f)+'.part',D[i[1:]]['u']])
    if r.returncode==0:Path(str(f)+'.part').rename(f)
    else:print('FAIL',i,flush=True)
L=[l.split()[1] for l in open('tools/clips.tsv') if l.strip()]
list(ThreadPoolExecutor(4).map(g,L));print('done',sum((T/f'{i}.mp4').exists() for i in L),'of',len(L))
