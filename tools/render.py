# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""Render a project's plan in Blender (through the GPU lock, full output in a log, timings printed).

    python tools/render.py <project> draft|test|final|still [--shots S01,S02] [--frames 30,60] [--check]
                           [--out NAME] [--look cinema|draft|v12] [--resume]
Presets (blender/engine/core.py): draft = half size, 8 samples, no motion blur (critic rounds); test = half size,
16 samples, motion blur; final = full size, 32 samples, raytracing, motion blur; still = 64 samples (test frames).
--out NAME: the frames go to <project>/renders/NAME (a relative name is always inside the project's renders/, from
any folder; an absolute path is used as is). Default <project>/renders/<preset>.
--look: cinema (the default), draft (fast: no haze, no depth of field, no detail pass) or v12 (the flat v1.2 rig);
overrides LOOK in shots.py for this run (references/LOOK.md)."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        raise SystemExit(__doc__)
    proj, preset = os.path.abspath(a[0]), a[1]
    extra = a[2:]
    out = os.path.join(proj, "renders", preset)
    if "--out" in extra:  # the report and the log live where the frames go (else a stale report was summarised)
        i = extra.index("--out")
        o = extra[i + 1]
        out = o if os.path.isabs(o) else os.path.join(proj, "renders", o)  # never <cwd>/<out>
        extra = extra[:i] + ["--out", out] + extra[i + 2:]
    os.makedirs(out, exist_ok=True)
    log = os.path.join(out, f"render_{time.strftime('%H%M%S')}.log")
    dt = common.run_blender(os.path.join(common.BLENDER_DIR, "render_plan.py"), [proj, preset] + extra, log)
    tag = "check" if "--check" in extra else "render"
    rp = os.path.join(out, f"{tag}_report.json")
    r = json.load(open(rp)) if os.path.exists(rp) else {}
    n = sum(s.get("frames", 0) for s in r.get("shots", {}).values())
    what = "checks only, no frames rendered" if tag == "check" else f"{n} frames"
    print(f"{tag}: {dt:.1f} s wall, {what}, {len(r.get('issues', []))} check issues; log {log}")
    for i in r.get("issues", [])[:20]:
        print("  CHECK", i["shot"], i["frame"], i["kind"], i["who"], i["detail"])


if __name__ == "__main__":
    main()
