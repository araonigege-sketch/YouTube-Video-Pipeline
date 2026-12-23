"""Terrain + imagery tiles for the Mediterranean (Rome to the Levant). Elevation: AWS Terrain Tiles.
Imagery: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0). Usage: fetch_terrain.py <outdir>"""
import sys,os,io,json,math,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
# fetch_terrain.py <outdir> [W S E N demzoom imgzoom]
out=sys.argv[1]; a=[float(v) for v in sys.argv[2:]] or [5,28,40,48,6,7]; W,S,E,N=a[:4]; DZ,IZ=int(a[4]),int(a[5]); os.makedirs(out,exist_ok=True)
def xy(lon,lat,z):
    n=2**z; return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
def get(u):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'youtube-video-pipeline/1.0'}),timeout=40).read()
        except Exception:
            if k==3: raise
            time.sleep(1+2*k)
meta={'bbox':[W,S,E,N]}
for name,t,z,ext in (('dem','https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',DZ,'png'),('img','https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg',IZ,'jpg')):
    x0,y0=xy(W,N,z); x1,y1=xy(E,S,z); a,b,c,d=int(x0),int(y0),int(x1),int(y1)
    js=[(x,y) for y in range(b,d+1) for x in range(a,c+1)]; im=Image.new('RGB',((c-a+1)*256,(d-b+1)*256))
    with ThreadPoolExecutor(8) as ex:
        for (x,y),by in ex.map(lambda j:(j,get(t.format(z=z,x=j[0],y=j[1]))),js): im.paste(Image.open(io.BytesIO(by)).convert('RGB'),((x-a)*256,(y-b)*256))
    im=im.crop((round((x0-a)*256),round((y0-b)*256),round((x1-a)*256),round((y1-b)*256))); im.save(f'{out}/{name}.png'); print(name,len(js),im.size)
json.dump(meta,open(out+'/meta.json','w'))
