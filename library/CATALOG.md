# Library catalogue (Blocky Shorts 2.0)

Every character and set of the v1.2 library, built in Blender from the same design data (`library/design/*.json`,
ported from v1.2 by `tools/port_v12.py`). Sheets: `library/sheets/`. Contact sheets: `contact_cast.jpg`,
`contact_sets.jpg`. Rebuild everything: `python tools/libbuild.py all`.

## Characters

| id | scale | look | sheet |
|---|---|---|---|
| `DAD` | 1.2 | alien, skin #6fcf5a, shirt #2a7de1, antennae, print ring, eyes x1, accessories: hat, bag, badge, wrist, kicks | `sheets/char_DAD.jpg` |
| `KID` | 1.0 | alien, skin #9be36e, shirt #ff8a1f, antennae, print star, eyes x1.38, accessories: goggles, jetpack, badge, kicks | `sheets/char_KID.jpg` |
| `KID_PJ` | 1.0 | alien, skin #9be36e, shirt #5fb8ff, antennae, print star, eyes x1.38, accessories: goggles | `sheets/char_KID_PJ.jpg` |
| `SELLER` | 0.7 | alien, skin #b48cf0, shirt #d6283c, antenna1, print bow, eyes x1, accessories: apron, glasses, headset | `sheets/char_SELLER.jpg` |
| `KID_A` | 1.0 | human, skin #f1c393, shirt #f5c400, shaggy, print bolt, eyes x1, accessories: - | `sheets/char_KID_A.jpg` |
| `KID_B` | 1.0 | human, skin #a7663c, shirt #ff4d94, puffs, print heart, eyes x1, accessories: - | `sheets/char_KID_B.jpg` |
| `HUMAN_C` | 1.0 | human, skin #f1c393, shirt #7fe3b8, shaggy, print heart, eyes x1, accessories: - | `sheets/char_HUMAN_C.jpg` |
| `CROWD_1` | 1.05 | alien, skin #f0a040, shirt #7fe3b8, antennae, print heart, eyes x1.1, accessories: helmet, kicks | `sheets/char_CROWD_1.jpg` |
| `CROWD_2` | 1.05 | alien, skin #5fd8ff, shirt #ffd23a, antennae, print bolt, eyes x1.1, accessories: goggles, kicks | `sheets/char_CROWD_2.jpg` |
| `CROWD_3` | 1.05 | alien, skin #ff8ac8, shirt #2fd0bd, antennae, print star, eyes x1.1, accessories: badge, kicks | `sheets/char_CROWD_3.jpg` |
| `CROWD_4` | 1.05 | alien, skin #c8e04a, shirt #b04ae0, antennae, print ring, eyes x1.1, accessories: helmet, badge, kicks | `sheets/char_CROWD_4.jpg` |
| `CROWD_5` | 1.05 | alien, skin #ff9a6a, shirt #2a7de1, antenna1, print heart, eyes x1.1, accessories: goggles, kicks | `sheets/char_CROWD_5.jpg` |
| `CROWD_6` | 1.05 | alien, skin #7fe3b8, shirt #ff5aa0, antennae, print bolt, eyes x1.1, accessories: helmet, kicks | `sheets/char_CROWD_6.jpg` |
| `CROWD_7` | 1.05 | alien, skin #a08aff, shirt #ff8a1f, antennae, print star, eyes x1.1, accessories: badge, wrist, kicks | `sheets/char_CROWD_7.jpg` |

Use: `blocky.Character(tag, blocky.LOOKS[id], scale)`; scales from `motion.SCALE` (dad 1.2, seller 0.7, crowd 1.05).
Emotions: happy, shock, sad, joy, sly, love, curious (face.py). Tears: `fx.Tear` on `character.fx`.

## Sets

