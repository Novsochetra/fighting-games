"""The fallen tree as the deck it becomes: its walk line straight and level, its torn roots on the near bank."""
import random

import numpy as np

from sp_topples_bits import hung
from sp_topples_shape import picture, values

# rows over the walk line, for its roots
ABOVE = 16


def paste(canvas, image, left, top):
    source = values(image)
    height, width = source.shape[:2]
    solid = source[..., 3] > 0
    canvas[top:top + height, left:left + width][solid] = source[solid]


def undersides(array, x):
    solid = np.nonzero(array[:, x, 3])[0]

    return int(solid[-1]) + 1 if len(solid) else None


def tree_deck(trunk, length, roots, walk_row):
    """the trunk across the gully, its torn roots on the near bank, a little moss under it"""
    pad = max(roots, trunk.width - roots - length) + 1
    height = ABOVE + trunk.height + 14
    canvas = np.zeros((height, length + 2 * pad, 4), np.uint8)
    paste(canvas, trunk, pad - roots, ABOVE - walk_row)

    chance = random.Random(6)
    for x in range(pad + 14, pad + length - 10, 21):
        at = x + chance.randint(-5, 5)
        under = undersides(canvas, at)
        if under:
            hung(canvas, at, under - 1, chance.randint(5, 13), chance.random())

    return picture(canvas), ABOVE
