"""Pixabay video candidates (never AI-generated) -> media/cand/v.json + contact sheets build/cs/v*.jpg"""
import json,os,io,subprocess,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; K=os.environ['PIXABAY_API_KEY']
Q='varanasi;ganges aarti;ganges boat;diya lamp;oil lamp flame;oil lamp india;lighting candle;candle lit from candle;candle blown out;candles many;incense temple;incense china;chinese temple;china village;china mountains mist;joss paper;red lanterns;buddha statue;buddhist monk;buddhist monks walking;prayer wheel;tibet monastery;thailand temple;bodh gaya;hindu temple;sadhu;sanskrit;jain temple;india train crowd;india street;sari fabric;clothes hanging wind;laundry line;cloth wind;fire flame dark;fire zoroastrian;iran mountains;narrow bridge fog;suspension bridge fog;bridge abyss;mountain ridge walk;tower scales;justice scales;gavel;courtroom;counting money;rich man luxury;old man poor;volunteer helping elderly;hands holding elderly;nurse old patient;cemetery;cemetery fog;cemetery flowers;funeral;graveyard autumn;war cemetery;grave candle;menorah;torah;synagogue;jerusalem old city;western wall;judean desert;dead sea;qumran;church resurrection;church interior light;church candles;easter;stained glass;cross sunrise;mosque interior;quran;hands praying;fingerprint;dna;seed sprout;sprout timelapse;wheat grain;lagos;nigeria;africa village;africa dance mask;african drums;west africa market;baobab;road africa dusk;walking home dusk;baby grandfather;grandmother grandchild;newborn baby hand;family album;old photographs;photo frame;empty chair;empty room;rocking chair;window rain;widow;old couple;old woman window;sleeping man;dream clouds;bed night;city timelapse night;city construction timelapse;crane skyscraper;tokyo crossing;strangers street;futuristic train;drone sky;earth space night;galaxy;stars rotating;milky way;classroom children;school children spain;kids drawing;spain town;puppet;puppet theatre;theatre curtain;mouse;alligator;crocodile;lion;hippopotamus;feather falling;feather;reeds wind;reeds sunset;nile;nile boat;egypt temple;egypt tomb;desert ruins;clay hands;pottery;pouring water;water jug;water drop;dust light beam;dark cave light;cave entrance;tunnel light;digging soil;archaeology;shovel earth;camera flash;snow plain russia;birch forest winter;campfire winter;mammoth;fox snow;deer antler;deer forest;galilee;israel hills;ocean madagascar;fishing boat africa;fishermen pulling net;outrigger;village beach children;ambulance;hospital corridor;operating room;ecg monitor;cpr;defibrillator;hospital bed;brain;mri scan;neurons;headphones ear;library books;research desk;laptop data;paper stack;scientist;typewriter;pen writing;notebook writing;painting artist;musician violin;bridge building;newspaper press;greek ruins;greek temple;garden philosophers;olive tree;statue greek;bamboo forest;footprints sand;footsteps beach;crossroads;path forest;door opening light;open door;sunrise mountains;sunset silhouette person;people walking crowd;faces people;holding hands;hugging;tears;clock ticking;hourglass;book pages turning;wales village;wales mountains;sheep wales;tea table two cups;child bubble;kite;river flowing;waves shore;leaves falling;tree seasons;snow falling window;light through trees;smoke dark;embers;lightning storm;moon clouds;birds flying sunset;butterfly;cocoon butterfly;wheel turning;water wheel;potter wheel;ferris wheel'.split(';')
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
