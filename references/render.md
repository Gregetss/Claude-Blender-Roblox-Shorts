# Render pipeline, budget and QA

All commands from the skill folder. `PY` = `.venv\Scripts\python -I` (Mac: `.venv/bin/python -I`).

## A project
```
<project>/plan/story.py      the story: shots anchored to words (or seconds), tags      (copy template/)
<project>/vo/                voice.wav, script.txt, timings.json                      (references/voice.md)
<project>/shots.py           the staging: SETS, CAST, MOOD, LENS, stage()              (GPL: it runs inside Blender)
<project>/plan/plan.json     written by tools/plan_src.py
<project>/renders/<preset>/<shot>/<frame>.jpg|png  + render_report.json, check_report.json, logs
<project>/out/               <name>_<preset>.mp4, qa.json, captions.ass, shot sheet
```

## Commands
```
PY tools/plan_src.py <project>                               plan.json + SHOTS.md (re-run after every VO change)
PY tools/render.py <project> draft --check                   numeric checks on every frame (no render)
PY tools/render.py <project> draft --look draft              fast blocking: no haze, no depth of field, no detail (LOOK.md)
PY tools/render.py <project> still --frames 31,77,120        test frames (one per shot)
PY tools/render.py <project> draft [--shots S01,S02]         half-size draft (critic rounds)
PY tools/render.py <project> final [--resume]                full quality (--resume keeps frames already written)
PY tools/render.py <project> final --out final2              a second version: frames in <project>/renders/final2
                                                             (a relative --out is always inside the project's renders/)
PY tools/assemble.py <project> draft|final --voice vo/voice.wav [--music bed.wav] [--sfx whoosh.wav] [--silent]
                     [--grain 5] [--fade-out 0.8] [--name short]   (the renders folder name: draft, final, final2...)
PY tools/shot_sheet.py <video> <sheet.jpg>                   the middle frame of every shot, labelled
PY tools/critic.py <video> <voiced.mp4>                      sync, static >= 2 s, caption edges, sound (v1.2)
PY tools/region_flicker.py <video> f0 f1 x y w h             strobing inside a fire / glow region (v1.2)
PY tools/flicker.py / analyze_pacing.py / measure.py / compare.py   (v1.2 QA scripts)
PY tools/libbuild.py all                                     library sheets, contact sheets, CATALOG.md
PY tools/bench.py                                            this machine's speed -> tools/bench.json
```

Silent Shorts: `assemble.py <project> draft --silent` (no `--voice`); the captions come from `plan/plan.json` (the
`CAPTIONS` of `plan/story.py` for a silent Short, the voice's words for a voiced one). The film is
`<project>/out/<name>_<preset>.mp4` (default name `short`: `out/short_draft.mp4`), with `out/qa.json`,
`out/captions.ass` and the shot sheet `out/<name>_<preset>_shots.jpg`.

Assembly reads the frames as a numbered image sequence (hard links). Never feed them through an ffmpeg concat list with
per-file durations: under `-r 30` it duplicated the first frame and every cut landed one frame late.

## Presets (`blender/engine/core.py`)
| preset | size | Eevee samples | raytracing | motion blur | use |
|---|---|---|---|---|---|
| draft | 540×960 | 8 | probe | off | critic rounds, timing (checks on every frame) |
| test | 540×960 | 16 | screen | on | motion tests, previews (checks on every frame) |
| final | 1080×1920 | 32 | screen | on (cinema: 180°; v12: 126°, per shot 72° / 45°) | the film (checks on every 2nd frame) |
| still | 1080×1920 | 64 | screen | off | test frames, sheets (checks on every frame) |

## Budget (RTX 4060 Ti 8 GB, measured with the 2.0.0 cinema look and checks)
Per 10 s of Short: draft 3.5-8 min, test about 7 min, final 10-12 min (up to 16 when the GPU is shared). A 60 s
Short: draft 20-45 min, final about 70 min. Table and sources: `INSTALL.md`. The flat v1.2 benchmark scene alone:
draft 0.14 s/frame, final 0.67 s/frame.
Levers if over budget: draft samples 8 → 6, volume tile 8 → 16, fewer grass blades far from the lens, raytracing off on
wides, final samples 32 → 24. The renderer rebuilds a set only when the set changes (shaders compile once per run).
Disk: drafts are JPEG; finals PNG (~3 MB each: ~6 GB per 60 s); delete final frames after the MP4 passes QA.

## One GPU job at a time
`tools/gpu_lock.py` (from v1.2): an OS file lock (released on exit, even after a crash) shared with v1.2's Remotion
renders, plus a wait while any other Blender process runs (other Blender tools that take no lock: we wait for them;
they do not wait for us). Every tool that renders uses it.

## QA after every assembly (`out/qa.json`)
1080×1920, 30 fps, frame count = plan, every cut within 1 frame of its word (of its second, for a silent plan),
−14 LUFS ±0.5, true peak ≤ −1 dBTP. A half-size draft is scaled to 1080×1920 at assembly, so it passes the size check;
a silent Short has no sound, so `lufs` and `dbtp` are null and only the four picture checks run.
Then the shot sheet, then 20 full frames weighted to flagged shots (faces above the caption band, nothing cut, no haze
over faces, no hot specular spots, fire not hidden in the ground, particles not blobbing near the lens).

## Mac
Same commands with `.venv/bin/python`. Blender runs on Metal (Eevee and Cycles; no OptiX); expect 1.5-3× slower renders
on base M-series chips: `tools/bench.json` says which draft size keeps a 60 s draft near 10 minutes. `gpu_lock.py`
uses `flock`; the Blender process scan uses `ps`. The Mac installer is written but has not been tested on a Mac yet.
