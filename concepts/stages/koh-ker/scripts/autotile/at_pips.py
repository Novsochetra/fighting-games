"""Fills that do not stud a wall (quality round 2, fixes 10 and 15):

- `unpipped`: the joint crossing in a fill's corner (where the painting set a round pip) laid in
  the joint's own colour, on three fills in four, so a pip shows at about one crossing in four;
- `blotched`: the summit's grey corner blotches kept on none, one or two corners of a block, not
  all four on every block.
"""
import random

import numpy as np

from at_match import plained

CELL, HALF = 16, 8
# how many of a summit block's corners keep their blotch, fill by fill
CORNERS_KEPT = (0, 1, 2, 0, 1, 2, 1, 0)


def unpipped(cell):
    out = cell.copy()
    joint = cell[CELL - 1, HALF].copy()
    for y, x in ((CELL - 1, CELL - 1), (CELL - 1, CELL - 2), (CELL - 2, CELL - 1)):
        out[y, x] = joint

    return out


def pips_thinned(parts):
    out = dict(parts)
    for name in ('c', 'c2'):
        if name in parts:
            out[name] = [cell if i % 4 == 0 else unpipped(cell) for i, cell in enumerate(parts[name])]

    return out


def blotched(cell, kept, chooser):
    # the plain stone, with the painted stone given back in `kept` of its four corner quarters
    out = plained(cell)
    for row, column in chooser.sample([(0, 0), (0, 1), (1, 0), (1, 1)], kept):
        ys, xs = slice(row * HALF, (row + 1) * HALF), slice(column * HALF, (column + 1) * HALF)
        out[ys, xs] = cell[ys, xs]
    out[CELL - 1] = cell[CELL - 1]
    out[:, CELL - 1] = cell[:, CELL - 1]

    return out


def blotches_varied(parts, seed=13):
    chooser = random.Random(seed)
    fills = [blotched(cell, kept, chooser) for cell, kept in zip(parts['c'], CORNERS_KEPT)]

    return {**parts, 'c': fills}
