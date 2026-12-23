# Upgrading from Blocky Shorts 1.2

**2.0 is a separate skill, not an update.** 1.2 renders with Remotion and three.js (Node, a web browser engine);
2.0 renders with Blender 5.2. Keep both: they don't share files. Unzip 2.0 into its own folder and open Claude Code
there; your 1.2 projects keep working in 1.2. The skill is named `blocky-shorts-2` so it never replaces an installed
`blocky-shorts` (1.2).

## What is the same
- The characters: the same 14 looks (the dad, the kid, the kid in pyjamas, the seller, the crowd, the humans) built
  from the same design numbers, the same blocky family (U = 0.27 m, rigid limbs, decal faces).
- The worlds: the planet store, the kid's room, the shop in space, Earth's town, the planets.
- The story formula (`references/scripts.md`): one rule, the hook at 0.0 s, the friend at stake, the twist at ~70 %,
  the ending back on the rule.
- The workflow: idea, script, voice, plan on the words, cast and sets, numeric checks, test frames, half-size drafts
  with two critics, final, QA. The plan format (`plan/story.py` → `plan_src.py`) and the pop captions.
- The pace: a hard cut every ~1.4 s on its word, a push-in in every shot, nobody standing still.

## What is new
- **Real light** in Blender: raytracing, global illumination, soft shadows, light shafts, glass, fire that lights the
  scene.
- **The cinema look by default** (`references/LOOK.md`): golden hour with the sun behind every subject, haze, film
  colour, a real 24-70 lens with shallow focus and focus pulls, a camera operator, a 180 degree shutter, toys that
  have been handled. `--look draft` for speed, `LOOK = "v12"` for the flat 1.2 light.
- **Characters with detail** (`references/DETAIL.md`): folds, hair strands, collars, stitching, laces, a watch.
- **Faces in relief** that act all the time: blinks, gliding brows, popping mouths, real tears.
- **More acting**: laugh, float, kick, dance, hop, zero gravity, a walk with planted feet, hands that really hold.
- **Photographed space**: a realistic Earth with weather and a glowing atmosphere, the Moon, a sunrise from orbit.
- **Two new examples**: `examples/say_it` and `examples/laugh_float`.
- **Captions** that never jump between lines and stay readable on bright skies.

## What it costs
Blender is slower than 1.2: a 10 s piece takes 3.5-8 minutes as a half-size draft and 10-12 minutes as a final on
an RTX 4060 Ti 8 GB (1.2 rendered a whole 60 s Short in about 4 minutes). Measured numbers: `INSTALL.md`.

## Moving a 1.2 project
Your `plan/story.py` and voice files carry over unchanged. The staging is new: 2.0 stages shots in a Python file
(`shots.py`, the same ideas as 1.2's stage functions); copy `template/` and ask Claude to port your shots.
