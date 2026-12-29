"""Fit every owner-clip shot inside one scene of its reel. Shots whose scene is long enough get a shifted in-point (written to
plan/fits.json, read by build.py); the rest are listed with spare scenes from the same clip.  python3 plan/fit.py"""
import json, sys
from pathlib import Path
sys.argv = ['x']; S = Path(__file__).resolve().parent; P = S.parent
sys.path.insert(0, str(S)); sys.path.insert(0, str(P.parent.parent))
(S / 'fits.json').write_text('{}'); (S / 'fast.json').write_text('[]'); (S / 'slow.json').write_text('{}')
import build as b
from channels.by_design_with_joe.compose import played_speed
import re
J = json.load(open(P / 'media/pd/shots.json')); R = {}      # range files (yt_<id>_<start>.mp4) back to the video's own seconds
F1 = {}
for a, (i, _) in b.CLIPS.items():
    for k, g in J.items():
        m = re.fullmatch(r'yt_' + re.escape(i) + r'(?:_([\d.]+))?\.mp4', k)
        if m: st = float(m.group(1) or 0); F1.setdefault(a, k); R.setdefault(f'yt_{i}.mp4', []).extend({'s': x['s'] + st, 'e': x['e'] + st} for x in g)
for g in R.values(): g.sort(key=lambda x: x['s'])
slow = {}; fits = {}; used = {}; bad = []
rows = [(r, n[0] - r[0]) for r, n in zip(b.rows, b.rows[1:]) if r[2].split('@')[0] in F1]
# real lengths, after the cuts have been moved onto the music (edit.yaml of the last build)
import yaml
from channels.by_design_with_joe.compose import plan_shots
from pipeline.words import Words
E = yaml.safe_load((P / 'edit.yaml').read_text()); LEN = {}
for x in plan_shots(E, Words.load(P / 'words.json'), 30, P): LEN[str(x['at'])] = (x['f1'] - x['f0']) / 30
rows = [(r, max(d - .02, LEN.get(r[1], d + .12))) for r, d in rows]
sp = {a: played_speed(P, {'src': f'pd/{k}'}, 30) for a, k in F1.items()}
def scene(a, t):
    for k, g in enumerate(R.get(f'yt_{b.CLIPS[a][0]}.mp4', [])):
        if g['s'] - .05 <= t < g['e']: return k, g
    for k, g in enumerate(R.get(f'yt_{b.CLIPS[a][0]}.mp4', [])):      # just before a scene (a dissolve was trimmed off it)
        if g['s'] - 1.3 <= t < g['s']: return k, g
    return None, None
def clash(a, x, y):                                     # short scene: one use; long take (>20 s): 3 s between moments
    k, g = scene(a, x + .01)
    if g is None: return True
    if g['e'] - g['s'] <= 20: return any(g['s'] - .05 <= p < g['e'] - .05 for p, q, _ in used.get(a, []))
    return any(x < q + 3.2 and y > p - 3.2 for p, q, _ in used.get(a, []))
for pas in (0, 1):                                      # first the shots that already fit, then the rest around them
    for (t, ph, src, o), d in rows:
        a, f = src.split('@'); f = float(f); need = (d + .03) * (1 if o.get('real') else sp[a]); k, g = scene(a, f)
        if g is None: pas or bad.append((t, ph, src, need, 'no scene')); continue
        ok = g['s'] - .02 <= f and f + need <= g['e'] and (o.get('reuse') or not clash(a, f, f + need))
        if ok and not pas: used.setdefault(a, []).append((f, f + need, ph)); continue
        if pas and not any(u[2] == ph for u in used.get(a, [])):
            room = g['e'] - g['s'] - .02
            if need > room and .73 * need <= room: slow[ph] = v = round(room / need - .005, 3); need *= v
            c = [g['s'] + .01] + [x / 10 for x in range(int(g['s'] * 10) + 1, int((g['e'] - need) * 10))]
            c = [round(x, 2) for x in c if x + need <= g['e'] + .005]
            if o.get('reuse') and c: c = [min(c, key=lambda v: abs(v - f))]
            c = [x for x in c if o.get('reuse') or not clash(a, x, x + need)]
            if c: x = min(c, key=lambda v: abs(v - f)); fits[ph] = x; used.setdefault(a, []).append((x, x + need, ph))
            else: bad.append((t, ph, src, need, f'scene {g["s"]:.1f}-{g["e"]:.1f}'))
# a shot whose scene has room plays at the judder-free 1.2x (no interpolation: 20 times quicker to make); the rest keep their own speed
fast = []
for (t, ph, src, o), d in rows:
    a = src.split('@')[0]; u = next((u for u in used.get(a, []) if u[2] == ph), None)
    if not u or sp[a] < 1.05 or ph in slow: continue
    k, g = scene(a, u[0]); need = (d + .03) * sp[a]
    if g is None: continue
    others = [q for q in used[a] if q is not u and g['s'] - .05 <= q[0] < g['e']]
    x = u[0]
    if x + need > g['e'] and not others and not o.get('reuse'): x = round(g['e'] - need - .02, 2)
    if x < g['s'] or x + need > g['e'] or any(x < q[1] and x + need > q[0] for q in others): continue
    if x != u[0]: fits[ph] = x
    fast.append(ph)
print(len(fast), 'at 1.2x,', len(rows) - len(fast), 'at their own speed')
(S / 'fast.json').write_text(json.dumps(fast, ensure_ascii=False, indent=0))
(S / 'slow.json').write_text(json.dumps(slow, ensure_ascii=False, indent=0)); print(len(slow), 'eased', sorted(slow.values())[:12])
(S / 'fits.json').write_text(json.dumps(fits, ensure_ascii=False, indent=0)); print(len(fits), 'shifted')
# a scene shorter than the 3 s guard around long takes, or already used in a short scene, counts as one use
for t, ph, src, need, why in sorted(bad): print(f'{t:7.1f} {ph[:42]:42} {src:12} needs {need:.1f}  {why}')
al = sorted({x[2].split('@')[0] for x in bad})
for a in F1:
    sc = R.get(f'yt_{b.CLIPS[a][0]}.mp4', [])
    fr = [f"{g['s']:.1f}-{g['e']:.1f}" for g in sc if g['e'] - g['s'] >= 2.2 and not clash(a, g['s'], g['e'])]
    if a in al: print('spare', a, f'x{sp[a]:.2f}', ' '.join(fr))
