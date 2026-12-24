"""Add dissolves (find_dissolves.py output) and hand-seen cuts to media/pd/shots.json, so fit.py keeps every shot clear of them.
python3 plan/addd.py <dissolves.json>"""
import json, sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent; f = P / 'media/pd/shots.json'; R = json.load(open(f)); D = json.load(open(sys.argv[1]))
HAND = {'yt_Hx1gmPGKiPE.mp4': [8.6, 10.5, 12.6, 52.7, 75.5, 76.5, 151.5, 166.0], 'yt_x-G6cEuFDJM.mp4': [231.0, 259.0, 264.0]}   # seen on the sheets, missed by both scans
for n, g in R.items():
    cuts = [(a - .45, b + .45) for a, b in D.get(n, []) if b - a < 2.5] + [(c - .1, c + .1) for c in HAND.get(n, [])]
    for a, b in cuts:
        new = []
        for s in g:
            if b <= s['s'] or a >= s['e']: new.append(s); continue
            if a > s['s'] + .3: new.append(dict(s, e=round(a, 2)))
            if b < s['e'] - .3: new.append(dict(s, s=round(b, 2)))
        g = new
    R[n] = g
json.dump(R, open(f, 'w'))
