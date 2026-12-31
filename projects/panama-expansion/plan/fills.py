"""fills_t.txt (time | clip@in-point | options) → fills.txt (row phrase | ...). Lists the owner-clip slots still empty.  python3 plan/fills.py"""
import re, sys
from pathlib import Path
S = Path(__file__).resolve().parent; (S / 'fills.txt').write_text('# made by fills.py from fills_t.txt\n'); sys.argv = ['x']; sys.path.insert(0, str(S))
import build as b
Y = [(t, ph, src) for t, ph, src, _ in b.rows if src[:2] in('Y:','X:')]; out = {}; n = {t: u - t for (t, *_), (u, *_) in zip(b.rows, b.rows[1:])}
for ln in open(S / 'fills_t.txt'):
    if not ln.strip() or ln.startswith('#'): continue
    c = [x.strip() for x in ln.split('|')]; t = float(c[0]); r = min(Y, key=lambda y: abs(y[0] - t))
    if abs(r[0] - t) > .35: print('NO SLOT AT', t, c[1:], 'nearest', r); continue
    if r[1] in out: print('TWICE', t, r[1])
    out[r[1]] = ' | '.join([r[1]] + c[1:])
(S / 'fills.txt').write_text('# made by fills.py from fills_t.txt\n' + '\n'.join(out.values()) + '\n')
for t, ph, src in Y:
    if ph not in out: print(f'{t:7.1f} {n[t]:4.1f}  {ph} | {src}')
print(len(out), 'filled of', len(Y))
