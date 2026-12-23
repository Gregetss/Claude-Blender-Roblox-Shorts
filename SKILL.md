---
name: blocky-shorts-2
version: 2.0.0
description: Make vertical "in this world…" animated Shorts with blocky toy-like 3D characters (our own original characters and worlds), rendered in Blender 5.2 by Claude - the user never opens Blender - with a photographed cinema look by default (golden hour, haze, film colour, a real 24-70 lens with focus pulls, a camera operator, detailed characters). The v1.2 story formula (rule, hook, twist, ending, titles), the v1.2 look rebuilt with real light (Eevee raytracing, GI, soft shadows, volumetric shafts), painted-vinyl and procedural PBR materials, faces in relief that act (blinks, gliding brows, popping mouths, real tears), real rigid-body physics, fire, smoke, sparks and dust; a library of every v1.2 character and set built from the same design data (planet store, kid's room, shop in space, the living Earth town, 13 planet kinds); word-anchored shots (hard cuts every ~1.4 s, push-ins), numeric raycast checks, half-size drafts and a two-critic loop, Poppins pop captions, -14 LUFS mix, QA, a GPU lock. Use when planning, scripting, voicing, building, rendering, reviewing or fixing a blocky 3D Short, or adding blocky characters or sets.
---

# Blocky Shorts 2.0.0

Vertical Shorts (1080×1920, 30 fps) in a blocky-avatar world: rigid toy characters with raised decal faces, cinematic
light, a hard cut every ~1.4 s on the words, a camera that never rests. Version 2.0 keeps the v1.2 story formula,
characters, worlds, pace and workflow, and renders every 3D frame in **Blender** (Eevee for films, Cycles for stills),
driven entirely by scripts: **you (Claude) do all the Blender work; the user never opens Blender.** The look is
photographed by default (`references/LOOK.md`), the characters carry a detail pass (`references/DETAIL.md`).
History: `CHANGELOG.md`. Members start with `START_HERE.md`; their prompts are in `PROMPTS_FOR_MEMBERS.md`.
This skill is `blocky-shorts-2`; if a 1.2 `blocky-shorts` skill is also installed, follow THIS folder's files.

**Setup check first:** `tools/blender/` must hold Blender 5.2.4 and `.venv/` must exist; otherwise ask the user to run
`install.ps1` (Windows) or `install.sh` (Mac) — see `INSTALL.md`. All commands: `PY` = `.venv\Scripts\python -I`
(Mac: `.venv/bin/python -I`; in Git Bash on Windows: `.venv/Scripts/python.exe -I`), run from this folder.

| file | what |
|---|---|
| `references/scripts.md` | the story formula: hook at 0.0 s, the world's rule, twist at ~70 %, ending, length, titles |
| `references/style.md` | the look as rules and numbers (v1.2, still the target), with the 2.0 notes at the top |
| `references/blender.md` | the engine: three space, characters, faces, sets, light, materials, fx, physics, budget |
| `references/render.md` | every command, presets, render budget, GPU lock, QA, Mac |
| `references/critic.md` | the critic loop: packet, the brief, two critics, plateau, cinema-look checks |
| `references/LOOK.md` | the photographed look (the default), `--look draft` for speed, `v12`, every key |
| `references/DETAIL.md` | the character detail pass and its extras per actor |
| `references/SIGN_WORDS.md` | every word on a sign in the world, invented and web-checked (add yours) |
| `references/voice.md` | voice-over: ElevenLabs (the user's own key, samples first) or the user's wav; word timing |
| `references/library.md` | using and extending the library (`library/CATALOG.md`) |
| `references/pitfalls.md` | every defect found in testing (v1.2 rounds 1-3 + the Blender port) and its rule |
| `blender/` (GPL-3.0-or-later) | the engine (`engine/*.py`), `render_plan.py`, `sheet.py`, `testframes.py`, `bench.py`. Also GPL-3.0-or-later: every file that imports bpy (runs inside Blender), i.e. `template/shots.py` and `examples/*/shots.py` (marked in their headers); a new project's `shots.py` copied from the template is GPL too |
| `tools/` (MIT) | plan, render, assemble, captions, voice, QA, critic, library, GPU lock (no bpy) |
| `library/` | design data (`design/*.json`, ported from v1.2), `CATALOG.md`, sheets, two contact sheets |
| `template/` | a 3-shot, 4.5 s project that renders out of the box (copy it for a new Short) |
| `examples/say_it/` | "Say It" (22 s, 20 shots): the cinema look, light blocks, a car, the domed rocket, space |
| `examples/laugh_float/` | "Laugh Float" (19.8 s, 16 shots): laugh, float, kick, dance, a fixed golden sun |
| `examples/planet-short/` | "The Planet That Talks Back": the v1.2 49-shot word-anchored plan |

## Workflow: idea → final (show the user at each ★)
1. **Idea + script ★** with `references/scripts.md`: one rule everyone has, a visible effect, a named friend at
   stake, twist at ~70 %, ending back on the rule. ~260 words/min. Made-up names only; web-check every sign word.
2. **Voice-over ★** (`references/voice.md`): ElevenLabs with the user's own key (read from `.env.local` by the code;
   never open, print or ask for it), **samples first**, then the build; or the user's own wav. Then word timing:
   `PY tools/transcribe.py <project>/vo/voice.wav <project>/vo/script.txt <project>/vo/timings.json`.
3. **Plan on the words ★**: copy `template/` to a new project folder; in `plan/story.py` anchor every shot to a word
   (`(line, "word", nth)`), a cut every ~1.25-1.5 s, the world in frame 0; `PY tools/plan_src.py <project>` →
   `plan/plan.json` + `plan/SHOTS.md`.
4. **Cast and sets from the library** (`library/CATALOG.md`, look at the sheets). New ones only when nothing is close
   (`references/library.md`).
5. **Stage** in `<project>/shots.py` (the template shows the pattern; `examples/say_it` and `examples/laugh_float`
   show the cinema look, lenses in mm with `cams.mm`, rack focus, orbits, zero-g, acting): poses as pure functions of t
   (`motion.base/walk/sit`, `pop()` on big moves ≥ 0.7 s); `alive()`, springs, blinks and emotion glides are added
   by the renderer. Lenses: subject + offset or a fixed position (`cams.py`), push-in built in. Everyone acts in
   every shot: walk, gesture, use props, react on the word.
6. **Numbers first:** `PY tools/render.py <project> draft --check` until 0 issues (LENS_IN, BLOCKED, FACE_HIDDEN,
   OVERLAP, FRAMING, FACING; raycasts on every frame).
7. **Test frames ★** of every shot: `PY tools/render.py <project> still --frames <one per shot>`; look at them.
8. **Critic loop on half-size drafts ★** (`references/critic.md`): `PY tools/render.py <project> draft`,
   `PY tools/assemble.py <project> draft --voice vo/voice.wav`, two strict critics, fix shared notes on test frames,
   repeat; stop at the plateau and show the user.
9. **Final ★**: `PY tools/render.py <project> final` (measured on an RTX 4060 Ti 8 GB: 10-12 min per 10 s, about
   70 min for 60 s; drafts 3.5-8 min per 10 s; `INSTALL.md`), then
   `PY tools/assemble.py <project> final --voice vo/voice.wav [--music <licensed bed>] [--sfx <licensed whoosh>]`.
10. **QA ★**: `out/qa.json` must pass (1080×1920, 30 fps, frame count, cuts on words, −14 LUFS ±0.5, ≤ −1 dBTP);
    look at frames extracted from the final MP4 (captions readable, faces above the caption band, nothing cut).

## Rules
- **Original only:** our characters, world, rules and stories. No game logos, avatars, textures, meshes, names or
  lookalikes; no real brands or celebrities. Every sign word invented and web-checked.
- **Every frame is a pure function of its time:** no randomness without a seed; physics baked from a fixed state
  (`physics.check()` re-bakes and compares); nothing carried from frame to frame.
- **Nobody stands still, the camera never rests:** `alive()` on everyone, a push-in in every shot, still frames < 6 %.
- **Faces read:** never cut by the frame, above the caption band (bottom 32 %), turned to the lens in face shots,
  nothing between the lens and the face; checked numerically before every render.
- **One GPU job at a time:** every Blender or Remotion render goes through `tools/gpu_lock.py` (the tools do it); it
  also waits while any other Blender render runs (kits that take no lock).
- **Keep every version**: `renders/<preset>/` is overwritten by the next run of that preset, so give a version you
  want to keep its own folder (`render.py ... final --out final2`, then `assemble.py <project> final2`); sheets never
  overwrite; logs next to every render.
- **Test before rendering:** check every fix on a test frame; full renders only for review rounds.
- **Licences:** `blender/` and every file that imports bpy (runs inside Blender): `template/shots.py` and `examples/*/shots.py`, each marked GPL-3.0-or-later in its header are GPL-3.0-or-later (`blender/LICENSE`); everything else is MIT (`LICENSE`).
- **Licensed assets only:** the included OFL fonts; music and SFX only from files the user holds a licence for (none
  ship with the skill); textures procedural or CC0 with the source listed.
- **Never** open, print or cat a `.env` file, never ask for an API key in chat, never upload anything.
