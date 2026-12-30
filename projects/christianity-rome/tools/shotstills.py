"""shotstills.py <outdir> <from s> <to s> [key,key...] : start and end still of every picture shot in the range (all, or those using the keys) + contact sheet build/sh/un.jpg"""
import json,os,sys,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]; os.chdir(R); o,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); K=set(sys.argv[4].split(',')) if len(sys.argv)>4 else None; T=[]
for s in json.load(open('build/shots.json')):
    k={u.rstrip('+') for u in s['use']}
    if a<=s['a']<b and s['kind'] in('art','relic','doc') and (not K or k&K): T+=[f"{s['a']+.35:.2f}",f"{s['b']-.3:.2f}"]
subprocess.run(['rm','-rf',o]); h=(len(T)+3)//4*2
P=[subprocess.Popen(['node','tools/stills.mjs',o,'.4',','.join(x)],stdout=subprocess.DEVNULL) for x in (T[:len(T)//4*2],T[len(T)//4*2:]) if x]; [p.wait() for p in P]
subprocess.run([sys.executable,'/tmp/claude-0/s/573285870143/scratchpad/sh.py',o,'build/sh/un.jpg','6']); print(len(T)//2,'shots')
