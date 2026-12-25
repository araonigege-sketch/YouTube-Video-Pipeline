"""Fetch whole archive.org pages (retries until the picture decodes)."""
import sys,subprocess; from pathlib import Path; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parents[1]/'media/ia'
P=[('bibliahebraic02kitt',14,'bh'),('newtestamentinor00west_2',114,'wh'),('newtestamentinor00west_2',113,'wh')]
def one(p):
    i,n,k=p; f=D/f'{k}{n}.jpg'
    for t in range(4):
        try: Image.open(f).load(); return f.name,Image.open(f).size
        except Exception: subprocess.run(['curl','-sSL','-m','150','-A','youtube-video-pipeline/1.0','-o',str(f),f'https://archive.org/download/{i}/page/n{n}_w2400.jpg'])
    return f.name,'FAILED'
with ThreadPoolExecutor(3) as e:
    for r in e.map(one,P): print(*r,flush=True)
