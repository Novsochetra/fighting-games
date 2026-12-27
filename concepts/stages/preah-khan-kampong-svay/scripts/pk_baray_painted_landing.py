"""The landing before the Outer Wall, offsets 1448 to 1686: whole stones of `wall-face-2` under copings of `wall-edges-3`, as on the wall it
runs into, and the mouth of the city's drain off the sheet `baray-parts`. The stones and the walk over them are two pictures: the
wall's first stones, `painted-join`, lie between them. What of the stones stands in the lake is a third, before the water.

    ~/flux3-env/bin/python pk_baray_painted_landing.py
"""
import numpy as np

from pk_baray_painted_parts import part
from pk_baray_painted_tones import in_few, kept
from pk_wall_left_dusk import DUSK_JOINTS, dusky
from pk_wall_painted_cut import FIRST, LUMA, lay, sheet, solid
from pk_wall_painted_edges import edged
from pk_wall_painted_lay import laid, picked
from pk_wall_painted_pieces import LIGHTS, SANDSTONE, coping
from pk_wall_painted_stones import grown
from pk_wall_painted_tones import RAMPS, kinds, toned
from pk_wall_painted_walls import walk

# a column of the sheet is so much less than an offset of the zone
ZERO = 1448
TOP, FOOT = 112, 222
# what is dark between the stones, up to the wall's first ones: from which offset and row on. In the lake it begins where the water
# ends, or the evening is seen through a joint
DARK, WALL = ((1452, 122), (1449, 172)), 1686
WALK = (('i', 'sand'), ('k', 'grey'), ('-h', 'sand'), ('o', 'sand'), ('p', 'sand'), ('n', 'sand'))
# what of the front stands out into the lake: past its last column the water has ended, over its first row there is none
IN_THE_LAKE = (1436, 1452, 172)
# (stone, its kind if it is not as painted, offset, row, columns wider, rows higher), course by course: no two reds beside or over
# each other. The lowest ones at the left stand in the lake
STONES = (
    (22, None, 1451, 126), (39, None, 1519, 126), (21, None, 1558, 126), (69, None, 1630, 126, 1, 0),
    (20, None, 1446, 151, 4, 0), (75, 'brown', 1473, 151), (66, None, 1529, 153), (13, None, 1570, 152, -8, 0), (25, 'sand', 1633, 153, 2, 0),
    (41, None, 1441, 173, -2, 0), (24, None, 1529, 173, 0, 2), (62, None, 1610, 173, -11, 3),
    (3, None, 1436, 194), (31, 'brown', 1475, 208), (28, None, 1530, 211), (15, None, 1573, 212), (35, None, 1588, 200), (74, 'brown', 1610, 205, -11, 0), (53, None, 1662, 195, 0, 6),
)
# the mouth of the drain: its first offset and row, and how much of its painted light is left on it under the walk
DRAIN, DRAIN_LIGHT = (1467, 165), 0.8
# the light of the open lake on the front, and that of the wall it runs into
LIGHT = ((1448, 1640), (0.95, 0.7))
COLOURS = 80
# darker than this is no stone
JOINT = 90


def light(column, _row):
    return np.interp(column + ZERO, *LIGHT)


def of_kind(piece, painted, wanted):
    """A stone in the tones of another kind, each for its own."""
    out = piece.copy()
    for tone, new in zip(RAMPS[painted], RAMPS[wanted or painted]):
        out[(np.abs(piece[..., :3] - tone).max(-1) < 1), :3] = new

    return out


def stones():
    on, shares = laid([(number, offset - ZERO, *more) for number, _kind, offset, *more in STONES], light)
    for number, kind, offset, row, *longer in STONES:
        lay(on, of_kind(edged(picked(number, *longer)), kinds()[abs(number)], kind), offset - ZERO, row)

    return dusky(on, shares)


def front():
    on, shown = sheet(), stones()
    drain = toned(part('drain') * (*(DRAIN_LIGHT,) * 3, 1), SANDSTONE['sand'], LIGHTS)
    mouth = lay(sheet(), drain, DRAIN[0] - ZERO, DRAIN[1])
    shown[grown(solid(mouth), 1)] = 0
    shown[solid(mouth)] = mouth[solid(mouth)]

    for first, top in DARK:
        on[top:, first - ZERO - FIRST:WALL - ZERO - FIRST] = (*DUSK_JOINTS[0], 255)
    beside = grown(solid(shown), 1) & solid(on)
    on[beside] = (*DUSK_JOINTS[1], 255)
    on[solid(shown)] = shown[solid(shown)]

    return on


def shown_from(on, first, past, top=TOP, foot=FOOT):
    return on[top:foot, first - ZERO - FIRST:past - ZERO - FIRST]


def walk_over():
    on = walk(sheet(), 0, TOP, WALK, ('BL',))
    # with the sky behind them, joints that reach the walk's first row stand on it like spikes
    on[TOP][on[TOP, :, :3] @ LUMA < JOINT] = 0

    return on


if __name__ == '__main__':
    stands = in_few(front(), COLOURS, rounds=0)
    kept('landing-stones', shown_from(stands, IN_THE_LAKE[0], WALL))
    kept('landing-foot', shown_from(stands, *IN_THE_LAKE))
    kept('landing-walk', shown_from(walk_over(), ZERO, WALL, foot=TOP + coping('i').shape[0]), COLOURS, rounds=0)
