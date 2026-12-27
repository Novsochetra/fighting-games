"""The wall behind the way down, as stones and light: the plain wall with its doorway above, `gal-fall` below. Each of the two begins
and ends on a joint, so where they meet whole stones of different height lie across it (`_fall_across`)."""
from functools import cache

import numpy as np

from pk_hall_painted_fall_across import FOOT, ROOF, WIDTH, across
from pk_hall_painted_fall_foot import FIRST, far
from pk_hall_painted_fall_lay import bare
from pk_hall_painted_fall_stones import STONE
from pk_hall_painted_fall_upper import PAST, TOP, upper

WALL = 684
# a stone that is some rows higher here than it is painted has its pit that much deeper, as a hard upright hole: the rows and the
# columns of that, and how many columns away the face of the stone is plain, for the upper rows and the corners of what is left
PITS = (
    ((249, 254), (311, 317), 7), ((254, 255), (311, 312), -1), ((254, 256), (316, 317), 1), ((256, 257), (311, 313), -2),
    ((457, 462), (143, 149), 7), ((462, 463), (143, 144), -1), ((462, 464), (148, 149), 1), ((464, 465), (143, 145), -2),
)


@cache
def wall():
    """The hall without its first rows."""
    out = bare(WALL, WIDTH)
    out[TOP:PAST] = upper()
    foot = far()
    own = np.ones(foot.shape[:2], bool)
    own[:PAST - FIRST] &= (foot[:PAST - FIRST, :, STONE] > 0) & (out[FIRST:PAST, :, STONE] <= 0)
    out[FIRST:][own] = foot[own]
    for place in (ROOF, FOOT):
        across(out, place)
    for (top, past), (first, last), aside in PITS:
        out[top:past, first:last] = out[top:past, first + aside:last + aside]

    return out
