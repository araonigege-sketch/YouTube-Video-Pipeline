"""tools/overrun.py : on-screen words that stay up after their own shot has ended (they would label the wrong picture). Reads build/shots.json; run shots.mjs first."""
import json
S=json.load(open('build/shots.json')); n=0
for s,q in zip(S,S[1:]):
    for t in s.get('tx',[]):
        if t['t1']>s['b']-.05: n+=1; print(f"{s['part']} {s['at'][:28]:28} ends {s['b']:.2f}, text to {t['t1']:.2f} | {t.get('big')} {t.get('small',t.get('lines','')) } -> {q['at'][:26]} {q['use']}")
print(n,'overrun')
