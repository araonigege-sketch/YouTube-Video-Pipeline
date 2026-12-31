"""tools/labels.py : the corner labels against the owner's rules (2026-12-31): few, short, and never what the voice already says.
Run tools/shots.mjs first. Fails (exit 1) when there are more than one per two minutes, a meaning is over 7 words, or the narration near it already says most of it."""
import json,re,sys
S=json.load(open('build/shots.json'));W=json.load(open('film/words.json'))
P=W['parts'] if isinstance(W['parts'],list) else list(W['parts'].values());w=[(q[1],re.sub(r"[^\w]",'',q[0].lower())) for p in P for q in p]
STOP=set('a an the of in on for to and or who that which is was by with from its his their at as about ad bc now after today'.split())
j=lambda v:' '.join(v) if isinstance(v,list) else (v or '')
OK={'Roman graffiti: “Alexamenos worships his god”','Paul’s letters, copied about AD 200','A Roman slave’s collar','Saint Peter’s: the later church'} # looked at and wanted
n=0;bad=0
for s in S:
    for t in s.get('tx') or []:
        if t.get('kind') in('quote','num'): continue
        n+=1;a=t['t0'];sm=j(t.get('small'));K=[re.sub(r"[^\w]",'',x.lower()) for x in sm.split()];K=[x for x in K if x and x not in STOP];near={x for q,x in w if a-8<q<a+10}
        said=sum(x in near for x in K)/len(K) if K else 0;why=[]
        if len(sm.split())>7: why.append(f'{len(sm.split())} words')
        if said>=.5: why.append('the voice says it')
        if not j(t.get('big')) and sm not in OK: why.append('only names the picture?')
        if why: bad+=1
        print('!!' if why else 'ok',f'{int(a//60)}:{int(a%60):02d}',j(t.get('big')),'|',sm,'|',', '.join(why))
lim=round(S[-1]['b']/120);print(f'{n} labels, limit {lim}; {bad} to look at');sys.exit(n>lim or bad>0)
