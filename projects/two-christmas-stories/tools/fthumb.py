"""Missing footage thumbnails, gently -> contact sheets build/cs/w*.jpg (only the ones that came back)"""
import json,io,subprocess; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; V=json.load(open(R/'media/cand/v.json')); T=R/'media/th/v'; T.mkdir(parents=True,exist_ok=True)
Q='old book;bible pages;hebrew;torah;quran;mosque;islamic;arabic;greek;ephes;wedding;nativity;christmas;advent;gold coins;incense;footsteps;storm;dawn;sunrise;light rays;stone wall;cave;stable;family;tree roots;old tree;wheat;crowd;suitcase;passport;world map;clock;sand hour;church;stained;assisi;italy;snow;fire sparks;ink;smoke'.split(';'); V=[x for x in V if any(x['q'].startswith(q) for q in Q)]
def t(x):
    f=T/f"{x['id']}.jpg"
    if not f.exists():
        import time; time.sleep(.8)
        r=subprocess.run(['curl','-sSL','-f','-m','15','-A','youtube-video-pipeline/1.0',x['th']],capture_output=True)
        if r.returncode: return r.stderr.decode()[-60:]
        f.write_bytes(r.stdout)
    try: im=Image.open(f).convert('RGB'); im.thumbnail((158,90)); return im
    except Exception as e: f.unlink(); return repr(e)[:60]
with ThreadPoolExecutor(1) as e: I=list(e.map(t,V))
bad=[i for i in I if isinstance(i,str)]; print(len(V),'bad',len(bad),bad[:2]); L=[(x,i) for x,i in zip(V,I) if not isinstance(i,str)]
for n in range(0,len(L),180):
    q=L[n:n+180]; S=Image.new('RGB',(1920,-(-len(q)//12)*104),'#111'); d=ImageDraw.Draw(S)
    for i,(x,im) in enumerate(q): S.paste(im,(i%12*160,i//12*104)); d.text((i%12*160+2,i//12*104+90),f"{x['id']} {x['dur']}s {x['q'][:12]}",fill='yellow')
    S.save(R/f'build/cs/w{n//180}.jpg',quality=80)
