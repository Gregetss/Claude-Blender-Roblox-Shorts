# Changelog

## 2.0.0 — Blender engine (community)
New against 1.2 (the three.js / Remotion skill). 2.0 is a separate skill: both can be installed side by side
(`UPGRADING_FROM_1.2.md`).

**The engine**
- Every 3D frame is rendered in Blender 5.2.4 (Eevee for films, Cycles optional for stills), driven by scripts: you
  never open Blender. No Node, Remotion or three.js needed. Installers for Windows (`install.ps1`) and Mac on Apple
  Silicon (`install.sh`, written and reviewed, not yet run on a real Mac) download Blender from blender.org and check
  its SHA-256 against blender.org's file and a pinned value. Blender is never bundled.
- The v1.2 library rebuilt from the same design data (`library/design/*.json`): all 14 looks, the planet store (day,
  whisper, golden), the kid's room (night, golden), the shop in space, Earth's town (day, night), 13 planet kinds +
  Earth, every prop. Sheets per character and set, two contact sheets, `library/CATALOG.md`.
- Real light (raytracing, GI, soft shadows, volumetric shafts, neon signs as area lights); faces in relief that act
  (blinks, gliding brows, popping mouths, faces that never freeze, refractive tears); 3D Poppins text on every sign.
- Effects: rocket fire, smoke, sparks drawn as streaks, embers, dust, chips, glints, motes; real rigid bodies; grass
  and leaves in one wind.
- Raycast checks before rendering (lens inside, blocked view, hidden face, overlap, framing, facing): every frame in
  drafts, tests and test frames, every 2nd frame in finals.

**The cinema look, by default** (`references/LOOK.md`, `references/DETAIL.md`; from the Laugh Float and Say It Shorts)
- Golden hour with the sun cheated behind every subject, a soft key beside the lens, haze, AgX film, a 24-70 lens on a
  full-frame camera (`cams.mm`), f/2.8 with the focus puller and rack focus (`cams.rack`), a camera operator, lens
  orbits, a 180 degree shutter, handled-toy wear, film grain at assembly, a fade-out ending.
- The character detail pass: folds, hair strands and coils, collars, hems, stitching, laces, toe caps; extras per
  actor (locks, nape hair, a watch, a bracelet).
- `--look draft` (or `LOOK = "draft"`): the same shots without haze, depth of field, wear and detail, for speed.
  `LOOK = "v12"`: the flat v1.2 rig.
- Photographed space (`engine/space.py`): a procedural Earth with weather and lit atmosphere shells, the Moon, a
  sunrise over the limb, the Earth cheated behind close-ups, zero-g floating; a glass-domed rocket with Fresnel glass.
- The acting kit: laugh, float, kick, dance, hop, a planted walk (no foot skate), eyes that lead the head, directed
  and expression-change blinks, solved arms so hands meet and hold.

**Tested from the zip** on a clean folder (installer, the template, and a new 17.6 s voiced Short made with the
skill's own workflow). Fixed on the way: PyAV pinned to 15.1.0 (faster-whisper 1.2.1 broke on 19.x), the shot sheet
and critic tools read the project's `plan/plan.json`, a voice shorter than the picture no longer shortens the film,
names keep their capitals in captions (`KEEP_CASE` in `plan/story.py`), `motion.clap_pose()` (hands that meet),
`tools/bench.py` projects from measured Shorts (never faster than measured).

**Examples**: `examples/say_it/` (22 s, 20 shots) and `examples/laugh_float/` (19.8 s, 16 shots), both silent with
captions; `examples/planet-short/` (the v1.2 49-shot plan).

**Pipeline**
- Word-anchored plans (`tools/plan_src.py` → `plan.json`), one Blender process per plan, per-shot baking, presets
  draft / test / final / still, `--resume` after a crash, render reports with seconds per frame.
- Assembly: hard cuts read as an image sequence (exact on every cut), the v1.2 pop captions burned with libass: never
  auto-wrapped (a long chunk shrinks or splits into two fixed lines), fully opaque with a strong outline and shadow;
  voice + licensed SFX/music, −14 LUFS / ≤ −1 dBTP, QA json, shot sheet.
- Voice: ElevenLabs with your own key (samples first) or any wav of your own (tested with a local Windows voice);
  word timing with faster-whisper on the CPU; or no voice at all, captions only.
- `tools/render.py --out NAME` always writes into the project's `renders/NAME` (it wrote to the current folder).
- `tools/gpu_lock.py` also waits for other running Blender renders.
- Sign words: every one invented and web-checked (`references/SIGN_WORDS.md`).
- Licences: `blender/` GPL-3.0-or-later; everything else MIT.

## 1.2 (community)
The premium pass in three.js (see the v1.2 skill).
