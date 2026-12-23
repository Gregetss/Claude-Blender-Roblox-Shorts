# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors. (v1.2 plan_src.py, generalised.)
"""Word-anchored plan: shots, tags and caption chunks anchored to WORDS of the voice-over, not to seconds. Re-run after
every voice-over change: the times move with the words.

    python tools/plan_src.py <project>           (reads <project>/plan/story.py and <project>/vo/timings.json)

story.py defines:
    TITLE = "The Planet That Talks Back"
    SHOTS = [("S01", (1, "in", 1), "store", "what we see"), ...]   anchor = (line, word, nth) or seconds (silent Shorts)
    TAGS = [(line, word, "TEXT", "on what")]  (optional)   DURATION = 15.0 (silent only)   TAIL = 0.6 (optional)
timings.json (vo/transcribe.py): {"turns": [{"turn": 1, "words": [{"w": "In", "t": 0.0, "end": 0.12}, ...]}, ...]}

Writes <project>/plan/plan.json (read by blender/render_plan.py and tools/assemble.py) and plan/SHOTS.md (readable).
Pace (references/style.md 5): a hard cut about every 1.25-1.5 s; warns under 0.75 s or over 2.2 s."""
import importlib.util
import json
import os
import re
import sys

FPS = 30
LEAD = 2  # captions appear 2 frames before the word


def load_words(p):
    words = []
    for tr in json.load(open(p, encoding="utf-8"))["turns"]:
        for w in tr["words"]:
            words.append({"turn": tr["turn"], "w": w["w"], "t": w["t"], "end": w["end"]})
    return words


def bare(w):
    return w.lower().strip(".,!?;:\"'")


def find(words, turn, word, nth=1):
    k = 0
    for w in words:
        if w["turn"] == turn and bare(w["w"]) == word.lower():
            k += 1
            if k == nth:
                return w
    raise SystemExit(f"anchor not found: turn {turn} word {word!r} #{nth}")


def letters(w):
    return len(re.sub(r"[^a-z]", "", w.lower()))


KEEP = {"I"}  # words that keep their case in captions (names: story.py KEEP_CASE = ["Leo", "Mia"])


def cap_word(w):
    core = w.strip(".,!?;:\"'\u2026")
    return w if (core in KEEP or core.rstrip("'s") in KEEP) else w.lower()


def chunks(words, picture_end):
    """v1.2 makeChunks: 1 word, or 2 short ones (<= 4 + <= 5 letters, <= 9 together) unless the first ends a sentence.
    Captions are lowercase (the v1.2 style) except "I" and the names in story.py KEEP_CASE."""
    out = []
    i = 0
    while i < len(words):
        w = words[i]
        n = words[i + 1] if i + 1 < len(words) else None
        ends = bool(re.search(r"[.?!,]$", w["w"]))
        two = n is not None and not ends and letters(w["w"]) <= 4 and letters(n["w"]) <= 5 and letters(w["w"]) + letters(n["w"]) <= 9
        ws = [w, n] if two else [w]
        out.append({"text": " ".join(cap_word(x["w"]) for x in ws), "a": round(w["t"] - LEAD / FPS, 4), "b": 0.0})
        i += len(ws)
    for k, c in enumerate(out):
        c["b"] = out[k + 1]["a"] if k + 1 < len(out) else round(picture_end, 4)
    return out


def main(proj):
    proj = os.path.abspath(proj)
    spec = importlib.util.spec_from_file_location("story", os.path.join(proj, "plan", "story.py"))
    st = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(st)
    tail = getattr(st, "TAIL", 0.6)
    KEEP.update(getattr(st, "KEEP_CASE", []))
    tp = os.path.join(proj, "vo", "timings.json")
    words = load_words(tp) if os.path.exists(tp) else []
    if not words and not hasattr(st, "DURATION"):
        raise SystemExit(f"no word timings at {tp}: for a voiced Short run tools/transcribe.py first (references/voice.md); "
                         "for a silent Short set DURATION = <seconds> in plan/story.py and anchor shots to seconds")
    total = (words[-1]["end"] + tail) if words else float(st.DURATION)
    shots = []
    for i, (sid, anchor, set_, note) in enumerate(st.SHOTS):
        if isinstance(anchor, (int, float)):
            t0 = float(anchor)
        else:
            t0 = 0.0 if i == 0 else find(words, *anchor)["t"]
        shots.append({"id": sid, "t": round(t0, 3), "set": set_, "word": "" if isinstance(anchor, (int, float)) else f"{anchor[0]}:{anchor[1]}", "note": note})
    for a, b in zip(shots, shots[1:] + [{"t": total}]):
        a["end"] = round(b["t"], 3)
        a["f0"] = round(a["t"] * FPS)
        a["f1"] = round(a["end"] * FPS) - 1
        ln = a["end"] - a["t"]
        if ln < 0.75:
            print(f"WARN {a['id']} is only {ln:.2f} s")
        if ln > 2.2:
            print(f"WARN {a['id']} is {ln:.2f} s (cut about every 1.25-1.5 s)")
    assert all(a["t"] < b["t"] for a, b in zip(shots, shots[1:])), "shots out of order"
    caps = chunks(words, (words[-1]["end"] + 0.35) if words else total) if words else getattr(st, "CAPTIONS", [])
    tags = [{"text": tx, "t": round(find(words, tn, wd)["t"], 3), "note": nt} for tn, wd, tx, nt in getattr(st, "TAGS", [])] if words else []
    plan = {"title": getattr(st, "TITLE", os.path.basename(proj)), "fps": FPS, "duration": round(total, 3),
            "frames": round(total * FPS), "last_word_end": words[-1]["end"] if words else None,
            "shots": shots, "words": [[w["w"], w["t"], w["end"]] for w in words], "chunks": caps, "tags": tags}
    json.dump(plan, open(os.path.join(proj, "plan", "plan.json"), "w", encoding="utf-8"), indent=1)
    lens = [s["end"] - s["t"] for s in shots]
    md = [f"# Shot plan: {plan['title']}", "", f"Generated by `tools/plan_src.py`. {len(shots)} shots, {total:.2f} s "
          f"({plan['frames']} frames at {FPS} fps), hard cuts, mean shot {sum(lens) / len(lens):.2f} s.", "",
          "| shot | start | end | len | frames | set | starts on | spoken during the shot | what we see |", "|---|---|---|---|---|---|---|---|---|"]
    for s in shots:
        said = " ".join(w["w"] for w in words if s["t"] - 1e-6 <= w["t"] < s["end"] - 1e-6)
        md.append(f"| {s['id']} | {s['t']:.2f} | {s['end']:.2f} | {s['end'] - s['t']:.2f} | {s['f0']}-{s['f1']} | {s['set']} | {s['word']} | {said} | {s['note']} |")
    if tags:
        md += ["", "Signs and tags (diegetic text, readable muted):", ""] + [f"- {t['t']:.2f} s · **{t['text']}** · {t['note']}" for t in tags]
    open(os.path.join(proj, "plan", "SHOTS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(f"{len(shots)} shots (mean {sum(lens) / len(lens):.2f} s), {len(caps)} caption chunks, {total:.2f} s = {plan['frames']} frames")
    print("wrote plan/plan.json, plan/SHOTS.md")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
