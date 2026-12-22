"""The low wet rock under the Cave's arch, which the first flood washes over: worn humps where the tiles drew a
ruler's line, a wet crust over them that says here one may walk, and between the last two a still pool that has the
crack's day in it."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_matter import noise
from pd_zone_cave_arch import SOAKED
from pd_zone_cave_masses import crowned, stones, turned
from pd_zone_cave_water import CLEAR

LEFT, TOP, TALL = 262, 176, 18
# the humps, as (offset in the zone, row)
LINE = [(262, 184), (268, 183), (278, 181.6), (288, 181), (298, 181.8), (306, 182.6), (316, 183), (326, 182.6), (336, 182), (341, 183),
        (344, 185), (361, 185), (364, 183), (369, 181.4), (377, 181), (384, 182.4), (388, 184)]
# the pool as (from, to, its row)
POOL = (343, 362, 183)
PEBBLES = [(299, 3, 2), (322, 2, 1), (366, 2, 1), (289, 2, 1), (274, 3, 1)]


def slab():
    x = np.arange(LEFT, LINE[-1][0])
    grain = noise((128, 8), (6, 8), 671)[0][: len(x)]
    tops = np.round(np.interp(x, *zip(*LINE)) + grain * 0.5).astype(int) - TOP
    solid = np.arange(TALL)[:, None] >= tops[None]
    below = np.pad(solid, ((0, 9), (0, 0)), mode='edge')
    pixels = turned(stones(LEFT, TOP, (len(x), TALL + 9)), below, 1.0)[:TALL]
    pixels = crowned(pixels, np.where((x < 342) | (x > 363), tops, np.nan), 673, SOAKED)
    for i, top in enumerate(tops):
        # a glint where a hump turns up to the day
        if i % 7 < 2 and grain[(i * 3) % len(x)] > 0.1:
            pixels[top - (pixels[top - 1, i, 3] > 0), i, :3] = CLEAR[2]

    for middle, wide, tall in PEBBLES:
        at = middle - LEFT
        for up in range(1, tall + 1):
            pixels[tops[at] - 1 - up, at : at + wide - (up == tall and tall > 1)] = (*(CLEAR[0] * 0.5 + (50, 40, 32)), 255)

    pooled(pixels)

    return picture_of(pixels)


def pooled(pixels):
    """Still water from stone to stone, one pale line on its face and the day broken under it."""
    first, last, row = POOL[0] - LEFT, POOL[1] - LEFT, POOL[2] - TOP
    pixels[row, first:last] = (*CLEAR[1], 255)
    pixels[row, first + 3 : last - 4] = (*CLEAR[3], 255)
    for under in range(1, 4):
        inset = under * 2
        pixels[row + under, first + inset // 2 : last - inset // 2] = (*(CLEAR[0] * (0.72 - under * 0.12)), 255)
        pixels[row + under, first + 5 + inset : last - 5 - under] = (*CLEAR[3 - under], 255)
