"""The far wall of flying palaces behind the broken span (`moat-near`, by sp_layers_west_moat.py): two bays of the one
painting, and no two alike. The left one stands clear in the sun. The right one is the painting's own shaded bay, and a
creeper that took root on its coping has come down over its upper edge and its far third in a curtain, with a thicket
grown up before its near corner: what is left to see is a palace in cool shade among leaves, and no round frame.
Nothing carved is broken; it is only grown over.
"""
import numpy as np

from sp_layers_west_kit import image, rgba
from sp_zone_raft_bushes import lump, put, tone_of

# the leaves with this depth's air in them already: blue-teal shade to the sun on them
LEAVES = [(58, 84, 88), (66, 96, 82), (86, 112, 80), (112, 130, 78), (142, 150, 84), (176, 174, 98), (212, 202, 130)]
BLOSSOM = (236, 226, 190)
# room over the coping for its crown, and past the wall's end for what hangs out there
OVER, PAST = 17, 16
# the shaded bay's own tones, from its deepest shade: what was plum in the painting is brick in blue-teal shade
BRICK = [(58, 78, 88), (80, 90, 94), (108, 98, 96), (134, 108, 96), (152, 116, 98), (170, 132, 106), (188, 154, 122)]
COOL = [(58, 78, 88), (66, 90, 98), (80, 104, 108), (98, 120, 120), (118, 138, 132), (140, 154, 142), (160, 170, 152)]
# how far into the shaded bay the sun still reaches along the coping and the foot, brick by brick, from the top down
SUNLIT = {range(0, 4): 15, range(4, 8): 9, range(8, 12): 12, range(12, 15): 5, range(61, 65): 7, range(65, 69): 13, range(69, 74): 10}


def in_shade(bay):
    values = rgba(bay)
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    ranks = np.digitize(light, (66, 80, 94, 108, 124, 146))
    warm = values[..., 0] > values[..., 2] + 8
    # the bare round the palace stands on is brick too: its courses are drawn in, so it is no pale disc
    course = np.arange(len(values))[:, None] % 5 == 2
    ranks = np.where(warm & course & (ranks > 1), ranks - 1, ranks)
    values[..., :3] = np.where(warm[..., None], np.array(BRICK, float)[ranks], np.array(COOL, float)[ranks])

    return values


# what a wide green and grey strip's own few colours would lose: the creeper's own greens
KEPT = LEAVES[1:6]


def two_bays(sunny, shaded):
    near, far = rgba(sunny), in_shade(shaded)
    for rows, reach in SUNLIT.items():
        far[rows.start:rows.stop, :reach] = near[rows.start:rows.stop, :reach]

    return image(np.concatenate([near, far], axis=1))


def rooted(wall, rows):
    """its lowest course gone on down behind the turf, so no sky shows under it"""
    values = rgba(wall)

    return image(np.concatenate([values, np.repeat(values[-1:], rows, axis=0)]))


def curtain(out, strands, rng):
    """`strands`: (x, first row, how long): a stem that wanders, its leaves left and right of it, smaller and further
    apart toward its end, those on the sun's side lit"""
    for x, top, long in strands:
        across = float(x)
        for i in range(long):
            across += rng.choice([-0.6, 0, 0, 0.6])
            column, row, gone = round(across), top + i, i / long
            put(out, column, row, tone_of(LEAVES, 1.6 + gone))
            if i % (2 if gone < 0.6 else 3) == 0:
                side = 1 if (i // 2 + x) % 2 else -1
                tone = 3.6 - side * 1.1 - gone * 0.6 + rng.normal(0, 0.5)
                for dx, dy, less in ((1, 0, 0), (2, 0, 0.3), (2, 1, 1), (1, 1, 1.8)):
                    put(out, column + side * dx, row + dy, tone_of(LEAVES, tone - less))


def masses(out, boxes, seed):
    rng = np.random.default_rng(seed)
    for box in boxes:
        lump(out, box, LEAVES, rng)


def flowers(out, spots):
    for x, y in spots:
        for dx, dy, ink in ((0, 0, BLOSSOM), (1, 0, BLOSSOM), (0, 1, BLOSSOM), (1, 1, LEAVES[5])):
            put(out, x + dx, y + dy, ink)


# (x in the bay, how far down): short over the palace's head, to the ground at the wall's end
STRANDS = [
    (3, 9), (7, 14), (10, 22), (13, 12), (17, 17), (21, 30), (23, 40), (30, 14), (34, 22), (38, 24), (41, 41), (45, 34),
    (48, 52), (52, 45), (56, 57), (60, 40), (64, 30), (67, 22),
]
DEEP = [(44, 13, 17, 8, 1.3), (54, 30, 8, 13, 1.1), (22, 12, 16, 4, 1.2), (56, 46, 5, 9, 1.0)]
HEADS = [
    (58, 6, 13, 8, 2.6), (18, 4, 13, 4, 2.7), (40, 1, 17, 9, 3.2), (50, 20, 7, 7, 2.6), (34, 14, 9, 5, 2.9), (8, 12, 6, 4, 2.6),
    (57, 34, 5, 6, 2.2), (30, -5, 9, 5, 3.6), (46, -8, 11, 6, 3.5),
]
BLOSSOMS = [(31, 13), (38, 5), (44, 22), (53, 9), (27, 2), (49, 33), (58, 25), (12, 11), (36, -6)]


def grown_over(wall, bay):
    """`wall` with the growth on it; `bay`: the first column of the bay it has taken. As tall as the wall and OVER more,
    PAST wider at its right"""
    values = rgba(wall)
    height, width = values.shape[:2]
    out = np.zeros((height + OVER, width + PAST, 4))
    out[OVER:, :width] = values

    placed = lambda boxes: [(bay + x, OVER + y, *rest) for x, y, *rest in boxes]
    masses(out, placed(DEEP), 3)
    curtain(out, [(bay + x, OVER + 10, long) for x, long in STRANDS], np.random.default_rng(12))
    masses(out, placed(HEADS), 8)
    flowers(out, placed(BLOSSOMS))

    return image(out)


def thicket(size, spots, seed):
    """young growth from the ground up, before the wall, as wide and tall as it is: `spots` (x, half width, how tall)"""
    width, height = size
    out, rng = np.zeros((height, width, 4)), np.random.default_rng(seed)
    for x, half, tall in spots:
        for share, wide, tone in ((0.3, 1, 1.6), (0.55, 0.8, 2.5), (0.82, 0.55, 3.3)):
            lump(out, (x - half * 0.1, height - tall * share, half * wide, tall * 0.24, tone), LEAVES, rng)

    return image(out)
