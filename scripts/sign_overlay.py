"""Letter a blank lit sign panel in a video clip, with traditional tools only.

Used for the OP's storefront shot (production/demo/op-opening-titles.md, demo-op-sh07):
Flow made the sign panel blank, and this adds "BETTER CALL SOPHIE" to its yellow face
and the phone number to its red band. Each line is drawn with Pillow, pinned to four
corners picked on one reference frame, tracked through the clip with the same OpenCV
tracker as scripts/chalk_overlay.py, and dimmed frame by frame with the panel's own
brightness, so the letters flicker on with the sign.

Usage (from the repo root):

    uv run --no-project --with opencv-python --with numpy --with pillow \
        python scripts/sign_overlay.py IN.mp4 OUT.mp4 --ref-time 5.0 \
        --face 440,213,785,200,785,250,440,260 --band 440,260,785,250,785,267,440,276

--face and --band are top-left, top-right, bottom-right, bottom-left in pixels on the
frame at --ref-time (pick them on a frame where the sign is fully lit). Add --static to
skip tracking. ffmpeg must be on PATH; the original audio is copied. Default fonts are
Windows system fonts (Segoe UI Black Italic, Bookman Old Style Bold Italic); check their
license before any commercial release, or pass open fonts.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chalk_overlay import read_frames, track_homographies  # noqa: E402

FACE_INK = (128, 18, 24)    # deep burgundy, the show's suit color, on the yellow face
BAND_INK = (255, 226, 120)  # warm yellow on the red band


def quad(s: str) -> np.ndarray:
    v = [float(x) for x in s.split(",")]
    if len(v) != 8:
        raise SystemExit("a quad needs 8 numbers: TL, TR, BR, BL")
    return np.array(v, np.float32).reshape(4, 2)


def render_line(parts: list[tuple[str, str]], width: int, height: int, fill_frac: float) -> np.ndarray:
    """Draw text runs [(text, font_path), ...] side by side, centered, as an alpha mask (0..1)."""
    scale = 4
    W, H = width * scale, height * scale
    size = int(H * fill_frac)
    while True:
        fonts = [ImageFont.truetype(f, size) for _, f in parts]
        d = ImageDraw.Draw(Image.new("L", (1, 1)))
        boxes = [d.textbbox((0, 0), t, font=fn, anchor="ls") for (t, _), fn in zip(parts, fonts)]  # relative to the baseline
        gap = size * 0.28
        total = sum(b[2] - b[0] for b in boxes) + gap * (len(parts) - 1)
        if total <= W * 0.92 or size < 8:
            break
        size = int(size * 0.95)
    img = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(img)
    x = (W - total) / 2
    top = min(b[1] for b in boxes)
    bottom = max(b[3] for b in boxes)
    baseline = (H - (bottom - top)) / 2 - top  # one shared baseline for every run
    for (t, _), fn, b in zip(parts, fonts, boxes):
        d.text((x - b[0], baseline), t, font=fn, fill=255, anchor="ls")
        x += b[2] - b[0] + gap
    img = img.resize((width, height), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.4))
    return np.asarray(img, np.float32) / 255.0


def warp(mask: np.ndarray, dst: np.ndarray, size: tuple[int, int]) -> np.ndarray:
    h, w = mask.shape
    src = np.array([[0, 0], [w, 0], [w, h], [0, h]], np.float32)
    m = cv2.getPerspectiveTransform(src, dst.astype(np.float32))
    return cv2.warpPerspective(mask, m, size, flags=cv2.INTER_LINEAR)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--face", required=True, help="yellow face of the panel: x1,y1,...,x4,y4 (TL, TR, BR, BL)")
    ap.add_argument("--band", help="red band below it, same order; omit to letter only the face")
    ap.add_argument("--ref-time", type=float, default=0.0)
    ap.add_argument("--title", default="BETTER CALL|SOPHIE", help="face text; '|' splits the sans run from the serif run")
    ap.add_argument("--band-text", default="505-555-0148")
    ap.add_argument("--font-sans", default="C:/Windows/Fonts/seguibli.ttf")
    ap.add_argument("--font-title", default="C:/Windows/Fonts/BOOKOSBI.TTF")
    ap.add_argument("--static", action="store_true", help="no tracking: pin to the same pixels in every frame")
    ap.add_argument("--report", type=Path, help="write per-frame panel brightness and corners as JSON")
    a = ap.parse_args()

    frames, fps = read_frames(a.src)
    H, W = frames[0].shape[:2]
    ref = min(len(frames) - 1, round(a.ref_time * fps))
    face = quad(a.face)
    band = quad(a.band) if a.band else None
    region = np.vstack([face, band]) if band is not None else face
    hull = cv2.convexHull(region).reshape(-1, 2)
    centre = hull.mean(axis=0)
    grown = (centre + (hull - centre) * 3.0).astype(np.float32)
    homs = [np.eye(3)] * len(frames) if a.static else track_homographies(frames, ref, grown)

    # Masks in reference-frame pixels; each frame warps them with its homography.
    fw = int(np.linalg.norm(face[1] - face[0]))
    fh = int(np.linalg.norm(face[3] - face[0]))
    sans, _, serif = a.title.partition("|")
    runs = [(sans.strip(), a.font_sans)] + ([(serif.strip(), a.font_title)] if serif.strip() else [])
    face_mask = warp(render_line(runs, fw * 2, fh * 2, 0.62), face, (W, H))
    masks = [(face_mask, np.array(FACE_INK, np.float32))]
    if band is not None and a.band_text:
        bw = int(np.linalg.norm(band[1] - band[0]))
        bh = int(np.linalg.norm(band[3] - band[0]))
        band_mask = warp(render_line([(a.band_text, a.font_sans)], bw * 2, bh * 2, 0.62), band, (W, H))
        masks.append((band_mask, np.array(BAND_INK, np.float32)))
    face_area = np.zeros((H, W), np.uint8)
    cv2.fillConvexPoly(face_area, face.astype(np.int32), 1)

    # The panel's brightness per frame (in the reference geometry), relative to its brightest frame.
    lum = []
    for img, hm in zip(frames, homs):
        back = cv2.warpPerspective(img, np.linalg.inv(hm), (W, H))
        gray = cv2.cvtColor(back, cv2.COLOR_BGR2GRAY)
        lum.append(float(gray[face_area > 0].mean()))
    top = max(lum)

    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
         "-i", str(a.src), "-map", "0:v", "-map", "1:a?", "-c:v", "libopenh264", "-b:v", "12M", "-pix_fmt", "yuv420p",
         "-c:a", "copy", str(a.out)],
        stdin=subprocess.PIPE,
    )
    report = []
    for img, hm, l in zip(frames, homs, lum):
        k = (l / top) ** 1.2  # letters dim with the panel
        out = img.astype(np.float32)
        for mask, ink in masks:
            m = cv2.warpPerspective(mask, hm, (W, H))[..., None]
            ink_bgr = ink[::-1] * k
            out = out * (1 - m) + ink_bgr * m
        enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
        corners = cv2.perspectiveTransform(face.reshape(-1, 1, 2), hm).reshape(-1, 2)
        report.append({"brightness": round(l, 1), "k": round(k, 3), "face": corners.round(1).tolist()})
    enc.stdin.close()
    enc.wait()
    if a.report:
        a.report.write_text(json.dumps(report, indent=1))
    drift = max(float(np.abs(np.array(r["face"]) - face).max()) for r in report)
    print(f"wrote {a.out}: {len(frames)} frames, panel brightness {min(lum):.0f}-{top:.0f}, max corner drift {drift:.1f} px")


if __name__ == "__main__":
    main()
