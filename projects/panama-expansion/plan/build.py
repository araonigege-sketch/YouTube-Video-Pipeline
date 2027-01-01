import sys,re,yaml,json
from pathlib import Path
S=Path(__file__).resolve().parent; P=S.parent; sys.path.insert(0,str(P.parent.parent))
from pipeline.words import Words
w=Words.load(P/'words.json'); pg=yaml.safe_load((P/'pages.yaml').read_text())
rows=[]; prev=0.0; err=0
# owner clips: alias -> (file, crop that removes a burned-in signature, logo or subtitle)
LOW=[0.06,0,0.88,0.88]                              # burnt-in subtitle or caption line at the bottom
import wave as _w
with _w.open(str(Path(__file__).resolve().parent.parent/'vo/vo.wav')) as _f: END=round(_f.getnframes()/_f.getframerate(),2)   # the film ends with the narration
CLIPS={'BAS':('JI7r0EX1UE4',None),'GAT':('0nDzCuDqsuk',None),'TRI':('7BiUOB1lHCM',[0,0.2,0.8,0.8]),'MAR':('bUh9aLwR3Cc',None),'FIL':('kWrLidIySO8',None),'DEC':('VF7cA6I3zGY',None),'INA':('6Bldyo5tD_E',None),'ATL':('V58j-xIeqDs',[0,0.14,0.86,0.86]),'CSP':('hOU7TM4-5Do',[0,0.12,0.88,0.88]),
       'P4K':('mkxtTGygwMk',None),'TLP':('285D9n4dA04',None),'GLK':('wue0CGVKPsE',None),'F24':('MhtwN6dihs0',None),'PRE':('8J0dUE5wJLs',None),'DWE':('dwgD54O8Qe8',None),
       'CBS':('8ghTWrz-rrA',None),'IND':('_gcisczyMB8',None),'ROA':('H1qOlxzvRqw',None),'RES':('06G_uxZzOSw',[0.08,0,0.83,0.83]),'WAT':('MCd0Zib_apw',None),'SIL':('Z1Ig5BD8n94',None),'EXT':('Raub70XtNKk',None)}
BOX={'F24','PRE','DWE','CBS'}                               # news: shown in a window
def clip_file(a,t):
    """(file, in-point inside it): the owner's PC sends ranges as yt_<id>_<start>.mp4 or whole videos as yt_<id>.mp4"""
    i=CLIPS[a][0]; W=P/'media/pd'/f'yt_{i}.mp4'
    if W.exists(): return W,t
    c=[(float(m.group(1)),f) for f in (P/'media/pd').glob('yt_*.mp4') if (m:=re.fullmatch(r'yt_'+re.escape(i)+r'_([\d.]+)',f.stem)) and float(m.group(1))<=t+.01]
    if not c: return None,t
    st,f=max(c); return f,round(t-st,2)
fills={}; STAND='fmc'      # -s: a placeholder picture for archive items that have not arrived (for --check only)
for ln in (open(S/'fills.txt') if (S/'fills.txt').exists() else []):
    if ln.strip() and not ln.startswith('#'):
        c=[x.strip() for x in ln.strip().split(' | ')]; fills[c[0]]=(c[1],dict(x.split('=',1) for x in c[2:]))
