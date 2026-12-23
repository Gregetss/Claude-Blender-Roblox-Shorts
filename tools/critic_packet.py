# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""A critic packet from a video + its plan: frames at the middle (and 25 % / 75 %) of every shot, labelled, in grids,
plus the brief (references/critic.md) and the shot list. Give the folder to two fresh critic agents.

    python tools/critic_packet.py <video.mp4> <plan.json> <out_dir> [--per-shot 3]"""
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose  # noqa: E402

FF = shutil.which("ffmpeg") or "ffmpeg"


def main():
    a = sys.argv[1:]
    video, plan_p, out = a[0], a[1], a[2]
    per = int(a[a.index("--per-shot") + 1]) if "--per-shot" in a else 3
    plan = json.load(open(plan_p, encoding="utf-8"))
    os.makedirs(out, exist_ok=True)
    fr = os.path.join(out, "frames")
    os.makedirs(fr, exist_ok=True)
    items = []
    fps = plan.get("fps", 30)
    for s in plan["shots"]:
        n = s["f1"] - s["f0"] + 1
        for k in range(per):
            f = s["f0"] + int(n * (k + 1) / (per + 1))
            p = os.path.join(fr, f"{s['id']}_{f:05d}.jpg")
            subprocess.run([FF, "-v", "error", "-y", "-ss", f"{f / fps + 0.001:.4f}", "-i", video, "-frames:v", "1", "-q:v", "3", p], check=True)
            items.append(f"{p}:{s['id']} f{f}")
    chunk = 12
    for i in range(0, len(items), chunk):
        compose.grid(os.path.join(out, f"frames_{i // chunk + 1}.jpg"), 6, 300, "", items[i:i + chunk])
    brief = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "references", "critic.md"), encoding="utf-8").read()
    shots = "\n".join(f"- {s['id']} {s['t']:.2f}-{s['end']:.2f} s ({s['set']}): {s['note']}" for s in plan["shots"])
    caps = "\n".join(f"- {c['a']:.2f}-{c['b']:.2f} s: {c['text']}" for c in plan.get("chunks", []))
    open(os.path.join(out, "PACKET.md"), "w", encoding="utf-8").write(
        f"# Critic packet: {plan.get('title', '')}\n\nVideo: `{os.path.basename(video)}` (silent comparison clip). Frames: `frames_*.jpg` "
        f"({per} per shot, labelled shot + frame).\n\n## Shots\n{shots}\n\n## Captions\n{caps}\n\n## The brief\n{brief}\n")
    print("packet:", out, len(items), "frames")


if __name__ == "__main__":
    main()
