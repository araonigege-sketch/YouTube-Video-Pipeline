"""First, middle and last frame of every placed shot, straight from the source with its crop and speed: sheets <folder>/fl_N.jpg.
Needs no render, so flaws are found before the clips are built. Shots already seen are skipped (--all: every shot; --own: only owner clips).
  python tools/first_last.py projects/<slug> <folder> [--own] [--all]"""
import yaml,json,subprocess,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from channels.by_design_with_joe.compose import plan_shots, played_speed
from pipeline.words import Words
P=Path(sys.argv[1]); L=Path(sys.argv[2]); L.mkdir(parents=True,exist_ok=True)
E=yaml.safe_load((P/'edit.yaml').read_text()); S=plan_shots(E,Words.load(P/'words.json'),30,P)
D=L/'fl'; D.mkdir(exist_ok=True); seen=set((L/'fl_seen.txt').read_text().split('\n')) if (L/'fl_seen.txt').exists() and '--all' not in sys.argv else set()
J=[]
for i,s in enumerate(S):
    src=str(s.get('src','')); f=P/'media'/src
    if not src or not f.exists(): continue
    if '--own' in sys.argv and not src.startswith('pd/'): continue
    n=(s['f1']-s['f0'])/30; sp=played_speed(P,s,30); a=float(s.get('from',0)); key=f"{src}|{a}|{n:.2f}|{s.get('crop')}|{sp:.2f}"
    if key in seen: continue
    J.append((i,s,f,a,n*sp,key))
def cut(j):
    i,s,f,a,d,key=j; o=D/f'{i:03d}.jpg'
    c=s.get('crop'); cr=f"crop=iw*{c[2]}:ih*{c[3]}:iw*{c[0]}:ih*{c[1]}," if c else ''
    ims=[]
    for k,t in enumerate((a+.02,a+d/2,a+d-.05)):
        q=D/f'{i:03d}_{k}.jpg'; subprocess.run(['ffmpeg','-v','error','-y','-threads','1','-ss',f'{t:.3f}','-i',str(f),'-frames:v','1','-vf',f"{cr}scale=400:226",'-q:v','4',str(q)]); ims.append(str(q))
    t=f"{s['f0']/30:.1f} {s['at'][:32] if isinstance(s['at'],str) else s['at']}".replace("'","").replace(":","")
    subprocess.run(['convert','+append',*ims,'-gravity','NorthWest','-pointsize','20','-fill','yellow','-undercolor','black','-annotate','+2+2',f"{t} {Path(str(f)).name[3:10]}@{a:.1f}",str(o)]); [Path(x).unlink(missing_ok=True) for x in ims]; return o
with ThreadPoolExecutor(3) as ex: O=[x for x in ex.map(cut,J) if x.exists()]
for f in L.glob('fl_[0-9]*.jpg'): f.unlink()
for k in range(0,len(O),32): subprocess.run(['montage',*map(str,O[k:k+32]),'-tile','2x','-geometry','+3+3','-quality','80',str(L/f'fl_{k//32}.jpg')])
(L/'fl_seen.txt').write_text('\n'.join(seen|{j[5] for j in J})); print(len(O),'shots',len(list(L.glob('fl_[0-9]*.jpg'))),'sheets')
