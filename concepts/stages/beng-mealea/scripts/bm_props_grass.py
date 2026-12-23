"""Grass out of a joint of the stones: blade by blade, shaded where it is rooted and lit at its tips, where the
sun gets at it."""
import numpy as np

from bm_props_matter import blank

# how big, where it is rooted, and its blades, the ones behind first: how far aside its root is, where its
# tip is from the middle and how high, how thick, how light its tip is
TUFTS = (
    ((22, 20), 10, [
        (1, 5, 15, 1, 0.3), (2, 9, 11, 1, 0.24), (0, 2, 17, 1, 0.3), (-3, -9, 9, 1, 0.68), (3, 10, 6, 1, 0.66), (-1, -5, 15, 1, 0.72),
        (2, 7, 13, 2, 0.8), (-2, -7, 12, 2, 0.84), (1, 3, 14, 2, 0.84), (-1, -2, 18, 2, 0.9), (-3, -10, 5, 2, 0.84), (3, 8, 8, 2, 0.78),
        (0, -3, 10, 2, 0.9), (2, 4, 9, 2, 0.74), (-3, -6, 7, 2, 0.8),
    ]),
    ((25, 16), 11, [
        (2, 6, 12, 1, 0.3), (3, 12, 7, 1, 0.3), (-2, -5, 12, 1, 0.4), (-3, -10, 8, 2, 0.62), (1, 2, 14, 2, 0.6), (3, 9, 10, 2, 0.6),
        (-1, -4, 14, 2, 0.74), (2, 5, 9, 2, 0.7), (-4, -11, 4, 2, 0.7), (4, 11, 4, 2, 0.6), (0, -1, 9, 2, 0.8),
    ]),
    ((17, 15), 7, [
        (1, 6, 10, 1, 0.34), (0, 3, 13, 1, 0.5), (-1, -6, 7, 1, 0.66), (2, 7, 5, 2, 0.62), (-1, -3, 11, 2, 0.76), (1, 1, 9, 2, 0.7),
        (-2, -6, 3, 2, 0.7),
    ]),
)


def blade(out, foot, root, tip, high, thick, light):
    """Up out of the tuft and over: it leans further the higher it is, and is one line all the way."""
    before = root
    for step in range(high):
        share = step / (high - 1)
        x = round(root + (tip - root) * share ** 1.7)
        tone = np.interp(share, (0, 0.3, 0.6, 1), (0.34, min(light, 0.42), light * 0.84, light))
        reach = range(min(before + 1, x), max(before - 1, x) + 1) if x != before else (x,)
        for column in {*reach, *(x + wide for wide in range(thick if share < 0.55 else 1))}:
            if 0 <= column < out.width:
                out.light[foot - step, column], out.ink[foot - step, column] = tone - 0.14 * (column > x), 'leaf'

        before = x


def tuft(kind=0):
    size, middle, blades = TUFTS[kind]
    out = blank(*size)
    for root, tip, high, thick, light in blades:
        blade(out, size[1] - 1, middle + root, middle + tip, high, thick, light)

    out.light[-1, middle - 4:middle + 6], out.ink[-1, middle - 4:middle + 6] = 0.17, 'leaf'

    return out
