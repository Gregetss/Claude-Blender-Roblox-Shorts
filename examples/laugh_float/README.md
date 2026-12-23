# Example: "Laugh Float" (19.8 s, 16 shots, silent with captions)

An original story: in this world, every time you laugh, you float. The hero floats like a balloon; his best friend
never laughs; faces, jokes and a dance fail; he laughs so hard he floats away; she grabs his hand, laughs, and they
float together.

What it shows (all of it is in the engine; this folder only stages it):
- the acting: `motion.laugh` (the body shakes in "ha" pulses, the mouth pulses with it), `motion.floating` (balloon
  bob, dangling legs), `motion.kick`, `motion.dance`, crossed arms, a catch by the hands (the rigid arms solved so the
  hands meet), hand in hand in the air, eyes that lead the head, a planted walk, directed blinks
- a LOOK of its own (a dict in `shots.py`): one golden-hour sun fixed in the world (`sun_dir`, no `cheat`), haze,
  AgX film, f/2.8 with the focus puller, a camera operator, handled-toy wear
- the DETAIL pass with extras per actor (locks, a watch; coil hair down the nape, a bracelet)
- the lawn: 95,000 grass blades, flowers, butterflies, leafy bushes and pines, woods on the far hills

Files: `plan/story.py` (shots and captions) -> `tools/plan_src.py` -> `plan/plan.json` + `plan/SHOTS.md`;
`shots.py` the staging and the lenses.

Make it (from the skill folder, `PY` = the venv Python with `-I`):
```
PY tools/render.py examples/laugh_float still --frames 40,300,560     # test frames
PY tools/render.py examples/laugh_float draft
PY tools/render.py examples/laugh_float final
PY tools/assemble.py examples/laugh_float final --silent --grain 5 --name laugh_float
```
