"""tools/modest.py [film.mp4] : first and last frame of every artwork shot, 15 shots to a sheet -> build/modest/sN.jpg. LOOK AT EVERY SHEET before the full render.
Owner rule (2026-12-25): no nudity, even in art: no bare bodies, breasts, buttocks, unclothed infants or cherubs. A pan can reveal what one still hides, so both ends are shown.
Without a film it reads stills made by tools/stills.mjs into build/modest/st (the command is printed)."""
import json,sys,os,subprocess
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
S=[s for s in json.load(open('build/shots.json')) if s['kind'] in('art','relic','scene','clip')]; O='build/modest'; os.makedirs(O+'/st',exist_ok=True)
seen=set(); L=[]
for s in S:
    if s['kind']!='art':                      # props and clips: once each is enough
        k=str(s['use'])
        if k in seen: continue
        seen.add(k)
    L+=[(s,s['a']+.25),(s,s['b']-.25)]
F=sys.argv[1] if len(sys.argv)>1 else None
if F: list(ThreadPoolExecutor(4).map(lambda x:subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{x[1]:.2f}','-i',F,'-frames:v','1','-vf','scale=480:-1','-q:v','4',f'{O}/st/{x[1]:07.2f}.jpg']),L))
elif not any(os.path.exists(f'{O}/st/{t:07.2f}.jpg') for _,t in L):
    T=','.join(f'{t:.2f}' for _,t in L); open(O+'/run.sh','w').write(f'for i in 0 1 2; do node tools/stills.mjs {O}/st .25 "{T}" $i 3 & done; wait\n'); sys.exit(f'first: bash {O}/run.sh   then run this again')
n=30
for q in range(0,len(L),n):
    im=Image.new('RGB',(6*482,5*292)); d=ImageDraw.Draw(im)
    for i,(s,t) in enumerate(L[q:q+n]): x,y=i%6*482,i//6*292; (lambda f: im.paste(Image.open(f).resize((480,270)),(x,y)) if os.path.exists(f) else None)(f'{O}/st/{t:07.2f}.jpg'); d.text((x+4,y+274),f"{int(t//60)}:{t%60:04.1f} {','.join(map(str,s['use']))[:60]}",fill=(255,255,120))
    im.save(f'{O}/s{q//n}.jpg',quality=88)
print(len(L),'frames on',(len(L)+n-1)//n,'sheets')
