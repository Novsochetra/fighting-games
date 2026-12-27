"""The rest of the lake's bed behind the bank, on both sides of the isle and of its water (`baray/isle-painted`): from the old
landing to there (`baray/mud-west`), and from there to a second bay, the last water before the wall (`baray/mud-east`,
`baray/far-water-east`).

    ~/flux3-env/bin/python pk_baray_painted_mud_ends.py
"""
import numpy as np

from pk_baray_painted_isle import LAYER, SHORE_AT, WIDE, mud_ramp
from pk_baray_painted_mud import FOOT_OF_MUD, SCREEN, ground
from pk_baray_painted_tones import kept
from pk_baray_painted_water import LAST_FAR, SHALLOWS, open_water
from pk_sheet import onto
from pk_wall_painted_cut import LUMA, solid, there_and_back
from pk_wall_painted_stones import closed_in, moved, parts

# the columns of the isle's layer, from the zone's left wall, that each has; two of them lie under the isle's own picture
WEST, EAST = (-4, LAYER + 2), (LAYER + WIDE - 2, 1180)
# the second bay: a plate is dry if its middle lies left of its shore, which runs from this column so many to the left with every
# row. The painted plates are lighter than this and their cracks darker; those by the horizon stay, and what has less rows is no plate
BAY, SLANT = 1100, 1.4
PLATE, FAR, ROWS = 128, 2, 4
# a plate that the isle's own picture cuts is seen whole from so many columns before
BEFORE = 90
# a crack no wider than this between two plates keeps its own painted dark, or the water behind it is seen in it; and a plate's shade
# with fewer pixels belongs to none that is here
NARROW, LOOSE = (5, 6), 12


def between(plates):
    """What has a plate near on both its sides: over and under, or left and right."""
    out = np.zeros_like(plates)
    for axis, far in enumerate(NARROW):
        steps = [((step, 0), (-step, 0)) if axis == 0 else ((0, step), (0, -step)) for step in range(1, far + 1)]
        before, after = (np.any([moved(plates, pair[side]) for pair in steps], 0) for side in (0, 1))
        out |= before & after

    return out & ~plates


def mud(first, past):
    columns = np.arange(first, past)

    return ground(columns - LAYER - SHORE_AT, np.ones((FOOT_OF_MUD, len(columns)), bool))


def east():
    """It ends in whole plates, each with the dark of its own painted crack for its shade."""
    first = EAST[0] - BEFORE
    on = mud(first, EAST[1])
    light = solid(on) & (on[..., :3] @ LUMA > PLATE)
    number, dry = parts(light), np.zeros(light.shape, bool)
    for plate in np.unique(number[number > 0]):
        rows, columns = np.nonzero(number == plate)
        shore = BAY - SLANT * (rows.mean() - SHALLOWS)
        if rows.max() - rows.min() >= ROWS and (rows.mean() < SHALLOWS + FAR or columns.mean() + first < shore):
            dry |= number == plate

    shade = np.any([moved(dry, step) for step in ((1, 0), (2, 0), (0, 1), (0, -1))], 0) | between(dry)
    stays = dry | shade & ~light
    stays |= closed_in(stays)
    whole = parts(stays)
    on[~stays | (np.bincount(whole.ravel())[whole] < LOOSE)] = 0

    return on[:, BEFORE:]


def water():
    on = np.zeros((SCREEN, EAST[1] - EAST[0], 4))
    piece = open_water()
    on[SHALLOWS:LAST_FAR] = piece[:, there_and_back(piece.shape[1], on.shape[1])]

    return on


if __name__ == '__main__':
    kept('mud-west', onto(mud(*WEST), mud_ramp()))
    kept('mud-east', onto(east(), mud_ramp()))
    kept('far-water-east', water(), 24, rounds=0)
