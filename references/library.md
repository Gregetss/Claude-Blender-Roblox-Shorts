# The library

`library/CATALOG.md` lists every character and set with its sheet. Pick from it first; build new ones only when
nothing is close.

## Design data
`library/design/*.json` is the v1.2 library's data (looks, body spec, scales, layouts, moods, planet kinds), ported by
`tools/port_v12.py` (`--check` compares it with a v1.2 folder). The engine reads only this data, so a new look is
data, not code.

## A new character
1. Add a look to `library/design/looks.json` (same fields as v1.2's `Look`: skin, shirt, pants, shoes, sole, hair,
   hairStyle antennae | antenna1 | shaggy | puffs, accent, print bolt | heart | ring | star | bow, cheeks, eyeScale,
   belt, cuffs, kicks, acc {hat, bag, apron, glasses, goggles, jetpack, badge, helmet, headset, wrist, backpack}).
2. One silhouette each (an accessory set), one saturated colour each; never near-black clothes; spread skin tones.
3. `PY tools/libbuild.py chars --only <ID>` → `library/sheets/char_<ID>.jpg`; look at it; rebuild the contact sheet.

## A new set
Write a class in `blender/engine/sets.py` (or a module next to it) with the `_Anim` pattern: build in three space
under one root, animate in `set(rec, frame, t)`. Rules: foreground, middle and background in every lens; 15-40 props per
framing; practicals are real lights (≤ 3 near faces, ≥ 1 m from faces); made-up words only (web-checked). Add it to
`tools/libbuild.py` (`SETS`, notes, spots) and to `sheet.py setsheet` with three tested lenses; build its sheet.

## Planets
13 kinds in `design/planets.json` (bands, rocky, rings, glow, atmosphere); `planets.Planet(name, p, r, kind, spin,
tilt)`, `planets.Earth(...)`. Time a planet's spin so its feature faces the lens in its insert.
