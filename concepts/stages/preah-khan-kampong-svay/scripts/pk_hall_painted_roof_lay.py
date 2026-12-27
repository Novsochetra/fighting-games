"""Lays the stones of `pk_hall_painted_roof_stones.py` side by side and on each other, each whole, with its dark joint round it,
and the last sun on what lies in the open."""
import numpy as np

from pk_hall_painted_roof_stones import JOINT, picked, retoned
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_lay import SIDES, jointed, near_both
from pk_wall_painted_stones import moved

# the light edge goes so many rows down a worn corner
BEND = 2


def crowned(piece):
    """What lies in the open: the last sun is one thin line along its upper edge, down to the bend of its corners."""
    over = np.pad(~solid(piece), ((1, 0), (0, 0)), constant_values=True)[:-1] & solid(piece)
    over[BEND:] = False

    return retoned(piece, over, lambda _tone: 5)


def shaded(piece, most=3):
    """What lies under another stone has no sun on it."""
    return retoned(piece, solid(piece), lambda tone: min(tone, most))


def in_a_row(left, row, stones, joint=1):
    """`stones`: (name, kind), and how many columns wider and rows higher, side by side with a joint of so much between
    them. Gives what `laid` takes."""
    out = []
    for name, kind, *longer in stones:
        out.append((name, kind, left, row, *longer))
        left += picked(name, kind, *longer).shape[1] + joint

    return out


def over(on, piece, column, row):
    """A stone that lies before others has its joint round it."""
    ring = np.pad(solid(piece), 1)
    ring = np.any([ring, *[moved(ring, step) for step in SIDES]], 0)
    x, y = max(1 - column, 0), max(1 - row, 0)
    part = on[row - 1 + y:row - 1 + len(ring), column - 1 + x:column - 1 + ring.shape[1]]
    part[ring[y:, x:][:part.shape[0], :part.shape[1]]] = 0

    return lay_on(on, piece, column, row)


def laid(size, stones, finish=crowned, under=None):
    """`stones`: (name, kind, column, row), and how many columns wider and rows higher, the hindmost first; `under`: what is
    laid already."""
    on = np.zeros((*size[::-1], 4)) if under is None else under.copy()
    for name, kind, column, row, *longer in stones:
        over(on, finish(picked(name, kind, *longer)), column, row)

    return on


def closed(on, walks=()):
    """The dark between the stones. `walks`: (row, first column, past the last) of what is walked on: a joint is shut there, and
    has its notch of sky only over it."""
    out = jointed(on, JOINT)
    for row, first, past in walks:
        gap = near_both(solid(out))[row, first:past]
        out[row, first:past][gap] = (*JOINT[1], 255)
        holes = first + np.flatnonzero(~solid(out)[row, first:past])
        if len(holes):
            raise SystemExit(f'holes in the walk of row {row}: columns {holes}')

    return out


def between(there, axis):
    """What has a stone before it and after it on its line."""
    after = np.logical_or.accumulate(there, axis)
    before = np.flip(np.logical_or.accumulate(np.flip(there, axis), axis), axis)

    return after & before


def without_slits(piece, axes=(0,)):
    """No far water is seen between a stone and what it lies on."""
    there, out = solid(piece), piece.copy()
    slits = ~there & np.all([between(there, axis) for axis in axes], 0)
    out[slits] = (*JOINT[0], 255)

    return out
