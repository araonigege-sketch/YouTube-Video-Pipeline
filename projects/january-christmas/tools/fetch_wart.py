"""Wikimedia originals listed in wart.tsv (key<TAB>title start) -> media/art2/<key>.jpg + media/art2/wcredits.json. Standard-size thumbnails (w.wiki/GHai), as Wikimedia asks of automated clients. One request at a time, backs off on refusal."""
import re,json,subprocess,io,time,sys
from pathlib import Path
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=Path(__file__).resolve().parents[1]; O=R/'media/art2'; W=json.load(open(R/'media/cand/w.json')); P=O/'wcredits.json'; C=json.loads(P.read_text()) if P.exists() else {}
SZ=((960,1280,1920),(960,1280),(960,)) # a size nobody has asked for before may be refused; the next round asks for the next smaller standard size
R0=int(sys.argv[2]) if len(sys.argv)>2 else 0
gap=float(sys.argv[1]) if len(sys.argv)>1 else 20.0
todo=[l.split('\t') for l in (R/'tools/wart.tsv').read_text().splitlines() if l.strip()]
try:
    U={}; [U.setdefault(u.rstrip('+'),q['a']) for q in json.load(open(R/'build/shots.json')) for u in q['use']]; SRC=''.join(f.read_text() for f in (R/'film').glob('parts/*.js')); [U.setdefault(q[0],-1) for q in todo if f"'{q[0]}'" in SRC or f":{q[0]}'" in SRC]; todo=sorted((q for q in todo if q[0] in U),key=lambda q:U[q[0]]) # only pictures the film uses, in film order
except OSError: pass
for rnd in range(R0,8):
    left=[]; todo=sorted(todo,key=lambda q:q[0] in('p46b','fulln','codth','symdi','symle','tacit'))
    for k,t in todo:
        if k in C and (O/f'{k}.jpg').exists(): continue
        m=[v for n,v in W.items() if v and n.startswith(t)]
        if not m: print('NOMATCH',k,t,flush=True); continue
        v=m[0]; z=max([x for x in SZ[min(rnd,2)] if x<v['w']],default=0); z=3840 if k in ('isasg','code2','cth1','cth2','cth3','tib93') and v['w']>3840 else z; z=z if rnd or z<3840 else z; url=re.sub(r'/\d+px-',f'/{z}px-',v['th']) if z and re.search(r'/\d+px-',v.get('th') or '') else v['u']; 
        if not z: print('SMALL',k,v['w'],flush=True); continue # only the original is big enough, and Wikimedia refuses originals to automated clients: use another picture
        r=subprocess.run(['curl','-sSL','-m','90','-A','youtube-video-pipeline/1.0 (documentary stills; one request at a time)','-D','-','-o',str(O/f'.{k}.tmp'),url],capture_output=True,text=True).stdout
        try: im=Image.open(O/f'.{k}.tmp').convert('RGB'); im.thumbnail((3000,3000),Image.LANCZOS); im.save(O/f'{k}.jpg',quality=93); C[k]=[v['t'],v['by'],v['lic'],v['page']]; P.write_text(json.dumps(C,ensure_ascii=False,indent=0)); print(k,end=' ',flush=True); time.sleep(gap)
        except Exception as e:
            f=O/f'.{k}.tmp'; f.exists() and f.stat().st_size<20000 and (R/'build/refused.txt').write_bytes(f.read_bytes()); left.append((k,t)); w=[x.split(':')[1].strip() for x in r.splitlines() if x.lower().startswith('retry-after')]; s=max(gap,int(w[-1])) if w and w[-1].isdigit() else gap; print(f'[{k} {(re.findall(r"HTTP/\S+ (\d+)",r) or ["?"])[-1]} {s}s]',end=' ',flush=True); time.sleep(s)
        (O/f'.{k}.tmp').unlink(missing_ok=True)
    todo=left
    if not todo: break
print('\nEND left',[k for k,_ in todo],flush=True)
