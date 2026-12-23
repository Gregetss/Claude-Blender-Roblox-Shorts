# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""One labelled frame from the middle of every shot of a render, tiled into a sheet (to review a whole film shot by shot).

    python tools/shot_sheet.py <project>/out/short_final.mp4 <project>/out/short_final_sheet.jpg [cols] [offset_s] [--plan P]

Shot times come from the project's plan/plan.json (tools/plan_src.py), found next to the video's out/ folder or given
with --plan. offset_s = the time of the render's first frame (0 for a full render). Never overwrites: refuses an
existing output.
"""
import json, subprocess, sys, tempfile
from pathlib import Path


def find_plan(video, argv):
    """the project's plan/plan.json: --plan <path>, else <project>/plan/plan.json for a video in <project>/out/"""
    if "--plan" in argv:
        p = Path(argv[argv.index("--plan") + 1])
    else:
        p = Path(video).resolve().parent.parent / "plan" / "plan.json"
    if not p.exists():
        sys.exit(f"no plan at {p}: pass --plan <project>/plan/plan.json (the video is usually <project>/out/<name>.mp4)")
    return json.loads(p.read_text(encoding="utf8"))["shots"]

argv = sys.argv[1:]
pos = [a for i, a in enumerate(argv) if a != "--plan" and (i == 0 or argv[i - 1] != "--plan")]
video, out = pos[0], Path(pos[1])
cols = int(pos[2]) if len(pos) > 2 else 7
offset = float(pos[3]) if len(pos) > 3 else 0.0
if out.exists():
    sys.exit(f"{out} already exists: every sheet is kept, pick a new name")
shots = find_plan(video, argv)
font = (Path(__file__).resolve().parent.parent / "assets" / "fonts" / "Poppins-ExtraBold.ttf").as_posix().replace(":", "\\:")  # quoted and colon-escaped in the filter (like assemble.py)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video], capture_output=True, text=True).stdout.strip().rstrip(","))
with tempfile.TemporaryDirectory() as tmp:
    tiles = []
    for s in shots:
        mid = (s["t"] + s["end"]) / 2 - offset
        if mid < 0 or mid > dur - 0.05:
            continue
        f = Path(tmp) / f"{s['id']}.jpg"
        label = f"{s['id']}  {s['t']:.1f}s"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{mid:.3f}", "-i", video, "-frames:v", "1",
                        "-vf", f"scale=216:-1,drawtext=fontfile='{font}':text='{label}':fontsize=17:fontcolor=white:borderw=3:bordercolor=black:x=8:y=8",
                        str(f)], check=True)
        if f.exists():
            tiles.append(f)
    rows = (len(tiles) + cols - 1) // cols
    lst = Path(tmp) / "list.txt"
    lst.write_text("".join(f"file '{t.as_posix()}'\n" for t in tiles), encoding="utf8")
    subprocess.run(["ffmpeg", "-v", "error", "-n", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-vf", f"tile={cols}x{rows}:padding=4:color=white", "-frames:v", "1", "-q:v", "3", str(out)], check=True)
print(f"{out}  ({len(tiles)} shots)")
