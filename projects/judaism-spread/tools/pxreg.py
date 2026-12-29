"""Pexels clips returned by the vidIQ search in this session's log -> media/cand/px.json + build/sh/px_N.jpg (preview sheet). pxreg.py <log.jsonl>"""
import re,sys,json,io,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1];P=R/'media/cand/px.json';D=json.loads(P.read_text()) if P.exists() else {}
t=open(sys.argv[1],encoding='utf8').read()
for u,s,w,h,page,mp,pv in re.findall(r'\d\. ([^\\\n]{1,60}?) \((\d+)s, (\d+)×(\d+)\) — \[Pexels source\]\((https://www\.pexels\.com/video/[^)]+)\) · \[MP4\]\((https://videos\.pexels\.com[^)]+)\) · \[Preview\]\((https://images\.pexels\.com[^)]+)\)',t):
    i=re.search(r'-(\d+)/$',page).group(1)
    if i not in D:D[i]=dict(user=u,dur=int(s),page=page,u=mp,th=pv.replace('h=630&w=1200','h=180&w=320'),n=len(D))
P.write_text(json.dumps(D,indent=0,ensure_ascii=False));T=R/'media/th/px';T.mkdir(parents=True,exist_ok=True)
def g(i):
    f=T/f'{i}.jpg'
    if not f.exists():
        try:Image.open(io.BytesIO(subprocess.run(['curl','-sSL','-m','25','-A','youtube-video-pipeline/1.0',D[i]['th']],capture_output=True).stdout)).convert('RGB').save(f)
        except Exception:return
list(ThreadPoolExecutor(6).map(g,D));K=sorted(D,key=lambda i:D[i].get('n',0));C=8
for p in range(0,len(K),72):
    S=Image.new('RGB',(1920,-(-len(K[p:p+72])//C)*150),'#111');d=ImageDraw.Draw(S)
    for j,i in enumerate(K[p:p+72]):
        f=T/f'{i}.jpg'
        if f.exists():im=Image.open(f);im.thumbnail((236,133));S.paste(im,(j%C*240,j//C*150))
        d.text((j%C*240+2,j//C*150+135),f"{i} {D[i]['dur']}s {D[i]['page'].split('/')[-2][:22]}",fill='yellow')
    S.save(R/f'build/sh/px_{p//72}.jpg',quality=84)
print(len(D))
