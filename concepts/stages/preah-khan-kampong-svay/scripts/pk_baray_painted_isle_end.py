"""The isle's right end. The scene `baray-scene` has both of its walls end there in one upright line, as if sawn off: here they go
down in steps, and two of the isle's own stones lie where they fell. `pk_baray_painted_isle.py` lays them."""
import numpy as np

from pk_wall_painted_cut import LUMA, lay_on, solid

# boxes of the painting: the two stones on top of the low wall, the last stone of its lower course, and three of the bank's
SMALL, HIGH, LAST = (346, 124, 357, 129), (357, 121, 369, 129), (361, 129, 369, 134)
# the upper two of the bank's three courses by their rows, and how many columns shorter each ends: what is from that column on moves
COURSES = ((134, 144, 5, 364), (144, 152, 3, 366))
PAST = 378
# the last of the grass, and what is lighter than this on it is the bed of the lake behind it
TIP, SKY = (365, 132, 379, 141), 190
# where the high stone lies now, and the small one, in the grass
HIGH_AT, SMALL_AT = (346, 121), (362, 131)
# a stone of the bank's middle course, and the layer's column and row it lies on at the bank's foot
LOOSE, LOOSE_AT, CORNERS = (320, 144, 327, 151), (536, 152), ((0, 0), (0, -1), (-1, 0), (-1, -1))


def cut(art, box, first):
    x0, y0, x1, y1 = box

    return slice(y0 - first[1], y1 - first[1]), slice(x0 - first[0], x1 - first[0])


def stepped(art, first):
    """`first`: the painting's column and row of the isle's own first."""
    out = art.copy()
    tip = out[cut(art, TIP, first)]
    for row, column in zip(*np.nonzero(solid(tip) & (tip[..., :3] @ LUMA > SKY))):
        tip[row, column] = tip[row, column - 1]
    small, high = (art[cut(art, box, first)].copy() for box in (SMALL, HIGH))
    for box in (SMALL, HIGH, LAST):
        out[cut(art, box, first)] = 0
    lay_on(out, high, HIGH_AT[0] - first[0], HIGH_AT[1] - first[1])
    for top, foot, shorter, column in COURSES:
        end = out[cut(art, (column + shorter, top, PAST, foot), first)].copy()
        out[cut(art, (column, top, PAST, foot), first)] = 0
        lay_on(out, end, column - first[0], top - first[1])
    under = lay_on(np.zeros_like(out), small, SMALL_AT[0] - first[0], SMALL_AT[1] - first[1])

    return lay_on(under, out, 0, 0)


def fallen(on, art, first):
    """The stone at the bank's foot, on the layer."""
    stone = art[cut(art, LOOSE, first)].copy()
    for corner in CORNERS:
        stone[corner] = 0

    return lay_on(on, stone, *LOOSE_AT)
