# Pitfalls: what went wrong in 8 test rounds, and how to avoid it

The template's 10 s example went through 7 render → compare → critic → fix rounds (majors per round: 9, 7, 5, 6, 4, 2,
0). Every item below was a real defect in a render.

## Look
| defect | cause | fix |
|---|---|---|
| candy-bright, neon toy look (L* 64, chroma 45 vs targets ~48 / ~28) | the toon defaults: high ambient, high saturation | ambient ≈ half, stronger sun, saturation ≤ 1, grass #4f8f2c not neon; measure every version with `tools/compare.py` |
| no deep shade, flat | hemisphere light dominating | hemisphere ≈ 0.66, contact shadows under every foot, body, rock, trunk and house base |
| grass read as polka dots | tiled blotchy texture | value noise at two scales + fine specks; never round blobs |
| the "wilted" patch read as mud, then as a spotlight, then as a smudge | wrong colour; then a hard disc; then a wide blur | grey-green #646a55 / #8a8f7a, cracks + dead stalks, a defined edge ~20% soft |
| sparkles landed on a tree or a forearm | burst centred on the head, random directions | burst around the prop, upward directions only |
| dust puffs read as soap bubbles | translucent spheres | opaque, flat, fast scale-out |

## Things passing through each other
| defect | fix |
|---|---|
| shoes hover above the grass, shadow detached | soles pressed 8–15 mm into grass + a contact blob + a darker footprint |
| the held cone inside the arm box | hold the prop 5 cm **past** the hand end, never inside the arm |
| her cone leaned 35° into her face | after any arm raise, apply the exact inverse rotation so the prop is upright in the world, then add the deliberate tilt |
| petals through the shoe | spawn flowers beside/behind the planted heel, never under the swing path; `check_motion.ts` tests flowers vs soles |
| a corner of the rock inside the toe | move props a few cm; `check_motion.ts` reports overlaps |
| raised arms cut into the torso | arms raised sideways also move outward from the shoulder |

## Framing (the most frequent major)
| defect | fix |
|---|---|
| the action happened half out of frame (the trip at the left edge) | `framing_check.ts`: project every character's boxes through every camera on every frame; fail if cut |
| the end two-shot cropped one character and left 40% empty grass | centre the pair, ≥ 6% margins, fill the lower half with the story (patches, flowers) |
| the hero's own near arm covered his face in the hook | hold the prop in the far hand, swing the near arm low; the check tests face and prop vs the own arms |
| a lamp pole / mailbox "growing" out of a head | the check measures props near heads (≥ 1 head width away) |
| the foreground back of a character took 40% of the frame | keep a foreground body ≤ 30% of the frame width |
| a 1.1 s shot of nearly empty sky | ≤ 0.65 s, keep a roof or tree at the frame edge, make the flying object 6–8% of the width |
| thumbnails disagreed (critic vs builder) | judge on full frames, not on the contact sheet; trust the numeric checks for framing |

## Motion and blur
| defect | cause | fix |
|---|---|---|
| flowers in the hook showed 6–8 stacked hard-edged copies | big close objects sliding fast past a moving low lens; 4 blur samples | keep the camera still relative to the ground in that shot; shutter 45° there (`BlockyTest.tsx`) |
| the fall smeared into a "plank" | 180° shutter on a fast whole-body move | 126° by default, 72° on the fall shot |
| the fall read as floating at 45° | the motion restarted from zero speed mid-fall | one continuous accelerating ease-in from the tip to the impact; the hip never rises |
| the fall ended as a flat heap of overlapping boxes | limbs folded into the body | arms forward in a V, legs straight, the shin resting on the rock, a small bounce |
| the walk read as a slide | legs only | ±30° legs, counter-swinging free arm, small body dip and sway |
| three near-identical frames in one shot | only the push changed | one pose change or head turn per ~0.5 s, or split the shot |
| a cheering arm ghosted for 3 frames | arm rotating too fast for 4 samples | fewer degrees per frame (≤ ~4 rad/s) |
| the flicker tool flags a frame | real cut between two shots of the same character, or fast motion | trace each flag on full frames; a new flag at a code change is real |

## Story readability
| defect | fix |
|---|---|
| the hook was a shin and a shoe: no one to care about | the hero's face, the prop and the rule's effect in one frame from 0.0 s |
| "the catch" was cut away (scoop in the sky → already on the cone) | show the landing on screen: the cone lifted toward it, a 2-frame squash, a pop ring, the face flips on that frame |
| the twist's other half (his loss) was too small to see in a wide | wilt 4–5 flowers clearly (tilt ≥ 60°, shrink, grey-brown) and end on a closer over-the-shoulder two-shot |

