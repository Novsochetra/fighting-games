"""The stones of the passages that let go: the two of the squeeze and the one the roots hold. Each is a mason's block
in the roof's own slate: squared, its corners knocked off, a pale edge along its top, its left end in what light there
is and its right end and its foot turned from it.
"""
import numpy as np
from PIL import Image, ImageDraw

from bm_kit_matter import noise
from bm_props_matter import blank

# where each hangs in the zone (24-beng-mealea-passages.js, `fallingBlocks`), its size, and its corners from there
LONG = (609, 112), (44, 24), ((0, 7), (3, 3), (10, 3), (12, 1), (38, 0), (43, 4), (43, 17), (38, 21), (27, 21), (24, 23), (6, 23), (1, 18))
SHORT = (659, 107), (25, 29), ((1, 5), (4, 1), (18, 0), (24, 5), (24, 13), (22, 15), (23, 24), (18, 28), (5, 28), (1, 24), (2, 14), (0, 11))
# how deep a block's worn edge is at its top and round the rest of it, and how light its front is
TOP, BEVEL, FRONT = 3, 2, 0.42
# how much lighter or darker an edge is by where it looks: up, left, right, down
UP, LEFT, RIGHT, DOWN = 0.36, 0.13, -0.15, -0.2


def slab(size, corners, seed, front=FRONT):
    """One block: a flat front with a little grain, and along each of its edges a face that looks its own way."""
    wide, tall = size
    mask = Image.new('L', size)
    ImageDraw.Draw(mask).polygon(corners, fill=255)
    inside = np.asarray(mask) > 0
    grain = noise(size, (6, 3), seed) * 0.05
    light = front + grain
    held = np.pad(inside, 4)
    for (down, across), deep, more in (((1, 0), BEVEL, DOWN), ((0, 1), BEVEL, RIGHT), ((0, -1), BEVEL, LEFT), ((-1, 0), TOP, UP)):
        for step in range(deep, 0, -1):
            open_there = ~held[4 + down * (step + 1):4 + tall + down * (step + 1), 4 + across * (step + 1):4 + wide + across * (step + 1)]
            light = np.where(open_there, front + more * (1 if step < deep else 0.5) + grain, light)

    line = ~(held[3:3 + tall, 4:4 + wide] & held[5:5 + tall, 4:4 + wide] & held[4:4 + tall, 3:3 + wide] & held[4:4 + tall, 5:5 + wide])
    out = blank(wide, tall)
    out.light[inside], out.ink[inside] = np.where(line, 0.03, light).clip(0.03, 0.9)[inside], 'slate'

    return out


def marked(out, lines):
    """Cuts and cracks, each a dark line with the light on its lower lip."""
    for (x0, y0), (x1, y1) in lines:
        far = max(abs(x1 - x0), abs(y1 - y0), 1)
        for step in range(far + 1):
            x, y = round(x0 + (x1 - x0) * step / far), round(y0 + (y1 - y0) * step / far)
            if out.ink[y, x]:
                out.light[y, x] = 0.09
                if y + 1 < out.height and out.ink[y + 1, x]:
                    out.light[y + 1, x] = max(out.light[y + 1, x], 0.52)

    return out


def grooved(out, rows, span):
    """The mason's moulding along its front: a roll between two grooves."""
    for row in rows:
        for x in range(*span):
            if out.light[row, x] > 0.1:
                out.light[row, x] -= 0.24
                out.light[row + 1, x] = max(out.light[row + 1, x], 0.55)

    return out


def long_stone():
    out = grooved(slab(LONG[1], LONG[2], 7), (8, 14), (3, 41))

    return marked(out, (((29, 1), (27, 6)), ((27, 6), (31, 12)), ((31, 12), (28, 20)), ((9, 17), (15, 19))))


def short_stone():
    return marked(slab(SHORT[1], SHORT[2], 12), (((8, 1), (10, 8)), ((10, 8), (7, 14)), ((7, 14), (9, 19)), ((16, 21), (22, 18))))


LOOSE = {'pass-stone-long': (long_stone, *LONG[0]), 'pass-stone-short': (short_stone, *SHORT[0])}
