"""Holes in a crown through which the bright sky looks like sparks: each takes the next painted pixel left of it."""
import numpy as np

from pk_wall_painted_cut import solid
from pk_wall_painted_stones import moved

SIDES = ((1, 0), (-1, 0), (0, 1), (0, -1))


def open_from_above(clear):
    """What of it a line of free pixels leads to from the first row."""
    out = np.zeros_like(clear)
    out[0] = clear[0]
    while True:
        grown = clear & np.any([out, *[moved(out, side) for side in SIDES]], 0)
        if (grown == out).all():
            return out

        out = grown


def filled(layer, first, past):
    """The holes between these columns."""
    clear = ~solid(layer)
    holes = clear & ~open_from_above(clear)
    for row, column in zip(*np.nonzero(holes[:, first:past])):
        layer[row, first + column] = layer[row, first + column - 1]

    return layer