## Process
- A critic told to "find problems" always finds some, and some are wrong. Verify each item on full frames before
  fixing; stop when the verified majors are gone.
- Keep every render (`tools/render.py ... --out final2` gives a version its own folder) and compare versions side by
  side (`tools/compare.py`).
- An unattended run that must resume after a usage limit needs its scheduled task's permission mode set before you
  leave, or it stops at the first approval prompt.

# Round 2: a 60 s voiced Short ("The Planet That Talks Back", 49 shots)

One voiced 60 s Short, built with the library in `template/src/library/` (worked example: `examples/planet-short/`).
4 test renders, 3 full versions, ~45 look-dev stills. Every row was a real defect; the rule column makes the first
version right. In short: **set every lens with numbers** (`planet_check.ts`), **look at every shot** (`shot_sheet.py`),
**measure the film** (`critic.py`) before calling a version done.

## Voice and plan
| defect | cause | rule |
|---|---|---|
| Whisper skipped the first 3 lines (0–6.9 s got guessed times) | the script's opening was passed as `initial_prompt` | never give Whisper the script as a prompt; align Whisper's words to the script afterwards (`tools/transcribe.py`), and warn on any unheard word |
| "99" in the transcript vs "Ninety-nine" in the script | Whisper writes numbers as digits | captions use the script's words, Whisper only gives the times |
| the planner warned on every shot | its old comment said 4–7 s per shot | shots follow style.md §5 (a cut every ~1.25–1.5 s); warn only under 0.75 s or over 2.2 s |

