"""The forest's crowns hanging into the terrace's top corners (`te-boughs.png`, a front layer that sways):
two boughs that come in from the screen's sides and thin out toward its middle, leaf clump by leaf clump, to
a bare twig with a last few leaves on it, so neither ends on a cut however much of it is seen.

World pixels: the picture's top left is 8 w left of the screen and 10 w over it.
"""
import math

import numpy as np

from sp_zone_terrace_growth import along
from sp_zone_terrace_stone import Paint

SIZE, LEFT, TOP = (520, 100), -8, -10
# from the noon through a dry leaf down to the blue-teal of a crown's inside
LEAF = [(212, 190, 104), (178, 156, 74), (138, 126, 60), (102, 104, 56), (72, 86, 58), (50, 70, 62), (36, 54, 58)]
BARK = [(150, 122, 92), (108, 86, 70), (70, 62, 60), (46, 52, 58)]

# each bough's limbs, then its clumps: (x, y, half its width, half its height, how lit), furthest back first
LIMBS = [
    ([(-8, -4), (24, 3), (52, 2), (78, 5), (98, 4), (113, 9)], 5),
    ([(40, 3), (56, 12), (70, 17)], 2),
    ([(78, 5), (90, 11), (99, 17)], 1),
    ([(400, -6), (366, 2), (334, 1), (304, 5), (276, 4), (252, 8), (241, 13)], 6),
    ([(318, 4), (298, 14), (284, 20)], 2),
    ([(276, 4), (264, 12), (257, 19)], 1),
]
CLUMPS = [
    # the left crown: deep over the hoist, then smaller and higher toward the clock
    (4, 0, 22, 17, 1.6), (38, -2, 20, 15, 1.8), (64, -4, 16, 13, 1.6), (-4, 14, 16, 18, 1.0), (18, 16, 15, 14, 0.6),
    (36, 12, 14, 14, 0.8), (54, 9, 13, 13, 0.2), (28, 26, 9, 9, 0.2), (69, 14, 10, 10, 0.2), (78, 1, 10, 9, 0.0),
    (10, 2, 15, 12, -0.6), (45, 0, 13, 10, -0.6), (92, 4, 7, 6, 0.2), (99, 16, 5, 5, 0.4), (106, 5, 4, 4, 0.0),
    # the right one: its creepers' crown over the pavilion, thinning over the fig tree
    (372, 0, 26, 18, 1.6), (336, 0, 24, 16, 1.8), (304, -2, 18, 14, 1.6), (380, 20, 18, 18, 1.2), (352, 18, 17, 17, 0.8),
    (326, 16, 15, 14, 0.8), (302, 13, 14, 13, 0.4), (366, 32, 11, 10, 0.6), (338, 28, 10, 9, 0.4), (284, 19, 9, 9, 0.4),
    (356, 0, 16, 12, -0.6), (318, 0, 15, 11, -0.6), (280, 2, 11, 9, 0.0), (264, 3, 7, 6, 0.0), (257, 19, 5, 5, 0.4),
    (250, 7, 4, 4, 0.0),
]
# the last leaves along a bare twig: (x, y, degrees from level)
LOOSE = [(112, 9, 40), (109, 8, 100), (114, 10, 10), (241, 13, 140), (244, 11, 70), (239, 14, 175)]
CREEPERS = [(300, 18, 40, 1), (304, 22, 27, 2), (356, 30, 34, 3), (361, 28, 46, 4), (61, 16, 26, 5), (30, 28, 15, 6)]


def limb(paint, points, thick):
    """a branch, thinning along its length, lit along its top"""
    path = list(along(points))
    for i, (x, y) in enumerate(path):
        wide = max(1, round(thick * (1 - i / len(path) * 0.85)))
        for row in range(wide):
            tone = BARK[0] if row == 0 and wide > 1 else BARK[1] if row < wide * 0.6 else BARK[2 if wide > 1 else 1]
            paint.put(x, y + row, tone)

        if wide > 2:
            paint.put(x, y + wide, BARK[3])


def leaf(paint, x, y, degrees, step, long=5):
    """one pointed leaf from its stalk to its tip, its half toward the sun a step lighter"""
    turn = math.radians(degrees)
    ahead, aside = (math.cos(turn), math.sin(turn)), (-math.sin(turn), math.cos(turn))
    # which side of its rib looks up and left
    sunny = -1 if aside[0] + aside[1] > 0 else 1
    for i in range(long):
        wide = 0 if i in (0, long - 1) else 1
        for side in range(-wide, wide + 1):
            tone = step - 1 if side == sunny else step + 2 if side == -sunny else step + (i < 2)
            paint.put(round(x + ahead[0] * i + aside[0] * side), round(y + ahead[1] * i + aside[1] * side),
                      LEAF[int(np.clip(tone, 0, len(LEAF) - 1))])


def clump(paint, spot, rng):
    """a ball of leaves hanging from its middle: the lower ones laid first, so each row's tips lie over
    the next; lit at its upper left, teal at its lower right and in between its leaves"""
    x, y, wide, tall, dark = spot
    count = max(6, round(wide * tall * 0.27))
    spots = []
    for _ in range(count):
        turn, far = rng.random() * 2 * math.pi, math.sqrt(rng.random())
        spots.append((math.cos(turn) * far, math.sin(turn) * far))

    for across, down in sorted(spots, key=lambda each: -each[1]):
        light = (across + down * 1.25) * 1.5 + dark + rng.normal(0, 0.4)
        degrees = 90 - across * 62 + rng.normal(0, 16)
        long = 6 if rng.random() < 0.4 else 5
        leaf(paint, x + across * (wide - 3), y + down * (tall - 4) - 2, degrees, round(2.4 + light), long)


def creeper(paint, x, y, long, rng):
    """a dry creeper down out of the leaves, its own leaves in pairs, thinner and paler to its tip"""
    for row in range(long):
        column = x + round(math.sin(row / 7 + x) * 1.3)
        paint.put(column, y + row, BARK[1 if row % 5 else 0])
        if row % 4 == 1 and row > 3:
            side = 1 if rng.random() < 0.5 else -1
            reach = 2 if row < long * 0.6 else 1
            tone = 1 + int(rng.integers(0, 3))
            for i in range(1, reach + 1):
                paint.put(column + side * i, y + row + i // 2, LEAF[tone])
                paint.put(column - side * i, y + row + 1 + i // 2, LEAF[tone + 2])

            paint.put(column + side, y + row + 1, LEAF[tone + 1])


def boughs(seed=23):
    rng = np.random.default_rng(seed)
    paint = Paint(*SIZE, LEFT, TOP)
    for points, thick in LIMBS:
        limb(paint, points, thick)

    for x, y, long, _ in CREEPERS:
        creeper(paint, x, y, long, rng)

    for spot in CLUMPS:
        clump(paint, spot, rng)

    for x, y, degrees in LOOSE:
        leaf(paint, x, y, degrees, 2 + int(rng.integers(0, 2)))

    return paint.values


if __name__ == '__main__':
    import sys
    from PIL import Image

    image = Image.fromarray(boughs(), 'RGBA')
    out = Image.new('RGBA', image.size, (170, 205, 218, 255))
    out.alpha_composite(image)
    out.resize((image.width * 4, image.height * 4), Image.NEAREST).save(sys.argv[1])
