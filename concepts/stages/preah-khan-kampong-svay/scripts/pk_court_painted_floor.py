"""The floor of the Garuda Court in the fight (`court/floor-painted`): the worn slabs of `court-scene`, moved up to the rows the game
walks on, and under them whole stones of the plain wall `wall-face-2`, as in the road's dike and the great wall.

    ~/flux3-env/bin/python pk_court_painted_floor.py
"""
import numpy as np

from pk_court_painted_cut import SCENE, of_the_scene, screen
from pk_court_painted_save import kept
from pk_court_painted_soft import RAMPS, boxed, in_kind
from pk_hall_painted_roof_stones import JOINT, KINDS
from pk_wall_painted_cut import LUMA, flip, lay_on, painting, solid
from pk_wall_painted_edges import toned_as
from pk_wall_painted_fitted import fitted
from pk_wall_painted_stones import outline, stones, wall

# (column, row, past the last, past the last, kind) in the painting, and how many rows higher each group is laid
LEFT = (((0, 172, 17, 180, 'honey'), (17, 172, 42, 180, 'sand')), -5)
SLABS = (((39, 186, 65, 193, 'sand'), (65, 186, 107, 193, 'honey'), (107, 186, 151, 193, 'sand'), (151, 186, 182, 193, 'honey'),
          (182, 186, 206, 193, 'sand'), (206, 186, 238, 193, 'honey'), (238, 186, 264, 193, 'sand')), -3)
RIGHT = (((265, 178, 280, 186, 'honey'), (280, 178, 297, 186, 'sand'), (297, 178, 319, 186, 'honey'), (319, 178, 346, 186, 'sand'),
          (346, 178, 367, 186, 'honey'), (367, 178, 384, 186, 'sand')), -3)
SLAB_LIGHT = 7
# the stones under them: the number in the plain wall, `-` turned over, the kind, the screen's column and row, wider and higher
STONES = (
    # the left base
    ('43', 'umber', 0, 177, -1), ('37', 'brown', -5, 194), ('1', 'rust', 20, 193, 1), ('44', 'rust', -10, 208),
    ('12', 'honey', 30, 208, -4),
    # under the fight
    ('49', 'rust', 41, 192), ('75', 'brown', 110, 192, 1), ('31', 'umber', 110, 209), ('62', 'umber', 166, 192),
    ('-34', 'wine', 229, 192, 5),
    # the base of the rest house
    ('-51', 'brown', 266, 185, 4, 1), ('5', 'honey', 335, 185, 1), ('69', 'umber', 367, 185), ('73', 'umber', 264, 209),
    ('-28', 'rust', 337, 211), ('46', 'brown', 380, 210),
)
# they lie in the shade of the slabs: so many half tones less, and the lightest their upper edges are
SHADED, MOST = -0.5, 6
# where it is stone all the way down, joints and all: columns, and the first row
STONE = ((0, 40, 168), (40, 264, 184), (264, 384, 176))
# the evening on the upper edge of what is walked on: the half tones of its two rows, from as light as the edge is painted to so
# many shares of that; and where two slabs meet, its two darker pixels
EDGE, SHARES, MEET = ((10, 9, 8), (8, 7, 6)), (0.94, 0.8), ((6, 9), (4, 7))


def stone(name, kind, *longer, lighter=SHADED):
    number = abs(int(name))
    box, mask = outline(number)
    own = stones()[box] == number
    out = in_kind(np.dstack([wall()[box], mask * 255.0]), own, kind, lighter, MOST)
    out[mask & ~own, :3] = JOINT[0]
    out = fitted(out, *longer) if longer else out

    return flip(out) if name.startswith('-') else out


def in_the_evening(on, group, higher):
    left, top, past = group[0][0], group[0][1], group[-1][2]
    for row, tones in enumerate(EDGE):
        light = painting(SCENE)[top + row, left:past] @ LUMA
        tone = np.array(tones)[(light[:, None] < np.array(SHARES) * np.median(light)).sum(1)]
        for joint in (box[0] - left for box in group[1:]):
            tone[joint:joint + 2] = MEET[row]
        on[top + higher + row, left:past, :3] = KINDS['sand'][tone]

    return on


def picture():
    on = screen()
    for left, past, top in STONE:
        on[top:, left:past] = (*JOINT[0], 255)
    for name, kind, column, row, *longer in STONES:
        lay_on(on, stone(name, kind, *longer), column, row)
    for group, higher in (LEFT, SLABS, RIGHT):
        left, top = group[0][:2]
        lay_on(on, boxed(of_the_scene((left, top, group[-1][2], group[0][3])), group, (left, top), 0, SLAB_LIGHT), left, top + higher)
        in_the_evening(on, group, higher)
    # the base of the rest house begins a column before the painting's
    on[175:183, 264] = on[175:183, 265]

    for left, past, top in STONE:
        on[top - 2, left:past] = on[top + 1, left:past]
        edge = on[top - 2:top - 1, left:past]
        edge[:] = toned_as(edge, solid(edge), lambda _step: 2, RAMPS)

    return on


if __name__ == '__main__':
    kept('floor-painted', picture(), 72, anchor='left')
