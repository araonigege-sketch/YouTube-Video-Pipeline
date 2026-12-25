"""Pixabay video candidates (never AI-generated) -> media/cand/v.json + contact sheets build/cs/v*.jpg"""
import json,os,io,subprocess,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; K=os.environ['PIXABAY_API_KEY']
Q='mosque prayer;muslims praying;people praying mosque;mosque interior;minaret;minaret sunset;adhan sunset mosque;kaaba mecca;hajj;medina mosque;quran;quran reading;arabic manuscript;islamic geometric;islamic tiles;prayer beads;ramadan;ramadan lantern;dates ramadan;desert dunes;desert wind sand;desert sunrise;desert storm;camel caravan;camel walking;horse running;horse desert;horses dust;oasis;palm oasis;arabian desert mountains;yemen;oman;oman fort;wadi rum;petra;jordan;syria;damascus;jerusalem dome of the rock;iraq;iran mosque;iran desert;isfahan;persepolis;egypt nile;cairo;cairo mosque;coptic church;church candles;byzantine;istanbul mosque;hagia sophia;istanbul bosphorus;turkey mosque;spain cordoba;alhambra;granada;morocco;morocco medina;marrakech;fes morocco;tunisia;sahara;sahara camel;salt desert;africa market;mali;nigeria;senegal;timbuktu;mud mosque;zanzibar;dhow;sailing boat ocean;sailboat sunset;ocean waves;indian ocean;monsoon rain;harbor boats;port market;spices market;bazaar;gold coins;coins falling;coin macro;scales balance;ledger writing;writing ink;old paper;old book pages;library shelves;sheep flock;sheep herd;india delhi;taj mahal;india temple;ganges;bangladesh;bangladesh river;rice field;rice planting;rice paddy aerial;jungle river;mangrove;forest clearing;indonesia;indonesia mosque;jakarta;java indonesia;sumatra;borneo;malaysia mosque;uzbekistan;samarkand;bukhara;silk road;steppe horses;mongolia;mongolia horse riders;snow steppe;fire battle;burning city;smoke war;torches;candle dark;oil lamp;crowd walking;crowd city aerial;baby family;children running;earth from space;world map;clock gears;sand hourglass;river valley;canyon;ruins;sword;forge blacksmith;boxing;boxing ring;tent desert;campfire desert;stars desert'.split(';')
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
