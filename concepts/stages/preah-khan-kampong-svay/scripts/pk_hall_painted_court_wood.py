"""The flooded wood far behind the Fallen Galleries, and the stretch where the row of pillars before it has fallen."""
import numpy as np

from pk_hall_painted_open_sky import FAR, SCENE, open_sky
from pk_hall_painted_sky import between
from pk_wall_painted_cut import LUMA, lay_on, painting

HIGH = 216
# so many rows higher than painted: the two paintings then have the same row of pillars on the same rows
UP = {SCENE: 14, FAR: 23}
# rows of the game: the first tree, the pillars' roof, the shore, the first row that shows less of `gal-scene`
TREES, ROOF, SHORE = 76, 90, 113

# in `gal-far` a tall tree is less red than the first, the wood from that row on than the second
RED, WOOD_FROM = (84, 104), 81

# the row has fallen between these columns: there the low sun stands over the wood. Which columns of `gal-far` the wood is
# from, its first column here, and how many rows lower it stands: at the right, behind the tower's side, it stands higher, or the
# bare sky would end there at the row like a door
GAP, WOOD_FOOT = (208, 298), 96
WOOD = [((304, 330), 272, 8), ((302, 328), 262, 13), ((176, 208), 208, 17), ((127, 141), 240, 17), ((265, 277), 254, 17),
        ((278, 301), 266, 17)]
# before it the dark trees by the shore: the box, how red they are at most, the first column and row here
NEAR, NEAR_RED, NEAR_AT = (293, 109, 374, 114), 91, (208, 108)
SUNLIT = (1.1, 1.04, 0.86)
# on either side it ends with a pillar, its roof a stone short, and more of them at the right, where a tree stands over it: from
# which row on, the last column left and the first right
ENDS = [(TREES, 207, 284), (ROOF, 208, 296), (92, 208, 294), (94, 210, 291), (97, 209, 289), (110, 211, 285)]
# light to colour, for a tree
TREE = ((47, 64), (115, 74, 50), (145, 89, 57))


def raised(name, art):
    """A painting at the game's rows; below its last row the water goes on turned over."""
    return art[np.pad(np.arange(UP[name], HIGH), (0, UP[name]), 'reflect')]


def ramped(art, ramp):
    (low, high), dark, pale = ramp

    return between(dark, pale, np.clip((art @ LUMA - low) / (high - low), -0.25, 1.1))


def trees(name, art):
    """Where a tree or the wood stands before the open sky: less red than half way from it to the sky of that row."""
    rows = np.arange(HIGH)[:, None]
    if name == SCENE:
        reds = (open_sky(rows[:, 0] + UP[SCENE])[:, :1] + 145) / 2
    else:
        reds = np.where(rows < WOOD_FROM, *RED[:2])

    return (rows >= ROOF) | ((rows >= TREES) & (art[..., 0] < reds))


def wood(plain, columns, lower):
    """A part of the wood of `gal-far`, so many rows lower than it is painted, and its first row."""
    rows = slice(TREES, min(SHORE - lower, WOOD_FOOT))
    part = np.dstack([ramped(plain[rows, slice(*columns)], TREE) * SUNLIT, trees(FAR, plain)[rows, slice(*columns)] * 255.0])

    return part, TREES + lower


def gap(out, plain):
    """Where the row has fallen."""
    whole = out.copy()
    out[:SHORE, slice(*GAP)] = 0
    for columns, first, lower in WOOD:
        part, row = wood(plain, columns, lower)
        lay_on(out, part, first, row)
    for (row, left, right), below in zip(ENDS, [*[end[0] for end in ENDS[1:]], SHORE]):
        for ends in (slice(GAP[0], left + 1), slice(right, GAP[1])):
            lay_on(out, whole[row:below, ends], ends.start, row)
    x0, y0, x1, y1 = NEAR
    near = painting(FAR)[y0:y1, x0:x1]

    return lay_on(out, np.dstack([ramped(near, TREE), (near[..., 0] < NEAR_RED) * 255.0]), *NEAR_AT)
