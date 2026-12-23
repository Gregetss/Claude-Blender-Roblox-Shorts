# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""Compare two renders of the same plan: N frame-matched moments (same frame numbers from both) and a side-by-side
video (A left, B right, labelled).

    python tools/side_by_side.py <A.mp4> <B.mp4> <out_dir> <frame> <frame> ... [--labels "v1.2 (Remotion)" "2.0 (Blender)"]"""
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

FF = shutil.which("ffmpeg") or "ffmpeg"


def frame(video, n, out):
    subprocess.run([FF, "-v", "error", "-y", "-i", video, "-vf", f"select=eq(n\\,{n})", "-fps_mode", "passthrough", "-frames:v", "1", out], check=True)


def main():
    a = sys.argv[1:]
    labels = ["A", "B"]
    if "--labels" in a:
        i = a.index("--labels")
        labels = a[i + 1:i + 3]
        a = a[:i]
    A, B, out = a[0], a[1], a[2]
    frames = [int(x) for x in a[3:]]
    os.makedirs(os.path.join(out, "moments"), exist_ok=True)
    pairs = []
    for n in frames:
        pa = os.path.join(out, "moments", f"{n:04d}_A.png")
        pb = os.path.join(out, "moments", f"{n:04d}_B.png")
        frame(A, n, pa)
        frame(B, n, pb)
        ia, ib = Image.open(pa).convert("RGB"), Image.open(pb).convert("RGB")
        w, h = ia.size
        S = Image.new("RGB", (w * 2 + 12, h + 90), compose.BG)
        S.paste(ia, (0, 90))
        S.paste(ib, (w + 12, 90))
        d = ImageDraw.Draw(S)
        compose.label(d, (16, 20), f"{labels[0]}   frame {n}", 44)
        compose.label(d, (w + 28, 20), f"{labels[1]}   frame {n}", 44)
        p = os.path.join(out, "moments", f"moment_{n:04d}.jpg")
        S.save(p, quality=90)
        pairs.append(p)
    compose.grid(os.path.join(out, "moments.jpg"), 3, 700, "The same frames: A (left) and B (right)", [f"{p}:frame {n}" for p, n in zip(pairs, frames)])
    fnt = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "fonts", "Poppins-ExtraBold.ttf").replace("\\", "/").replace(":", "\\:")
    vf = (f"[0:v]drawtext=fontfile='{fnt}':text='{labels[0]}':x=30:y=30:fontsize=46:fontcolor=white:borderw=4:bordercolor=black[a];"
          f"[1:v]drawtext=fontfile='{fnt}':text='{labels[1]}':x=30:y=30:fontsize=46:fontcolor=white:borderw=4:bordercolor=black[b];"
          f"[a][b]hstack=inputs=2,scale=1080:960:flags=lanczos[v]")
    subprocess.run([FF, "-v", "error", "-y", "-i", A, "-i", B, "-filter_complex", vf, "-map", "[v]", "-c:v", "libx264", "-crf", "17",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(out, "side_by_side.mp4")], check=True)
    print("wrote", out, len(pairs), "moments + side_by_side.mp4")


if __name__ == "__main__":
    main()
