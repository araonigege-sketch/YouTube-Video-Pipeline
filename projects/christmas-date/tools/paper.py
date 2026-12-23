"""python3 tools/paper.py <article.pdf> : pages of Schmidt 2026 (CC BY 4.0) toned to parchment -> film/art/pg*.jpg; also the framed December page (dec354)."""
import sys,subprocess,shutil
from pathlib import Path
import numpy as np
from PIL import Image
R=Path(__file__).resolve().parents[1]; (R/'build/x').mkdir(parents=True,exist_ok=True); pap,ink=np.array([250,243,226.]),np.array([34,24,18.])
for n in (1,5,7,8,24,26):
    o=R/f'build/x/pg-{n:02d}'; subprocess.run(['pdftoppm','-r','260','-f',str(n),'-l',str(n),'-singlefile','-jpeg',sys.argv[1],str(o)],check=True)
    a=np.array(Image.open(f'{o}.jpg').convert('RGB'),'f4')/255; k=a.shape[1]/439.37
    if n==1: a[int(221.5*k):int(236*k),int(88*k):int(179*k)]=1  # the author's e-mail address stays off screen
    Image.fromarray((ink+(pap-ink)*a).astype('uint8')).save(R/f'film/art/pg{n}.jpg',quality=90); Image.new('L',(64,96),110).save(R/f'film/art/pg{n}_d.jpg')
shutil.copy(R/'film/img/page_dec.jpg',R/'media/art2/dec354.jpg'); sys.argv=['art.py','none','0','1']; sys.path.insert(0,str(R/'tools')); import art; art.art('dec354',art.ses('depth.onnx'))
