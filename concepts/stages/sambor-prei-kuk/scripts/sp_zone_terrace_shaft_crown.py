"""The top of the wall the last hoist rises along (sp_zone_terrace_shaft.py), where the terrace stands on it: its
foundation stone by stone, the lowest of them fallen course by course so that the brick shows between; the hollow the
biggest fall left, its sides stepping in to a last stone, with a dove on her nest in the sun that reaches its floor; and
the great root coming in over it all from the forest.
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_zone_terrace_growth import tapering
from sp_zone_terrace_ride import foundation, overgrown
from sp_zone_terrace_stone import DRY, FROND, ROOT, STONE, Paint, block, moss
from sp_zone_terrace_wall import hole

HEIGHT = 136
# which stones have fallen, course by course: the row a course starts at, and from where to where a stone's middle was
FALLEN = {
    83: [(174, 188)], 90: [(153, 213)], 102: [(76, 117), (150, 228), (322, 384)],
    115: [(53, 124), (160, 254), (306, 384)], 122: [(28, 240), (296, 384)], 135: [(0, 384)],
}
# the hollow: its rows down to the brick's own top, and the columns it lies between
HOLLOW = (83, 118, 150, 228)
SHADE = (24, 42, 54)
# roots of the terrace's own fig that come down past its face, each from the row under it
STRAYS = [([(99, 0), (100, 7), (97, 12), (98, 20)], 2), ([(155, 0), (153, 9), (157, 20), (156, 33), (160, 39)], 2),
          ([(290, 0), (291, 9), (288, 21), (289, 32)], 2), ([(314, 0), (312, 10), (315, 20), (313, 30), (316, 46)], 2)]


def fallen(x, y, wide):
    return any(start <= x + wide // 2 < end for start, end in FALLEN.get(y, ()))


def standing(stones, shape):
    """where the foundation's stones are still in their places"""
    held = np.zeros(shape, bool)
    for x, y, wide, tall in stones:
        held[y:y + tall, max(0, x):max(0, x + wide)] = not fallen(x, y, wide)

    return held


def hollow(paint, gone):
    """the wall's core at the back of it, a course of it lit where the sun comes in from the upper left, the near stones'
    shade down from its roof and along its left, and their thickness lit along its right"""
    top, foot, left, right = HOLLOW
    for y in range(top, foot):
        for x in range(left, right):
            if not gone[y, x]:
                continue

            roof = next((i for i in range(1, 7) if not gone[y - i, x]), 9)
            near = next((i for i in range(1, 7) if not gone[y, x - i]), 9)
            far = next((i for i in range(1, 7) if not gone[y, x + i]), 9)
            joint = (y - top) % 7 == 6 or (x + 6 * ((y - top) // 7 % 2)) % 13 == 0
            # the sun's own patch, a whole stone of the core at a time
            across, down = (x + 6 * ((y - top) // 7 % 2)) // 13 * 13, (y - top) // 7 * 7
            sunny = across - 184 > (foot - top - down) * 0.8 and down > 7
            step = 9 if joint else 6 if sunny else 8
            if roof < 6 or near < 6:
                step = 9
            elif far < 6:
                step = 8 if (y - top) % 12 == 11 else 2 if far > 2 else 4

            paint.put(x, y, STONE[step])

    for x in range(left, right):
        if gone[foot - 1, x]:
            paint.put(x, foot - 2, STONE[2 if x > 180 else 5])
            paint.put(x, foot - 1, STONE[4 if x > 180 else 7])


def nested(paint, foot, seed=7):
    """a dove on her nest of twigs and straw, a stone fallen in beside it, a fern down from the roof"""
    rng = np.random.default_rng(seed)
    dropped = Paint(20, 9)
    block(dropped, 0, 0, 17, 8, STONE, rng, base=4)
    for y, x in zip(*np.nonzero(dropped.values[..., 3])):
        paint.put(155 + int(x), foot - 9 + int(y) + (int(x) < 8), dropped.values[y, x, :3])

    dove = np.asarray(Image.open(GAME / 'backdrops/sambor-prei-kuk/dress/te-dove-0.png').convert('RGBA'))
    for y, x in zip(*np.nonzero(dove[..., 3])):
        paint.put(191 + int(x), foot - 14 + int(y), dove[y, x, :3])

    for row, (start, end) in enumerate(((189, 206), (187, 208), (187, 208), (189, 206), (191, 204))):
        for x in range(start, end):
            step = (x * 5 + row * 3) % 4
            tone = DRY[0] if row == 0 and step else DRY[1] if step > 1 else ROOT[2] if row > 2 else DRY[2]
            paint.put(x, foot - 6 + row, tone)

    for x, y in ((185, 3), (186, 4), (209, 4), (210, 5), (208, 2), (184, 1)):
        paint.put(x, foot - y, DRY[2])

    for root_at, long in ((176, 12), (180, 19), (184, 9)):
        above = next(y for y in range(HOLLOW[0], foot) if tuple(paint.values[y, root_at, :3]) == STONE[9])
        for i in range(long):
            column = root_at + round(np.sin((i + root_at) / 3.4))
            paint.put(column, above + i, FROND[1 if i % 4 else 0] if i > long - 6 else ROOT[1 if i % 3 else 2])


def cast(values, onto, thrower, rows):
    """a shade in whole pixels: `rows` its steps, each how far down and to the right it reaches and how deep it is"""
    for reach, deep in rows:
        thrown = np.zeros_like(thrower)
        for i in range(1, reach + 1):
            thrown[i:, i // 2:] |= thrower[:-i, :thrower.shape[1] - i // 2]

        part = thrown & onto
        values[part] = np.rint(values[part] * (1 - deep) + np.array(SHADE) * deep).astype(np.uint8)


def crowned(values, rooted):
    """the foundation over the wall's first rows, and over that the roots that are already on the wall (`rooted`)"""
    paint, stones = foundation(HEIGHT)
    held = standing(stones, (HEIGHT, values.shape[1]))
    top, foot, left, right = HOLLOW
    open_here = np.zeros_like(held)
    open_here[top:foot, left:right] = ~held[top:foot, left:right]
    hollow(paint, open_here)
    nested(paint, foot)
    hole(paint, 44, 71, 15, 12)
    for points, wide in STRAYS:
        tapering(paint, points, wide, np.random.default_rng(wide))

    for x, y, wide in ((228, 115, 12), (122, 102, 9), (40, 122, 8), (270, 122, 10)):
        moss(paint, x, y, wide, np.random.default_rng(x))

    laid = held | open_here
    grown = rooted[:HEIGHT]
    crown = values[:HEIGHT, :, :3]
    cast(crown, ~laid & ~grown, held, ((5, 0.3), (3, 0.42)))
    stone = overgrown(paint.values[..., :3])
    crown[laid & ~grown] = stone[laid & ~grown]
    cast(crown, laid & ~grown, grown, ((5, 0.3), (2, 0.45)))

    return values