## Lenses and framing (the most frequent defects again)
| defect | rule |
|---|---|
| the lens sat inside a character (a walking dad, a sitting kid's shoe) | run `planet_check.ts` after every staging change: LENS_IN fails if the lens is inside a body or furniture |
| a character or a customer stood between the lens and the subject | BLOCKED check (the lens→subject line); move background extras off every lens line |
| a face shot showed the back / side of the head (5 shots) | FACING check: in a face shot the face must turn toward the lens (dot > 0.3). When a character faces a shelf or a wall, shoot **from inside the shelf** (frame-in-frame between two boards) or from the far end of the aisle |
| the near arm covered the face while pointing / waving | point and wave with the arm **far** from the lens (compute which side the lens is on) |
| the lens aimed at a moving prop and jerked with it | aim at a fixed point (or a face); never at a prop that is being raised |
| a caption covered a price tag / a held card | keep diegetic text above the caption band (y < ~0.6 of the frame): raise the prop or lower the lens |
| text ran off its sign ("PRICELESS" → "RICELES") | every text card shrinks its font to fit 86 % of its width (`textTex` in `library/props.tsx`) |
| a small character (0.7×) leaning in sank behind a counter: a one-colour frame | hide a box under small characters so their head clears the furniture in the close-ups |
| a moving pair: the camera ahead of the kid was inside the dad | the follower walks **behind**, never between the lens and the hero |
| shots of a set aimed by guessing took 3–4 tries | search lens positions numerically: "face toward the lens + subject and prop inside ±12.5° + nothing in between" |

## Passing through each other
| defect | rule |
|---|---|
| a background customer stood inside the dad; the dad stood inside the sitting kid; the kid stood inside a shelf; the kid's chest went into the window sill | OVERLAP check: characters vs characters (cylinders) and vs furniture boxes, on every frame; move people when you move anyone |
| a body in a bed / at a sill | leave 5–10 cm between a leaning body and the furniture |

## Motion
| defect | rule |
|---|---|
| characters stiff in stills, frozen between moves | an idle layer on every actor (`alive()`): breathing bob, slow sway, head + arm drift, antenna wobble |
| big moves flat | anticipation + overshoot (`pop()`): a small dip back, a fast move, a settle |
| shock arms / a raised card smeared into a blur ("out of focus") | a big arm move takes ≥ 0.7 s (≤ ~4 rad/s); a raised prop ≥ 1.0 s |
| the strongest flicker spikes | trace each on full frames: lightning, a caption switch and a big prop sweeping are legit; a jerking lens is not |

## Look
| defect | cause | rule |
|---|---|---|
| a flat, "not premium" look | ambient-only light | key + soft fill + strong rim per shot (style.md §8), bloom on emissives, fake AO, coloured bounce lights |
| a hidden sign behind a hanging mobile | props hung at sign height | hanging props ≥ 0.5 m below signs |
| an orange shirt washed to peach | a strong practical light right over the hero's walk | practicals ≤ ~3 near characters; check skin and shirt colours on the hero in every set |
| a store wide at L* 62 | white floor tiles + low bloom threshold | store exposure ~0.28, tiles ≤ #d4c6f4, bloom threshold 0.8 indoors |
| a night room 30 % near-black | dark navy walls + only moonlight | walls ≥ #4a52b0, hemisphere ≥ 0.65, a warm lamp fill |
| Jupiter's top blown out | a lightning point light next to the planet | effect lights ≤ 1 intensity, ≤ 1.6 m range |
| the hero planet's storm on its back side | the spin turned it away | time a planet's slow spin so its feature faces the lens in its insert |
| a glass jar rendered as solid white | opacity 0.2 + a glow light against the glass | glass opacity ~0.1, front faces only, glow lights off the glass |

## Process
| defect | rule |
|---|---|
| a version or a still overwritten by reusing a name | never overwrite: a preset's folder (`renders/<preset>`) is reused by the next run of that preset, so give every version and every batch of test frames its own name (`tools/render.py ... --out final2`, `--out tf3`); `tools/shot_sheet.py` refuses an existing sheet |
| (v1.2) `render.sh` stopped after the video (no QA) | its line `tr -d ",<CR>"` holds an invisible carriage return (ffprobe prints `369,\r` on Windows); a Python re-save turned it into a line break. Edit shell scripts byte-safe (2.0's `install.sh` too); never re-save them through a text round-trip |
| a filtered render output hid the failure | write every render's full output to `v<N>_render.txt`; never pipe it through `grep` |
| a `// comment` appended mid-line commented out the rest of a code line (twice) | comments on their own line; typecheck after every code edit, before any render |
| a failed bundle left a half-written `build/` that blocked the next one | delete `build/` (generated files only) after a failed bundle |
| `python3` opened the Microsoft Store | Windows: run the tools with the skill's own Python, `.venv\Scripts\python -I tools/render.py ...` (Git Bash: `.venv/Scripts/python.exe`), never a bare `python3` |
| faster-whisper crashed (`metadata_errors`) | pin `av<16` with faster-whisper 1.2.x |

# Round 3: the premium pass (physics, PBR, cinematic light) on the 60 s Short

| what went wrong | the rule now |
|---|---|
| the first engine-only pass (env light + AO + clear coat) barely changed the stills | the "premium" read comes from materials, light shafts, louder silhouettes and effects; the engine pass is the base, not the result |
| a baked wood albedo around 0.6 turned every tinted wood brown | albedo near white; the material colour carries the colour |
| a pink-tinted wood shelf end went dark maroon under the store light (not a UV bug: a plain box changed nothing) | coloured, painted parts stay clear-coated paint; real wood for boards, floors, doors, counters |
| wall plaster tiled at 2.5 m per texture looked like stucco | 0.4-0.6 m per tile on walls |
| a 1 cm tear did not read on a phone | tear radius ~6 % of the head width (16 mm on a 0.27 m head), two drops, one per eye, staggered |
| additive fire over a bright day sky washed out to white | outer flame layers alpha-blended (saturated, HDR), only the core additive |
| the rocket stood on its nozzle: the flame was inside the ground | hover the vehicle on its fire before lift-off; let the smoke spread on the ground |
| a moonbeam crossing the kid's face washed it out; the gold version blew the face out entirely | aim shafts beside faces; ending shafts dimmer than night ones |
| dust motes a few cm from the lens became frame-wide white blobs (S02, S11, S27, S41); the stills had missed it | every particle fades within 0.25-0.75 m of the lens, glow sprites <= 160 px, shafts fade within 0.35-1.4 m; check the shot sheet AND 20 frames of every version |
| glossy face paint (clear coat 0.9) caught a close bounce light as a hot spot over the eyes | face decals: clear coat ~0.3, roughness ~0.45; the bump keeps the relief |
| the far city at full height read as pale boxes floating over the trees | keep it low, behind hills, with a window grid; day fog ~0.007 |
| I wrote estimated clock times into the log (twice) | take every log time from the clock when the line is written |
| an empty `cat >` in a chained shell command waited for input and hung | write edit scripts with the file tool, then run them |
| a bounce point light 0.5 m from a sitting kid lit his face as a warm hotspot (S11, still visible in short_v6 at a lower level) | keep practical / bounce point lights >= 1 m from faces in close-ups, or lower them; check faces at full resolution, not only on the shot sheet |

# Round 4: the Blender port (2.0)

| what went wrong | the rule now |
|---|---|
| the first line-up rendered upside down | the engine is authored in y-up three space: build camera bases by hand (`core.cam_quat`), never `to_track_quat` |
| every planet rendered black | set an image's colour space before filling its pixels (afterwards Blender reloads a generated image blank) |
| light-shaft spots and the flashlight pointed backwards | spots and area lights emit along local −z: check the ±90° sign on a test frame |
| the store filled with fog | Eevee fills a volume object's bounding box: shape the density in the shader (`fx.beam`) |
| the jar was a dark solid at night | full refraction against a dark window reads as solid: a clear blended pane with highlight streaks |
| a mote 0.5 m from the lens bloomed into a white disc in a close-up | particles fade out between 1.5 and 0.6 m from the lens (`fx.CAM`); v1.2's 0.25-0.75 m was too close with real bloom |
| the face check flagged every frame | rays must pass through see-through volumes, glass and glows (`checks.solid_ray`) |
| the dad's raised arm went through the kid's jetpack | the OVERLAP check found it: raise the arm away from the other character |
| a character cut at the frame edge as two walk toward the lens | FRAMING runs on every frame, not just the first: widen the lens or slow the walk |
| `printf` in a shell ate `	` and `` in a log | write files with a file tool or a script file; never with shell escapes |
| the assembled video had 2 extra frames | the ffmpeg concat list repeats its last file: limit with `-frames:v` |

# Round 5: the Blender Shorts (Laugh Float, Say It, the 2.0.0 cinema pass)

## Look and light
| what went wrong | the rule now |
|---|---|
| a world Volume Scatter (haze) rendered every frame black | Eevee: a world volume absorbs the sun and the world light. Haze is a large box with a volume material (`moods.haze`, LOOK `haze`) |
| a fixed world sun lit some setups flat and backlit others to mush ("the light is not right") | cheat the sun per setup behind the subject (LOOK `cheat`), like a film crew; move it per shot with lens `sun_side=`/`sun_el=` |
| a soft key scaled by distance squared blew a frame white (the subject was the sun, 535 m away) | cap the distance (`key_max` 10 m); turn the key off on such shots (lens `key=0.0`) |
| the sun flaring right behind a close-up washed the face out | move it aside for that shot (`sun_side=80`), lower `key` to 0.7 |
| a travelling light on the swirling blocks (up to 1800 W) washed a 70 mm close-up | cap practical lights (12 W per block, 360 W max); dim them per shot when they pass the lens |
| a block flew through the lens: one white frame | particles and flying props stay behind the subject in a shot (never between the subject and the lens) |
| frames too dark overall | the outdoor look runs at `ev` 0.5 with a lens-side bounce 0.14 and ambient 0.085; check mean luminance per shot on the shot sheet |
| faces in space went flat when lifted +0.45 EV | +0.3 (`mood_ev`): space needs a hard key and a dark side to read as space |
| lens ghosts stacked a column of orbs above the sun in space | no `ghosts` in the deep_space POST |
| the Earth's city lights read as rectangles or yellow dots on the day side | city lights only on a night side, weak |
| the Earth seen from orbit at sunrise read as a pale grey-beige plate | the side lights (fill, rim, lens fill, ambient) were lighting it: lens `key_dir` from the sun and `fill_k` 0.12 for that shot |
| the atmosphere shell is see-through: the sun showed through the Earth's edge | a sun that rises must start below the real surface |
| a sun that rose on a 1.1 s smoothstep popped out from behind the limb in 3 frames | move it linearly so the disc takes the whole shot to clear the limb (its angular size in world units decides the speed) |
| the over-blue sky (saturation 1.45) and spotless plastic read as fake | sky_sat 1.1; LOOK `wear` 1.0 (handled-toy wear); grain at assembly |
| a bare green field to the horizon behind the near houses | woods and wooded hills on both sides of the street (`sets._woods`); haze must reach them (`air_end` 260, box 160 m) |

## Glass, focus and lenses
| what went wrong | the rule now |
|---|---|
| faces behind the dome glass were soft | BLENDED glass writes depth, so the focus blur treats the face as far: DITHERED glass in close-ups |
| dithered glass speckled across the top of the dome in wides | a BLENDED copy for the wides; one of the two visible per shot (`rec.vis`) |
| the dome vanished against a pale sky (kids seemed to stand on the rocket's top) | a steel-blue tinted Fresnel edge on the outdoor wide copy (`space.glass_bubble(edge=True)`) |
| the glass milked the faces in close-ups shot through it | hide the glass in those shots (a crew pulls that wall) |
| heads poked through the dome | measure: a kid is 1.6 m with hair and floats +0.17 m in zero-g; the dome needs 2.25 m |
| sparks were soft round blobs at f/2.8 | small (0.4x), many, drawn as streaks along their last 1/60 s (`fx.streak`) |
| a shake smeared a face at a 180 degree shutter | shake 0.5 cm, operator 1.2; narrower lens `shutter=` on fast moves near the lens |
| a 24 mm wide placed the lens inside a lawn tree / a kerb top filled a corner, white and defocused | numeric LENS_IN catches objects, not near surfaces: look at the first and last frame of every shot at full size |
| the townsfolk reverse angle could not be framed (fence and houses right behind them) | check the room behind the lens before planning a reverse angle; drop it if the lens has < 3 m |

## Characters and acting
| what went wrong | the rule now |
|---|---|
| folds read as wood grain, hair grooves as carving | broad folds with soft creases, fine strands at a low bump (references/DETAIL.md) |
| the back of her head was bare skin under the buns | DETAIL `nape=True` |
| walks skated about 19 cm per step | cadence from speed and leg length (`motion.walk_hz`), linear stance (`motion.stride`) |
| a hand hovered beside the jar it carried | solve the rigid arm to a point beside the held thing (shoulder to grip 0.457 m at scale 1) |
| inner arms crossed the other kid's body in a two-shot | seat them wider (0.82 m apart in the dome), inner arms down so the inner hands meet |
| an outer hand went through the dome when the kids turned in zero-g | arms close to the body (out 0.02) before `floating` adds its 0.2 |
| clapping hands never met (arms raised level, swung inward) | the inward swing comes before the forward raise: hands move in by arm x cos(raise) x sin(out); raise 0.6 and out -1.16 make the palms meet (`motion.clap_pose`) |
| a townsperson walked through another during the launch | everyone in frame reacts to the big event: stop walkers, turn them, point |

## Captions
| what went wrong | the rule now |
|---|---|
| a long chunk jumped between one and two lines during the pop, its lines drifting apart | libass re-wraps every frame of a scale animation: never auto-wrap (`\q2`); shrink a long chunk to stay on one line, or split it into two fixed lines (`tools/captions.py layout()`) |
| a caption fading in over a bright sky could not be read | fully opaque from the first frame, 6 px outline, a dense 12 px shadow |

## Process
| what went wrong | the rule now |
|---|---|
| word timing failed on a fresh install: `TypeError ... metadata_errors` | faster-whisper 1.2.1 needs PyAV < 16: `requirements.txt` pins `av==15.1.0`; never upgrade it alone |
| a voiced story with no `vo/timings.json` crashed plan_src | run `tools/transcribe.py` first; a silent Short sets `DURATION` |
| `render.py --out NAME` wrote to `<cwd>/NAME` when run from the skill folder | fixed: a relative `--out` always lands in `<project>/renders/NAME` |
| the final died silently at the heaviest shot (the town at 1080x1920 with raytracing) | `render.py ... final --resume` keeps the frames already written |
| Eevee "shadow buffer full": shadows went missing in a big set | shadow pool 1024 MB (`core.setup_render` sets it) |
| the assembled cuts were one frame late | frames are read as a numbered image sequence, never an ffmpeg concat list |
| render logs hold absolute paths (Blender prints file paths) | never share or ship logs; ship sheets and MP4s |
| a queued render waited a long time | another project's Blender held the GPU: the lock waits for any running Blender (expected) |
| deleting a folder failed while the shell's working folder was inside it | leave the folder first; never delete a renders folder you are standing in |
| a half-size draft of 8 shots took 23 min, 16 of them in the checks | finals check every 2nd frame; drafts and test frames every frame; `--look draft` while blocking |
| a shell heredoc or `python -c` ate the backslashes in an edit (`\N`, `\q2`, paths) | write edit scripts with a file tool, then run them |
