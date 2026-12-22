"""Where one of the raiders sleeps, dug into the wall the first hoist passes (sp_ride_hoist.py): a low hole under one
bent log, his mat, cloths and straw hat on a bench of poles, his gourd, a clay lamp on the floor and a cloth drawn aside. It
stands across the way from a timbered drift, and nothing in it is that drift's.
"""
import os

import numpy as np
from PIL import Image

from sp_zone_dig_draw import ART, LOG, SHADE, fill, lay, log
from sp_zone_dig_jars import folded, hat

CLOTH = [(44, 36, 34), (82, 62, 48), (118, 90, 64), (152, 120, 84), (184, 150, 108)]
POLE = [(62, 48, 36), (118, 92, 58), (164, 134, 88)]
MAT = [(74, 58, 42), (132, 104, 68), (172, 142, 96)]
# where the lamp's flame stands in it, by its size
FLAME = (24, -14)


def dressed(name):
    return np.asarray(Image.open(os.path.join(ART, 'dress', f'{name}.png')).convert('RGBA')).astype(float)


def mouth(width, height, random):
    """The hole: its own earth far back in it, darker to the top, its rim broken stone by stone."""
    back = fill()[90:90 + height, 40:40 + width].copy()
    rows, columns = np.mgrid[0:height, 0:width]
    near = np.clip(1 - np.hypot((columns - FLAME[0]) / 56, (rows - height - FLAME[1]) / 44), 0, 1)
    shade = np.floor(near * 5) / 5
    back[..., :3] = back[..., :3] * (0.26 + 0.8 * shade[..., None]) + SHADE * 0.4 * (1 - shade[..., None])

    left, right = (np.repeat(random.integers(0, 5, height // 5 + 1), 5)[:height] for _ in range(2))
    lean = np.maximum(0, 9 - np.arange(height)) // 2
    for y in range(height):
        back[y, :3 + left[y] + lean[y], 3] = 0
        back[y, width - 3 - right[y] - lean[y]:, 3] = 0

    return back


def bench(canvas, left, right, top):
    """Two poles on crossed feet and a mat over them, its edge frayed, his cloths folded at its head and his hat."""
    foot = canvas.shape[0] - 4
    for x in (left + 4, right - 8):
        for i in range(foot - top):
            canvas[top + i, x + i // 3] = (*POLE[1], 255)
            canvas[top + i, x + 5 - i // 3] = (*POLE[0], 255)

    canvas[top + 3, left:right] = (*POLE[2], 255)
    canvas[top + 4, left:right] = (*POLE[0], 255)
    for x in range(left + 2, right - 2):
        canvas[top + 1, x] = (*MAT[2 if x % 4 else 1], 255)
        canvas[top + 2, x] = (*MAT[1 if x % 3 else 0], 255)
        if x % 5 < 2:
            canvas[top + 3, x] = (*MAT[1], 255)

    lay(canvas, folded(13, ('cream', 'red')), (top - 7, right - 21))
    lay(canvas, hat(15), (top - 6, left + 1))


def cloth(canvas, right, long):
    """Hemp on a rope, drawn aside and tied to the wall: its folds run in to the knot and fall open under it, each lit
    on the side the lamp is, its hem uneven."""
    rows = np.arange(long)
    wide = np.interp(rows, [0, long * 0.62, long * 0.7, long - 1], [27, 10, 9, 15])
    folds = 5
    for y in rows:
        for i in range(int(wide[y])):
            share = i / wide[y] * folds
            fold, across = int(share), share % 1
            if y > long - 4 and (fold * 7 + 3) % 4 > long - 1 - y:
                continue

            tone = 3 if across < 0.3 else 2 if across < 0.7 else 1
            tone += int(fold < 2 and y > long * 0.25) - int(fold > 3) - int(y < 4)
            canvas[5 + y, right - int(wide[y]) + i] = (*CLOTH[max(0, tone)], 255)

    knot = 5 + int(long * 0.66)
    canvas[knot:knot + 2, right - 10:right + 1] = (*POLE[2], 255)
    canvas[knot + 2, right - 9:right + 1] = (*POLE[0], 255)


def gourd(canvas, at):
    """His water, hung from the log."""
    y, x = at
    canvas[y - 12:y, x + 2] = (*POLE[0], 255)
    for dy, line in enumerate(('..o..', '.ol..', '.old.', '..d..', '.lod.', 'loold', 'loodd', '.odd.')):
        for dx, ink in enumerate(line):
            if ink != '.':
                canvas[y + dy, x + dx] = (*{'l': MAT[2], 'o': MAT[1], 'd': MAT[0]}[ink], 255)


def bunk(width, height):
    random = np.random.default_rng(12)
    canvas = mouth(width, height, random)
    gourd(canvas, (20, 33))
    bench(canvas, 30, width - 14, height - 17)
    lay(canvas, dressed('oil-lamp-0')[:18], (height - 21, 6))
    cloth(canvas, width - 4, height - 14)
    # the floor he left when he dug it, trodden and lit by the lamp
    for x in range(4, width - 5):
        lit = LOG[4] if abs(x - FLAME[0]) < 14 else LOG[3] if abs(x - FLAME[0]) < 30 else LOG[2]
        canvas[height - 4, x] = (*lit, 255)
        canvas[height - 3, x] = (*LOG[2], 255)
        canvas[height - 2:height - int(random.integers(0, 2)), x] = (*LOG[1], 255)

    beam, _ = log(width - 6, 7, 3, random)
    lay(canvas, beam, (-6, -3))

    return Image.fromarray(np.clip(canvas, 0, 255).round().astype(np.uint8), 'RGBA')
