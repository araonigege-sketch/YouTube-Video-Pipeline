"""Pixabay video candidates (never AI-generated) -> media/cand/v.json + contact sheets build/cs/v*.jpg"""
import json,os,io,subprocess,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; K=os.environ['PIXABAY_API_KEY']
Q='campfire close;bonfire sparks night;fire flames black background;oil lamp flame;diya lamp;candle flame dark;ganges river;varanasi;india temple;hindu ceremony;sunrise river mist;pottery clay hands;wet clay;sand wind;desert dunes sunset;turkey landscape hills;starry sky timelapse;milky way timelapse;australia coast aerial;australia outback;red desert australia;ocean waves cliff;great ocean road;stream water stones;eel;nigeria;africa market;yoruba;palm tree nuts;drum africa;egypt pyramid;nile river;desert egypt temple;jerusalem;western wall;torah;mosque interior;quran reading;kaaba;japan shrine;torii gate;fushimi inari;buddhist monk;buddha statue;incense smoke;iran;yazd;archaeology excavation;brush dirt;cave entrance;cave interior;moonrise;clouds timelapse;sunrise timelapse;smoke black background;ink water;london street;christmas ornament star;flowers grave;cemetery;library books;old book pages;writing brush calligraphy;elderly hands;footprints sand'.split(';')
def j(q):
    d=json.loads(subprocess.run(['curl','-sS','-m','25','-A','youtube-video-pipeline/1.0',f'https://pixabay.com/api/videos/?per_page=12&safesearch=true&key={K}&q='+urllib.parse.quote(q)],capture_output=True,text=True).stdout)
    o=[]
    for x in d['hits']:
        v=x['videos']; b=max((y for y in v.values() if y.get('url')),key=lambda y:y['width'])
        if x.get('isAiGenerated') or b['width']<1920: continue
        o.append(dict(id=x['id'],q=q,dur=x['duration'],w=b['width'],h=b['height'],u=v['large']['url'] if v['large'].get('url') else b['url'],th=v['tiny'].get('thumbnail') or v['small'].get('thumbnail'),tags=x['tags'],page=x['pageURL'],user=x['user']))
    return o[:9]
with ThreadPoolExecutor(4) as e: V=[x for l in e.map(j,Q) for x in l]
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
