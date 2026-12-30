"""Rijksmuseum public-domain originals -> media/art2/<key>.jpg + lcredits.json. rijks.py key=objectNumber|title ..."""
import json,sys,subprocess,urllib.parse,re
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1]; O=R/'media/art2'; P=O/'lcredits.json'; C=json.loads(P.read_text()); UA='youtube-video-pipeline/1.0'
def J(u,ld=0): return json.loads(subprocess.run(['curl','-g','-sSL','-m','25','-A',UA,*(['-H','Accept: application/ld+json'] if ld else []),u],capture_output=True,text=True).stdout)
for a in sys.argv[1:]:
    k,q=a.split('=',1); f='objectNumber' if q.startswith(('SK-','RP-','BK-','NG-','AK-')) else 'title'
    r=J(f'https://data.rijksmuseum.nl/search/collection?{f}={urllib.parse.quote(q)}'); I=[x['id'] for x in r.get('orderedItems',[])][:4]; print(k,r['partOf']['totalItems'])
    for i in I:
        try:
            a_=J(i,1); s=J(a_['shows'][0]['id'],1); g=J(s['digitally_shown_by'][0]['id'],1); assert 'publicdomain' in json.dumps([a_,s,g]); u=g['access_point'][0]['id'].replace('/full/max/','/full/!3000,3000/')
            t=[x['content'] for x in a_['identified_by'] if x.get('type')=='Name'][-1]; f_=O/f'.{k}.t'; subprocess.run(['curl','-sSL','-m','60','-A',UA,'-o',str(f_),u]); im=Image.open(f_).convert('RGB'); f_.unlink(); im.save(O/f'{k}.jpg',quality=93); C[k]=[t,'Rijksmuseum','Public domain',i]; P.write_text(json.dumps(C,ensure_ascii=False,indent=0)); print(k,t,im.size); break
        except Exception as e: print(k,i,str(e)[:80])
