"""python3 plan/scenes.py <ytid> ... : every hard cut, by frame difference against the local level (tools/reel_scenes.py missed cuts
between similar pictures, e.g. two aerials of the same lake). Rewrites that clip's scene list in media/pd/shots.json."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
D = Path(__file__).resolve().parent.parent / 'media/pd'; J = D / 'shots.json'
def scenes(f):
    n, d = subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=avg_frame_rate','-of','csv=p=0',f], capture_output=True, text=True).stdout.strip().split('/'); fps = int(n) / int(d)
    a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=64:36,format=gray','-f','rawvideo','-'], capture_output=True).stdout, np.uint8).reshape(-1, 36, 64).astype(np.float32)
    x = np.abs(a[1:] - a[:-1]).mean((1, 2)); c = []
    for i, v in enumerate(x):
        w = np.r_[x[max(0, i - 8):i], x[i + 1:i + 9]]
        if v > 7 and v > 3.5 * max(np.median(w), .5) and v >= w.max() * 1.5: c.append((i + 1) / fps)
    e = [0] + c + [len(a) / fps]; return [{'s': round(p, 2), 'e': round(q, 2)} for p, q in zip(e, e[1:])]
if __name__ == '__main__':
    j = json.loads(J.read_text())
    for y in sys.argv[1:]:
        k = f'yt_{y}.mp4'; s = scenes(str(D / k)); print(k, 'scenes', len(j.get(k, [])), '→', len(s)); j[k] = s
    J.write_text(json.dumps(j))
