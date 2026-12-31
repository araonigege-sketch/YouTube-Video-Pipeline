"""Look at chosen Wikimedia candidates: wpeek.py <out.jpg> <title start>... (small thumbnails, one request at a time)"""
import json,sys,re,io,subprocess,time,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; W=json.load(open(R/'media/cand/w.json')); T=R/'media/th/w'; T.mkdir(parents=True,exist_ok=True); I=[]
for a in sys.argv[2:]:
    v=next((v for n,v in W.items() if v and n.startswith(a)),None)
    if not v: print('no',a); continue
    f=T/(hashlib.md5(v['t'].encode()).hexdigest()[:12]+'.jpg')
    for k in range(6):
        if f.exists(): break
        b=subprocess.run(['curl','-sSL','-m','30','-A','youtube-video-pipeline/1.0 (documentary stills; one request at a time)',re.sub(r'/\d+px-','/500px-',v['th'])],capture_output=True).stdout
        try: Image.open(io.BytesIO(b)).load(); f.write_bytes(b); time.sleep(1)
        except Exception: time.sleep(6)
    if f.exists(): I.append((a,Image.open(f).convert('RGB')))
c=Image.new('RGB',(1880,((len(I)+4)//5)*380)); d=ImageDraw.Draw(c)
for n,(a,i) in enumerate(I): i.thumbnail((370,350)); c.paste(i,(n%5*376,n//5*380)); d.text((n%5*376+4,n//5*380+354),a[:60],fill='yellow')
c.save(sys.argv[1])
