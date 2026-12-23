# DETAIL: the character detail pass

Close-ups at 70 mm show every character large. The detail pass makes them read as real toys with real clothes:
on by default with the cinema look, off with `--look draft` and `LOOK = "v12"`.

## What every character gets (the base pass)
- worn cloth: long soft folds on shirts, horizontal bunching on jeans, a shade darker in the creases (`mats.folds`)
- hair texture: combed strands on shaggy hair, tight coils on puffs, darker roots (`mats.hair`)
- a rib-knit collar, shirt and sleeve hems
- turned-up jeans cuffs (the lighter inside), stitched front pockets (thread colour)
- shoes: laces across the front, a rubber toe cap

## Extras per actor (shots.py)
```
DETAIL = {"hA": dict(locks=34, watch=("#3a2a20", "#f4f1e8")),                       # extra hair locks, a watch
          "hB": dict(nape=True, bracelet=("#2fd0bd", "#ffffff", "#ffd23a"), thread="#e0b060"),
          "eC": False}                                                              # no detail for this actor
DETAIL = False                                                                      # no detail for anyone
```
| key | what |
|---|---|
| `locks` | N tapered locks over the top and back of a shaggy head (34 reads as messy, not wild) |
| `nape` | coil hair down the back of the head to the nape and behind the ears (puffs: the v1.2 kit covers only the top) |
| `watch` | (strap, face) a leather-strap watch on the left wrist |
| `bracelet` | (bead colours...) a beaded bracelet |
| `thread` | pocket stitching colour (default "#d79a3c") |
| `laces`, `toecap` | lace and toe-cap colours |

## Rules learned
- Folds must be broad with soft creases (bump 0.6, crease 0.18): finer ones read as wood grain.
- Hair strands fine (85) at a low bump (0.35): deeper grooves read as carving.
- Detail is for close-ups and mediums; in a wide of 8 characters it costs render time and is invisible: a crowd can
  set `DETAIL[key] = False` for its actors.
- Never copy another creator's characters for detail: layered clothes, folds, messy hair and small accessories are
  general ideas; our shapes, colours and accessories are our own.
