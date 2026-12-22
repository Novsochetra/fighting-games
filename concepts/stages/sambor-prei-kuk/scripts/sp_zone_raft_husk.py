"""Spare: a hollow trunk that leans out over the water, its top broken off, its heart gone, creepers let down from its
rim. `husk()` is the picture. By the far landing it hid the round tower; no islet carries it now.
"""
import numpy as np

from sp_layers_west_kit import image, rgba
from sp_zone_raft_leaves import OLIVE, put
from sp_zone_raft_sun import SNAG, sunlit

WIDE, TALL = 62, 86
# how far under the top each column of the break lies, from the high splinters on the left to the low right side
BREAK = [9, 4, 1, 0, 2, 7, 5, 12, 16, 13, 19, 23, 20, 25, 28, 26, 31, 33]
# the black-green hero walks past in front of it: its hollow and its far side keep the light the water throws up
HEART = [(50, 90, 94), (68, 112, 112), (100, 140, 132), (118, 102, 74)]
HUSK = [(46, 74, 84), (60, 86, 92), *SNAG[2:]]
SHELF = [(232, 212, 162), (190, 158, 108), (84, 78, 66)]


def axis(y):
    # it leans to the left, more toward its top
    return 40 - 19 * ((TALL - y) / TALL) ** 1.25


def half(y):
    up = (TALL - y) / TALL

    return 8.2 - 1.6 * up + 9 * max(0, 0.24 - up) ** 1.1 / 0.24 ** 1.1 + 0.7 * np.sin(y / 6.0)


def trunk():
    out = np.zeros((TALL, WIDE, 4))
    for y in range(TALL):
        left, right = axis(y) - half(y), axis(y) + half(y)
        for x in range(max(0, round(left)), min(WIDE, round(right) + 1)):
            column = min(len(BREAK) - 1, x - round(axis(20) - half(20)))
            if y >= 3 + (BREAK[column] if column >= 0 else 14):
                out[y, x] = (128, 128, 128, 255)

    # a bough gone from its right side, and a root run out to the left
    for i in range(9):
        for dy in range(-2 + i // 4, 3 - i // 5):
            put(out, round(axis(50) + half(50)) + i - 1, 48 - i // 2 + dy, (128, 128, 128))

    return rgba(sunlit(image(out), HUSK, bark=1.1, seed=7))


def hollow(out):
    """the heart rotted out of it: a long slit, its far wall in the light, its near lip a dark line"""
    for y in range(30, 57):
        t = (y - 30) / 26
        reach = 4.4 * np.sin(np.pi * min(1, t * 1.02)) ** 0.7
        middle = axis(y) + 0.6
        first, last = round(middle - reach), round(middle + reach)
        for x in range(first, last + 1):
            lit = (x > last - 3) + (x == last) + (y > 40 and (x * 2 + y // 4) % 5 == 0)
            # darkest under its upper lip
            tone = HUSK[0] if y < 35 and x < last else HEART[min(2, lit)]
            put(out, x, y, tone)

        put(out, last + 1, y, SNAG[5] if y % 7 else SNAG[4])
        if y in (30, 56):
            put(out, first, y, HEART[3])


def shelves(out):
    # bracket fungus up its sunny side
    for y, long in ((62, 5), (66, 3), (41, 4)):
        x = round(axis(y) - half(y))
        for dx in range(long):
            put(out, x - 2 + dx, y, SHELF[0])
            put(out, x - 1 + dx, y + 1, SHELF[1 if dx < long - 2 else 2])


# creepers: (x and row they hang from, how long, how they lean)
STRANDS = [(16, 13, 22, -0.03), (30, 28, 13, 0.04), (37, 37, 33, 0.05)]


def sprig(out, x, y, side, tone):
    # a creeper's own small leaf, its outer half in the light
    for dx, dy, up in ((1, 0, 0), (2, 0, 1), (2, -1, 1), (3, -1, 2), (1, 1, -1), (2, 1, -1)):
        put(out, x + side * dx, y + dy, OLIVE[max(0, min(6, tone + up * (side < 0)))])


def strand(out, x, top, long, lean, seed):
    for i in range(long):
        put(out, round(x + lean * i + 0.8 * np.sin(i / 5 + seed)), top + i, OLIVE[1 if i % 3 else 2])

    for i in range(2, long + 1, 4):
        side = 1 if (i // 4 + seed) % 2 else -1
        sprig(out, round(x + lean * i), top + i, side, 3 if side < 0 else 2)


def rim(out):
    # what took root in the break: a tuft along its low side
    for x, y, tone in ((24, 20, 4), (28, 24, 4), (31, 28, 3), (34, 32, 3), (37, 36, 2)):
        sprig(out, x, y, -1, tone)
        sprig(out, x, y - 1, 1, tone - 1)
        put(out, x, y - 2, OLIVE[min(6, tone + 1)])


def husk():
    out = trunk()
    hollow(out)
    shelves(out)
    for seed, (x, top, long, lean) in enumerate(STRANDS):
        strand(out, x, top, long, lean, seed)

    rim(out)

    return image(out)
