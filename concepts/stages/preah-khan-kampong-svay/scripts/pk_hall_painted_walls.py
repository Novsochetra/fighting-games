"""The back walls of the two low halls beside their pillars and the lowest storey of the split tower, laid stone by stone out of
the plain wall `wall-face-2`, whose stones the owner approved, each whole and with its painted marks. The halls lie in the dusk;
the tower's feet stand before them in the open, a step lighter, each with an outer edge of its own. Columns and rows are those of
the screen."""
import numpy as np

from pk_hall_painted_keep import SCREEN
from pk_hall_painted_roof_lay import shaded
from pk_hall_painted_roof_stones import JOINT, picked
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_stones import grown

WATER = 196
# (stone of the plain wall, `-` for one turned over, kind, first column, first row), and how many columns wider and rows higher
WEST_HALL = (
    # under the roof and under the weak stretch
    ('8', 'brown', 96, 122), ('37', 'brown', 165, 120),
    # behind the two pillars and beside them: what is between them is one piece of a painting (`pk_hall_painted_bays.py`)
    ('-16', 'wine', 97, 135), ('66', 'rust', 167, 135), ('23', 'brown', 103, 148), ('28', 'umber', 165, 156),
    ('-20', 'rust', 105, 169), ('-10', 'wine', 157, 177, -4),
)
EAST_HALL = (
    ('-31', 'brown', 303, 133), ('26', 'umber', 268, 151), ('40', 'wine', 308, 151, -4), ('68', 'brown', 347, 151),
    ('57', 'brown', 291, 170, 0, 5),
    # two courses under the lamp, no joint of one over a joint of the other
    ('37', 'umber', 313, 164), ('16', 'rust', 337, 164, 5, 2), ('44', 'umber', 306, 178), ('38', 'brown', 346, 178),
)
WEST_FOOT = (
    ('46', 'umber', 201, 134), ('-45', 'brown', 215, 134), ('71', 'umber', 205, 150), ('34', 'umber', 200, 169),
    ('53', 'brown', 206, 193), ('55', 'brown', 217, 193),
)
EAST_FOOT = (
    # the ragged top of the wall between the tower and the broken roof
    ('46', 'umber', 299, 126), ('70', 'brown', 291, 124),
    ('37', 'umber', 262, 134), ('-12', 'brown', 286, 133), ('39', 'umber', 262, 149, -7),
    ('25', 'sand', 262, 174, 0, -2), ('-46', 'brown', 286, 177),
    ('1', 'brown', 262, 193), ('12', 'brown', 281, 193),
)
# what hangs over them has its shade on them, and the light of the split is nearer to their lower stones
FALL_FOOT = {'west': ((140, 0.76), (158, 0.95), (180, 1)), 'east': ((140, 0.7), (157, 0.84), (180, 1))}


def laid(stones, most, fall=((0, 1), (216, 1))):
    """`most`: the lightest tone a stone may show; `fall`: how much of a stone is seen, by the row its middle is on."""
    on = np.zeros(SCREEN)
    for name, kind, column, row, *longer in stones:
        piece = shaded(picked(name, kind, *longer), most)
        piece[..., :3] *= np.interp(row + len(piece) / 2, *zip(*fall))
        lay_on(on, piece, column, row)
    on[WATER:] = 0

    return on


def in_the_dark(on, place, seen=1):
    """All of a place that no stone fills is joint, lighter beside a stone."""
    out, stones = on.copy(), solid(on)
    for mask, colour in ((place, JOINT[0]), (place & grown(stones, 1), JOINT[1])):
        out[mask & ~stones, :3] = np.array(colour) * seen
        out[mask & ~stones, 3] = 255

    return out


def outer_end(on, open_right):
    """The first column of the stones of each row on the side away from the split, or the last; between two of them the way from
    one to the other."""
    there = solid(on)
    rows = np.flatnonzero(there.any(1))
    ends = there.argmax(1) if open_right else on.shape[1] - 1 - there[:, ::-1].argmax(1)

    return np.interp(np.arange(len(on)), rows, ends[rows])[:, None]
