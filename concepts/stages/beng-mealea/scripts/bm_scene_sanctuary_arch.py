"""The opening in the far wall of the drowned gallery, under the last gate: two jambs, a lintel cracked over them, a sill at the
water. What one sees through it is a pool with the moon on it, a low far bank, and one pillar left standing in that."""
import numpy as np

# (first column, past its last, its upper row, the row of its sill) of the hole itself, and how wide its jambs are
HOLE, JAMB = (343, 357, 181, 201), 3
# the far bank's upper row, the row where the water starts, and the pillar: (first column, how wide, its foot's row)
BANK, POOL, PILLAR = 189, 192, (346, 3, 195)
# where the moon lies on the water, a row each: (first column, how long)
MOON_ON_WATER = ((351, 5), (352, 3), (350, 6), (353, 3), (351, 4), (352, 5), (351, 3), (350, 5), (353, 2))
# the step on the gallery's own ramp (bm_scene_sanctuary_crypt.py) of each thing
SKY, NIGHT, FAR, WATER, MOON = 5, 4, 1.8, 3.2, 6


def framed(tones, x, y):
    left, right, top, sill = HOLE
    out = tones.copy()
    beside = (y >= top) & (y < sill) & (((x >= left - JAMB) & (x < left)) | ((x >= right) & (x < right + JAMB)))
    out[beside] = 1.6
    # the jamb at the right looks at the moon's side of the pool, and both have a joint half way up
    out[beside & (x == right)] = 3.4
    out[beside & (x == left - 1)] = 2.4
    out[beside & (y == top + 10)] = 0.6

    slab = (x >= left - JAMB - 3) & (x < right + JAMB + 2) & (y >= top - 5) & (y < top)
    out[slab] = np.select([y == top - 5, y == top - 1], [3.2, 0.5], 2)[slab]
    out[slab & (np.abs(x - left - 9 - (y - top)) < 0.6)] = 0.4

    step = (x >= left - JAMB - 1) & (x < right + JAMB + 1) & (y >= sill) & (y < sill + 2)
    out[step] = np.where(y == sill, 4.4, 1.6)[step]

    return out


def opened(tones, x, y):
    left, right, top, sill = HOLE
    out = framed(tones, x, y)
    hole = (x >= left) & (x < right) & (y >= top) & (y < sill)
    out[hole] = np.select([y < top + 3, y < BANK, y < POOL], [NIGHT, SKY, FAR], WATER)[hole]
    # a few trees stand on the bank
    out[hole & (y >= BANK - 2) & (y < BANK) & np.isin(x, (350, 351, 355)) | hole & (y == BANK - 1) & np.isin(x, (349, 352, 354, 356))] = FAR
    for i, (first, long) in enumerate(MOON_ON_WATER):
        out[hole & (y == POOL + i) & (x >= first) & (x < first + long)] = MOON if i % 2 == 0 else SKY

    first, wide, foot = PILLAR
    stem = hole & (x >= first) & (x < first + wide) & (y < foot)
    out[stem] = np.where(x == first + wide - 1, 3.2, 1.4)[stem]
    out[hole & (x >= first - 1) & (x < first + wide + 1) & (y < top + 2)] = 1.4
    out[hole & (x >= first) & (x < first + wide) & (y >= foot) & (y < foot + 5) & (y % 2 == 0)] = 1.8

    return out
