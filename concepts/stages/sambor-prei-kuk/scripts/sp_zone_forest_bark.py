"""The dead tree's wood, in the tones of the trunks round it: pale and bleached where the sun is on it, umber and
grey-green in its shade. Its painting came in steel blue, one stretch of it said again three times over, so lying
down it read as a stream over stones. The painting keeps its roots, its stubs and its broken crown; between them the
wood is drawn again, in long lines that run with it.

Used by sp_topples_tree.py, on the tree laid flat: its roots on the left, its sunny side up.
"""
import numpy as np
from PIL import Image

from sp_topples_shape import picture, values
from sp_zone_forest_ink import chances

# from the dark in its cracks to the sun on it
WOOD = ['1d2224', '2a2e2c', '3a3f38', '4b4d40', '5c5a48', '706a52', '877c5e', 'a0906c', 'b8a47c', 'cfbb8e', 'e2cf9f', 'f2e3b6']
# the tone of the round trunk from its top row to its belly, a little light coming back under it
ROUND = [(0.0, 9.6), (0.1, 10.6), (0.3, 10.0), (0.46, 8.4), (0.6, 6.2), (0.74, 4.0), (0.88, 2.6), (0.95, 3.0), (1.0, 1.6)]
# the dark splits in it: (how far from its roots, how long, how far down its side, how wide)
SPLITS = [(42, 24, 0.4, 2), (62, 36, 0.7, 1), (78, 26, 0.3, 1), (86, 15, 0.52, 1), (110, 27, 0.38, 2), (52, 14, 0.62, 1), (118, 20, 0.76, 1)]
# where a limb came off: (how far from its roots, how far down its side)
KNOTS = [(68, 0.52), (105, 0.62)]


def rgb(tone):
    colour = WOOD[int(np.clip(round(tone), 0, len(WOOD) - 1))]

    return [int(colour[i:i + 2], 16) for i in (0, 2, 4)]


def recoloured(array):
    """every tone of the painting to the wood's own of the same brightness"""
    solid = array[..., 3] > 0
    bright = array[solid][:, :3] @ np.array([0.3, 0.59, 0.11])
    steps = np.interp(bright, [6, 24, 44, 70, 100, 140, 175, 205, 235], [0, 1, 2, 3.4, 5, 7, 8.6, 10, 11])
    array[solid, :3] = [rgb(step) for step in steps]

    return array


def sides(array):
    """the trunk's own upper and lower row in each column, its stubs left out"""
    solid = array[..., 3] > 0
    height, width = solid.shape
    upper = np.where(solid.any(axis=0), solid.argmax(axis=0), height)
    lower = np.where(solid.any(axis=0), height - 1 - solid[::-1].argmax(axis=0), 0)
    near = lambda rows, x: int(np.median(rows[max(0, x - 13):x + 14]))

    return [near(upper, x) for x in range(width)], [near(lower, x) for x in range(width)]


def lines(rows, long, seed):
    """the wood's lines: each row runs on in one tone for a long way before it changes"""
    out = np.zeros((rows, long))
    for row in range(rows):
        chance, x = chances(seed * 31 + row), 0
        while x < long:
            # a long line, then a short darker furrow where it ends
            run, furrow = chance.randint(12, 38), chance.randint(5, 14)
            out[row, x:x + run] = chance.choice([-0.6, 0, 0, 0.5, 0.9])
            out[row, x + run:x + run + furrow] = chance.choice([-1.4, -1.9, -2.4])
            x += run + furrow

    return out


def split_at(x, share, tall):
    """how much darker a point is for the splits near it, or lighter on the lip under one"""
    for start, long, side, wide in SPLITS:
        along = (x - start) / long
        if not 0 <= along <= 1:
            continue

        middle = side + 0.05 * np.sin(along * 5 + start)
        off = (share - middle) * tall
        half = wide * (1 - abs(2 * along - 1) ** 2.5) * 0.75
        if abs(off) <= half:
            return -5.5

        if half < off <= half + 1:
            return 1.4

    return 0


def knot_at(x, share, tall):
    for at, side in KNOTS:
        away = np.hypot((x - at) / 4.6, (share - side) * tall / 2.7)
        if away <= 0.42:
            return -7

        if away <= 1.1:
            return 2.2 if share < side else -2.2

    return 0


def grained(array, start, end, seed=5):
    """the wood between two columns drawn again; it takes over from the painting at a column of its own each row"""
    upper, lower = sides(array)
    wood, chance = lines(40, array.shape[1], seed), chances(seed)
    ragged = [(chance.randint(-7, 7), chance.randint(-7, 7)) for _ in range(40)]
    for x in range(start - 7, end + 7):
        top, tall = upper[x], max(1, lower[x] - upper[x])
        for row in range(tall + 1):
            if not start + ragged[row][0] <= x < end + ragged[row][1] or array[top + row, x, 3] == 0:
                continue

            share = row / tall
            line = int(np.clip(row + round(1.3 * np.sin(x / 19 + 1)), 0, 39))
            tone = np.interp(share, *zip(*ROUND)) + wood[line, x] * (1 if share < 0.8 else 0.6)
            array[top + row, x, :3] = rgb(tone + split_at(x, share, tall) + knot_at(x, share, tall))

    return array


def barked(image, span):
    return picture(grained(recoloured(values(image)), *span))


def upright(image, foot, head):
    """the same for the standing tree: drawn from `foot` over its roots to `head` under its top"""
    flat = image.transpose(Image.Transpose.ROTATE_270)

    return barked(flat, (foot, flat.width - head)).transpose(Image.Transpose.ROTATE_90)
