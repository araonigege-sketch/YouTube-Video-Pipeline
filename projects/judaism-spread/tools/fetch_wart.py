"""Wikimedia originals listed in wart.tsv (key<TAB>title start) -> media/art2/<key>.jpg + media/art2/wcredits.json. One request at a time, backs off on refusal."""
import re,json,subprocess,io,time
from pathlib import Path
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=Path(__file__).resolve().parents[1]; O=R/'media/art2'; W=json.load(open(R/'media/cand/w.json')); P=O/'wcredits.json'; C=json.loads(P.read_text()) if P.exists() else {}
gap=11.0
todo=[l.split('\t') for l in (R/'tools/wart.tsv').read_text().splitlines() if l.strip()]
for rnd in range(8):
    left=[]
    for k,t in todo:
        if k in C and (O/f'{k}.jpg').exists(): continue
        m=[v for n,v in W.items() if v and n.startswith(t)]
        if not m: print('NOMATCH',k,t,flush=True); continue
        v=m[0]; big=next((s for s in (1920,1280,960) if s<v['w']),0); url=re.sub(r'/\d+px-',f'/{big}px-',v['th']) if big and v.get('th') and re.search(r'/\d+px-',v['th']) else v['u']; r=subprocess.run(['curl','-sSL','-m','90','-A','youtube-video-pipeline/1.0','-D','-','-o',str(O/f'.{k}.tmp'),url],capture_output=True,text=True).stdout
        try: im=Image.open(O/f'.{k}.tmp').convert('RGB'); im.thumbnail((3000,3000),Image.LANCZOS); im.save(O/f'{k}.jpg',quality=93); C[k]=[v['t'],v['by'],v['lic'],v['page']]; P.write_text(json.dumps(C,ensure_ascii=False,indent=0)); print(k,end=' ',flush=True); time.sleep(gap)
        except Exception as e: left.append((k,t)); w=[x.split(':')[1].strip() for x in r.splitlines() if x.lower().startswith('retry-after')]; s=int(w[-1]) if w and w[-1].isdigit() else 5; print(f'[{k} {(re.findall(r"HTTP/\S+ (\d+)",r) or ["?"])[-1]} {s}s]',end=' ',flush=True); time.sleep(s)
        (O/f'.{k}.tmp').unlink(missing_ok=True)
    todo=left
    if not todo: break
print('\nEND left',[k for k,_ in todo],flush=True)
