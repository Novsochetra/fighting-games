"""The False Naga's painted poses made small, plainly: every pixel of the sheet is one square cell of the
painting and takes a colour the painter put in it. Nothing is drawn, mended or averaged here.

A cell goes to what fills most of it: first to a kind (its orange light, its dark line, bone or metal),
then to the tone of that kind that is nearest to all of them in the cell. Its light is thin and is its life,
so it wins a near tie (`EAGER`).
"""
import numpy as np
from PIL import Image

from np_art import MISSION, grown, labelled
from np_settle import eyes

PAINTINGS = MISSION / 'chatgpt/rework'
RIM_BLUE = 0.72
RIM_WIDE = 3
CRUMB = 5
LIGHT, LINE, BONE, METAL = KINDS = range(4)
# how much more than its share of a cell a kind counts
EAGER = np.array([1.35, 1.0, 1.0, 1.0])


def opened(name):
    """The painting and where the snake is on it, with no pink left in its outline."""
    rgb = np.asarray(Image.open(PAINTINGS / f'{name}.png').convert('RGB')).astype(int).copy()
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    solid = ~((red > green + 60) & (blue > green + 45))
    pinkish = (red > green + 14) & (blue > green + 22) & (blue > red * RIM_BLUE)
    rim = solid & pinkish & grown(~solid, RIM_WIDE)
    rgb[rim] = np.minimum(np.minimum(red, green), blue)[rim][:, None]

    return rgb, solid


def figures(solid, by_rows=False):
    """Each figure on a painting alone, as (its box, where it is): left to right, or from the top down."""
    small = solid[::2, ::2]
    labels, count = labelled(grown(small, 2))
    found = []
    for label in range(1, count + 1):
        near = labels == label
        rows, columns = np.nonzero(near & small)
        if len(rows) > 2000:
            box = (columns.min() * 2, rows.min() * 2, columns.max() * 2 + 2, rows.max() * 2 + 2)
            found.append((box, np.kron(near, np.ones((2, 2), bool))[:solid.shape[0], :solid.shape[1]] & solid))

    return sorted(found, key=lambda figure: figure[0][by_rows])


def kinds_of(colours):
    red, green, blue = np.asarray(colours, int).T
    light = (red > 150) & (red > blue + 90) & (red > green + 50)
    line = np.maximum(np.maximum(red, green), blue) < 34
    bone = (red > blue + 12) & (red > 105)

    return np.select([light, line, bone], [LIGHT, LINE, BONE], METAL)


def shares(cuts, length):
    """How much of each pixel lies in each cell, a row a cell."""
    at = np.arange(length)

    return np.array([np.clip(np.minimum(at + 1, end) - np.maximum(at, start), 0, 1) for start, end in zip(cuts, cuts[1:])])


def read(index, colours, step, start, crumb=CRUMB):
    """`index` holds a colour's number from 1 for each pixel of a painting, 0 where it is clear. What hangs on
    nothing and has fewer pixels than `crumb` goes."""
    across, down = (
        shares(np.arange(first, length + step, step), length) for first, length in zip(start, index.shape[::-1])
    )
    worn = np.unique(index[index > 0])
    held = np.stack([down @ (index == colour) @ across.T for colour in worn])

    kinds, seen = kinds_of(colours)[worn - 1], eyes(colours)[worn - 1]
    of_kind = np.stack([held[kinds == kind].sum(0) for kind in KINDS])
    winner = (of_kind * EAGER[:, None, None]).argmax(0)
    out = np.zeros(winner.shape, int)
    for kind in set(kinds):
        mine = kinds == kind
        apart = np.linalg.norm(seen[mine][:, None] - seen[mine][None], axis=2)
        far = np.where(held[mine] > 0, np.tensordot(apart, held[mine], 1), np.inf)
        out = np.where(winner == kind, worn[mine][far.argmin(0)], out)

    out[held.sum(0) < 0.5 * step * step] = 0

    return without_crumbs(out, crumb)


def without_crumbs(index, crumb):
    pieces, _ = labelled(index > 0)

    return np.where(np.bincount(pieces.ravel())[pieces] < crumb, 0, index)


def start_of(across, down, cell):
    """The first cell's corner on a cut-out, so that a cell begins at this spot of it."""
    return (across % cell) - cell, (down % cell) - cell
