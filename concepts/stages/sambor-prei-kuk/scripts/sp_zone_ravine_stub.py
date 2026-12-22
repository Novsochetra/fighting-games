"""What is left of a tower on the Ravine's far rim (in `ravine-near.png`, by the way in): a plain stub of brick,
both its sides broken down in steps of their own, its own rubble round its foot."""
import numpy as np

from sp_layers_west_kit import image
from sp_zone_ravine_prasat_growth import drift, straw
from sp_zone_ravine_prasat_lay import CORE, COURSE, Tower

WIDE, TALL, FOOT = 76, 74, 71
# how far it reaches left and right of its middle, course by course from its foot
LEFT = [21, 21, 20, 20, 20, 19, 19, 20, 19, 19, 18, 18, 14, 13, 13, 9, 9, 8, 2]
RIGHT = [19, 19, 19, 18, 18, 16, 16, 17, 11, 10, 10, 9, 9, 4, 3, 3, 3, -1, -2]
MIDDLE = 38


def stub():
    tower = Tower(WIDE, TALL, (18, 58), 9)
    for i, (left, right) in enumerate(zip(LEFT, RIGHT)):
        top = FOOT - COURSE * (i + 1)
        tower.slab((MIDDLE - left, top, MIDDLE + right, top + COURSE), 0.2 + 0.4 * (i in (4, 9)))
        # what the course over it left bare looks up at the sun
        over = (LEFT + [0])[i + 1], (RIGHT + [0])[i + 1]
        tower.shade((MIDDLE - left, top, MIDDLE - over[0], top + 1), 1.2)
        tower.shade((MIDDLE + over[1], top, MIDDLE + right, top + 1), 1.4)
        tower.shade((MIDDLE + right - 1, top, MIDDLE + right, top + COURSE), -1)

    for top, left, right in ((29, 33, 40), (32, 31, 42), (35, 34, 44), (38, 36, 42), (53, 24, 30), (56, 22, 31)):
        tower.slab((left, top, right, top + COURSE), -1.5, CORE, long=(3, 6), uneven=0.7)

    values, chance = np.zeros((TALL, WIDE, 4)), np.random.default_rng(2)
    drift(values, [(2, 71), (10, 66), (18, 61), (24, 66), (30, 72)], TALL - 2, 5)
    drift(values, [(46, 72), (54, 63), (62, 66), (73, 72)], TALL - 2, 6, lit=(3, 1.6))
    straw(values, (18, 28, FOOT - 36, 4), chance)
    straw(values, (28, 40, FOOT - 54, 5), chance)
    straw(values, (48, 56, FOOT - 24, 4), chance)
    out = image(tower.pixels())
    out.alpha_composite(image(values))

    return out
