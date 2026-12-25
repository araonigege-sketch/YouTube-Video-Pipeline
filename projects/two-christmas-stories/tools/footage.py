"""Pixabay video candidates (never AI-generated) -> media/cand/v.json + contact sheets build/cs/v*.jpg"""
import json,os,io,subprocess,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; K=os.environ['PIXABAY_API_KEY']
Q='starry sky desert;star night sky;shooting star;milky way desert;camel desert;camel caravan sunset;desert night;sheep flock;shepherd sheep;sheep hills sunrise;goats israel;donkey;donkey eating hay;ox cow hay;barn hay;hay straw;baby feet;newborn hand;newborn sleeping;candle flame;candles dark;oil lamp;torch fire night;torches;olive trees;olive grove israel;israel hills;judean desert;jerusalem old city;jerusalem western wall;bethlehem;nazareth;galilee;egypt nile;egypt pyramids;egypt desert;palm tree wind;dates palm fruit;temple columns;roman ruins;marble statue;colosseum rome;roman forum;papyrus;writing quill ink;old book pages turning;bible pages;hebrew scroll;torah scroll;quran pages;mosque;islamic pattern;arabic calligraphy;greek ruins turkey;ephesus;wedding rings;wedding dance;wedding guests;wedding candles;nativity scene;christmas tree lights;christmas ornaments;christmas market;christmas choir;advent candle;snow village night;gold coins;incense smoke;myrrh resin;footsteps sand;footsteps road dust;storm clouds;lightning;dawn hills;sunrise mountains;light rays window;stone wall;cave;stable;family tree;tree roots;old tree;wheat field;crowd walking;passport queue;suitcase;world map;clock;sand hourglass;church interior;stained glass;assisi;italy hill town;snow forest night;fire sparks;ink in water;smoke dark'.split(';')
def j(q):
    d=json.loads(subprocess.run(['curl','-sS','-m','25','-A','youtube-video-pipeline/1.0',f'https://pixabay.com/api/videos/?per_page=12&safesearch=true&key={K}&q='+urllib.parse.quote(q)],capture_output=True,text=True).stdout)
    o=[]
    for x in d['hits']:
        v=x['videos']; b=max((y for y in v.values() if y.get('url')),key=lambda y:y['width'])
        if x.get('isAiGenerated') or b['width']<1920: continue
        o.append(dict(id=x['id'],q=q,dur=x['duration'],w=b['width'],h=b['height'],u=v['large']['url'] if v['large'].get('url') else b['url'],th=v['tiny'].get('thumbnail') or v['small'].get('thumbnail'),tags=x['tags'],page=x['pageURL'],user=x['user']))
    return o[:9]
with ThreadPoolExecutor(3) as e: V=[x for l in e.map(j,Q) for x in l]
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
