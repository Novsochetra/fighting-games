"""Finds every stone of ChatGPT's plain wall `wall-face-2` and lifts it out whole, round corners, chips and cracks and all,
so that a wall is laid out of whole stones and none is sliced."""
from functools import cache

import numpy as np

from pk_wall_painted_cut import FACE, LUMA, painting

# the wall's first column is its last one too; so much of it stands twice, or the stones on that edge would be halves
AROUND, AGAIN = 383, 72
# darker than this is a joint; a stone is at least so many pixels
JOINT, LEAST, SHRED = 42, 40, 60
STEPS = ((0, 1), (0, -1), (1, 0), (-1, 0))


@cache
def wall():
    art = painting(FACE)[:, :AROUND]

    return np.concatenate([art, art[:, :AGAIN]], 1)


def moved(art, step):
    return np.roll(art, step, (0, 1))


def is_moss(art):
    return (art[..., 1] > 0.66 * art[..., 0]) & (art[..., 2] < 0.46 * art[..., 1]) & (art @ LUMA > 40)


def spread(numbers, rounds):
    """Each number goes on into the pixels beside it that have none."""
    out = numbers.copy()
    for _ in range(rounds):
        before = out.copy()
        for step in STEPS:
            found = (out == 0) & (moved(before, step) > 0)
            out[found] = moved(before, step)[found]

    return out


def parts(mask):
    """A number for everything that hangs together."""
    padded = np.pad(mask, 1)
    out = np.where(padded, np.arange(1, padded.size + 1).reshape(padded.shape), 0)
    while True:
        best = np.max([out, *[moved(out, step) for step in STEPS]], 0) * padded
        if (best == out).all():
            return out[1:-1, 1:-1]
        out = best


@cache
def stones():
    """Every stone's number, 0 in the joints, counted in rows from the top left. Those the painting's own edge slices have
    none."""
    art = wall()
    body = (art @ LUMA > JOINT) & ~is_moss(art)
    # two stones that touch in a single pixel are two
    thick = body & (moved(body, (0, 1)) | moved(body, (0, -1))) & (moved(body, (1, 0)) | moved(body, (-1, 0)))
    found = parts(thick)
    edge = np.concatenate([found[0], found[-1], found[:, 0], found[:, -1]])
    names, counts = np.unique(found[(found > 0) & ~np.isin(found, edge)], return_counts=True)
    firsts = []
    for name in names[counts > LEAST]:
        rows, columns = np.nonzero(found == name)
        if columns.min() < AROUND:
            firsts.append((rows.min(), columns.min(), name))

    out = np.zeros_like(found)
    for number, (_row, _column, name) in enumerate(sorted(firsts), 1):
        out[found == name] = number

    return out


@cache
def owned():
    """Every pixel's stone: its cracks and the dark round it are its own."""
    return spread(stones(), 40)


def grown(mask, by):
    for axis in (0, 1):
        mask = np.any([np.roll(mask, step, axis) for step in range(-by, by + 1)], 0)

    return mask


def closed_in(mask):
    """A mask with its holes."""
    outside = parts(np.pad(~mask, 1, constant_values=True))

    return (outside != outside[0, 0])[1:-1, 1:-1]


@cache
def outline(number):
    """The box a stone lies in, and the stone in it with its holes and its cracks, and its moss if it has more than a shred."""
    own = stones() == number
    rows, columns = np.nonzero(own)
    box = (slice(rows.min(), rows.max() + 1), slice(columns.min(), columns.max() + 1))
    inner = np.pad(own[box], 4)
    # a crack that reaches the edge is no wider than four pixels
    shut = ~grown(~grown(inner, 2), 2)
    moss = (is_moss(wall()) & (owned() == number))[box]

    return box, closed_in(inner | shut)[4:-4, 4:-4] | (moss & (moss.sum() > SHRED))
