# SPDX-License-Identifier: MIT
# Blocky Shorts 2.0. Copyright (c) 2026 the Blocky Shorts authors.
"""Image composition for library sheets, contact sheets and before/after comparisons (Pillow; never imports bpy).

    python tools/compose.py pairs  <out.jpg> <left_title> <right_title> <lineupL.png> <lineupR.png> <n_chars> <setL1> <setR1> [<setL2> <setR2> ...]
    python tools/compose.py grid   <out.jpg> <cols> <cell_w> <title> <img1:label1> <img2:label2> ...
    python tools/compose.py strip  <out.jpg> <img1> <img2> ...        (side by side, same height)
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(os.path.dirname(HERE), "assets", "fonts", "Poppins-ExtraBold.ttf")
BG = (22, 18, 40)
FG = (240, 236, 250)
DIM = (170, 160, 200)


def font(px):
    try:
        return ImageFont.truetype(FONT, px)
    except OSError:
        return ImageFont.load_default()


def fit_h(im, h):
    return im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)


def label(draw, xy, text, px=30, fill=FG, anchor="la"):
    draw.text(xy, text, font=font(px), fill=fill, anchor=anchor)


def pairs(out, lt, rt, lineup_l, lineup_r, n, sets):
    """characters cropped from two line-ups rendered with the same camera (equal spacing), then set pairs"""
    A, B = Image.open(lineup_l).convert("RGB"), Image.open(lineup_r).convert("RGB")
    W, H = A.size
    # character i sits at x = W/2 + (i - (n-1)/2) * col (same lens, 1.05 m spacing, 30 deg vfov, 16:9, 7.82 m away)
    col = round(W / 2 * 1.05 / (7.82 * 0.4763))
    y0, y1 = int(H * 0.14), int(H * 0.86)
    cw = col
    pair_w = 2 * cw + 6
    pad = 24
    set_h = 960
    set_ims = [(fit_h(Image.open(a).convert("RGB"), set_h), fit_h(Image.open(b).convert("RGB"), set_h)) for a, b in sets]
    set_row_w = sum(x.width + y.width + 6 for x, y in set_ims) + pad * (len(set_ims) + 1)
    char_row_w = n * pair_w + pad * (n + 1)
    Wt = max(set_row_w, char_row_w)
    head = 110
    Ht = head + (y1 - y0) + 70 + set_h + 90
    S = Image.new("RGB", (Wt, Ht), BG)
    d = ImageDraw.Draw(S)
    label(d, (pad, 24), "Blocky Shorts: the same characters and sets, same lenses", 40)
    label(d, (pad, 74), f"in each pair: left = {lt}, right = {rt}", 26, DIM)
    x = pad + (Wt - char_row_w) // 2
    for i in range(n):
        cx = W // 2 + round((i - (n - 1) / 2) * col)
        box = (cx - cw // 2, y0, cx + cw // 2, y1)
        S.paste(A.crop(box), (x, head))
        S.paste(B.crop(box), (x + cw + 6, head))
        x += pair_w + pad
    y = head + (y1 - y0) + 50
    x = pad + (Wt - set_row_w) // 2
    for a, b in set_ims:
        S.paste(a, (x, y))
        S.paste(b, (x + a.width + 6, y))
        label(d, (x + 12, y + 12), lt, 26)
        label(d, (x + a.width + 18, y + 12), rt, 26)
        x += a.width + b.width + 6 + pad
    S.save(out, quality=90)
    print("wrote", out, S.size)


def grid(out, cols, cell_w, title, items):
    if not items:
        return
    ims = []
    for it in items:
        p, _, lab = it.rpartition(":")
        im = Image.open(p).convert("RGB")
        im = im.resize((cell_w, round(im.height * cell_w / im.width)), Image.LANCZOS)
        ims.append((im, lab))
    cell_h = max(im.height for im, _ in ims) + 50
    rows = (len(ims) + cols - 1) // cols
    pad = 16
    head = 80 if title else 0
    S = Image.new("RGB", (cols * (cell_w + pad) + pad, head + rows * (cell_h + pad) + pad), BG)
    d = ImageDraw.Draw(S)
    if title:
        label(d, (pad, 20), title, 38)
    for k, (im, lab) in enumerate(ims):
        r, c = divmod(k, cols)
        x, y = pad + c * (cell_w + pad), head + pad + r * (cell_h + pad)
        S.paste(im, (x, y))
        label(d, (x + 6, y + im.height + 8), lab, 26)
    S.save(out, quality=88)
    print("wrote", out, S.size)


def strip(out, paths):
    ims = [Image.open(p).convert("RGB") for p in paths]
    h = min(i.height for i in ims)
    ims = [fit_h(i, h) for i in ims]
    S = Image.new("RGB", (sum(i.width for i in ims) + 6 * (len(ims) - 1), h), BG)
    x = 0
    for i in ims:
        S.paste(i, (x, 0))
        x += i.width + 6
    S.save(out, quality=88)
    print("wrote", out, S.size)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    if a[0] == "pairs":
        out, lt, rt, ll, lr, n = a[1], a[2], a[3], a[4], a[5], int(a[6])
        rest = a[7:]
        pairs(out, lt, rt, ll, lr, n, list(zip(rest[0::2], rest[1::2])))
    elif a[0] == "grid":
        grid(a[1], int(a[2]), int(a[3]), a[4], a[5:])
    elif a[0] == "strip":
        strip(a[1], a[2:])
