"""The raiders' timber under the rim of the hoist's shaft (bm_scene_hoist_rim.py)."""
import numpy as np

from bm_props_matter import blank
from bm_scene_hoist_parts import WIDE, timber

# the rim's picture: the shaft's row it starts on and how tall it is
RIM_TOP, RIM_TALL = 22, 104
# the court's cut in the shaft's rows, and the row its mouth's picture ends on: a baulk lies under it there on
# either side
CUT, EDGE = 44, 112
# where each mast goes up between two baulks, and where the box's rope runs over a log
COLLARS = (237, 347)
ROPE_AT = 391
# where its free end stops short, where the stone before its other end begins, and the row the foot of its brace stands on:
# all on the rim's picture
FREE, SOCKET, STANDS = ROPE_AT - 13, 415, 82


def bracket():
    """The beam the box's rope comes down from, on its brace. Its butt goes in behind one stone and under another, and the
    brace stands on a third (bm_scene_hoist_held.py)."""
    wood = blank(WIDE, RIM_TALL)
    top = CUT - RIM_TOP + 34
    timber(wood, (ROPE_AT + 4, top + 5), (ROPE_AT + 25, STANDS + 3), 6, 7, base=0.4)
    # sawn level where it stands
    wood.light[STANDS + 1:, ROPE_AT:SOCKET + 14] = np.nan
    timber(wood, (FREE + 1, top), (SOCKET + 14, top + 1), 9, 5, base=0.46)
    splintered(wood, FREE, top, -1)
    for turn in range(3):
        wood.light[top - 5:top + 6, ROPE_AT - 4 + turn * 3:ROPE_AT - 2 + turn * 3], wood.ink[top - 5:top + 6, ROPE_AT - 4 + turn * 3:ROPE_AT - 2 + turn * 3] = 0.62, 'rope'
        wood.light[top - 5, ROPE_AT - 4 + turn * 3:ROPE_AT - 2 + turn * 3] = 0.94

    # the shade of the stone it goes in under, a step deeper every other pixel
    for deep, x in enumerate(range(SOCKET - 5, SOCKET + 2, 2)):
        wood.light[top - 6:top + 7, x:x + 2] *= 0.86 - 0.17 * deep

    wood.light[top - 6:top - 3, ROPE_AT + 14:SOCKET + 2] *= 0.62

    return wood


def splintered(wood, end, middle, way):
    """A free end, broken off and never sawn, which goes on past `end` the `way` it points (-1 or 1): how far short of the
    longest each row of it stops, and how light it is."""
    for row, (short, shade) in enumerate(((5, 0.8), (2, 0.72), (6, 0.66), (0, 0.6), (3, 0.5), (5, 0.42), (1, 0.34))):
        for far in range(-2, 8 - short):
            wood.light[middle - 3 + row, end + way * far] = 0.94 if far == 7 - short else shade
            wood.ink[middle - 3 + row, end + way * far] = 'new_timber'


def woodwork():
    """The two baulks that carry the edge of the mouth, a mast lashed to the end of each."""
    wood = blank(WIDE, RIM_TALL)
    baulk = EDGE - RIM_TOP + 3
    for x in COLLARS:
        away = 1 if x > 292 else -1
        # the head of the mast, sawn off over the lashing: its picture ends under the baulk
        wood.light[baulk - 13:baulk - 3, x - 4:x + 5] = np.array([0.05, 0.86, 0.74, 0.62, 0.52, 0.4, 0.3, 0.22, 0.05])[None]
        wood.ink[baulk - 13:baulk - 3, x - 4:x + 5] = 'bamboo'
        wood.light[baulk - 14, x - 3:x + 4], wood.ink[baulk - 14, x - 3:x + 4] = 0.94, 'bamboo'
        timber(wood, (min(x + away * 32, x - away * 18), baulk), (max(x + away * 32, x - away * 18), baulk + 1), 8, x, base=0.46)
        if away > 0:
            splintered(wood, x + 32, baulk, 1)

        for turn in range(4):
            row = slice(baulk - 5, baulk + 6)
            column = slice(x - 5 + turn * 3, x - 3 + turn * 3)
            wood.light[row, column], wood.ink[row, column] = (0.5 + 0.12 * (turn % 2)), 'rope'
            wood.light[row.start, column] = 0.9

    return wood
