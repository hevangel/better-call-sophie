"""Paint out a brief round blemish (a generation glitch) in a video clip, with traditional tools only.

Used for the OP title plate (demo-op-sh09 v01), where Flow left a soft pale disc on the
leather chair for about half a second. In every frame the script looks for a bright spot
near --center (within --search pixels) that stands out from its surroundings by more than
--threshold grey levels; where it finds one, it fills a circle of --radius around it with
OpenCV inpainting (Telea). Other frames pass through untouched.

Usage (from the repo root):

    uv run --no-project --with opencv-python --with numpy \
        python scripts/spot_cleanup.py IN.mp4 OUT.mp4 --center 340,558 --radius 26 \
        --search 20 --threshold 5 --range 2.5,4.5

ffmpeg must be on PATH; the original audio is copied. The script prints which frames it
changed; check them by eye.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import cv2
import numpy as np


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--center", required=True, help="x,y where the blemish is, in pixels")
    ap.add_argument("--radius", type=int, default=24, help="radius of the painted-out circle")
    ap.add_argument("--search", type=int, default=40, help="how far from --center to look for it")
    ap.add_argument("--threshold", type=float, default=18.0, help="grey levels above the surroundings that count as a blemish")
    ap.add_argument("--range", help="START,END in seconds: only look in this part of the clip")
    a = ap.parse_args()
    cx, cy = (int(v) for v in a.center.split(","))
    t0, t1 = (float(v) for v in a.range.split(",")) if a.range else (0.0, float("inf"))

    cap = cv2.VideoCapture(str(a.src))
    fps = cap.get(cv2.CAP_PROP_FPS)
    W, H = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
         "-i", str(a.src), "-map", "0:v", "-map", "1:a?", "-c:v", "libopenh264", "-b:v", "12M", "-pix_fmt", "yuv420p",
         "-c:a", "copy", str(a.out)],
        stdin=subprocess.PIPE,
    )
    s, r = a.search, a.radius
    x0, y0 = max(0, cx - s - 2 * r), max(0, cy - s - 2 * r)
    x1, y1 = min(W, cx + s + 2 * r), min(H, cy + s + 2 * r)
    changed = []
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
        spot = cv2.GaussianBlur(g, (0, 0), r / 3) - cv2.GaussianBlur(g, (0, 0), r * 1.5)
        win = np.full_like(spot, -1e9)
        win[cy - s - y0:cy + s - y0, cx - s - x0:cx + s - x0] = spot[cy - s - y0:cy + s - y0, cx - s - x0:cx + s - x0]
        py, px = np.unravel_index(np.argmax(win), win.shape)
        if win[py, px] > a.threshold and t0 <= i / fps <= t1:
            mask = np.zeros((H, W), np.uint8)
            cv2.circle(mask, (px + x0, py + y0), r, 255, -1)
            f = cv2.inpaint(f, mask, 7, cv2.INPAINT_TELEA)
            changed.append((i, px + x0, py + y0, round(float(win[py, px]), 1)))
        enc.stdin.write(f.tobytes())
        i += 1
    enc.stdin.close()
    enc.wait()
    print(f"wrote {a.out}: {i} frames, {len(changed)} changed")
    for c in changed:
        print(f"  frame {c[0]} ({c[0] / fps:.2f} s): spot at {c[1]},{c[2]}, contrast {c[3]}")


if __name__ == "__main__":
    main()
