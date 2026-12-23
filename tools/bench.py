# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""Measure this machine's render speed (blender/bench.py: a blocky scene, draft and final Eevee settings) and write
tools/bench.json with the projected time of a 60 s Short in the cinema look.

    python tools/bench.py
Real Shorts are heavier than the benchmark scene. The factors are calibrated on the reference machine (RTX 4060 Ti
8 GB) against the slowest measured Short (the Say It example: street + space, checks included), so the projection
there equals what was measured (draft ~32 min, final ~72 min for 60 s) and never promises faster."""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

HEAVY_DRAFT = 8.0   # Say It draft 709 s / 22 s vs the bench draft on the reference machine
HEAVY_FINAL = 3.6   # Say It final 1588 s / 22 s vs the bench final


def main():
    out = tempfile.mkdtemp(prefix="blocky_bench_")
    common.run_blender(os.path.join(common.BLENDER_DIR, "bench.py"), [out], os.path.join(out, "bench.log"))
    b = json.load(open(os.path.join(out, "bench.json")))
    d = b["draft_50pct_8s"]["steady_mean_s"] * HEAVY_DRAFT
    f = b["final_100pct_32s"]["steady_mean_s"] * HEAVY_FINAL
    draft_min = d * 1800 / 60
    scale = 50 if draft_min <= 40 else max(30, int(50 * (40 / draft_min) ** 0.5))  # a slow GPU: smaller drafts
    res = {"measured": b, "projected_60s_draft_min": round(draft_min, 1), "projected_60s_final_min": round(f * 1800 / 60, 1),
           "recommended_draft_scale_pct": scale}
    json.dump(res, open(os.path.join(common.TOOLS, "bench.json"), "w"), indent=1)
    print(f"this machine, a 60 s Short in the cinema look: draft ~{draft_min:.0f} min, final ~{f * 1800 / 60:.0f} min "
          f"(projected from a benchmark; 10 s: draft ~{draft_min / 6:.1f} min, final ~{f * 1800 / 360:.1f} min)")


if __name__ == "__main__":
    main()
