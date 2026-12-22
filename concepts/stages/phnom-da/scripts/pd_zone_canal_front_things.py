"""What lies nearest the eye on the old canal besides the reeds and the lotus: drowned fence posts, the prow of a sunk
boat. All of it low and dark, its tops only a little over the water. Light from the left."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_things import cane, drawn

WOOD = tones('1c2120', '2b302c', '3d4239', '545748')
RING = (176, 170, 148)
FENCE = tones('161b1b', '20272a', '2c3536', '3b4644')


def fence(seed):
    """What is left of a field's fence in the flood: four posts at four heights, a rail hanging
    from one."""
    chance = np.random.default_rng(seed)
    foot = 41
    pixels = drawn(70, foot + 1)
    heads = []
    for x, tall in ((4, 12), (22, 20), (41, 8), (58, 15)):
        lean = int(chance.choice((-2, 0, 0, 2)))
        cane(pixels, [(x, foot), (x + lean, foot - tall)], FENCE, 4, 12)
        heads.append((x + lean, foot - tall))

    cane(pixels, [(heads[0][0] + 3, heads[0][1] + 6), (heads[1][0], heads[1][1] + 11)], FENCE, 2, 99)
    cane(pixels, [(heads[2][0] + 3, heads[2][1] + 3), (heads[2][0] + 11, heads[2][1] + 7)], FENCE, 2, 99)

    return picture_of(pixels)


def sheer(column, width):
    share = column / (width - 1)

    return round(27 - 5 * share - 17 * share ** 3)


def keel(column, width):
    """The row the hull ends on: under the water, then up the raked stem to its head."""
    share = max(0, (column - width * 0.56) / (width * 0.44 - 1))

    return round(30 - 19 * share ** 1.7)


def prow(width=60):
    """The bow of a sunk boat out of the water, raked forward over it: its planks curving up to the stem's
    head, one of them sprung, a rope's end hanging clear, and the water's pale ring where it goes in."""
    pixels = drawn(width, 30)
    for column in range(width):
        top, foot = sheer(column, width), max(sheer(column, width) + 3, keel(column, width))
        pixels[top:foot, column] = (*WOOD[1], 255)
        pixels[top, column] = (*WOOD[3], 255)
        pixels[top + 1, column] = (*WOOD[2], 255)
        pixels[foot - 1, column] = (*WOOD[0], 255)
        for seam in (5, 10):
            if top + seam < foot - 1 and (column + seam) % 23:
                pixels[top + seam, column] = (*WOOD[0], 255)

    stem = sheer(width - 1, width)
    cane(pixels, [(width - 5, stem + 4), (width - 2, stem - 3)], WOOD, 3, 99)
    cane(pixels, [(width - 7, stem + 5), (width - 8, stem + 13), (width - 6, stem + 17)],
         [WOOD[0], WOOD[1], WOOD[1], WOOD[2]], 1, 99)
    # stubs of its thwart and a sprung plank
    for start, end in (((26, 23), (24, 15)), ((36, 20), (39, 13))):
        cane(pixels, [start, end], WOOD, 2, 99)
    for column in range(14, 22):
        pixels[sheer(column, width) - 1, column] = (*WOOD[2], 255)

    for column, across in ((int(width * 0.6), 7), (int(width * 0.8), 4)):
        pixels[25, column:column + across] = (*RING, 150)
    pixels[27, int(width * 0.66):int(width * 0.66) + 11] = (*RING, 110)

    return picture_of(pixels)
