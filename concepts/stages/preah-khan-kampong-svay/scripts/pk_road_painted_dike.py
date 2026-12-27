"""The old dike at noon with the three steps up to it (`road/painted-dike`): the stones of the dike in `road-temple`, each where it
lies there, whole stones of `wall-face-2` where the painting ends, and the sandstone slabs of the sheet along every edge that is
walked on.

    ~/flux3-env/bin/python pk_road_painted_dike.py
"""
import numpy as np

from pk_road_painted_stones import JOINT, picked, slab
from pk_wall_painted_cut import flip, lay_on, solid
from pk_wall_painted_lay import SIDES, jointed
from pk_wall_painted_save import save
from pk_wall_painted_stones import moved

# the picture's first and past its last column and row, as they stand on the locked screen
LEFT, RIGHT, TOP, FOOT = 168, 450, 94, 216
# name or number, kind, column, row, and how much wider and higher than it is painted. A later one lies on the ones before it
STONES = (
    # the steps
    (4, 'wine', 166, 209), (3, 'rust', 214, 200), (71, 'umber', 252, 200), (17, 'brown', 267, 191),
    ('foot', 'umber', 172, 187), ('step', 'rust', 178, 172), ('upright', 'sand', 210, 179), ('pitted', 'brown', 224, 180, 3),
    # the dike as it is painted
    (53, 'umber', 324, 137), (29, 'umber', 335, 159), (59, 'umber', 279, 210),
    ('small-left', 'umber', 253, 121, 2), ('patched', 'rust', 274, 121), ('small-right', 'brown', 319, 121),
    ('holed', 'umber', 334, 129), ('chipped', 'brown', 253, 139, 2), ('low-red', 'wine', 299, 139), ('narrow', 'rust', 327, 149, 5),
    ('left', 'rust', 253, 161, 1), ('cracked', 'umber', 286, 160), ('long', 'brown', 339, 168, 5),
    ('pale', 'sand', 267, 178), ('broken', 'rust', 278, 190), ('broad', 'wine', 313, 190),
    # its stair of three, up to where the lake's bank begins
    (70, 'umber', 385, 113), (8, 'rust', 421, 124), (25, 'brown', 371, 122), (9, 'umber', 395, 106), (61, 'brown', 392, 134, 2),
    (51, 'umber', 392, 155),
    ('cornered', 'rust', 359, 145), (39, 'rust', 388, 178), (5, 'wine', 425, 178), (43, 'brown', 359, 200), (33, 'umber', 400, 204), (30, 'brown', 444, 205),
    ('last', 'umber', 357, 185),
)
# the number or the name of a slab, `-` turned over, its column, its row, wider, and how light it is
FLAGS = (
    ('low', 208, 168, 10), ('7', 175, 168), ('2', 192, 160, -11, 1.03),
    ('east', 335, 120, 1), ('0', 244, 112), ('3', 275, 112, 0, 1.03), ('5', 308, 112, 4, 0.97),
    ('1', 368, 112, -14), ('-3', 384, 104, -16, 0.98), ('-5', 448, 104), ('-6', 400, 96, 0, 1.02), ('-2', 434, 96, -13),
)

# the rows of the joint under a slab of the sheet, whatever lies below it: one of the scene has its own
UNDER = 2

# from which column on the way goes on so high: whatever is under it is dike
WAY = ((176, 168), (192, 160), (208, 168), (256, 112), (336, 120), (368, 112), (384, 104), (400, 96), (448, 104))


def laid():
    on = np.zeros((FOOT, RIGHT + 40, 4))
    for name, kind, column, row, *longer in STONES:
        piece = np.pad(picked(name, kind, *longer), ((1, 1), (1, 1), (0, 0)))
        around = np.any([moved(solid(piece), step) for step in SIDES], 0)
        # a stone that lies before another one has its joint all round
        lay_on(on, np.dstack([piece[..., :3], around * 1.0]), column - 1, row - 1)
        on[on[..., 3] == 1] = 0
        lay_on(on, piece, column - 1, row - 1)
    for number, column, row, *more in FLAGS:
        name = number.lstrip('-')
        of_the_sheet = name.isdigit()
        piece = slab(int(name) if of_the_sheet else name, *more)
        if of_the_sheet:
            on[row + len(piece):row + len(piece) + UNDER, column:column + piece.shape[1]] = 0
        lay_on(on, flip(piece) if number.startswith('-') else piece, column, row)

    return on


def dike():
    """Where a stone is worn off at an edge of the dike, the joint behind it is seen, but none in the corner of a slab."""
    on = jointed(laid(), JOINT)
    for (column, row), past in zip(WAY, [*(column for column, _ in WAY[1:]), RIGHT]):
        behind = on[row + 3:, column:past]
        behind[~solid(behind)] = (*JOINT[0], 255)

    return on[TOP:FOOT, LEFT:RIGHT]


if __name__ == '__main__':
    save('painted-dike', dike(), 60, 'road')
