"""The dead tree at the head of the Ravine's brick yard (`dress/ra-split-tree.png`): lightning went down it long
ago, so it stands in two halves, one still tall with its dry thorns on, one broken off short and leaning away,
the pale heartwood bare between them and burnt dark in the cleft. A bough of it holds the hornbill.
"""
import numpy as np
from scipy import ndimage

from sp_dress_kit import grounded, trimmed
from sp_layers_west_kit import image

WIDE, TALL, FOOT = 92, 132, 129
BARK = np.array([(34, 50, 58), (58, 64, 64), (90, 78, 68), (128, 104, 82), (168, 138, 104), (208, 178, 136)], float)
HEART = np.array([(38, 44, 50), (104, 74, 56), (156, 112, 74), (200, 156, 104), (230, 196, 142), (246, 224, 178)], float)
EDGE = np.array([26, 36, 46], float)

# every part from its foot up: (middle, row, how wide)
WHOLE = [(37, 129, 34), (38, 124, 27), (39, 117, 23), (39, 106, 21), (38, 94, 21), (37, 84, 22), (36, 78, 22)]
TALLER = [(31, 82, 12), (29, 70, 11), (27, 56, 10), (27, 42, 8), (25, 28, 6), (23, 16, 4), (22, 5, 2)]
SHORTER = [(42, 84, 12), (45, 74, 11), (49, 64, 10), (53, 56, 9), (56, 50, 8)]
# where the bark is off and the split wood shows: left and right of it by row
SPLIT = [(52, 57, 60), (60, 50, 57), (66, 45, 53), (72, 41, 49), (78, 36, 47), (86, 36, 45), (94, 37, 44), (102, 38, 43), (110, 39, 42), (114, 40, 41)]
INNER = [(6, 22, 23), (20, 25, 27), (34, 28, 30), (48, 30, 32), (60, 31, 34), (70, 32, 35), (78, 34, 37)]
CLEFT = [(79, 36, 39), (84, 37, 40), (90, 39, 41), (98, 39, 41), (106, 40, 41)]
# splinters standing up out of the break: (x, tip row, foot row)
SPLINTERS = [(50, 47, 60), (52, 42, 58), (54, 46, 56), (57, 40, 55), (59, 45, 54), (61, 49, 55), (34, 74, 82), (39, 76, 84)]
ROOTS = [
    [(28, 118, 5), (22, 125, 4), (14, 128, 3), (7, 129, 2)], [(46, 118, 5), (53, 124, 4), (60, 128, 3), (68, 129, 2)],
    [(36, 122, 4), (34, 129, 3)],
]
LIMBS = [
    # the hornbill's
    [(46, 98, 5), (52, 93, 4), (59, 90, 4), (66, 89, 3), (73, 86, 2), (80, 84, 1)], [(66, 89, 2), (72, 91, 1), (77, 94, 1)],
    [(23, 48, 5), (17, 42, 4), (11, 38, 3), (6, 31, 2), (2, 27, 1)], [(11, 38, 2), (5, 39, 1), (1, 42, 1)], [(17, 42, 2), (14, 33, 1), (15, 27, 1)],
    [(27, 34, 4), (33, 26, 3), (38, 21, 2), (43, 13, 1), (44, 7, 1)], [(33, 26, 2), (40, 25, 1), (46, 21, 1)], [(38, 21, 1), (37, 13, 1), (39, 8, 1)],
    [(24, 22, 3), (18, 15, 2), (14, 8, 1), (13, 3, 1)], [(18, 15, 1), (12, 16, 1), (9, 13, 1)], [(23, 14, 1), (27, 8, 1), (28, 2, 1)],
    [(53, 62, 3), (60, 61, 2), (66, 57, 1), (69, 52, 1)],
]


def along(line, y):
    """the line's numbers at a row, between its own"""
    rows = [row for row, *_ in line]

    return [np.interp(y, rows, [spot[i] for spot in line]) for i in range(1, len(line[0]))]