used=set()
slow=json.loads((S/'slow.json').read_text()) if (S/'slow.json').exists() else {}     # a short scene eased to 0.8-0.99x (retimed, no judder)
fast=set(json.loads((S/'fast.json').read_text())) if (S/'fast.json').exists() else set()
for part in "abc":
    for ln in open(S/f'shots_{part}.txt'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        c=[x.strip() for x in ln.split(' | ')]; ph,src=c[0],c[1]; o=dict(x.split('=',1) for x in c[2:])
        if src[:2] in('Y:','X:') and ph in fills: src,x=fills[ph]; o.update(x); used.add(ph)
        if src.startswith('P:'): ph=pg[src[2:]]['at']
        try: t=0.0 if ph=='0' else w.T(ph,after=max(0,prev-1))
        except Exception as e: print('NOT FOUND',ph); err+=1; continue
        if t<prev or t-prev>25: print('ORDER?',ph,round(prev,1),'->',round(t,1)); err+=1
        if src.split('@')[0] in CLIPS and ph not in fast: o.setdefault('real','true'); o.update({'speed':str(slow[ph])} if ph in slow else {})   # own speed where the scene is too short for 1.2x
        prev=t; rows.append((t,ph,src,o))
for ph in set(fills)-used: print('UNUSED FILL',ph); err+=1
if (S/'fits.json').exists():                          # in-points shifted by plan/fit.py so the shot stays inside its scene
    fit=json.loads((S/'fits.json').read_text()); rows=[(t,ph,src.split('@')[0]+f'@{fit[ph]}' if ph in fit else src,o) for t,ph,src,o in rows]
rows.append((END,'END','',{}))
if __name__=='__main__':
    Y=0
    for (t,ph,src,o),(t2,*_) in zip(rows,rows[1:]):
        d=t2-t; f='' if src[:2] in('P:',) else ('LONG' if d>4.7 else 'SHORT' if d<1.6 else '')
        Y+=src[:2] in('Y:','X:')
        if '-a' in sys.argv or f: print(f'{t:7.1f} {d:4.1f} {f:5} {ph} | {src}')
    print(len(rows)-1,'shots',Y,'owner-clip slots',err,'errors')

    if '-w' in sys.argv:                              # write edit.yaml (refuses while a slot or an archive file is missing)
        import glob
        fmt=lambda v: json.dumps(v,ensure_ascii=False); L=[]; miss=[]; 
        limit=float(sys.argv[sys.argv.index('-w')+1]) if len(sys.argv)>sys.argv.index('-w')+1 else 1e9   # only up to this second
        for (t,ph,src,o),(t2,*_) in zip(rows,rows[1:]):
            if t>limit: break
            s={'at':0 if ph=='0' else ph}; src,_,fr=src.partition('@')
            if src in CLIPS:
                f,x=clip_file(src,float(fr))
                if f is None and '-m' in sys.argv: s.update(src=f'pd/pending_{len(L)}.mp4'); L.append('  - '+json.dumps(s,ensure_ascii=False)); continue
            if src=='-' or src.startswith('P:'):
                q=dict(pg[src[2:]]); q.pop('to',None); q={'at':q.pop('at'),'page':'illus',**q}
                L.append('  - '+yaml.safe_dump(q,allow_unicode=True,sort_keys=False,width=10000,default_flow_style=None).replace('\n','\n    ').rstrip()); continue
            if src.startswith('C:'): n,_,ti=src[2:].partition(' '); s.update(page='chapter',n=int(n),title=ti)
            elif src.startswith('A:'):
                f=[x for x in glob.glob(str(P/'media/archive'/(src[2:]+'.*')))]
                if f:
                    from PIL import Image
                    try: Image.open(f[0]).verify()
                    except Exception: f=[]                       # a refusal page saved as .jpg is not a photo
                if not f and '-s' in sys.argv: src='A:'+STAND; f=[str(P/'media/archive'/(STAND+'.jpg'))]
                if not f: miss.append((round(t,1),src)); continue
                s.update(page='photo',src='archive/'+Path(f[0]).name,zoom=0.05)
            else:
                a=src.split(':')[0]
                if src[:2] in('Y:','X:') and '-m' in sys.argv: s.update(src=f'pd/pending_{len(L)}.mp4'); L.append('  - '+json.dumps(s,ensure_ascii=False)); continue
                if src[:2] in('Y:','X:'): miss.append((round(t,1),src)); continue
                if src.startswith('F:'):
                    f=[x for x in glob.glob(str(P/'media/pd'/(src[2:]+'.*')))]
                    if not f and '-s' in sys.argv: L.append('  - '+json.dumps(dict(s,page='photo',src=f'archive/{STAND}.jpg',reuse='placeholder'))); continue
                    if not f: miss.append((round(t,1),src)); continue
                    s.update(src='pd/'+Path(f[0]).name,box=True)
                elif src in CLIPS:
                    s['src']='pd/'+(f.name if f else f'yt_{CLIPS[src][0]}.mp4'); fr=str(x)
                    if src in BOX: s['box']=True
                    if CLIPS[src][1]: s['crop']=CLIPS[src][1]
                elif re.match(r'p[xe]\d',src): s['src']=f'broll/{src}.mp4'
                else: s.update(src=src,box=True)
                if not (P/'media'/s['src']).exists(): miss.append((round(t,1),s['src'])); continue
                if fr: s['from']=float(fr)
                s['move']='none'
                d=t2-t
                if d<1.75: s['quick']=True   # deliberate rapid list
            for k,v in o.items(): s[k]={'true':True,'false':False}.get(v,yaml.safe_load(v) if k!='reuse' else v)
            L.append('  - {'+', '.join(f'{k}: {fmt(v)}' for k,v in s.items())+'}')
        print(len(miss),'missing',miss[:12])
        end=min(limit,END)
        head=f'''# By Design With Joe ep15 — "Why the Panama Canal’s Expansion Was Terribly Designed"
# Generated by plan/build.py -w from plan/shots_*.txt, plan/fills.txt, pages.yaml and plan/tail.yaml: edit those, not this file.
range: [0, {end}]

nudges: ["The Panama Canal joins two", "If that’s the side of"]
beat_snap: 0.18

shots:
'''
        if not miss: (P/'edit.yaml').write_text(head+'\n'.join(L)+'\n\n'+(S/'tail.yaml').read_text()); print('wrote edit.yaml',len(L))
