"""Footage by need: tools/need.txt (clip key(s)<TAB>query|query...) -> media/cand/v.json (Pixabay, no AI, never used in an earlier episode) + labelled sheets build/cs/n*.jpg. need.py [first line] [last line]"""
import json,os,io,subprocess,urllib.parse,glob,sys,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; K=os.environ['PIXABAY_API_KEY']; O=set()
for f in glob.glob(str(R.parent/'*/tools/clips.tsv')):
    if R.name not in f: O|={l.split()[1] for l in open(f) if len(l.split())>1}
L=[l.rstrip('\n').split('\t') for l in open(R/'tools/need.txt') if '\t' in l]; a,b=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,len(L)); L=L[a:b]
P=R/'media/cand/v.json'; V={str(x['id']):x for x in (json.loads(P.read_text()) if P.exists() else [])}
def q1(q):
    for n in range(6):
        try: d=json.loads(subprocess.run(['curl','-sS','-m','25','-A','youtube-video-pipeline/1.0',f'https://pixabay.com/api/videos/?per_page=40&safesearch=true&key={K}&q='+urllib.parse.quote(q)],capture_output=True,text=True).stdout); break
        except Exception: time.sleep(8)
    else: return []
    o=[]
    for x in d['hits']:
        v=x['videos']; g=max((y for y in v.values() if y.get('url')),key=lambda y:y['width'])
        if x.get('isAiGenerated') or g['width']<1920 or str(x['id']) in O or x['duration']<5 or ' ai' in ' '+x['tags'].lower().replace(',',' ') : continue
        o.append(dict(id=x['id'],q=q,dur=x['duration'],w=g['width'],h=g['height'],u=v['large']['url'] if v['large'].get('url') else g['url'],th=v['tiny'].get('thumbnail') or v['small'].get('thumbnail'),tags=x['tags'],page=x['pageURL'],user=x['user']))
    return o
def need(l):
    s=set(); o=[]
    qs=l[1].split('|'); r=[q1(q) for q in qs]
    for i in range(12):
        for c in r:
            if i<len(c) and c[i]['id'] not in s: s.add(c[i]['id']); o.append(c[i])
    return o[:12]
with ThreadPoolExecutor(3) as e: N=list(e.map(need,L))
for o in N:
    for x in o: V[str(x['id'])]=x
(R/f'media/cand/vv_{a}.json').write_text(json.dumps([x for o in N for x in o],indent=0)); T=R/'media/th/v'; T.mkdir(parents=True,exist_ok=True)
def t(x):
    f=T/f"{x['id']}.jpg"
    if not f.exists():
        r=subprocess.run(['curl','-sSL','-f','-m','20','-A','youtube-video-pipeline/1.0',x['th']],capture_output=True)
        if r.returncode: return
        f.write_bytes(r.stdout)
U={x['id']:x for o in N for x in o}
with ThreadPoolExecutor(6) as e: list(e.map(t,U.values()))
(R/'build/cs').mkdir(exist_ok=True)
for n in range(0,len(L),13):
    q=list(zip(L,N))[n:n+13]; S=Image.new('RGB',(1956,len(q)*112),'#111'); d=ImageDraw.Draw(S)
    for i,(l,o) in enumerate(q):
        d.text((2,i*112),l[0][:60]+'  <'+l[1][:40]+'>',fill='#7fd')
        for j,x in enumerate(o):
            try: im=Image.open(T/f"{x['id']}.jpg").convert('RGB'); im.thumbnail((160,86)); S.paste(im,(j*163,i*112+12))
            except Exception: pass
            d.text((j*163+2,i*112+99),f"{x['id']} {x['dur']}s",fill='yellow')
    S.save(R/f'build/cs/n{(a+n)//13}.jpg',quality=84)
print(len(L),'needs',len(U),'clips; empty',[l[0] for l,o in zip(L,N) if len(o)<2])
