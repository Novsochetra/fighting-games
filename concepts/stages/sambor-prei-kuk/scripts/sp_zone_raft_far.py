"""The far bank over the widest water, less even than the painting's repeat: some of its domed towers
taken down into the mist they stand in, the rest left in groups, and low hills breaking the line.
Called by sp_layers_west_raft.py (`raft_far`).
"""
import numpy as np

from sp_layers_west_kit import image, rgba

HILL = np.array((168.0, 192.0, 192.0))
# the olive wood starts on this row of the strip, its mist and towers over it
WOOD = 21
# the towers of the repeated painting, by their middles; those taken down are painted over with mist
# from beside them, so the rest stand in a pair, a pair and three
TOWERS = [17, 55, 91, 142, 167, 201, 237, 285, 327, 367, 402, 454, 479, 512, 550]
TAKEN = [91, 142, 167, 201, 327, 367, 402, 550]
# (middle, half width, rise over the mist's top) of the hills behind, low humps shouldering one another, so
# their line across the sky is never level
HILLS = [(96, 60, 6), (148, 44, 10), (190, 36, 5), (330, 50, 7), (378, 46, 13), (424, 40, 9), (468, 34, 5), (560, 40, 7)]
MIST_TOP = 9
# clear rows laid over the strip for them: it was cut at its towers' tops
AIR_ROWS = 16


def taken_down(values, middle):
    for shift in (-20, 20, -24, 24):
        source = middle + shift
        if min(abs(source - tower) for tower in TOWERS) > 13 and 8 <= source < values.shape[1] - 8:
            values[:WOOD, middle - 8:middle + 8] = values[:WOOD, source - 8:source + 8]
            return


def crest(width, seed=6):
    # how far the hills stand over the mist at each column, with the wood along their backs a pixel or two proud
    columns, rng = np.arange(width), np.random.default_rng(seed)
    high = np.zeros(width)
    for middle, half, rise in HILLS:
        share = np.clip(1 - ((columns - middle) / half) ** 2, 0, None)
        high = np.maximum(high, rise * share ** 0.8)

    wood, x = np.zeros(width), 0
    while x < width:
        wide, tall = int(rng.integers(4, 10)), rng.uniform(0.2, 2.4)
        across = (np.arange(wide) + 0.5) / wide * 2 - 1
        wood[x:x + wide] = (tall * np.sqrt(1 - across ** 2))[: width - x]
        x += wide

    return np.where(high > 0.8, high + wood, 0)


def hills(values):
    over = np.pad(values, ((AIR_ROWS, 0), (0, 0), (0, 0)))
    high, top = crest(values.shape[1]), MIST_TOP + AIR_ROWS
    for x, rise in enumerate(high):
        for y in range(top - round(rise), top + 2):
            if rise and over[y, x, 3] == 0:
                # the haze thickens down the slope, and the crest's sunlit side is a shade paler
                lit = 1.04 if y == top - round(rise) and x and high[x - 1] < rise else 1
                over[y, x] = (*np.minimum(255, HILL * (1 + (y - top) * 0.004) * lit), 255)

    return over


def varied(trees):
    values = rgba(trees)
    for middle in TAKEN:
        taken_down(values, middle)

    return image(hills(values))
