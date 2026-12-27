"""How a cloud of dry dust that PixelLab painted ends: its flakes are broken into crumbs, and picture by picture fewer of them are left and
each has fallen further. The crumbs are pieces of the painted dust; nothing is drawn.
"""
import random

import numpy as np

from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_stones import parts

WIDE, TALL, GAPS = (2, 3, 3, 4, 5), (2, 3, 4), (0, 1, 1, 2)
# rows a crumb falls: how much faster with each picture, and how much further than the slowest the quickest one is
FASTER, UNLIKE = 1.4, 2.2


def pieces(cloud):
    """Every part of it that hangs together, and the column and the row it lies at."""
    found = parts(solid(cloud))
    for number in np.unique(found[found > 0]):
        rows, columns = np.where(found == number)
        box = np.s_[rows.min():rows.max() + 1, columns.min():columns.max() + 1]

        yield np.where((found == number)[..., None], cloud, 0)[box], columns.min(), rows.min()


def crumbs(cloud, chance):
    for flake, column, row in pieces(cloud):
        along = 0
        while along < flake.shape[1]:
            wide, tall, first = chance.choice(WIDE), chance.choice(TALL), -chance.randrange(3)
            for down in range(first, len(flake), tall):
                yield flake[max(0, down):max(0, down + tall), along:along + wide], column + along, row + max(0, down)

            along += wide + chance.choice(GAPS)


def crumbling(cloud, seed, number, lasts):
    """`number`: which picture of its fall; `lasts`: how many of them the last crumb is seen in."""
    chance, out = random.Random(seed), np.zeros_like(cloud)
    for crumb, column, row in crumbs(cloud, chance):
        life, speed = chance.random(), chance.random()
        if life >= number / lasts:
            lay_on(out, crumb, column, row + int(number ** FASTER * (1 + UNLIKE * speed)))

    return out
