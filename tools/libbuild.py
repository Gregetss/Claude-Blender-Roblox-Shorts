# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""Build the library sheets, the two contact sheets and library/CATALOG.md (renders in Blender through the GPU lock).

    python tools/libbuild.py [chars|sets|all] [--only NAME ...]

Character sheet = 3/4 front, 3/4 back and four face close-ups (happy, shock, sad, joy) in the studio.
Set sheet = the set from its three tested lenses (wide / medium / close), in its mood."""
import json
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import compose  # noqa: E402

LIB = os.path.join(common.SKILL, "library")
SHEETS = os.path.join(LIB, "sheets")
RAW = os.path.join(LIB, "_raw")
SHEET_PY = os.path.join(common.BLENDER_DIR, "sheet.py")
LOOKS = json.load(open(os.path.join(LIB, "design", "looks.json"), encoding="utf-8"))["data"]
SETS = ["store", "store_whisper", "store_gold", "room", "room_gold", "town", "town_night", "space"]
SET_NOTES = {
    "store": "The planet store: an aisle of planet shelves with holo price tags, hanging mobiles, neon signs, wall shelves, three podium planets, the big window onto space, the island, the counter, the exit. Lamps with real light shafts.",
    "store_whisper": "The store, dark: one warm shaft on the speakers (the secret), aisle lamps dimmed.",
    "store_gold": "The store in the golden ending: gold shafts, the PRICELESS tag, the EARTH: NOT FOR SALE sign.",
    "room": "The kid's room at night: round window, moonlight shaft, the jar with Earth on the sill, bed, toys, desk lamp, glowing stickers.",
    "room_gold": "The kid's room in the golden ending (warm moon, brighter lamp).",
    "town": "Earth's town by day: lawns with 34,000 wind-blown blades, sidewalks, road, houses with lit windows, trees, fences, lamps, mailboxes, a hydrant, hills, toy-car traffic, a far city.",
    "town_night": "The town at night: lamps on, windows lit, the far city lit.",
    "space": "The shop in space on its asteroid, saucers queueing, far planets.",
}
SPOTS = {
    "store": "aisleX 1.25, shelfZ -1.3, earth (-1.19, 0.275, -0.72), chrome (1.19, 0.91, -0.36), ringed (1.19, 2.1, -2.25), giant (-2.7, 1.42, -3.3), saturn (2.7, 1.17, -3.3), jupiter (0, 1.1, -3.6), counter (2.75, 0, 1.0), island (1.45, 0, 0.2), door (-5.9, 0, 2.2)",
    "room": "window (0, 1.32, -2.0) r 0.62, sill y 0.86, jar (-0.02, 0.88, -1.84), kid (-0.5, 0, -1.25)",
    "town": "near lawn z > -0.9 (blades x -5..5, z -0.85..6.6), sidewalk z -2.4..-0.9, road z -9.7..-2.6, far houses z -15, hydrant (1.6, 0, -2.05)",
    "space": "shop (0, 0, -2), saucer queue (0.9, 1.6, 2.6) .. (12.8, 6.4, 21.0)",
}


def char_sheet(nm):
    pre = os.path.join(RAW, f"char_{nm}")
    log = os.path.join(RAW, "logs", f"char_{nm}.log")
    dt = common.run_blender(SHEET_PY, ["char", pre, "still", nm], log)
    ims = {k: Image.open(f"{pre}_{k}.png").convert("RGB") for k in ("front", "back", "happy", "shock", "sad", "joy")}
    H = 1100
    big = [compose.fit_h(ims["front"], H), compose.fit_h(ims["back"], H)]
    fw = big[0].width // 2
    faces = [ims[k].resize((fw, round(ims[k].height * fw / ims[k].width)), Image.LANCZOS) for k in ("happy", "shock", "sad", "joy")]
    fh = faces[0].height
    W = big[0].width + big[1].width + 2 * fw + 4 * 16
    S = Image.new("RGB", (W, H + 110), compose.BG)
    d = ImageDraw.Draw(S)
    compose.label(d, (16, 18), nm, 44)
    look = LOOKS[nm]
    acc = ", ".join(sorted((look.get("acc") or {}).keys())) or "none"
    compose.label(d, (16, 70), f"hair {look['hairStyle']} · print {look['print']} · accessories {acc}", 24, compose.DIM)
    x = 16
    for b in big:
        S.paste(b, (x, 100))
        x += b.width + 16
    for k, f in enumerate(faces):
        r, c = divmod(k, 2)
        S.paste(f.crop((0, (fh - H // 2 + 8) // 2, fw, (fh - H // 2 + 8) // 2 + H // 2 - 8)), (x + c * (fw + 16), 100 + r * (H // 2 + 8)))
    out = os.path.join(SHEETS, f"char_{nm}.jpg")
    S.save(out, quality=88)
    print(f"{nm}: {dt:.1f} s -> {out}")
    return dt


def set_sheet(name):
    pre = os.path.join(RAW, f"set_{name}")
    log = os.path.join(RAW, "logs", f"set_{name}.log")
    dt = common.run_blender(SHEET_PY, ["setsheet", pre, "still", name], log)
    paths = [f"{pre}_{k}.png" for k in (1, 2, 3)]
    ims = [compose.fit_h(Image.open(p).convert("RGB"), 1100) for p in paths]
    W = sum(i.width for i in ims) + 16 * 4
    S = Image.new("RGB", (W, 1100 + 110), compose.BG)
    d = ImageDraw.Draw(S)
    compose.label(d, (16, 18), name, 44)
    compose.label(d, (16, 70), "wide · medium · close (the tested lenses)", 24, compose.DIM)
    x = 16
    for i in ims:
        S.paste(i, (x, 100))
        x += i.width + 16
    out = os.path.join(SHEETS, f"set_{name}.jpg")
    S.save(out, quality=88)
    print(f"{name}: {dt:.1f} s -> {out}")
    return dt


def contacts():
    chars = [f"{os.path.join(RAW, f'char_{n}_front.png')}:{n}" for n in LOOKS if os.path.exists(os.path.join(RAW, f"char_{n}_front.png"))]
    compose.grid(os.path.join(LIB, "contact_cast.jpg"), 7, 300, "Blocky Shorts 2.0 · the cast (Blender, Eevee)", chars)
    sets = [f"{os.path.join(RAW, f'set_{s}_1.png')}:{s}" for s in SETS if os.path.exists(os.path.join(RAW, f"set_{s}_1.png"))]
    compose.grid(os.path.join(LIB, "contact_sets.jpg"), 4, 380, "Blocky Shorts 2.0 · the sets (Blender, Eevee)", sets)


def catalog(times):
    L = ["# Library catalogue (Blocky Shorts 2.0)", "",
         "Every character and set of the v1.2 library, built in Blender from the same design data (`library/design/*.json`,",
         "ported from v1.2 by `tools/port_v12.py`). Sheets: `library/sheets/`. Contact sheets: `contact_cast.jpg`,",
         "`contact_sets.jpg`. Rebuild everything: `python tools/libbuild.py all`.", "",
         "## Characters", "", "| id | scale | look | sheet |", "|---|---|---|---|"]
    for n, lk in LOOKS.items():
        s = {"DAD": 1.2, "SELLER": 0.7}.get(n, 1.05 if n.startswith("CROWD") else 1.0)
        acc = ", ".join(f"{k}" for k in (lk.get("acc") or {})) or "-"
        kind = "alien" if lk["hairStyle"].startswith("antenna") else "human"
        L.append(f"| `{n}` | {s} | {kind}, skin {lk['skin']}, shirt {lk['shirt']}, {lk['hairStyle']}, print {lk['print']}, eyes x{lk.get('eyeScale', 1)}, accessories: {acc}{', kicks' if lk.get('kicks') else ''} | `sheets/char_{n}.jpg` |")
    L += ["", "Use: `blocky.Character(tag, blocky.LOOKS[id], scale)`; scales from `motion.SCALE` (dad 1.2, seller 0.7, crowd 1.05).",
          "Emotions: happy, shock, sad, joy, sly, love, curious (face.py). Tears: `fx.Tear` on `character.fx`.", "",
          "## Sets", "", "| id | what | spots (three space, m) | sheet |", "|---|---|---|---|"]
    for s in SETS:
        base = s.split("_")[0]
        L.append(f"| `{s}` | {SET_NOTES[s]} | {SPOTS.get(base, '-')} | `sheets/set_{s}.jpg` |")
    L += ["", "Builders: `sets.Store(whisper=, gold=, poster=, tag99=)`, `sets.Room(gold=, lamp=, jar_glow=, hi=)`,",
          "`sets.Town(night=, blades=)`, `sets.Outside()`, `sets.PopHouse(...)`; planets: `planets.Planet(kind)` with the 13 kinds of",
          "`design/planets.json` and `planets.Earth(dusty=, hi=)`; props: `props.*` (jar, tag, neon_sign, HoloTag, shelf_unit,",
          "counter, catalog, card, Sandwich, RocketCar, Saucer, flashlight, message).", ""]
    if times:
        L += ["## Render times of these sheets (RTX 4060 Ti, Eevee 'still' preset, 64 samples, incl. scene build)", ""]
        L += [f"- {k}: {v:.1f} s" for k, v in times.items()]
    open(os.path.join(LIB, "CATALOG.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("wrote library/CATALOG.md")


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    only = sys.argv[sys.argv.index("--only") + 1:] if "--only" in sys.argv else None
    os.makedirs(SHEETS, exist_ok=True)
    os.makedirs(os.path.join(RAW, "logs"), exist_ok=True)
    times = {}
    if what in ("chars", "all"):
        for n in LOOKS:
            if only and n not in only:
                continue
            times[f"char {n}"] = char_sheet(n)
    if what in ("sets", "all"):
        for s in SETS:
            if only and s not in only:
                continue
            times[f"set {s}"] = set_sheet(s)
    contacts()
    tf = os.path.join(RAW, "times.json")
    old = json.load(open(tf)) if os.path.exists(tf) else {}
    old.update(times)
    json.dump(old, open(tf, "w"), indent=1)
    catalog(old)


if __name__ == "__main__":
    main()
