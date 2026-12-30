"""Library of Congress masters -> media/art2/<key>.jpg + lcredits.json. fetch_loc.py key=pk ... One at a time."""
import json,sys,subprocess,time
from pathlib import Path
from PIL import Image,ImageOps
Image.MAX_IMAGE_PIXELS=None
R=Path(__file__).resolve().parents[1]; O=R/'media/art2'; D=json.load(open(R/'media/cand/loc.json')); P=O/'lcredits.json'; C=json.loads(P.read_text()) if P.exists() else {}
for a in sys.argv[1:]:
    k,i=a.split('='); d=D[i]; b=d['u'].rsplit('r.jpg',1)[0]; f=O/f'.{k}.tif'
    for u in (b.replace('/service/','/master/')+'u.tif',b+'v.jpg'):
        r=subprocess.run(['curl','-sSL','-f','-m','100','-A','youtube-video-pipeline/1.0 (documentary stills; one request at a time)','-o',str(f),u]).returncode
        try:
            im=Image.open(f); sz=im.size; im=im.convert('I') if im.mode.startswith('I') else im
            if im.mode=='I': im=im.point(lambda v:v/256)
            im=ImageOps.autocontrast(im.convert('L'),cutoff=(1,1)).convert('RGB') if im.mode in('I','L') else im.convert('RGB'); im.thumbnail((int(__import__('os').environ.get('MAX',3000)),)*2,Image.LANCZOS); im.save(O/f'{k}.jpg',quality=93); C[k]=[d['t'],d.get('by') or '','Public domain (Library of Congress)',d['page']]; P.write_text(json.dumps(C,ensure_ascii=False,indent=0)); print(k,sz,im.size,flush=True); break
        except Exception as e: print(k,r,str(e)[:80],flush=True)
    f.unlink(missing_ok=True); time.sleep(1)
