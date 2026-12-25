"""First and late frame of every downloaded clip: build/cs/clips.jpg"""
import subprocess,io
from pathlib import Path
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; L=[l.split() for l in open(R/'tools/clips.tsv') if l.strip()]
def g(a):
    k,i=a[0],a[1]; f=R/f'media/clip/{i}.mp4'
    if not f.exists(): return k,[],''
    d=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','csv=p=0',str(f)],capture_output=True,text=True).stdout.split(); o=[]
    for s in ('1','7'):
        b=subprocess.run(['ffmpeg','-v','error','-ss',s,'-i',str(f),'-frames:v','1','-vf','scale=300:-2','-f','image2','-c:v','mjpeg','-'],capture_output=True).stdout
        if b: o.append(Image.open(io.BytesIO(b)))
    return k,o,' '.join(d)
r=list(ThreadPoolExecutor(3).map(g,L)); S=Image.new('RGB',(3*620,-(-len(r)//3)*200),'#111'); D=ImageDraw.Draw(S)
for n,(k,o,d) in enumerate(r):
    x,y=n%3*620,n//3*200
    for j,im in enumerate(o): S.paste(im,(x+j*305,y))
    D.text((x+4,y+174),k+' '+d,fill='yellow')
S.save(R/'build/cs/clips.jpg',quality=86)
