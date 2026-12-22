"""The Cave's roof edge, drawn over the stairs the tiles make of it: the kit's own stones let down to one
broken slope with teeth of every length under it, so no step, no riser and no lit cap shows. And the knobs
of rock that break the piers' upright sides."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_cave import ROCK
from pd_kit_matter import noise
from pd_zone_cave_arch import broken
from pd_zone_cave_masses import fringed, stones, turned

# each stretch's underside as (offset in the zone, row), a little under the tiles' own; how deep its rock is laid over them
BROWS = {
    # over the camp, sooted where the fire's smoke meets it
    'cave-brow-0': ([(108, -4), (112, 12), (117, 27), (134, 34), (148, 45), (163, 55), (178, 63), (193, 59), (206, 63), (220, 57), (227, 51), (231, 38), (234, 12)], 44),
    # over the sump, either side of the great column's head
    'cave-brow-1': ([(256, 4), (259, 26), (263, 39), (276, 34), (290, 24), (306, 30), (322, 27), (338, 24), (352, 35), (370, 44), (386, 43), (402, 37),
                     (416, 25), (434, 15), (446, 14), (452, 11), (456, 3), (458, -4)], 32),
    # down from the cell's dome to the squeeze and up again to the jar's shelf
    'cave-brow-2': ([(478, -4), (481, 4), (485, 11), (498, 15), (512, 27), (524, 32), (538, 49), (549, 61), (562, 69), (573, 84), (586, 95), (600, 99),
                     (612, 113), (627, 118), (642, 114), (659, 117), (673, 105), (684, 90), (698, 88), (709, 75), (718, 57), (732, 46),
                     (745, 37), (758, 26)], 46),
    'cave-brow-3': ([(757, 24), (770, 21), (786, 29), (802, 28), (816, 37), (832, 40), (846, 31), (858, 30), (869, 33)], 30),
    # right of the great chamber's hole, and over the hoist's right
    'cave-brow-4': ([(929, 26), (932, 42), (941, 49), (952, 56), (962, 51), (973, 41)], 40),
    'cave-brow-5': ([(1086, -4), (1089, 17), (1092, 32), (1101, 37), (1113, 34), (1124, 28), (1134, 31), (1144, 27)], 26),
}
SOOT = (197, 60, 34)


def brow(name):
    points, deep = BROWS[name]
    left, right = points[0][0], points[-1][0]
    seed = 431 + 7 * int(name[-1])
    x = np.arange(left, right)
    under = np.round(broken(np.interp(x, *zip(*points)), seed, 1.9)).astype(int)
    size = (len(x), max(under) + 34)
    rows = np.arange(size[1])[:, None]
    solid = rows < under[None]
    beyond = np.pad(solid, ((0, 0), (10, 10)), mode='edge')
    pixels = turned(stones(left - 10, 0, (size[0] + 20, size[1])), beyond, 0.94)[:, 10:-10]
    long = noise((max(size[0], 64), 8), (31, 8), seed + 1)[0][: size[0]]
    for share, least, most in ((0.5, -1, -0.3), (0.72, -0.3, 0.35), (1.0, 0.35, 1.01)):
        pixels = fringed(pixels, np.where((long >= least) & (long < most), under, np.nan), seed + round(share * 10), share)
    pixels[rows[:, 0][:, None] < under[None] - deep] = 0

    return picture_of(sooted(pixels, left) if name == 'cave-brow-0' else pixels)


def sooted(pixels, left):
    """Black breath of the raiders' fire on the stone over it, thickest at its middle."""
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    middle, row, reach = SOOT
    near = 1 - np.hypot((x + left - middle) / reach, (y - row) / 24) + noise((pixels.shape[1], pixels.shape[0]), (6, 5), 441) * 0.22
    for least, tone in ((0.12, 0.86), (0.34, 0.8), (0.58, 0.78)):
        pixels[near > least, :3] *= tone

    return pixels


# how far each knob stands out of the face, by row
KNOBS = [[0, 1, 2, 3, 3, 4, 4, 4, 4, 3, 3, 3, 2, 2, 1, 1, 0], [0, 1, 2, 3, 3, 3, 2, 2, 1, 1, 2, 3, 3, 3, 2, 1, 0],
         [0, 1, 2, 3, 4, 4, 5, 5, 5, 5, 5, 4, 4, 3, 3, 2, 1, 1, 0]]
DRIP = [(4, 3), (4, 3), (3, 2), (3, 2), (2, 2), (2, 1), (1, 1), (1, 0)]


def knob(kind, right):
    """A stone that has worn out of a pier's face, lit over its brow, with a tongue of flowstone let down it.
    It stands on the pier's own edge: 6 columns lie on the pier, the rest over the air."""
    out = KNOBS[kind]
    height, width = len(out) + 6, 16
    pixels = np.zeros((height, width, 4))
    for row, reach in enumerate(out):
        for column in range(-6 if reach else 0, reach):
            tone = 3.4 - row / len(out) * 2.0 + (row < 2) * 1.2 - (column > reach - 2) * (1.4 if right else -0.5)
            tone -= (column < -4 + row % 3) * 0.7
            pixels[row, 6 + column] = (*ROCK[int(np.clip(round(tone), 0, 6))], 255)
        if reach:
            pixels[row, 6 + reach] = (*ROCK[0], 255)
    pixels[len(out) - 1, 4:8] = (*ROCK[0], 255)
    for step, (wide, tone) in enumerate(DRIP):
        for column in range(wide):
            pixels[3 + step + kind, 4 + kind + column] = (*ROCK[int(np.clip(tone + 3 - column, 0, 6))], 255)

    return picture_of(pixels if right else pixels[:, ::-1])
