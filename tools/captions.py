# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""The v1.2 pop captions as an ASS subtitle file, burned by ffmpeg (libass): Poppins ExtraBold, white only, a thin dark
outline (#140c1c, 7 px CSS stroke = 3.5 px outside) and a soft dark shadow, 12 % side margins, centred at 68 % of the
height, at most 2 lines (never auto-wrapped: layout() shrinks a long chunk a little or splits it in two, see ass()), each chunk shown 2 frames before its word (plan_src.py) and popping in: scale 50 % -> 112 %
-> 100 % in 0.17 s (v1.2 PopCaptions ease-out-back), fully opaque from its first frame (2.0: a fade-in was
unreadable over bright skies), a 6 px outline and a dense 12 px shadow so white words read on any background.

    python tools/captions.py <plan.json> <out.ass> [--until SECONDS]"""
import json
import sys

W, H = 1080, 1920
SIZE = 176  # libass size matching v1.2's CSS 100 px Poppins, measured on a v1.2 frame (word widths)
POP = 0.17


def ts(t):
    t = max(0.0, t)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass(chunks, until=None):
    L = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "",
         "[V4+ Styles]",
         "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
         "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
         f"Style: Cap,Poppins ExtraBold,{SIZE},&H00FFFFFF,&H00FFFFFF,&H001C0C14,&H00000000,0,0,0,0,100,100,0,0,1,6,0,5,130,130,0,1",
         f"Style: Shadow,Poppins ExtraBold,{SIZE},&H40100408,&H40100408,&H40100408,&H00000000,0,0,0,0,100,100,0,0,1,12,0,5,130,130,0,1",
         "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    cx, cy = W // 2, round(H * 0.68)
    pk = round(POP * 0.55 * 1000)
    pe = round(POP * 1000)
    for c in chunks:
        a, b = c["a"], c["b"]
        if until is not None:
            b = min(b, until)
        if b <= a:
            continue
        # libass re-wraps a line on every frame of the pop (the scale changes its width), so a chunk wider than the
        # safe area jumped between one and two lines and its lines drifted apart. Never auto-wrap (\q2): a long chunk
        # shrinks a little to stay on one line, and a very long one is split into two lines, each its own event, that
        # pop out of the block's centre together.
        lines, fs = layout(c["text"])
        pop = (f"\\q2\\fs{fs}\\fscx50\\fscy50\\t(0,{pk},0.6,\\fscx112\\fscy112)\\t({pk},{pe},1.4,\\fscx100\\fscy100)"
               )  # no opacity fade: a half-transparent word over a bright sky could not be read (scale only)
        lh = round(LINE_H * fs)
        for i, txt in enumerate(lines):
            y = cy + round((i - (len(lines) - 1) / 2) * lh)
            if len(lines) == 1:
                at, ats = f"\\pos({cx},{y})", f"\\pos({cx},{y + 6})"
            else:  # the lines start stacked at the centre and part as they grow (a block-like pop)
                y0 = cy + round((i - (len(lines) - 1) / 2) * lh * 0.5)
                at, ats = f"\\move({cx},{y0},{cx},{y},0,{pk})", f"\\move({cx},{y0 + 6},{cx},{y + 6},0,{pk})"
            L.append(f"Dialogue: 0,{ts(a)},{ts(b)},Shadow,,0,0,0,,{{\\an5{ats}\\blur11{pop}}}{txt}")
            L.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\an5{at}{pop}}}{txt}")
    return "\n".join(L) + "\n"


SAFE_W = W - 2 * 100   # widest a caption line may be (outline included)
LIBASS_K = 0.564        # libass width of Poppins ExtraBold at size s = this x PIL's width at size s (measured)
LINE_H = 0.64           # line spacing as a fraction of the font size
MIN_K = 0.8             # a long chunk shrinks to 80 % at most before it is split into two lines


def width(txt, fs=SIZE):
    """rendered width in px of one caption line at font size fs (PIL with the skill's Poppins; a rough per-character
    estimate when PIL or the font is missing)"""
    try:
        import os
        from PIL import ImageFont
        f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "fonts",
                         "Poppins-ExtraBold.ttf")
        bb = ImageFont.truetype(f, 200).getbbox(txt)
        w = (bb[2] - bb[0]) * fs / 200.0
    except Exception:
        w = len(txt) * 0.62 * fs
    return w * LIBASS_K + 10


def layout(txt):
    """(lines, font size): one line at full size if it fits, else one line shrunk (down to MIN_K), else two lines
    split at the space that balances them best, shrunk only if the longer one still needs it"""
    w = width(txt)
    if w <= SAFE_W:
        return [txt], SIZE
    if w * MIN_K <= SAFE_W:
        return [txt], int(SIZE * SAFE_W / w)
    words = txt.split(" ")
    best = min(((max(width(" ".join(words[:k])), width(" ".join(words[k:]))), k) for k in range(1, len(words))),
               default=(w, len(words)))
    lines = [" ".join(words[:best[1]]), " ".join(words[best[1]:])] if len(words) > 1 else [txt]
    return lines, min(SIZE, int(SIZE * SAFE_W / best[0]))


def main():
    plan = json.load(open(sys.argv[1], encoding="utf-8"))
    until = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else None
    if until is None and plan.get("last_word_end"):
        until = plan["last_word_end"] + 0.35
    open(sys.argv[2], "w", encoding="utf-8").write(ass(plan["chunks"], until))
    print("wrote", sys.argv[2], len(plan["chunks"]), "chunks")


if __name__ == "__main__":
    main()
