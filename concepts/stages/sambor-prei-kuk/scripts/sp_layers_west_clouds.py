"""Clouds of more than one shape for `back-moat`: the painting's own were one lens over and over. Some are taken out
of the sky, which is one colour a row, and a great bank, a tower of cloud and a thin torn streak are heaped up out
of round puffs in their place, white to the upper left and the same grey-teal under them.
"""
import numpy as np
from PIL import Image

TONES = np.array([
    (120, 153, 160), (142, 173, 185), (167, 197, 213), (194, 223, 232), (218, 235, 237), (252, 253, 253),
], float)
SKY_ROWS = 100
# left, top, right, bottom of the lenses that go
GONE = [(56, 34, 134, 57), (203, 33, 276, 52), (221, 55, 281, 72), (268, 50, 326, 70), (324, 34, 401, 57),
        (355, 55, 433, 76), (399, 26, 455, 40), (432, 46, 488, 64), (184, 72, 232, 86)]

# puffs (x, y, half width, half height) over a flat foot
BANK = [
    (30, 27, 20, 9), (52, 19, 19, 14), (74, 13, 18, 13), (92, 18, 17, 12), (112, 24, 20, 10), (134, 29, 17, 6), (12, 31, 14, 5),
    (44, 11, 8, 6), (60, 7, 9, 6), (82, 4, 8, 6), (100, 10, 7, 6), (24, 20, 8, 5), (120, 17, 8, 5), (8, 28, 6, 4), (142, 26, 7, 4),
]
TOWER = [
    (36, 27, 22, 8), (32, 18, 16, 12), (50, 24, 15, 9), (41, 12, 13, 10), (22, 26, 12, 6), (33, 8, 8, 5), (49, 9, 8, 6),
    (64, 29, 13, 4), (56, 17, 7, 5), (18, 20, 7, 5),
]
STREAK = [(16, 7, 16, 3), (38, 5, 15, 4), (30, 3, 7, 3), (62, 8, 20, 2), (50, 4, 6, 3), (88, 9, 14, 1.5)]


def heaped(puffs, foot, seed):
    """which tone each pixel has, -1 where it is sky: a nearer puff lies over the ones before it"""
    rng = np.random.default_rng(seed)
    # room for the foot to fray at both ends
    puffs = [(x + 12, *rest) for x, *rest in puffs]
    wide = int(max(x + rx for x, _, rx, _ in puffs)) + 14
    ys, xs = np.mgrid[0:foot + 4, 0:wide]
    ragged = np.repeat(rng.uniform(-0.09, 0.09, (foot + 4, wide // 2 + 1)), 2, axis=1)[:, :wide]
    tones = np.full(xs.shape, -1)
    for x, y, rx, ry in puffs:
        across, down = (xs - x) / rx, (ys - y) / ry
        inside = np.hypot(across, down) + ragged < 1
        lit = -0.55 * across - 0.8 * down + ragged * 2
        step = np.select([lit > 0.12, lit > -0.16, lit > -0.42, lit > -0.7], [5, 4, 3, 2], 1)
        low = np.clip((ys - foot + 7) / 7, 0, 1)
        tones = np.where(inside, np.clip(np.round(step - low * 3.4), 0, 5), tones)

    tones[foot + 1:] = -1

    return torn(tones.astype(int), foot, rng)


def torn(tones, foot, rng):
    """the foot frays into long flat dashes past either end"""
    held = np.flatnonzero((tones[foot - 3:foot + 1] >= 0).any(axis=0))
    left, right = held[0], held[-1]
    for row, tone in ((foot - 2, 2), (foot - 1, 1), (foot, 1), (foot + 1, 2)):
        for x in range(left, right):
            if tones[row, x] >= 0 and row >= foot and (x * 7 // 5 + row) % 11 < 3:
                tones[row, x] = -1

        for start, step in ((left, -1), (right, 1)):
            for i in range(int(rng.integers(2, 11))):
                x = start + step * i
                if 0 <= x < tones.shape[1]:
                    tones[row, x] = tone

    return tones


def without(values):
    for left, top, right, bottom in GONE:
        for y in range(top, min(bottom, SKY_ROWS)):
            colours, counts = np.unique(values[y], axis=0, return_counts=True)
            values[y, left:right] = colours[counts.argmax()]


def laid(values, tones, at, haze=0.0):
    left, foot = at
    top = foot - len(tones) + 4
    for y, x in zip(*np.nonzero(tones >= 0)):
        colour = TONES[tones[y, x]]
        values[top + y, (left + x) % values.shape[1]] = colour + (np.array((206, 230, 235)) - colour) * haze


def new_clouds(plate):
    values = np.asarray(plate.convert('RGB')).astype(float)
    without(values)
    laid(values, heaped(STREAK, 10, 5), (50, 47))
    laid(values, heaped(BANK, 34, 2), (212, 74))
    laid(values, heaped(TOWER, 34, 8), (386, 66))

    return Image.fromarray(values.round().astype(np.uint8))
