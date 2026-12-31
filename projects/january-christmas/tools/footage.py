"""Pixabay video candidates (never AI-generated) -> media/cand/v.json + contact sheets build/cs/v*.jpg"""
import json,os,io,subprocess,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; K=os.environ['PIXABAY_API_KEY']
Q='synagogue;torah;menorah;hebrew;rabbi;kotel;jerusalem;israel desert;masada;galilee;tiberias;iraq;babylon;euphrates river;petra;yemen;mosaic floor;roman ruins;roman mosaic;roman forum;colosseum;roman aqueduct;ephesus;antioch;turkey ruins;tunisia;carthage;athens parthenon;alexandria egypt;papyrus;nile river;old book pages;old library;writing quill;ink pen paper;candle book;oil lamp;olive tree;wheat field wind;barley;shepherd sheep;desert wind sand;sand dunes blowing;sand hands;archaeology;digging shovel;garden digging;sea waves ancient;sailing ship;old ship sea;harbor boats;fish market;spice market;restaurant night;restaurant kitchen;waiter restaurant;street flyers;pavement cafe;lagos;nigeria;london bus;london thames;african market;plane landing;airport arrivals;church choir;church stained glass;basilica rome;rome vatican;bishop;baptism;cross candle;bible;monk;ethiopia;lalibela;mosque;quran;muslim prayer;minaret sunset;indonesia;java borobudur;dhow boat;mali;timbuktu;camel;sahara;iran isfahan;istanbul;hagia sophia;morocco;fez;amsterdam;venice;toledo;cordoba;granada alhambra;spain castle;crowd people;crowd crossing;city timelapse;earth night;family dinner;grandparents child;baby hand;children school;old street europe;cobblestone street;vilnius;krakow;warsaw;memorial candle;autumn leaves cemetery;stones memorial;typewriter;newspaper printing;sewing machine;tailor;theatre curtain;abacus;coins stack;calculator;dominoes;mountain summit clouds;rainbow;storm sea;ark;dove;stars milky way;sunrise mountain;stream river mountain;door open light;window light night;apartment windows night;keys old;letter seal wax;rain window;hands holding;village africa children;india cochin;jewish cemetery;prague'.split(';')
def j(q):
  import time
  for n in range(12):
   try: return j1(q)
   except Exception: time.sleep(8)
  return []
def j1(q):
    d=json.loads(subprocess.run(['curl','-sS','-m','25','-A','youtube-video-pipeline/1.0',f'https://pixabay.com/api/videos/?per_page=12&safesearch=true&key={K}&q='+urllib.parse.quote(q)],capture_output=True,text=True).stdout)
    o=[]
    for x in d['hits']:
        v=x['videos']; b=max((y for y in v.values() if y.get('url')),key=lambda y:y['width'])
        if x.get('isAiGenerated') or b['width']<1920: continue
        o.append(dict(id=x['id'],q=q,dur=x['duration'],w=b['width'],h=b['height'],u=v['large']['url'] if v['large'].get('url') else b['url'],th=v['tiny'].get('thumbnail') or v['small'].get('thumbnail'),tags=x['tags'],page=x['pageURL'],user=x['user']))
    return o[:9]
with ThreadPoolExecutor(2) as e: V=[x for l in e.map(j,Q) for x in l]
s=set(); V=[x for x in V if not (x['id'] in s or s.add(x['id']))]; (R/'media/cand/v.json').write_text(json.dumps(V,indent=0))
def t(x):
    try: im=Image.open(io.BytesIO(subprocess.run(['curl','-sSL','-m','25','-A','youtube-video-pipeline/1.0',x['th']],capture_output=True).stdout)).convert('RGB'); im.thumbnail((158,90)); return im
    except Exception: return None
with ThreadPoolExecutor(8) as e: T=list(e.map(t,V))
N=180
for n in range(0,len(V),N):
    S=Image.new('RGB',(1920,-(-len(V[n:n+N])//12)*104),'#111'); d=ImageDraw.Draw(S)
    for i,(x,im) in enumerate(zip(V[n:n+N],T[n:n+N])):
        a,b=i%12*160,i//12*104
        if im: S.paste(im,(a,b))
        d.text((a+2,b+90),f"{x['id']} {x['dur']}s {x['q'][:12]}",fill='yellow')
    S.save(R/f'build/cs/v{n//N}.jpg',quality=80)
print(len(V))
