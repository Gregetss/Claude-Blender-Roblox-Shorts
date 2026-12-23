# The Blender engine (`blender/`, GPL-3.0-or-later)

Blender 5.2.4, run headless (`blender -b --factory-startup --python-exit-code 1 -P <script> -- <args>`), always through
`tools/` (GPU lock, logs). Nothing here needs the Blender UI.

## Three space
Every object is authored in **three.js coordinates** (y up, +z toward the viewer: the v1.2 library's space) under one
empty, `Y_UP`, rotated +90° about X. So v1.2 positions, sizes and angles port 1:1. Euler angles: three's default 'XYZ'
order = Blender's `'ZYX'` mode (`core.node()` sets it); three 'ZYX' = Blender 'XYZ'. Cameras use `core.cam_quat()`
(mathutils' `to_track_quat` assumes z-up: never use it on three-space vectors). Rigid bodies live in world space:
convert with `core.to_world()`.

## Modules (`blender/engine/`)
| module | what |
|---|---|
| `core.py` | reset, the Y_UP root, `node()` / `mesh()`, cameras, render presets, colour (Khronos PBR Neutral), compositor bloom + vignette, Poppins font |
| `geo.py` | cached meshes in three conventions: `rbox` (bevelled, smooth bevels, flat faces), box (metre UVs), cylinder/cone, sphere (three UVs), icosphere, torus, plane, circle, ring (radial UV), extruded polygon, holed wall (exact boolean), tube along a path |
| `mats.py` | `plastic()` (painted vinyl: clear coat 0.55 / 0.12 matte, orange-peel micro bump), `emissive()`, `glass()`, `thin_glass()`, `jar_glass()`, procedural `pbr()` sets (plaster, wood planks, tiles, fabric, grass, concrete, asphalt, brick, siding, roof tiles, bark, brushed metal, crust, crumb, leaf, soil) |
| `motion.py` | the v1.2 motion kit 1:1: `pose/base/walk/sit`, `alive`, `pop/popT`, `blink_amount`, `face_point`, `spring`, `bounce`, `wobble`, `burst`, `flicker`, `secondary()` (antennae, bag, jetpack springs) |
| `blocky.py` | `Character(tag, LOOKS[id], scale)`: the v1.2 part tree (rigid parts, shoulder/hip/neck pivots), prints in relief, antennae, hair kits, every accessory; `set(rec, frame, pose, emotion, blink, t, since, prev, tilt, look)`; `hand("R")` = the socket for a held prop (kept upright like v1.2) |
| `face.py` | faces in relief: eyes (blink by closing), catch-lights, brows that glide (0.16 s, overshoot), a mouth per emotion that pops in, cheeks; emotions happy, shock, sad, joy, sly, love, curious |
| `planets.py` | v1.2 planet textures generated bit for bit (mulberry32 + value noise + fbm, same seeds) in numpy; `Planet(kind)`, `Earth(dusty, hi)`; fresnel atmospheres; rings with shadows |
| `props.py` | jar, tags, signs, neon signs (glowing 3D letters + tubes + an area light), holo tags, shelf unit, cradle, podium, counter, catalog, card, Sandwich, RocketCar, Saucer, flashlight, message; real 3D Poppins text sized to fit 86 % of the card |
| `sets.py` | `Store(whisper, gold, poster, tag99)`, `Room(gold, lamp, jar_glow, hi)`, `Outside()`, `Town(night, blades)`, `PopHouse`; houses, trees (leaf cards in one wind), grass blades (geometry-nodes wind), traffic, far city |
| `fx.py` | baked particles (`Particles`: location/size/object-colour keys) with the v1.2 emitters (motes, dust, smoke trail, sparks + embers, glints, chips), `Fire` (three noise-flame layers + glow volume + flickering light), `Tear` (refractive drop, wet streak, drip), `beam()` (a spot light inside a shaped volume cone); `fx.CAM` = the lens: particles fade out between 1.5 and 0.6 m from it |
| `physics.py` | real rigid bodies (Bullet) baked per shot from a fixed state; `check()` bakes twice and compares |
| `moods.py` | the v1.2 moods (design/moods.json) as real light: key from the lens's front-left (fixed in a shot), complementary fill, strong rim, lens fill, hemisphere world + painted sky; calibration `CAL` per mood |
| `cams.py` | the v1.2 lens model: `aim()`, `cam_at()` (subject + offset or fixed position, fov, face height, roll drift, push 9 %/s, `orbit=` deg/s), `handheld()` (the camera operator), `mm(f)` (24-70 focal lengths on the full-frame sensor), `rack(a, b, t0, t1)` (a focus pull) |
| `look.py` | the LOOK modes (no bpy): `CINEMA` (the default), `DRAFT_OFF`, `resolve()`, `detail_for()` (references/LOOK.md, DETAIL.md) |
| `space.py` | photographed space: `DeepSpace` (procedural Earth, weather, lit atmosphere shells, the Moon, a sun that rises), `earth_behind()` (cheat the Earth behind a close-up), `glass_bubble()` (Fresnel dome glass), `domed_rocket()` |
| `bake.py` | `Rec`: collect per-frame values, write keyframes in one go (linear; constant for visibility) |
| `checks.py` | raycast checks on every frame (LENS_IN, BLOCKED, FACE_HIDDEN, OVERLAP, FRAMING, FACING) |
| `studio.py` | the look-dev studio for sheets |
| `cars.py` | real-looking cars (lofted subdivided body, glass cabin, chrome, lamps, whitewalls, turning wheels), car paint with flakes and clear coat |
| `models.py` | the CC0 Poly Haven models (`assets/cc0/models`) as collection instances in three space (`place(asset, parent, p, yaw, height=, pick=)`) |
| `probes.py` | baked light probes per set (irradiance volume + reflection sphere) |
| `mats.scan()` / `cloth()` / `vinyl()` | real CC0 scans tinted to the palette (normalised to their linear mean), fabric clothes, vinyl skin with subsurface |

Scripts: `render_plan.py` (a plan → frames), `sheet.py` (line-ups, character and set sheets, comparison renders),
`testframes.py` (light / fire / tear look-dev frames), `bench.py` (render speed).

## What changed from v1.2 (three.js) and why
- **Light is real:** Eevee raytracing + fast GI + soft shadows replace v1.2's fake AO quads, contact blobs and fake
  bounce point lights (all removed). Practicals are real lights: lamp spots inside shaped volume shafts, neon signs as
  area lights, the jar's glow, the fire's flickering point light.
- **Faces are geometry** (raised paint ~3 mm) instead of a canvas decal: they act continuously and catch real light.
- **Text is 3D:** Poppins ExtraBold text objects (signs extruded 6 mm and glowing), fitted to 86 % of their card.
- **Particles are baked objects** (no Python runs while rendering).
- **Wind** on grass and leaves is a geometry-nodes modifier on Scene Time (v1.2's wind formula).
- **Colour:** view transform Khronos PBR Neutral keeps saturated toy colours and compresses only the highlights.
- **DOF:** v1.2 had none in wides and mediums. 2.0.0's cinema look photographs every shot with a real lens: f/2.8
  with the focus puller on the subject, f/4-8 on wides (lens `fstop=`). `--look draft` and `LOOK = "v12"` turn it off.

## Rules learned while porting (see pitfalls.md, round 4)
- Set an image's colour space **before** filling its pixels (afterwards Blender reloads a generated image blank).
- Eevee fills a volume object's **whole bounding box**: shape the density inside the cone in the shader (fx.beam).
- Spot and area lights emit along their local −z: check the sign of the ±90° rotation that aims them.
- Full-refraction glass on a dark night background reads as a dark solid: the jar is a clear blended pane.
- With bloom, a mote 0.5 m from the lens is a white blob: particles fade out between 1.5 and 0.6 m from the lens.

## Eevee vs Cycles
Eevee renders every film frame (drafts and finals). Cycles (OptiX on NVIDIA, Metal on Apple Silicon) is ~9× slower here
(5.8 s per 1080×1920 frame at 64 samples on the benchmark scene): use it for library sheets and stills when wanted
(`sheet.py ... --cycles`), and in a final at most for ~150 macro frames.

## 2.0 realism pass (stage 3)
Physical daylight sky with a lit cloud layer (moods.world_sky), CC0 scans on walls, floors, wood, roofs, roads and
clothes, board siding, hollow window casings with dark glass, brick with mortar, translucent leaves, real street
furniture, real cars, baked light probes, an eye light on the camera per shot (`LENS[...]["eye"]`, film practice for
close-ups), and the human layer (motion.human: arm and head follow-through, weight shift, eye darts).

## 2.0 animation pass
- Faces never freeze: mouths breathe (happy/joy/love), tremble (sad), gasp (shock), twitch (sly); brows drift, lift when the eyes
  look up and quiver when sad; love hearts beat; every face has its own phase.
- Blinks are asymmetric (`motion.blink_shape`: 50 ms down, hold, 110 ms up). An actor can carry directed blinks:
  `{"blinks": [(start_s, hold_s)]}` (hold 0.1-0.2 = a slow, warm blink; 0.4-0.6 = eyes squeezed shut) and `{"look": (x, y)}`.
- Shoulders: an arm swung inward while raised forward keeps its shoulder (`shoulder_x(out, raise_)`), so hands can meet in front
  of the chest. Solve the arm (shoulder to grip 0.457 m at scale 1) for a point beside the held thing: hugs and carried jars then
  touch (see the HUG / CARRY poses in examples).
- `PopHouse.set(..., mode="grow")`: houses rise out of the ground with a springy overshoot (reads as "built"); place them from the
  lens (depth along the view, offset sideways) so every rise is seen.
- Walks plant their feet: the cadence follows the speed and the leg length (`motion.walk_hz`) and the stance is linear
  (`motion.stride`); never speed a walk up without letting the cadence follow (the feet would skate).
- The eyes lead head turns; the head tips up as the body rises and nods on landings (`motion.human`); a blink marks a change
  of expression.
- Acting library (`motion.py`): `laugh(p, t, k)` -> (pose, pulse) with the pulse passed as actor extra `laugh` (the mouth
  pulses); `floating(p, t, h)` (also zero-g: add a slow drift); `kick(p, t)`; `dance(p, t, t0, spin_at=)`; `hop(tau, t0, dur, h)`; `clap_pose(k)` (palms meet in front of the belly).
  Examples: `examples/laugh_float/shots.py` (also the crossed arms, a catch by the hands, hand in hand in the air) and
  `examples/say_it/shots.py` (hops, zero-g in the dome, townsfolk who stop and point).
- Review motion as motion: a half-size draft of the segment, then strips of every 3rd frame per shot; judge one beat per shot,
  then look at full-size frames for hands that hover beside what they hold.

## 2.0.0 cinema pass (from the Laugh Float and Say It examples)
- The LOOK (references/LOOK.md) is the default: golden hour with a cheated sun, haze, AgX, a 24-70 lens on a full-frame
  sensor (`cams.mm`), f/2.8 with focus pulls (`cams.rack`), a camera operator, a 180 degree shutter, handled-toy wear,
  grain at assembly. `--look draft` for speed, `LOOK = "v12"` for the flat v1.2 rig.
- The DETAIL pass (references/DETAIL.md) is on by default: folds, hair strands and coils, collars, hems, stitching,
  laces, toe caps; extras per actor (locks, nape, watch, bracelet).
- Sparks are drawn as streaks along their last 1/60 s of travel (`fx.streak(now, before)`): at f/2.8 round sparks read
  as bokeh blobs.
- Glass a character stands behind: DITHERED (blended glass writes depth and the focus blur softens the face behind
  it); a BLENDED copy for wides (dithering speckles at a distance); hide the glass in close-ups shot through it (a
  film crew pulls that wall). `space.glass_bubble`, `space.domed_rocket` show the pattern.
- Space: `space.DeepSpace` with the `deep_space` mood. Cheat the Earth behind close-ups (`space.earth_behind`), turn
  an ocean under a shot (`ds.spin`), light a sunrise from the sun (lens `key_dir=`, `fill_k=0.12`: the face of the
  Earth we see is night and the limb glows). The atmosphere shells are see-through: a sun that rises must start below
  the real surface.
- Light blocks that build things, a car that launches past the lens, a house that grows (`PopHouse mode="grow"`):
  see `examples/say_it/shots.py` (block_at, BUILDS, setup).
