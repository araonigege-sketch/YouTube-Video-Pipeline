"""Contact sheets of the Wikipedia candidates by article key -> build/cs/q<n>.jpg + build/cs/q.txt (index -> file). wsheet.py <shard> <of>"""
import json,sys,io,subprocess,time
from pathlib import Path
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; W=json.load(open(R/'media/cand/w.json')); T=R/'media/th/w'; T.mkdir(parents=True,exist_ok=True)
L=[v for v in W.values() if v and v['w']>=1000 and v['h']>=640 and v['mime'].startswith('image') and v.get('th')]; L.sort(key=lambda v:v['k'])
import hashlib; fn=lambda v:T/(hashlib.md5(v['t'].encode()).hexdigest()[:12]+'.jpg')
if sys.argv[1]=='get':
    for v in L:
        f=fn(v)
        if f.exists(): continue
        import re; u=re.sub(r'/\d+px-','/250px-',v['th'])
        for k in range(5):
            r=subprocess.run(['curl','-sSL','-m','30','-A','youtube-video-pipeline/1.0','-D','-','-o',str(f)+'.p',u],capture_output=True,text=True).stdout
            c=re.findall(r'HTTP/\S+ (\d+)',r)
            if c and c[-1]=='200': Path(str(f)+'.p').rename(f); break
            w=[x.split(':')[1].strip() for x in r.splitlines() if x.lower().startswith('retry-after')]; time.sleep(int(w[-1]) if w and w[-1].isdigit() else 3)
        time.sleep(.12)
    print('END')
else:
    L=[v for v in L if fn(v).exists()]; o=[]
    for n in range(0,len(L),150):
        S=Image.new('RGB',(1920,-(-len(L[n:n+150])//12)*132),'#111'); d=ImageDraw.Draw(S)
        for i,v in enumerate(L[n:n+150]):
            im=Image.open(fn(v)).convert('RGB'); im.thumbnail((158,118)); S.paste(im,(i%12*160,i//12*132)); d.text((i%12*160+2,i//12*132+119),f"{n+i} {v['k']}",fill='yellow'); o.append(f"{n+i}\t{v['k']}\t{v['t']}\t{v['w']}x{v['h']}\t{v['lic']}")
        S.save(R/f'build/cs/q{n//150}.jpg',quality=80)
    (R/'build/cs/q.txt').write_text('\n'.join(o)); print(len(L))
