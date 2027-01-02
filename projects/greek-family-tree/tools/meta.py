"""use.tsv + picture sizes -> film/meta.js, so that shots can be aimed with the co-ordinates of the source picture"""
from PIL import Image
import importlib.util,json
from pathlib import Path
o={}
for l in open('tools/use.tsv'):
    if not l.strip():continue
    k,s,m,b=l.split();p=next(Path(d)/f'{s}.jpg' for d in('media/met','media/mp','media/drive') if (Path(d)/f'{s}.jpg').exists());w,h=Image.open(p).size;o[k]=[m,[float(x) for x in b.split(',')],round(w/h,4)]
open('film/meta.js','w').write('export default '+json.dumps(o,separators=(',',':'))+'\n');print(len(o))