| id | what | spots (three space, m) | sheet |
|---|---|---|---|
| `store` | The planet store: an aisle of planet shelves with holo price tags, hanging mobiles, neon signs, wall shelves, three podium planets, the big window onto space, the island, the counter, the exit. Lamps with real light shafts. | aisleX 1.25, shelfZ -1.3, earth (-1.19, 0.275, -0.72), chrome (1.19, 0.91, -0.36), ringed (1.19, 2.1, -2.25), giant (-2.7, 1.42, -3.3), saturn (2.7, 1.17, -3.3), jupiter (0, 1.1, -3.6), counter (2.75, 0, 1.0), island (1.45, 0, 0.2), door (-5.9, 0, 2.2) | `sheets/set_store.jpg` |
| `store_whisper` | The store, dark: one warm shaft on the speakers (the secret), aisle lamps dimmed. | aisleX 1.25, shelfZ -1.3, earth (-1.19, 0.275, -0.72), chrome (1.19, 0.91, -0.36), ringed (1.19, 2.1, -2.25), giant (-2.7, 1.42, -3.3), saturn (2.7, 1.17, -3.3), jupiter (0, 1.1, -3.6), counter (2.75, 0, 1.0), island (1.45, 0, 0.2), door (-5.9, 0, 2.2) | `sheets/set_store_whisper.jpg` |
| `store_gold` | The store in the golden ending: gold shafts, the PRICELESS tag, the EARTH: NOT FOR SALE sign. | aisleX 1.25, shelfZ -1.3, earth (-1.19, 0.275, -0.72), chrome (1.19, 0.91, -0.36), ringed (1.19, 2.1, -2.25), giant (-2.7, 1.42, -3.3), saturn (2.7, 1.17, -3.3), jupiter (0, 1.1, -3.6), counter (2.75, 0, 1.0), island (1.45, 0, 0.2), door (-5.9, 0, 2.2) | `sheets/set_store_gold.jpg` |
| `room` | The kid's room at night: round window, moonlight shaft, the jar with Earth on the sill, bed, toys, desk lamp, glowing stickers. | window (0, 1.32, -2.0) r 0.62, sill y 0.86, jar (-0.02, 0.88, -1.84), kid (-0.5, 0, -1.25) | `sheets/set_room.jpg` |
| `room_gold` | The kid's room in the golden ending (warm moon, brighter lamp). | window (0, 1.32, -2.0) r 0.62, sill y 0.86, jar (-0.02, 0.88, -1.84), kid (-0.5, 0, -1.25) | `sheets/set_room_gold.jpg` |
| `town` | Earth's town by day: lawns with 34,000 wind-blown blades, sidewalks, road, houses with lit windows, trees, fences, lamps, mailboxes, a hydrant, hills, toy-car traffic, a far city. | near lawn z > -0.9 (blades x -5..5, z -0.85..6.6), sidewalk z -2.4..-0.9, road z -9.7..-2.6, far houses z -15, hydrant (1.6, 0, -2.05) | `sheets/set_town.jpg` |
| `town_night` | The town at night: lamps on, windows lit, the far city lit. | near lawn z > -0.9 (blades x -5..5, z -0.85..6.6), sidewalk z -2.4..-0.9, road z -9.7..-2.6, far houses z -15, hydrant (1.6, 0, -2.05) | `sheets/set_town_night.jpg` |
| `space` | The shop in space on its asteroid, saucers queueing, far planets. | shop (0, 0, -2), saucer queue (0.9, 1.6, 2.6) .. (12.8, 6.4, 21.0) | `sheets/set_space.jpg` |

Builders: `sets.Store(whisper=, gold=, poster=, tag99=)`, `sets.Room(gold=, lamp=, jar_glow=, hi=)`,
`sets.Town(night=, blades=)`, `sets.Outside()`, `sets.PopHouse(...)`; planets: `planets.Planet(kind)` with the 13 kinds of
`design/planets.json` and `planets.Earth(dusty=, hi=)`; props: `props.*` (jar, tag, neon_sign, HoloTag, shelf_unit,
counter, catalog, card, Sandwich, RocketCar, Saucer, flashlight, message).

## Render times of these sheets (RTX 4060 Ti, Eevee 'still' preset, 64 samples, incl. scene build)

- char DAD: 7.3 s
- char KID: 7.4 s
- char KID_PJ: 7.3 s
- char SELLER: 7.9 s
- char KID_A: 7.2 s
- char KID_B: 7.3 s
- char HUMAN_C: 7.2 s
- char CROWD_1: 8.8 s
- char CROWD_2: 7.2 s
- char CROWD_3: 7.4 s
- char CROWD_4: 8.7 s
- char CROWD_5: 7.3 s
- char CROWD_6: 8.7 s
- char CROWD_7: 7.2 s
- set store: 31.8 s
- set store_whisper: 26.5 s
- set store_gold: 41.3 s
- set room: 14.7 s
- set room_gold: 16.2 s
- set town: 6.7 s
- set town_night: 6.8 s
- set space: 7.7 s
