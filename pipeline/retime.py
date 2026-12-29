"""Change a clip's frame rate without changing its speed (25 fps footage in a 30 fps film), by optical flow.

Does what ffmpeg's minterpolate does (a new frame between two real ones follows the movement instead of repeating a frame),
about five times quicker, and without its block-shaped tears around ropes and lattice. Frames that fall on a real one are kept
as they are. Where the two directions of flow disagree (something is covered or uncovered), the nearer real frame wins.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import cv2
import numpy as np

cv2.setNumThreads(1)          # several clips are made side by side, one CPU each


def _flow(dis, a, b, size):
    f = dis.calc(a, b, None)
    h, w = size
    out = cv2.resize(f, (w, h), interpolation=cv2.INTER_LINEAR)
    out[..., 0] *= w / f.shape[1]
    out[..., 1] *= h / f.shape[0]
    return out


def between(A, B, fab, fba, u, grid):
    """The picture at time u (0–1) between frames A and B."""
    gx, gy = grid
    # flow at time u, approximated from both directions
    ax, ay = gx - u * fab[..., 0], gy - u * fab[..., 1]
    bx, by = gx - (1 - u) * fba[..., 0], gy - (1 - u) * fba[..., 1]
    wa = cv2.remap(A, ax, ay, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    wb = cv2.remap(B, bx, by, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    # disagreement: how far the two flows are from cancelling each other, and how different the two warped pictures are
    back = cv2.remap(fba, ax, ay, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    err = cv2.magnitude(fab[..., 0] + back[..., 0], fab[..., 1] + back[..., 1])
    diff = cv2.absdiff(wa[..., 0], wb[..., 0]).astype(np.float32)
    bad = np.clip((err - 1.5) / 3, 0, 1) * np.clip((diff - 12) / 22, 0, 1)
    bad = cv2.blur(bad, (7, 7))
    mix = cv2.addWeighted(wa, 1 - u, wb, u, 0)
    m = bad > 0.02
    if m.any():
        near = wa if u < 0.5 else wb
        q = np.repeat(bad[m][:, None], 3, axis=1)
        mix[m] = (mix[m] * (1 - q) + near[m] * q + 0.5).astype(np.uint8)
    return mix


def retime(src: Path, start: float, frames: int, rate: float, fps: int, out: Path, crop=None) -> Path:
    """`frames` frames at `fps` from `src`, beginning at `start` seconds, played at their own speed; optionally cropped."""
    vf = "format=yuv444p"
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0",
                         str(src)], capture_output=True, text=True, check=True).stdout.strip().split(",")
    w, h = int(pr[0]), int(pr[1])
    if crop:
        cx, cy, cw, ch = crop
        x, y = int(w * cx) // 2 * 2, int(h * cy) // 2 * 2
        w, h = int(w * cw / 2) * 2, int(h * ch / 2) * 2
        vf = f"crop={w}:{h}:{x}:{y}," + vf
    need = int(frames * rate / fps) + 3
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-ss", f"{start:.3f}", "-i", str(src), "-vf", vf,
                           "-fps_mode", "passthrough", "-frames:v", str(need), "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "yuv444p", "-s", f"{w}x{h}", "-r", str(fps),
                           "-i", "-", "-threads", "1", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "8", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                           "-color_trc", "bt709", str(out)], stdin=subprocess.PIPE)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
    s = 0.5 if w > 1000 else 1.0
    grid = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    size = w * h * 3

    def read():
        b = rd.stdout.read(size)
        return cv2.merge(list(np.frombuffer(b, np.uint8).reshape(3, h, w))) if len(b) == size else None      # Y, U, V: no colour conversion

    def raw(f):
        return np.stack(cv2.split(f)).tobytes()

    def small(f):
        g = f[..., 0].copy()
        return cv2.resize(g, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s != 1 else g
    A = read()
    B = read()
    i, flows = 0, None
    if A is None:
        raise RuntimeError(f"no frames in {src} at {start}")
    sa, sb = small(A), small(B) if B is not None else None
    for k in range(frames):
        pos = k * rate / fps
        while int(pos + 1e-6) > i and B is not None:
            A, sa, i, flows = B, sb, i + 1, None
            B = read()
            sb = small(B) if B is not None else None
        u = pos - i
        if B is None or u < 0.02:
            wr.stdin.write(raw(A))
            continue
        if flows is None:
            if np.abs(sa.astype(np.int16) - sb).mean() > 40:          # a hard cut: nothing to follow
                flows = False
            else:
                flows = (_flow(dis, sa, sb, (h, w)), _flow(dis, sb, sa, (h, w)))
        wr.stdin.write(raw(between(A, B, *flows, u, grid) if flows else (A if u < 0.5 else B)))
    rd.stdout.close()
    rd.kill()
    rd.wait()
    wr.stdin.close()
    if wr.wait():
        raise RuntimeError(f"could not write {out}")
    return out
