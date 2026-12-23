# LOOK: the photographed look (cinema by default, draft for speed)

A Short in 2.0.0 is photographed: a sun, haze in the air, a film colour pipeline, a real 24-70 lens on a full-frame
camera, a focus puller, a camera operator, a 180 degree shutter and toys that have been handled. This is the
**default** for every new Short (the look of `examples/say_it` and `examples/laugh_float`). The data lives in
`blender/engine/look.py`; `render_plan.py` resolves it once per render and prints `LOOK cinema|draft|v12` in the log.

## The three modes
| mode | what you get | use it for |
|---|---|---|
| `cinema` (default) | everything below | test frames, critic drafts, finals |
| `draft` | cinema without the haze volume, the depth of field, the wear and the detail pass (same sun, lens, operator, shutter, framing) | fast blocking, timing, checks (about 20 % faster indoors, measured) |
| `v12` | the flat v1.2 game-engine rig: a key from the lens's front-left per shot, fill, rim, no film, no lens | comparing with v1.2, or a deliberately flat game look |

Choose it, strongest first:
```
PY tools/render.py <project> draft --look draft        # this run only (sets BLOCKY_LOOK)
LOOK = "draft"                                          # in shots.py: the whole project
LOOK = dict(...)                                        # in shots.py: your own look (replaces CINEMA: copy it, then edit)
(nothing)                                               # cinema
```
Do not mix up the **preset** (`draft` = half size, 8 samples; `final` = full size) with the **look** (`--look draft`
= cheaper shading). A critic draft is the `draft` preset with the cinema look: the critics judge the real look.

## Every key (look.CINEMA)
| key | default | what it does |
|---|---|---|
| `sun_dir` | (0, 15) | the world sun (azimuth deg: 0 = over the far houses, 90 = +x; elevation deg). Used when `cheat` is off |
| `cheat` | (28, 14) | cheat the sun **per setup** behind the subject: 28 deg off the lens axis, 14 deg up. Warm rims on hair and shoulders, glow in the haze, long shadows toward the lens. `None` = one fixed sun for the whole film (Laugh Float) |
| lens `sun_side=`, `sun_el=` | | per shot: move the cheated sun (e.g. 80 deg aside when it flares right behind a close-up) |
| `sun_color`, `sun`, `sun_angle` | "#ffbf7a", 7.0, 1.0 | golden-hour colour, strength, softness of the shadows (deg) |
| `amb` | 0.085 | the sky as ambient fill |
| `bounce`, `bounce_color` | 0.14, "#ffe0bf" | a weak reflector from the lens side |
| `sky_sat`, `sky_val`, `cloud_lit`, `cloud_dark` | 1.1, 0.95, ... | the painted sky behind the physical one (1.45 read over-blue) |
| `disc` | 0.4 | the sun disc in the sky |
| `haze` | ("#ffdcb4", 0.0024, 0.65, (160, 40, 160)) | colour, density, anisotropy, box size (m) of the haze volume. A box, never a world volume (Eevee renders a world volume black) |
| `air_end` | 260 | how far the haze reaches (m): the far hills fade |
| `wear` | 1.0 | handled-toy wear on painted plastic: dull finger patches, paint unevenness, dirt in the creases (skipped on glossy, emissive, glass) |
| `film` | ("AgX", "Punchy") | the view transform and look |
| `ev` | 0.5 | exposure on the outdoor (earth) mood |
| `mood_ev` | {"deep_space": 0.3} | exposure added per mood |
| `fstop` | 2.8 | depth of field on; the focus puller keeps the lens subject sharp. Lens `fstop=` per shot (4-8 on wides), lens `focus=` to focus elsewhere (`cams.rack(a, b, t0, t1)` = a focus pull) |
| `handheld` | 1.0 | a camera operator (slow aim drift, tremor, roll); lens `handheld=` scales it per shot (3 on a liftoff, 0.5 on a still close-up) |
| `key`, `key_size`, `key_at` | 8.5, 1.2, (0.9, 0.5, 0.1) | a soft key beside the lens (a bounce board), power x distance squared so faces get the same key at any distance (capped at `key_max` 10 m). Outdoors only (indoor moods already have a key; `key_all=True` forces it). Lens `key=` scales it, `key=0.0` turns it off |
| `sensor` | 36.0 | a full-frame camera held upright: use `cams.mm(f)` for lens `fov` so 24-70 mm read true (wides 24-35, close-ups 70 from further back: compressed, soft backgrounds) |
| `shutter` | 0.5 | 180 degrees: motion smears like a cinema camera. Lens `shutter=` per shot (0.2 on fast moves near the lens) |
| `detail` | True | the character detail pass (references/DETAIL.md) |

Per-shot lens keys that belong to the look: `orbit=` deg/s (the lens circles the subject), `key_dir=` (the key comes
from a set source, e.g. the sun in space), `fill_k=` (dims fill, rim, lens fill and ambient: a night side), `eye=`
(a fixed eye light instead of the soft key).

## Post (per mood, shots.py POST)
`POST = {"earth": dict(bloom=(0.72, 0.5), vignette=0.14, vig_color=(...), ca=0.006, ghosts=(4.0, 0.12))}`: bloom
(threshold, strength), vignette, chromatic aberration, lens ghosts. No ghosts in space (they stack orbs above the sun).
Film grain is added at assembly: `tools/assemble.py ... --grain 5`; a film ending: `--fade-out 0.8`.

## What it costs (RTX 4060 Ti 8 GB, measured: INSTALL.md)
Measured on the template (the planet store, 4.5 s, half-size draft preset): cinema 94 s, `--look draft` 76 s (the
cinema look costs about 1.25x indoors). Outdoors the haze volume adds more (not measured separately). Per 10 s of
Short with the cinema look: draft 3.5-8 min, final 10-12 min (INSTALL.md). Block a new Short with `--look draft`;
judge it in cinema.
