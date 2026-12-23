# Example: "The Planet That Talks Back" (60.5 s, voiced)

The v1.2 worked example, ported as a 2.0 project: `plan/story.py` holds its 49 word-anchored shots and tags unchanged
(`plan/SHOTS_v1.2.md` is the v1.2 shot table for reference). Every set, character and prop it needs is in the library.
The voice-over is not included. To make it: record or generate the script (the "spoken during the shot" column of
`SHOTS_v1.2.md`), then `PY tools/transcribe.py ... vo/timings.json`, `PY tools/plan_src.py examples/planet-short`, and
stage `shots.py` (see `template/shots.py`).
