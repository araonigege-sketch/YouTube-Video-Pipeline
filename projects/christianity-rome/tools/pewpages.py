"""Pages of the Pew report (9 June 2025) as documents: media/art2 -> film/art/pw_<page>.jpg at 230 dpi, and the boxes of the quoted words. pewpages.py <pdf> page:'phrase' ..."""
import sys,re,subprocess,tempfile,html
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1]; pdf=sys.argv[1]; D=230
for a in sys.argv[2:]:
    pg,_,ph=a.partition(':'); o=R/f'film/art/pw{pg}'; 
    if not o.with_suffix('.jpg').exists():
        subprocess.run(['pdftoppm','-r',str(D),'-f',pg,'-l',pg,'-jpeg','-singlefile',pdf,str(o)],check=True)
    im=Image.open(o.with_suffix('.jpg')); print(pg,im.size)
    if ph:
        t=subprocess.run(['pdftotext','-bbox','-f',pg,'-l',pg,pdf,'-'],capture_output=True,text=True).stdout; W=[(html.unescape(m[4]),*[float(x)*D/72 for x in m.groups()[:4]]) if 0 else (html.unescape(m.group(5)),*[float(m.group(i))*D/72 for i in(1,2,3,4)]) for m in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',t)]
        q=ph.split(); n=lambda s:re.sub(r'[^\w.%]','',s).strip('.')
        for i in range(len(W)-len(q)+1):
            if all(n(W[i+j][0])==n(q[j]) for j in range(len(q))):
                L={}; 
                for w in W[i:i+len(q)]: L.setdefault(round(w[2]/8),[]).append(w)
                print('  ',ph,[[round(min(w[1] for w in v)),round(min(w[2] for w in v)),round(max(w[3] for w in v)),round(max(w[4] for w in v))] for v in L.values()])
