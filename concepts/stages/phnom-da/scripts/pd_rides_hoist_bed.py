"""The broken wall the terrace's flood stands behind as the hoist comes up: the shaft's own bricks, worn down course by
course to just under the water's line, so the flood lies brimming over the whole of it and runs down its face where it
is lowest. It hides the line the terraces' picture ends on."""
import numpy as np

from pd_rides_lip import mossed
from pd_rides_hoist_water import SHEETS
from pd_rides_matter import edges
from pd_rides_rope import dim_rope, guides

# rows over the line the terraces' picture ends on, of which the first few are only air; and under it
OVER, UNDER = 11, 61
COURSE = 5
WET = 0.66


def worn(width, seed):
    """The wall's first row in each column: whole bricks gone from it here and there, a course deep and two at most, and
    lowest where the water has found its way over."""
    rng = np.random.default_rng(seed)
    top = np.zeros(width, int)
    column = 0
    while column < width:
        long = int(rng.integers(7, 15))
        top[column : column + long] = 1 + int(rng.choice((0, 0, 1, 1, 2))) + int(rng.choice((0, 0, 0, COURSE - 2)))
        column += long
    for left, wide, _ in SHEETS:
        top[max(left - 1, 0) : left + wide + 1] = COURSE

    return top


def darkened(picture, top):
    """Its face stays wet under every place the water comes over, less the farther down."""
    rows = np.arange(len(picture))
    for left, wide, holds in SHEETS:
        for column in range(max(left - 2, 0), min(left + wide + 2, picture.shape[1])):
            down = np.clip((rows - top[column]) / (holds * 1.2), 0, 1)
            share = WET + (1 - WET) * np.round(down * 3) / 3
            picture[:, column, :3] = (picture[:, column, :3] * share[:, None]).astype(np.uint8)


def piled(shaft, laid):
    """The guide timbers and the weight's rope go on up before the wall, the timbers to their sawn ends over it."""
    first = shaft.over - OVER
    rope = dim_rope(192)
    for strip, across, top in ((rope, -76, COURSE), (guides(), -70, 0), (guides(), 58, 1)):
        left, wide = shaft.deck + across, strip.shape[1]
        rows = np.arange(top, len(laid))
        whole = strip[(first + rows - shaft.foot) % len(strip)]
        spot = laid[top:, left : left + wide]
        spot[whole[..., 3] > 0] = whole[whole[..., 3] > 0]
        if strip is not rope:
            solid = whole[0, :, 3] > 0
            spot[:2, solid, :3] = np.minimum(spot[4:5, solid, :3].astype(int) + np.array((58, 30))[:, None, None], 255)

    return laid


def broken_wall(shaft, picture, seed=33):
    laid = picture[shaft.over - OVER : shaft.over + UNDER].copy()
    top = worn(laid.shape[1], seed)
    kept = np.arange(len(laid))[:, None] >= top
    darkened(laid, top)
    lit = edges(kept)['over']
    laid[lit, :3] = np.minimum(laid[lit, :3].astype(int) + (58, 44, 30), 255)
    laid[~kept] = 0
    mossed(laid, kept, seed)

    return piled(shaft, laid)
