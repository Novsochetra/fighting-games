"""The water he lands at, before the wall: a part of the near water of `pk_baray_painted_water.py`, two rows lower (`baray/last-pool`),
with its own strokes of light (`baray/last-strokes`), and before it the tongue of mud that ends in it (`baray/last-feet`).

    ~/flux3-env/bin/python pk_baray_painted_last_pool.py
"""
import numpy as np

from pk_baray_painted_bank import OVER, TOP
from pk_baray_painted_bank_ends import FIRST_EAST, LAST, SURFACE, east
from pk_baray_painted_shallows import pool
from pk_baray_painted_tones import kept
from pk_baray_painted_water import HIGH, LAKE, POOL_ROW, SHINE, STROKES, moving, strokes, toned
from pk_wall_painted_cut import painting

# the first column of the near water that it has
TAKEN = 104


def still():
    """The near water, with its broken upper edge."""
    lower = SURFACE - POOL_ROW
    out = np.zeros((HIGH, LAST[1] - LAST[0], 4))
    out[lower:] = pool()[:-lower, TAKEN:TAKEN + LAST[1] - LAST[0]]

    return out


def light():
    """The strokes that lie in it whole, in their frames."""
    first = STROKES[0] + TAKEN
    art = toned(painting(LAKE)[POOL_ROW:HIGH, first:first + LAST[1] - LAST[0]], POOL_ROW, SHINE)
    number = strokes(art, POOL_ROW, 6)
    number[np.isin(number, number[:, [0, 1, -2, -1]])] = 0

    return moving(art, number)


def feet():
    out = east()[:, LAST[0] - OVER - FIRST_EAST:].copy()
    out[:SURFACE - TOP] = 0

    return out


if __name__ == '__main__':
    kept('last-pool', still())
    kept('last-strokes', light(), 20, rounds=0)
    kept('last-feet', feet())