def grained(seed):
    """furrows that run down a trunk: long, broken, closer on its far side"""
    noise = np.random.default_rng(seed).normal(0, 1, (TALL, WIDE))
    rough = ndimage.gaussian_filter(noise, (4.2, 0.45))

    return rough / rough.std()


def trunk(values, line, seed):
    grain = grained(seed)
    by_row = [(row, middle, wide) for middle, row, wide in line][::-1]
    for y in range(by_row[0][0], by_row[-1][0] + 1):
        middle, wide = along(by_row, y)
        left, right = round(middle - wide / 2), round(middle + wide / 2)
        for x in range(left, right + 1):
            share = (x - left) / max(1, right - left)
            tone = 4.7 - 4.3 * share ** 0.9 + 0.75 * grain[y, x] - (0.5 if share < 0.08 else 0)
            values[y, x] = (*BARK[int(np.clip(round(tone), 0, 5))], 255)


def heartwood(values, line, seed, dark=0.0):
    """the split face: long pale fibres, a shaded one here and there"""
    grain = grained(seed)
    for y in range(line[0][0], line[-1][0] + 1):
        left, right = along(line, y)
        for x in range(round(left), round(right) + 1):
            share = (x - left) / max(1, right - left)
            tone = 4.4 - 1.7 * share + 0.85 * grain[y, x] - dark
            values[y, x] = (*HEART[int(np.clip(round(tone), 0, 5))], 255)


def splinters(values):
    for i, (x, tip, foot) in enumerate(SPLINTERS):
        for y in range(tip, foot):
            wide = 1 + (y - tip) // 5
            for step in range(wide):
                values[y, x + step] = (*HEART[max(1, 5 - step - (i % 3 == 2))], 255)


def bough(values, line, lit=0.0):
    """round and thin: its upper left in the sun, a thorn now and then"""
    for (x0, y0, thick0), (x1, y1, thick1) in zip(line, line[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            x, y, thick = (a + (b - a) * i / steps for a, b in ((x0, x1), (y0, y1), (thick0, thick1)))
            wide = max(1, round(thick))
            level = abs(x1 - x0) > abs(y1 - y0)
            for j in range(wide):
                tone = 4.4 - 3.8 * (j + 0.3) / wide + lit + (0.7 if (i * 3 + j) % 8 == 0 else 0)
                row, column = (round(y) - wide // 2 + j, round(x)) if level else (round(y), round(x) - wide // 2 + j)
                if 0 <= row < TALL and 0 <= column < WIDE:
                    values[row, column] = (*BARK[int(np.clip(round(tone), 0, 5))], 255)


def knot(values, x, y):
    """a dead bough's eye in the bark"""
    for dx, dy, step in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (-1, 0, 3), (-1, 1, 4), (0, -1, 4), (1, -1, 4), (2, 0, 1), (2, 1, 1), (0, 2, 3), (1, 2, 2)):
        values[y + dy, x + dx] = (*BARK[step], 255)


def lined(values):
    """its shaded side and the undersides of its boughs keep a dark line; the sunlit side has none"""
    solid = values[..., 3] > 0
    below = np.zeros_like(solid)
    below[1:] |= solid[:-1]
    below[:, 1:] |= solid[:, :-1]
    line = below & ~solid
    line[FOOT + 1:] = False
    values[line] = (*EDGE, 255)


def split_tree():
    values = np.zeros((TALL, WIDE, 4), float)
    for line in LIMBS[3:5] + LIMBS[8:10]:
        bough(values, line, -0.8)

    trunk(values, WHOLE, 4)
    trunk(values, TALLER, 9)
    trunk(values, SHORTER, 13)
    heartwood(values, INNER, 21, 0.3)
    heartwood(values, SPLIT, 22)
    heartwood(values, CLEFT, 23, 4.2)
    splinters(values)
    for line in ROOTS:
        bough(values, line, -0.2)

    for line in LIMBS[:3] + LIMBS[5:8] + LIMBS[10:]:
        bough(values, line)

    knot(values, 32, 104)
    knot(values, 26, 60)
    lined(values)

    return trimmed(image(values))


def build():
    return {'ra-split-tree': grounded(split_tree(), 'ra', 'ra-split-tree')}
