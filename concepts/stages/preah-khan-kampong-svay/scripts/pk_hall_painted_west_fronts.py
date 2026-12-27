"""What he walks on left of the split tower: the slabs of the landing, its step and the hall's floor, and under them their front of
big stones down into the water, with the low arch in it, all of `gal-landing` in the light it is painted in. It is laid as one wall
and cut in two on the hall's first column, so that a stone goes on from one front into the other. Columns are offsets of the zone,
rows those of the screen."""
from functools import cache

import numpy as np

from pk_hall_painted_scene import OVER, dark, in_colours, put, taken, tall
from pk_hall_painted_west_light import wetted
from pk_hall_painted_west_stones import TOP

PAGE = 'a'
# the jamb hides what is left of this offset; the hall's first offset; the end of its floor; past the last row
FIRST, HALL, END, FOOT = 16, 128, 240, 210
# its last stones end near that column, not on it
WIDE = 244
# and under the water, from this row on, each row ends so many columns sooner, or an upright edge would show through the pool
UNDER, SOONER = 197, 3
# the three floors: first offset, past the last, the row he stands on
FLOORS = ((FIRST, 112, 120), (112, HALL, 136), (HALL, END, 152))
# (box, column, row, kind, how much of its light), from below up; one is so many columns wider, to end before the pillar's foot
BLOCKS = (
    ((150, 170, 177, 188), 14, 196, None, 0.62), ((233, 167, 266, 188), 96, 194, None, 0.62), ((196, 167, 234, 188), 128, 194, 'brown', 0.62),
    ((160, 154, 200, 174), 164, 195, 'umber', 0.66), ((266, 171, 292, 188), 203, 194, None, 0.62), ((28, 170, 51, 186), 225, 196, None, 0.62),
    ((20, 138, 32, 151), 16, 126, None, 0.8), ((33, 138, 59, 151), 28, 126, None, 0.8), ((143, 138, 171, 155), 54, 126, 'umber', 0.84),
    ((114, 138, 143, 156), 82, 126, 'brown', 0.8), ((17, 152, 44, 172), 14, 139, None, 0.8), ((18, 171, 29, 188), 15, 158, 'umber', 0.8),
    ((28, 170, 51, 186), 12, 174, 'grey', 0.8), ((132, 155, 161, 171), 86, 142, 'wine', 0.8), ((160, 154, 200, 174), 102, 157, None, 0.8),
    ((171, 144, 191, 154), 115, 143, 'umber', 0.8, -9), ((138, 170, 150, 187), 102, 176, 'umber', 0.8), ((150, 170, 177, 188), 114, 177, None, 0.8),
    ((200, 154, 218, 168), 142, 159, 'umber', 0.84), ((217, 154, 260, 168), 159, 159, 'brown', 0.8),
    ((259, 154, 296, 171), 201, 159, 'umber', 0.8), ((28, 170, 51, 186), 139, 175, 'wine', 0.8), ((196, 170, 234, 188), 161, 174, 'rust', 0.76),
    ((233, 170, 267, 188), 199, 175, 'grey', 0.8), ((266, 170, 293, 188), 231, 175, None, 0.8),
)
# the slabs: (box, column, row, columns wider), the first row of each the one over that he stands on
SLABS = (
    ((45, 131, 65, 139), 16, 119, 0), ((64, 131, 85, 139), 35, 119, 0), ((84, 131, 105, 139), 55, 119, 0),
    ((104, 131, 124, 139), 75, 119, 0), ((149, 131, 171, 139), 95, 119, -4), ((171, 138, 191, 145), 111, 135, -3),
    ((190, 145, 209, 154), 128, 151, 0), ((209, 145, 250, 154), 147, 151, 0), ((250, 145, 283, 154), 188, 151, 0),
    ((283, 145, 312, 154), 221, 151, -9),
)
# its ring in one piece: its box, and from each row on the first and past the last columns of its two sides; how far it is moved,
# and its feet once more so many rows lower
RING = (51, 139, 139, 189), ((139, 75, 115), (147, 67, 81, 109, 123), (156, 58, 73, 117, 132), (165, 51, 65, 125, 139), (174, 51, 60, 130, 139))
RING_AT, FEET, LOWER = (-31, -3), ((51, 172, 139, 189), ((172, 51, 60, 130, 139),)), 17
RING_LIGHT, SHADE = 0.95, 0.7
# from each of the painting's rows on what is open inside it
OPEN = ((147, 81, 109), (155, 73, 117), (164, 65, 125), (173, 60, 130))
WET = ((191, 0.76),)


@cache
def fronts():
    """The layer of both, from offset 0 on; its first row is the first of a tall one."""
    on = dark(tall(), (FIRST, 119, END, FOOT))
    for box, column, row, kind, light, *wider in BLOCKS:
        put(on, taken(PAGE, box), column, row, kind, light, *wider)

    across, down = RING_AT
    (box, sides), (low, feet) = RING, FEET
    put(on, taken(PAGE, low, rows=feet), low[0] + across, low[1] + down + LOWER, light=RING_LIGHT, shade=SHADE)
    put(on, taken(PAGE, box, rows=sides), box[0] + across, box[1] + down, light=RING_LIGHT, shade=SHADE)
    on[OVER:][hollow()] = 0
    for box, column, row, wider in SLABS:
        put(on, taken(PAGE, box), column, row, wider=wider)

    for first, past, row in FLOORS:
        on[:OVER + row - 1, first:past] = 0
    on[:, :FIRST] = on[:, WIDE:] = 0
    on[OVER + FOOT:] = 0
    for row in range(UNDER, FOOT):
        on[OVER + row, WIDE - (row - UNDER) * SOONER:] = 0
    on[:OVER + FLOORS[-1][2] + 7, END:] = 0

    return np.concatenate([on[:OVER], wetted(on[OVER:], WET)])


def hollow():
    """The open inside of the arch, down to the foot of the wall."""
    across, down = RING_AT
    out = np.zeros(tall()[OVER:].shape[:2], bool)
    for row, first, past in OPEN:
        out[row + down:FOOT, first + across:past + across] = True

    return out


def cut_out(layer, first, past, top):
    return in_colours(layer[OVER + top:OVER + FOOT, first:past], TOP + top)
