# tools/peek.py key,key,… : art keys on one labelled sheet -> build/cs/peek.jpg
import sys; from PIL import Image,ImageDraw
K=sys.argv[1].split(','); C=6; S=Image.new('RGB',(C*320,-(-len(K)//C)*300)); d=ImageDraw.Draw(S)
import glob
for i,k in enumerate(K):
    f=[x for x in glob.glob(f'film/art/{k}.*') if x.endswith(('.jpg','.png'))]
    if not f: continue
    im=Image.open(f[0]).convert('RGB'); w=im.size; im.thumbnail((316,280)); x,y=i%C*320,i//C*300; S.paste(im,(x,y+16)); d.text((x+3,y+2),f'{k} {w[0]}x{w[1]}',fill='yellow')
S.save('build/cs/peek.jpg',quality=88)
