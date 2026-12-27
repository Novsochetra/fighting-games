"""The free ends of a coping. They are painted square, so each is cut along the worn corner of a stone of the plain wall."""
import numpy as np

from pk_wall_painted_cut import solid
from pk_wall_painted_edges import toned_as
from pk_wall_painted_pieces import SANDSTONE
from pk_wall_painted_tones import stone

# so much of a corner, no two in a row along the same stone: stones worn at their upper left, and at their lower left
BOX, ABOVE, BELOW = 5, (66, 69, 71), (44, 45, 52)
# the end by the hole faces the light that falls through it: how deep the light goes in, and how many tones up it brings it
DEEP, BRIGHTER = 3, 2


def worn(piece, corners, first=0):
    """`corners`: which of its corners stand free, 'TL', 'TR', 'BL', 'BR'. Its light edge ends before them."""
    out = piece.copy()
    for i, (upper, left) in enumerate(corners, first):
        turned = (slice(None, None, 1 if upper == 'T' else -1), slice(None, None, 1 if left == 'L' else -1))
        stones = ABOVE if upper == 'T' else BELOW
        shape = solid(stone(stones[i % len(stones)]))[turned[0]][:BOX, :BOX]
        corner = out[turned][:BOX, :BOX]
        corner[~shape] = 0
        rim = np.pad(shape, 1, constant_values=True)
        rim = shape & ~(rim[:-2, 1:-1] & rim[1:-1, :-2] & rim[:-2, :-2])
        corner[:] = toned_as(corner, rim, lambda tone: min(tone, 4 if upper == 'T' else 1), SANDSTONE)

    return out


def facing_the_light(on, box):
    """`box`: columns and rows of a sheet with the right end of a walk in it."""
    rows, columns = box
    part = on[rows, columns]
    air = np.pad(~solid(part), ((0, 0), (0, DEEP)), constant_values=True)
    near = np.any([air[:, step:step + part.shape[1]] for step in range(1, DEEP + 1)], 0) & solid(part)
    on[rows, columns] = toned_as(part, near, lambda tone: tone + BRIGHTER if tone else 1, SANDSTONE)

    return on
