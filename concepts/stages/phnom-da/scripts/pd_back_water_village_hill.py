"""The tower's hill as the Stilt Village sees it: so near and so high that the whole tower stands clear over
the long house's ridge. The hill is the painting's own, taken wider than the tower on it."""
import numpy as np

from pd_back_water_far import tower
from pd_back_water_kit import aired, picture_of

# the row the painted terrace ends at and the bare hill begins at, as shares of the painting's height
TERRACE = 0.54
SLOPE = 0.545
# the terrace is sunk this far into the hilltop's grass
SET_IN = 3
# how far the hilltop reaches from its middle, row by row, before it is as wide as it is painted
BROW = (31, 37, 42, 45, 49, 52, 54, 57, 59)


def near_hill(across, tower_width, ramps, air):
    """The tower as it is painted `tower_width` wide, on the hill as it is painted `across` wide, which goes
    pale toward the water."""
    painted = np.array(aired(tower(tower_width, ramps), air, 0.0))
    terrace = painted[:round(painted.shape[0] * TERRACE)]

    rise = terrace.shape[0] - SET_IN
    hill = np.array(tower(across, {**ramps, 'path': ramps['worn']}))
    hill = rounded(np.array(aired(picture_of(hill[round(hill.shape[0] * SLOPE):]), air, 0.12, 0.42)))
    out = np.zeros((rise + hill.shape[0], across, 4), np.uint8)
    out[rise:] = hill
    left = (across - tower_width) // 2
    solid = terrace[..., 3] > 0
    out[:terrace.shape[0], left:left + tower_width][solid] = terrace[solid]

    return picture_of(out)


def rounded(hill):
    """The painted hilltop, cut off level under its terrace, falling away to both sides of ours."""
    away = np.abs(np.arange(hill.shape[1]) - hill.shape[1] / 2)
    for row, reach in enumerate(BROW):
        hill[row, away > reach + (row * 7) % 3] = 0

    return hill
