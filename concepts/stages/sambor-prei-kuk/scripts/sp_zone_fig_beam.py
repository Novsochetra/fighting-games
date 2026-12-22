"""The bare stone beam broken off over the lone door frame at the Fig Ruin's end, for `sp_zone_fig_doors.py`: two
blocks with an open joint over the left jamb, worn back in steps at both ends, stained, lichen on its face, moss and
a creeper along its top. No carving: it stands for the plain side of a frame.
"""
import numpy as np
from scipy import ndimage

from sp_zone_fig_draw import dot, root

STONE = [(255, 240, 190), (246, 206, 140), (212, 164, 106), (164, 116, 80), (108, 78, 64), (54, 46, 52)]
LICHEN = [(196, 192, 116), (150, 150, 84), (108, 114, 72)]
MOSS = [(206, 214, 104), (150, 168, 78), (98, 124, 68)]
LEAVES = [(214, 222, 104), (150, 172, 78), (92, 126, 74), (46, 78, 72)]
STEM = [(200, 180, 124), (160, 140, 96), (120, 108, 82), (86, 84, 74), (52, 58, 62)]
# each block row by row: where its left and its right side are, from its top row down
WEST = (13, [6, 5, 5, 3, 3, 4, 2, 2, 2, 3, 5, 5, 7, 8], [19, 20, 20, 20, 20, 19, 19, 20, 20, 20, 20, 19, 18, 17])
EAST = (11, [25, 24, 23, 23, 22, 22, 23, 23, 22, 22, 22, 23, 23, 24, 26], [58, 60, 61, 61, 60, 60, 63, 63, 62, 60, 57, 57, 55, 54, 53])
# where the lower edge has lost a chip: from, to, how many rows
CHIPS = [(34, 36, 1), (45, 46, 1), (11, 12, 1)]
CRACK = [(47, 0), (47, 1), (46, 2), (46, 3), (47, 4), (47, 5), (48, 6), (48, 7), (47, 8), (47, 9)]
# where rain runs down its face: column and how far
STAINS = [(12, 6), (30, 9), (31, 5), (41, 7)]


def uneven(size, rng, wide):
    """soft patches a stone weathers in, as whole steps: -1, 0 or 1"""
    field = ndimage.gaussian_filter(rng.standard_normal(size), wide)

    return np.digitize(field / field.std(), [-0.75, 0.8]) - 1


def block(values, shape, rng):
    top, lefts, rights = shape
    high, patch = len(lefts), uneven(values.shape[:2], rng, (1.4, 2.6))
    for row, (left, right) in enumerate(zip(lefts, rights)):
        y = top + row
        for x in range(left, right + 1):
            lost = max((deep for start, end, deep in CHIPS if start <= x <= end), default=0)
            if row >= high - lost:
                continue

            body = 1 if row < 4 else 2 if row < high - 5 else 3
            tone = 0 if row < 2 or (x < left + 2 and row < high - 4) else body + patch[y, x]
            tone = 4 if row >= high - lost - 2 or x > right - 2 else tone
            tone = 5 if row == high - lost - 1 else tone
            dot(values, x, y, STONE[int(np.clip(tone, 0, 5))])


def weathered(values, rng):
    lichen = ndimage.gaussian_filter(rng.standard_normal(values.shape[:2]), (1.2, 2))
    lichen /= lichen.std()
    top = EAST[0]
    for y in range(top + 1, top + 12):
        for x in range(4, 60):
            if values[y, x, 3] and lichen[y, x] > 1.05:
                dot(values, x, y, LICHEN[0 if lichen[y, x] > 1.8 else 1 if y < top + 7 else 2])

    for x, long in STAINS:
        for y in range(top + 2, top + 2 + long):
            if values[y, x, 3]:
                values[y, x, :3] = values[y, x, :3] * 0.8

    for x, row in CRACK:
        dot(values, x, top + row, STONE[5])
        dot(values, x + 1, top + row, STONE[1])


def mossed(values):
    """a cushion along what holds the wet, thick over the joint and thin where the stone is bare"""
    for shape, spans in ((WEST, [(9, 15), (18, 20)]), (EAST, [(24, 29), (34, 58)])):
        for left, right in spans:
            for x in range(left, right + 1):
                deep = 1 + (x * 7 % 5 < 2) + (x * 3 % 7 == 0)
                dot(values, x, shape[0] - 1, MOSS[0 if x % 3 else 1])
                for down in range(deep):
                    dot(values, x, shape[0] + down, MOSS[1 if down == 0 else 2])


def leaf(values, x, y, tone):
    for dx, dy, step in ((0, 0, 0), (1, 0, 0), (2, 0, 1), (0, 1, 1), (1, 1, 1), (-1, 1, 2), (1, 2, 2)):
        dot(values, x + dx, y + dy, LEAVES[min(3, tone + step)])


def creeper(values, rng):
    """it came up the far side, lies along the broken third of the beam and hangs off its end and down its face"""
    root(values, [(38, 11, 1.2), (46, 9, 1.4), (56, 9, 1.4), (65, 13, 1.3), (70, 23, 1.1), (69, 38, 0.8)], rng, STEM)
    root(values, [(49, 10, 1), (51, 17, 0.9), (50, 25, 0.7)], rng, STEM)
    clumps = ((40, 9, 4), (47, 7, 6), (55, 6, 7), (62, 9, 6), (68, 16, 5), (71, 25, 4), (69, 34, 4), (51, 15, 3), (50, 22, 3), (58, 13, 3))
    for cx, cy, wide in clumps:
        spots = sorted(((rng.uniform(-wide, wide), rng.uniform(-wide / 2, wide / 2)) for _ in range(wide * 2)), key=lambda spot: -spot[1])
        for dx, dy in spots:
            leaf(values, int(cx + dx), int(cy + dy), 0 if dy < 0 and dx < wide / 3 else 1 if dy < wide / 4 else 2)


def beam(values, rng):
    # the frame's own shade under it, where its lower edge is chipped
    for x in range(8, 57):
        for y in (24, 25):
            dot(values, x, y, STONE[5])

    for shape in (WEST, EAST):
        block(values, shape, rng)

    weathered(values, rng)
    # the open joint, dark but for a root's thread in it
    for y in range(14, 26):
        dot(values, 21, y, STONE[5])
        if y > 16:
            dot(values, 20 + (y % 5 > 2), y, STEM[4])

    mossed(values)
    creeper(values, rng)
