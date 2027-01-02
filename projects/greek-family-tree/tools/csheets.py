"""all Met candidates once, grouped by query, as big sheets build/v<n>.jpg (thumbs cached in media/th)"""
import json,glob,io,subprocess,os,sys
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
os.makedirs('media/th',exist_ok=True);seen=set();L=[]
for f in sorted(glob.glob('media/cand/*.json')):
    k=f.split('/')[-1][:-5]
    if len(sys.argv)>1 and k not in sys.argv[1:]:continue
    for x in json.load(open(f)):
        if x['id'] in seen:continue
        seen.add(x['id']);L.append((k,x))
def g(a):
    k,x=a;p=f"media/th/{x['id']}.jpg"
    if not os.path.exists(p):
        r=subprocess.run(['curl','-sSL','-m','25','-A','youtube-video-pipeline/1.0',x['s'].replace('images.metmuseum','images2.metmuseum').replace(' ','%20')],capture_output=True).stdout
        try:im=Image.open(io.BytesIO(r)).convert('RGB');im.thumbnail((300,300));im.save(p)
        except Exception:pass
with ThreadPoolExecutor(6) as e:list(e.map(g,L))
N=14;c=142;h=168;R=12
for n in range(0,len(L),N*R):
    S=Image.new('RGB',(N*c,R*h));D=ImageDraw.Draw(S)
    for i,(k,x) in enumerate(L[n:n+N*R]):
        X,Y=i%N*c,i//N*h
        try:im=Image.open(f"media/th/{x['id']}.jpg");im.thumbnail((c-4,h-28));S.paste(im,(X,Y))
        except Exception:pass
        D.text((X+1,Y+h-26),f"{x['id']} {k}\n{','.join(t for t in x['tags'] if t not in('Men','Women'))[:22] or x['t'][:22]}",fill='yellow')
    S.save(f'build/v{n//(N*R)}.jpg')
print(len(L),-(-len(L)//(N*R)))
