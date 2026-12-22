"""The forest behind the Lion Terrace, where its far tower stands (sp_layers_east_terrace.py calls these): the
painted hedge's bushes without the scraps of wall that came with them, the tower's foot as three straight courses
of brick each wider than the one over it, and soft round bushes grown up against the lowest.
"""
import math

import numpy as np

from sp_layers_east import picture

# where each of the hedge's three bushes still has a piece of the wall it was painted before: (left, right, bottom)
SCRAPS = [(0, 58, 13), (20, 62, 17), (0, 112, 9)]
# brick rather than leaf, in the rows a scrap may still hang in
STRAY = 18
# a crown grown round again where a scrap was cut off it: how wide each of its heads is, and how high
HEADS, SWELL = 17, 5
ROUND = 44
# the hedge's brown bush goes flat and sandy so deep in the haze, so it is turned to the green of the others
GREENER = (0.68, 1.02, 1.3)

# the tower's own brick, from what the sun is on to its shade
BRICK = [(212, 194, 168), (198, 172, 148), (182, 158, 139), (164, 145, 134), (132, 126, 124), (112, 119, 122)]
# (its first row, its last, its left end, its right end)
COURSES = [(124, 127, 69, 142), (128, 133, 64, 147), (134, 139, 60, 151), (140, 150, 55, 156)]
ACROSS, DOWN, SHADED = 5, 2, 0.64

LEAF = [(198, 208, 176), (172, 192, 166), (148, 174, 160), (126, 154, 152), (108, 134, 142)]
# each round bush: (its middle, its top, half its width), the first of them seeded in the courses' own joints; the sun
# is at its upper left
CLUMPS = [
    (103, 131, 5), (110, 134, 4), (73, 127, 4), (44, 138, 15), (66, 142, 10), (84, 146, 9), (122, 145, 9), (137, 140, 12),
    (158, 134, 14), (176, 140, 12),
]
LOBES = ((0, 0, 1.0), (-0.62, 0.42, 0.66), (0.6, 0.5, 0.62), (-0.1, 0.72, 0.8))


def leaves_only(piece, which):
    """a bush of the painted hedge, its scraps of wall cleared"""
    values = np.asarray(piece).astype(float)
    left, right, bottom = SCRAPS[which]
    for x in range(left, right):
        values[:bottom + round(SWELL * (1 - abs(math.sin((x - left) * math.pi / HEADS)))) - x * 7 % 3, x] = 0

    for y in range(ROUND):
        # its box cut both its sides off straight
        far = round(12 * (1 - y / ROUND) ** 0.6) + y // 2 * 5 % 4
        values[y, :far + 1] = values[y, -far - 1:] = 0

    if which == 1:
        values[..., :3] *= GREENER
    else:
        part = values[:STRAY]
        part[part[..., 0] > part[..., 1] + 4] = 0

    return picture(values)


def footed(image):
    """the tower's foot, straight and wider course by course down into the bushes"""
    values = np.asarray(image).copy()
    rng = np.random.default_rng(8)
    for first, last, left, right in COURSES:
        bricks = rng.choice([1, 1, 2, 2, 2, 3], (8, 32))
        for y in range(first, last + 1):
            worn = [int(end) for end in rng.integers(0, 2, 2)] if y > first else (0, 0)
            for x in range(left + worn[0], right + 1 - worn[1]):
                step = tone(x - left, y - first, bricks) + (x - left > (right - left) * SHADED + y * 5 % 7)
                values[y, x] = (*BRICK[5 if y == last else min(4, step)], 255)

    return picture(values.astype(float))


def tone(along, down, bricks):
    """the sun along its top, then bricks of uneven light in broken joints"""
    if down == 0:
        return 1 if along % 13 in (4, 5) or along % 29 == 17 else 0

    row, high = divmod(down - 1, DOWN + 1)
    at, joint = divmod(along + row * 3, ACROSS)

    return 3 if high == DOWN or joint == 0 else int(bricks[row, at % 32])


def bushed(image, clumps=CLUMPS):
    """round bushes over its lowest course: heaps of leaf in whole steps of light, their edge a leaf's width uneven"""
    values = np.asarray(image).copy()
    rng = np.random.default_rng(4)
    for middle, top, half in clumps:
        for across, down, share in LOBES:
            heap(values, (middle + across * half, top + (1 + down) * half, half * share), rng)

    return picture(values.astype(float))


def heap(values, circle, rng):
    x0, y0, size = circle
    uneven = np.repeat(rng.integers(-1, 2, 24), 2)
    for y in range(int(y0 - size) - 1, min(values.shape[0], int(y0 + size * 1.6))):
        for x in range(max(0, int(x0 - size) - 1), int(x0 + size) + 2):
            u, v = (x + 0.5 - x0) / size, (y + 0.5 - y0) / size
            edge = 1 + uneven[int((math.atan2(v, u) + math.pi) * 7.6) % 48] * 0.8 / size
            if min(v, 0) ** 2 + u * u > edge * edge:
                continue

            leaf = ((x // 2 * 3 + y // 2 * 5) % 7) / 7 - 0.42
            light = -0.55 * u - 0.75 * v + leaf * 0.5
            values[y, x] = (*LEAF[sum(light < step for step in (0.62, 0.22, -0.2, -0.62))], 255)
