"""The finish of a drawn frame of her: no crumbs of dark in a lock, no sky through her hair close to her head,
no single pixels on her edge, and her line all round."""
from functools import reduce

import numpy as np
from scipy.ndimage import binary_closing, grey_dilation, label, maximum_filter

from bm_ap_inks import CLEAR, HAIR_INKS, LINE

# a seam of so few dark pixels is no line but a row of dots
CRUMBS = 5
# and over the whole frame a stub so short, with no other beside it, reads as a mark on her and not as hair
STUBS = 9
# a gap with fewer pixels than this is no gap but a hole
GAPS = 26


def unbroken(layer, deepest=HAIR_INKS[1], fewest=CRUMBS):
    """A broad lock without the crumbs of its seams: where two of its locks nearly touch, the dark between them
    shows only here and there. What is left of a seam is one line, and the crumbs take the ink beside them."""
    dark = (layer != CLEAR) & (layer <= deepest)
    pieces, _ = label(dark, np.ones((3, 3)))
    crumbs = dark & (np.bincount(pieces.ravel())[pieces] < fewest)

    return np.where(crumbs, grey_dilation(np.where(layer <= HAIR_INKS[3], layer, HAIR_INKS[1]), (3, 3)), layer)


def swept(grid):
    """The whole frame without the crumbs left where one broad lock lies over the line of another. What touches her
    face, her flower or the clear is drawn so, and stays."""
    others = maximum_filter((grid == CLEAR) | (grid > HAIR_INKS[-1]), 3)
    hair = np.where(grid <= HAIR_INKS[-1], grid, HAIR_INKS[-1])
    clean = unbroken(unbroken(hair, LINE, STUBS), HAIR_INKS[1], STUBS)

    return np.where(others, grid, clean)


def pinholes(solid):
    """Every gap of a few pixels that is closed all round."""
    labels, _ = label(~solid)

    return ~solid & (np.bincount(labels.ravel())[labels] < GAPS)


def joined(grid, middle):
    """The dark of her hair fills what is open between two locks close to her head, less the further
    out: no sky shows through there, and none through a gap of a few pixels anywhere."""
    solid = grid != CLEAR
    dark = pinholes(solid)
    y, x = np.ogrid[: grid.shape[0], : grid.shape[1]]
    # her head reaches further behind the middle of her face than before it
    away = np.hypot(x - middle[0] + 7, y - middle[1] + 4)
    for gap, near in ((3, 28), (2, 32), (1, 36)):
        disc = np.hypot(*np.ogrid[-gap : gap + 1, -gap : gap + 1]) <= gap + 0.3
        dark |= binary_closing(solid, disc) & (away < near)

    return np.where(dark & ~solid, HAIR_INKS[1], grid)


def smoothed(grid):
    """Without the single pixels that stand on an edge: each would flicker as the edge moves. A pixel
    that a thin line goes on from stays."""
    burrs = np.zeros(grid.shape, bool)
    for turns in range(4):
        solid = np.rot90(np.pad(grid != CLEAR, 1), turns)
        rows = [solid[1 + down : len(solid) - 1 + down] for down in (-1, 0, 1)]
        whole = reduce(np.logical_and, (rows[2][:, side : side - 2 or None] for side in range(3)))
        beside_it = rows[1][:, :-2] | rows[1][:, 2:]
        above = reduce(np.logical_or, (rows[0][:, side : side - 2 or None] for side in range(3)))
        burrs |= np.rot90(whole & rows[1][:, 1:-1] & ~beside_it & ~above, -turns)

    return np.where(burrs, CLEAR, grid)


def outlined(grid):
    """What touches the clear is her line: the shape does not grow by it."""
    grid = smoothed(grid)
    grid = np.where(pinholes(grid != CLEAR), HAIR_INKS[1], grid)
    solid = np.pad(grid != CLEAR, 1)
    held = solid[:-2, 1:-1] & solid[2:, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:]

    return np.where((grid != CLEAR) & ~held, LINE, grid)
