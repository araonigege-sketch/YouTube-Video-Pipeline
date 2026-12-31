"""tools/borders.py : paper borders or frame edges of a picture showing at the edge of the screen, from the stills made by tools/modest.py (build/modest/st). Lists frames whose outer strip differs from what is just inside it along most of that side."""
import glob,json,numpy as np
from PIL import Image
S=json.load(open('build/shots.json')); n=0
for f in sorted(glob.glob('build/modest/st/*.jpg')):
    a=np.asarray(Image.open(f).convert('L'),'f4'); t=float(f[-11:-4]); H=[]
    for side,b in(('left',a),('right',a[:,::-1]),('top',a.T),('bottom',a[::-1].T)):
        for w in(2,3,4,6,8,11):
            d=b[:,max(0,w-2):w].mean(1)-b[:,w+2:w+4].mean(1); m=np.median(d); same=(np.sign(d)==np.sign(m)).mean()
            if abs(m)>14 and same>.86: H.append(f'{side} {w*4}px {m:+.0f}'); break
    if H: n+=1; s=next((s for s in S if s['a']<=t<s['b']),{}); print(f'{int(t//60)}:{t%60:04.1f}',s.get('use'),' | '.join(H))
print(n,'frames to look at')
