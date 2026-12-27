"""The roof of the hall that gives way under him: five slabs out of `gate-roof`, no two of one width, and under them three whole
stones of the painted wall, whose joints are never under those of the slabs. Every piece is laid on its own, so that a slab sinks
with its stone, and what breaks off is what was lying there."""
import numpy as np

from pk_wall_painted_cut import GATE_ROOF, keyed, lay_on, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_lay import jointed, picked
from pk_wall_painted_pieces import LIGHTS, SANDSTONE, plant, rounded, tidied
from pk_wall_painted_tones import toned

# the picture, whose row `RISE` he stands on, and the rows of a slab in the painting
WIDTH, HIGH, RISE, ROWS = 98, 78, 20, (8, 27)
# the slabs from the left: the sheet's column their own begin at, the plain columns of each that stand twice or are left out,
# the sandstone, the first column in the picture
SLABS = (
    (10, np.r_[0:13, 8:19], 'sand', 0),
    (31, np.r_[0:10, 11:16], 'grey', 25),
    (49, np.r_[0:11, 8:16], 'sand', 41),
    (67, np.r_[0:12, 9:17], 'sand', 61),
    (86, np.r_[0:7, 9:18], 'grey', 82),
)
# the stones that hang under them: number, first column, row, and the slab each sinks with. The two outer slabs lie on the wall
UNDER = ((45, 17, 40, 1), (52, 35, 40, 2), (37, 53, 40, 3))
IN_THE_SHADE, EDGE = 0.86, 3
# the slabs at the two walls go on standing; and the dry tuft on the second one, by its first column
AT_THE_WALLS, TUFT, WITH_THE_TUFT = (0, 4), 27, 1


def slab(number):
    first, columns, kind, _at = SLABS[number]
    box = (first, ROWS[0], first + columns.max() + 1, ROWS[1])
    piece = toned(keyed(GATE_ROOF, box)[:, columns], SANDSTONE[kind], LIGHTS)
    piece[-2:][solid(piece[-2:]), :3] = SANDSTONE[kind][0]

    return rounded(tidied(piece))


def hanging(number):
    """Without its light upper edge, as that lies under a slab: one whole face."""
    piece = edged(picked(number))[EDGE:]
    piece[..., :3] *= IN_THE_SHADE

    return piece


def roof(sags=(0,) * len(SLABS)):
    """The whole of it, each slab as many rows lower as it has sunk."""
    on = np.zeros((HIGH, WIDTH, 4))
    for number, column, row, under in UNDER:
        lay_on(on, hanging(number), column, row + sags[under])
    for number, (*_painted, column) in enumerate(SLABS):
        lay_on(on, slab(number), column, RISE + sags[number])
    on, tuft = jointed(on), plant('tuft')

    return lay_on(on, tuft, TUFT, RISE + sags[WITH_THE_TUFT] - len(tuft) + 1)


def ends():
    on = np.zeros((HIGH, WIDTH, 4))
    for number in AT_THE_WALLS:
        lay_on(on, slab(number), SLABS[number][-1], RISE)

    return on
