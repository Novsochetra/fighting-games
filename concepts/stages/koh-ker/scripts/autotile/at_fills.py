"""Fills and inner corners for a kit.

A block painted 3 x 3 has one middle cell, too few fills for a ground that must not repeat, so its
fills are made of quarters: each quarter of a fill comes from a cell whose same quarter lies inside
the block (the middle cell, and the inner quarters of the edge cells), so no outline or grass ever
lands in a fill.

In a cave or a step the inner corner is the stone diagonal to the hole: in every ring the painter
made, that stone is a plain fill stone, its corner meeting the wall's outline and the floor's grass
in the cells beside it, so the inner corners are fill stones, picked from the fills not used most.
"""
import random

from at_pieces import HALF

# for each quarter (rows, columns), the pieces whose same quarter lies inside the block
INNER = {
    (0, 0): ('c', 'r', 'b', 'br'),
    (0, 1): ('c', 'l', 'b', 'bl'),
    (1, 0): ('c', 'r', 't', 'tr'),
    (1, 1): ('c', 'l', 't', 'tl'),
}


def listed(parts, name):
    found = parts[name]

    return found if isinstance(found, list) else [found]


def quarter_pool(parts, quarter):
    return [cell for name in INNER[quarter] for cell in listed(parts, name)]


def shuffled_fills(parts, count, seed=17):
    chooser = random.Random(seed)
    pools = {quarter: quarter_pool(parts, quarter) for quarter in INNER}
    out = []
    for _ in range(count):
        cell = parts['c'][0].copy()
        for (row, column), pool in pools.items():
            source = chooser.choice(pool)
            ys, xs = slice(row * HALF, (row + 1) * HALF), slice(column * HALF, (column + 1) * HALF)
            cell[ys, xs] = source[ys, xs]
        out.append(cell)

    return out


def inner_corners(parts):
    fills = parts['c']
    picks = [fills[(len(fills) - 1 - i) % len(fills)] for i in range(4)]

    return dict(zip(('innerTL', 'innerTR', 'innerBL', 'innerBR'), picks))
