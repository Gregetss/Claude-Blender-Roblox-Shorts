# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""Port the v1.2 library's DESIGN DATA (looks, body spec, scales, layouts, moods, planet kinds) from its TypeScript
sources to JSON, so the Blender engine builds the same characters and worlds with the same numbers. A maintainer tool:
the JSON it writes ships in library/design/; users never need to run it. Needs Node (any 18+) only while porting.

    python tools/port_v12.py <v1.2 skill folder> [--check]

It extracts the data statements (object literals) from the sources, strips the TypeScript types, evaluates them in
Node with stub texture functions (they only record their arguments), and writes one JSON file per topic. --check
re-extracts and fails (exit 1) if any value in library/design/ differs from the v1.2 source."""
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "library", "design")


def statement(src, name, kw="const"):
    """the full `[export] const NAME ... = <expr>;` statement, matched by bracket depth"""
    m = re.search(r"(?:export\s+)?" + kw + r"\s+" + re.escape(name) + r"\b[^=]*=", src)
    if not m:
        raise SystemExit(f"not found: {name}")
    i = m.end()
    depth = 0
    instr = None
    j = i
    while j < len(src):
        c = src[j]
        if instr:
            if c == "\\":
                j += 2
                continue
            if c == instr:
                instr = None
        elif c == "/" and src[j + 1:j + 2] == "/":
            j = src.index("\n", j)
            continue
        elif c == "/" and src[j + 1:j + 2] == "*":
            j = src.index("*/", j) + 2
            continue
        elif c in "\"'`":
            instr = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif c == ";" and depth == 0:
            return src[i:j].strip()
        j += 1
    raise SystemExit(f"unterminated: {name}")


def strip_ts(expr):
    expr = re.sub(r"\bas\s+(const|Look\[\]|Look|V3|\[string,\s*string\]|\[number,\s*number\]|PlanetKind|MoodPreset|Opts)(\[\])?", "", expr)
    expr = re.sub(r"\(\s*\[", "([", expr)
    return expr


def run_node(js):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(js)
        p = f.name
    try:
        out = subprocess.run(["node", p], capture_output=True, text=True, check=True).stdout
    finally:
        os.unlink(p)
    return json.loads(out)


def extract(v12):
    T = os.path.join(v12, "template", "src")
    rd = lambda *p: open(os.path.join(T, *p), encoding="utf-8").read()
    motion, blocky, chars = rd("blocky", "motion.ts"), rd("blocky", "Blocky.tsx"), rd("library", "characters.tsx")
    layout, lmood, bmood, sets = rd("library", "layout.ts"), rd("library", "mood.ts"), rd("blocky", "mood.ts"), rd("library", "sets.tsx")
    js = ["const bandsTex=(key,cols,seed,storm,extra)=>({fn:'bands',key,cols,seed,storm:storm??null,extra:extra??[]});",
          "const rockyTex=(key,a,b,seed)=>({fn:'rocky',key,a,b,seed});",
          "const ringTex=(key,cols,seed)=>({fn:'ring',key,cols,seed});",
          "const mk=(o)=>o;"]
    for n in ("U", "SPEC"):
        js.append(f"const {n} = {strip_ts(statement(motion, n))};")
    for n in ("KID_A", "KID_B"):
        js.append(f"const {n} = {strip_ts(statement(blocky, n))};")
    for n in ("DAD", "KID", "KID_PJ", "SELLER", "CROWD", "SCALE", "SINK", "GRASS_SINK"):
        js.append(f"const {n} = {strip_ts(statement(chars, n))};")
    for n in ("STORE", "ROOM", "EARTH_IN_JAR_Y"):
        js.append(f"const L_{n} = {strip_ts(statement(layout, n))};")
    js.append(f"const blockyDay = {strip_ts(statement(bmood, 'blockyDay'))};")
    # blockyDay is an IIFE around mk({...}); evaluate only the literal passed to mk
    lit = re.search(r"mk\((\{.*?\})\);\s*m\.post", statement(bmood, "blockyDay"), re.S)
    js[-1] = f"const blockyDay = {strip_ts(lit.group(1))};"
    for n in ("SPACE_SKY", "GOLD_SKY"):
        js.append(f"const {n} = {strip_ts(statement(lmood, n))};")
    moods = ("STORE", "WHISPER", "HOME", "EARTH_NIGHT", "GOLD_STORE", "GOLD_HOME", "GOLD_SPACE")
    for n in moods:
        js.append(f"const M_{n} = {strip_ts(statement(lmood, n))};")
    js.append(f"const KINDS = {strip_ts(statement(sets, 'KINDS'))};")
    js.append("""
const human_C = { ...KID_A, shirt: "#7fe3b8", hair: "#2b1912", print: "heart", accent: "#ff5aa0" };
const out = {
  body: { U, SPEC, SCALE, SINK, GRASS_SINK },
  looks: { DAD, KID, KID_PJ, SELLER, KID_A, KID_B, HUMAN_C: human_C, ...Object.fromEntries(CROWD.map((l, i) => ["CROWD_" + (i + 1), l])) },
  layout: { STORE: L_STORE, ROOM: L_ROOM, EARTH_IN_JAR_Y: L_EARTH_IN_JAR_Y },
  moods: { blockyDay, SPACE_SKY, GOLD_SKY, STORE: M_STORE, WHISPER: M_WHISPER, HOME: M_HOME, EARTH_NIGHT: M_EARTH_NIGHT, GOLD_STORE: M_GOLD_STORE, GOLD_HOME: M_GOLD_HOME, GOLD_SPACE: M_GOLD_SPACE },
  planets: KINDS,
};
process.stdout.write(JSON.stringify(out));
""")
    return run_node("\n".join(js))


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    data = extract(sys.argv[1])
    os.makedirs(OUT, exist_ok=True)
    src_note = "ported from the v1.2 community library by tools/port_v12.py; do not edit by hand"
    if "--check" in sys.argv:
        bad = 0
        for k, v in data.items():
            p = os.path.join(OUT, f"{k}.json")
            have = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None
            if have is None or have.get("data") != v:
                print("DIFF", k)
                bad += 1
        print("port check:", "OK" if not bad else f"{bad} differ")
        sys.exit(1 if bad else 0)
    for k, v in data.items():
        with open(os.path.join(OUT, f"{k}.json"), "w", encoding="utf-8") as f:
            json.dump({"_source": src_note, "data": v}, f, indent=1)
        n = len(v) if isinstance(v, dict) else 1
        print(f"wrote library/design/{k}.json ({n} entries)")


if __name__ == "__main__":
    main()
