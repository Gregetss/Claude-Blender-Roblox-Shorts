# Example: "Say It" (22 s, 20 shots, silent with captions)

An original story, made as a showreel of the 2.0 engine. In this world, whatever you describe gets built: a house
(she says "boring"), a car (a fast one), a rocket. Liftoff. In space she asks him to describe the view, and for once
he has no words. No brand name or logo on screen.

What it shows (all of it is in the engine; this folder only stages it):
- the cinema LOOK: golden hour with the sun cheated behind every subject (`cheat`), a soft key beside the lens
  (`key`), haze, AgX film, a 24-70 lens (`cams.mm`) on a full-frame sensor, f/2.8 with the focus puller, a rack focus
  (`cams.rack`, S07), a camera operator (`handheld`), an orbit (S15, lens `orbit=`), a 180 degree shutter
- the character DETAIL pass (folds, hair strands and locks, collars, stitching, laces, a watch, a bracelet)
- light blocks that fly in and build things, a toy car that launches past the lens, a house that rises
- the glass-domed rocket (`space.domed_rocket`: a dithered bubble for close-ups, a blended one with a tinted edge for
  the wides), ignition sparks drawn as streaks (`fx.streak`), fire, smoke, dust
- deep space (`space.DeepSpace`): the procedural Earth with lit atmosphere shells, the Moon, a sunrise over the limb
  (S18: lens `key_dir` + `fill_k`), the Earth cheated behind the close-ups (`space.earth_behind`), zero-g floating
  (`motion.floating`)
- the acting: hops (`motion.hop`), a laugh, crossed arms, townsfolk who stop and point

Files: `plan/story.py` (shots and captions) -> `tools/plan_src.py` -> `plan/plan.json` + `plan/SHOTS.md`;
`shots.py` the staging and the lenses.

Make it (from the skill folder, `PY` = the venv Python with `-I`):
```
PY tools/render.py examples/say_it still --frames 20,95,380,545      # test frames (about 1 min)
PY tools/render.py examples/say_it draft                             # half-size draft
PY tools/render.py examples/say_it final
PY tools/assemble.py examples/say_it final --silent --grain 5 --fade-out 0.8 --name say_it
```
Renders land in `examples/say_it/renders/`, the film in `examples/say_it/out/`. Measured times: `INSTALL.md`.
