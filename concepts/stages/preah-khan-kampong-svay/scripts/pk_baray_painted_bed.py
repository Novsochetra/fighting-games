"""The dry bed of the lake out of `baray-lake`: the far shore with the bed under it (`far-bed`), the nearer plates (`near-bed`) and
the shore of the last water (`shore`, laid by `pk_baray_painted_isle.py`). Each is cut along the cracks between the painted
plates, so no ruled line is seen where one ends.

    ~/flux3-env/bin/python pk_baray_painted_bed.py
"""
from functools import cache

import numpy as np

from pk_baray_painted_tones import graded, kept, whole
from pk_sheet import onto, palette_of
from pk_wall_painted_cut import LUMA, painting

LAKE, HIGH = 'baray-lake', 216
# rows of the painting: the first one of the far trees, the horizon, and the row its water begins on
TREES, HORIZON, WATER = 118, 126, 170
# between these rows the cracks run that the nearer plates begin at, and those round the last water
NEARER, ROUND = (133, 141), (143, 153)
# the last water: a crack goes down to it at both these columns, and between them the mud ends along cracks in these rows
SHORE, ENDS = (150, 170), (27, 356)
# a joint darker than so much of its plates is worth the way
CRACK = 0.8
# a crack may climb so many rows from one column to the next, and what a row costs it
STEEP, CLIMB = 3, 6
# and the front it leaves is no deeper than this
DEEP = 2
# how wide each is in the game, where it moves at 0.14 and at 0.4, and how much of it its colours are chosen from
FAR_WIDE, NEAR_WIDE = 610, 980
FAR_SEEN, NEAR_SEEN = 560, 768
COLOURS = 30

MUD = (('#f7bd78', '#efcb8c'), ('#eba354', '#d8ab66'), ('#e59b4d', '#cc9f5d'), ('#b5793f', '#a88050'), ('#8a5530', '#79573a'),
       ('#5f3820', '#55402b'), ('#9c8f60', '#aca47c'), ('#c6a26a', '#d3b980'), ('#fecd90', '#fecd90'))
# so much of the painting's own colour stays in the mud
OWN = 0.3
# far away the dust of the plain lies over it: so much of its colour at the horizon, none from this row on
DUST, DUSTY, CLEAR = (238, 206, 144), 0.45, 152


@cache
def bed():
    """The painting from its trees down to its water, in the ochre of this lake."""
    art = whole(painting(LAKE))[:WATER]
    out = graded(art, MUD, OWN)
    share = np.interp(np.arange(WATER), (HORIZON, CLEAR), (DUSTY, 0))
    share[:HORIZON] = 0
    out[..., :3] += (np.array(DUST, float) - out[..., :3]) * share[:, None, None]

    return out


def costs(rows, columns):
    first, past = rows
    light = painting(LAKE)[first:past, slice(*columns)] @ LUMA

    return np.maximum(light / np.median(light) - CRACK, 0) * 100 + np.linspace(0, 1, past - first)[:, None]


def cheapest(cost, start):
    """What each place costs from one row of the first column, and the step it was come by."""
    total, came = np.full(cost.shape, np.inf), np.zeros(cost.shape, int)
    total[start, 0] = cost[start, 0]
    for column in range(1, cost.shape[1]):
        before = np.pad(total[:, column - 1], STEEP, constant_values=np.inf)
        steps = np.stack([before[STEEP - step:len(before) - STEEP - step] + CLIMB * abs(step) for step in range(-STEEP, STEEP + 1)])
        came[:, column] = steps.argmin(0) - STEEP
        total[:, column] = steps.min(0) + cost[:, column]

    return total, came


@cache
def crack(rows, columns=(0, 384), ends=None):
    """The way along the painted cracks from column to column, a row for each; both ends meet, or lie on the row `ends`."""
    cost, best = costs(rows, columns), None
    high = len(cost)
    for start in range(high) if ends is None else (ends - rows[0],):
        total, came = cheapest(cost, start)
        last = range(max(start - STEEP, 0), min(start + STEEP + 1, high)) if ends is None else (start,)
        end = min(last, key=lambda row: total[row, -1])
        if best is None or total[end, -1] < best[0]:
            best = (total[end, -1], end, came)

    _, row, came = best
    way = np.zeros(cost.shape[1], int)
    for column in range(cost.shape[1] - 1, -1, -1):
        way[column] = row + rows[0]
        row -= came[row, column]

    return way


def shaded(way, columns):
    """The crack belongs to what lies over it, as its shade: its last dark row, column by column."""
    light = painting(LAKE)[:, slice(*columns)] @ LUMA
    out = way.copy()
    for column, row in enumerate(way):
        middle = np.median(light[row - 6:row + 6, column])
        while out[column] - row < DEEP and out[column] + 1 < WATER and light[out[column] + 1, column] < CRACK * middle:
            out[column] += 1

    return out


def far():
    out = np.zeros((HIGH, FAR_WIDE, 4))
    art = bed().copy()
    sky = np.abs(painting(LAKE)[:HORIZON] - (254, 205, 144)).max(-1) < 40
    art[:HORIZON][sky] = 0
    art[:TREES] = 0
    out[:WATER] = art[:, np.arange(FAR_WIDE) % art.shape[1]]

    return out


def near():
    out = np.zeros((HIGH, NEAR_WIDE, 4))
    art = bed().copy()
    art[np.arange(WATER)[:, None] < crack(NEARER)] = 0
    out[:WATER] = art[:, np.arange(NEAR_WIDE) % art.shape[1]]

    return out


def shore():
    """The last plates before the water, and the water's bay in them, whose broken edge has the dark crack for its shade."""
    art = bed().copy()
    rows = np.arange(WATER)[:, None]
    art[rows < crack(ROUND)] = 0
    art[:, slice(*ENDS)][rows > shaded(crack(SHORE, ENDS, WATER - 1), ENDS)] = 0

    return art


if __name__ == '__main__':
    for name, art, seen in (('far-bed', far(), FAR_SEEN), ('near-bed', near(), NEAR_SEEN)):
        kept(name, onto(art, palette_of([art[:, :seen]], COLOURS)))
