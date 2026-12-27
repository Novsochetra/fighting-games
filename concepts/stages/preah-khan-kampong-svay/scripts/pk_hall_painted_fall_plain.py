"""The stones of the plain wall `wall-face-2`, whose right end goes on in its left one and whose foot goes on in its head: each of
them whole, without the plants and the pale lichen that are painted on them."""
from functools import cache

import numpy as np

from pk_hall_painted_fall_stones import KIND, LIGHT, STONE, picture_of
from pk_wall_painted_cut import LUMA, painting
from pk_wall_painted_stones import closed_in, grown, is_moss, moved, parts

FACE = 'wall-face-2'
# the plain wall comes round again after so many rows and columns
ROUND_AGAIN = (216, 383)
# in it a joint is darker than this and a stone is no smaller; two of its stones touch on this row, between these columns
JOINT, LEAST, TOUCH = 42, 40, (slice(214, 216), slice(102, 150))
# how wide a plant is at the most, and how light the joint is that it leaves
WIDE_MOSS, MOSSY = 28, 12
# as much green to red is lichen, and it is no lighter than so much of its stone
LICHEN, PALE = 0.7, 1.12


@cache
def plain():
    """The plain wall, every stone whole though it goes over the painting's own edge."""
    art = painting(FACE)[:, :ROUND_AGAIN[1]]
    twice = np.tile(art, (2, 2, 1))
    body = (twice @ LUMA > JOINT) & ~is_moss(twice)
    body[TOUCH] = False
    thick = body & (moved(body, (0, 1)) | moved(body, (0, -1))) & (moved(body, (1, 0)) | moved(body, (-1, 0)))
    found, names = parts(thick), np.zeros(ROUND_AGAIN, int)
    for name in np.unique(found[found > 0]):
        rows, columns = np.nonzero(found == name)
        inside = rows.min() > 0 and columns.min() > 0 and rows.max() < len(twice) - 1 and columns.max() < twice.shape[1] - 1
        at = (rows % ROUND_AGAIN[0], columns % ROUND_AGAIN[1])
        if inside and len(rows) > LEAST and not names[at].any():
            names[at] = names.max() + 1

    moss = is_moss(art)
    hung = ~grown(~grown(moss, 2), 2)
    layer = without_moss(picture_of(art, spread_round(names), 12), hung)
    layer[TOUCH] = (MOSSY, 0, 0)

    return quieter(layer, art[..., 1] > LICHEN * art[..., 0])


def quieter(layer, pale):
    """Lichen is hardly lighter than its stone."""
    out, names = layer.copy(), layer[..., STONE]
    for name in np.unique(names[names > 0]):
        own = names == name
        out[own & pale, LIGHT] = np.minimum(out[own & pale, LIGHT], PALE * np.median(out[own, LIGHT]))

    return out


def without_moss(layer, moss):
    """No plant grows in the hall: where one hung over a stone the stone goes on, in the light of its next row that is free, and
    where it hung over a joint the joint does."""
    out, names = layer.copy(), layer[..., STONE]
    for row, column in zip(*np.nonzero(moss)):
        left, right = [names[row, (column + way * np.arange(1, WIDE_MOSS)) % names.shape[1]] for way in (-1, 1)]
        name = next((one for one in left if one > 0), 0)
        if name and name == next((one for one in right if one > 0), 0):
            below = (row + np.arange(1, WIDE_MOSS)) % len(names)
            free = [one for one in below if names[one, column] == name and not moss[one, column]]
            if free:
                out[row, column] = layer[free[0], column]
                continue
        out[row, column] = (MOSSY, *layer[row, column, KIND:])

    return out


def spread_round(names):
    """A stone with its own cracks and pits, also over the painting's edge."""
    twice = np.tile(names, (2, 2))
    for name in range(1, names.max() + 1):
        rows, columns = np.nonzero(twice == name)
        box = np.s_[rows.min():rows.max() + 1, columns.min():columns.max() + 1]
        if rows.max() - rows.min() < ROUND_AGAIN[0] - 9 and columns.max() - columns.min() < ROUND_AGAIN[1] - 9:
            body = np.pad(twice[box] == name, 3)
            shut = closed_in(body | ~grown(~grown(body, 1), 1))[3:-3, 3:-3]
            twice[box][shut & (twice[box] == 0)] = name

    return twice[:ROUND_AGAIN[0], :ROUND_AGAIN[1]]
