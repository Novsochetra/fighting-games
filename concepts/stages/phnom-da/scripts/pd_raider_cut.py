"""A raider's poses, cut from a picture of six and shrunk to the size the other raiders are drawn at.

Pixelize keeps a picture's own pixels, and these are finer than the game's by a part (1.5 to 1.9):
cut to a width, a line one pixel thick is there in one place and gone in the next. So a pose is
shrunk here with its lines kept: what lies inside its outline decides which pixels are its body, a
crease that crosses a pixel wins it, and the outline is laid round the body again, one pixel, whole.
"""
import numpy as np
from PIL import Image

from pd_art import cleared, grown, labelled
from pd_raider_inks import OUTLINE

# the pictures' own outline is this many of their pixels thick, and none of it lighter than this
RIM = 3
OUTLINE_LIGHT = 28
# no ink here
CLEAR = -1
# figures are told apart on every fourth pixel, which is quick and still finds the clear between two
GRAIN = 4
SMALLEST = 2000
# rows kept under the floor line, for a weapon that hangs lower than the feet
BELOW = 40


def inside_outline(figure):
    """What the outline goes round: a thin pole keeps all of its light, which cutting the edge
    away by its width would break."""
    solid = figure[..., 3] > 0
    light = figure[..., :3] @ np.array([0.299, 0.587, 0.114])

    return solid & ~(grown(~solid, RIM + 1) & (light < OUTLINE_LIGHT))


def overlap(one, other):
    """How much of the narrower of two runs of columns lies over the other."""
    shared = min(one[1], other[1]) - max(one[0], other[0])

    return shared / min(one[1] - one[0], other[1] - other[0])


def figures_of(solid):
    """Which figure each pixel belongs to: a weapon on the floor goes with the body over it."""
    coarse = solid[::GRAIN, ::GRAIN]
    labels, count = labelled(coarse)
    groups = []
    for label in range(1, count + 1):
        columns = np.nonzero((labels == label).any(0))[0]
        run = (columns.min(), columns.max() + 1)
        home = next((group for group in groups if overlap(group['run'], run) > 0.6), None)
        if home:
            home['labels'].append(label)
            home['run'] = (min(home['run'][0], run[0]), max(home['run'][1], run[1]))
        else:
            groups.append({'run': run, 'labels': [label]})

    groups.sort(key=lambda group: group['run'][0])
    whole = np.repeat(np.repeat(labels, GRAIN, 0), GRAIN, 1)[: solid.shape[0], : solid.shape[1]]

    return [np.isin(whole, group['labels']) & solid for group in groups]


def poses(path):
    """The figures of a picture, left to right, each on the whole picture's canvas with nothing but
    itself on it, so a pose is placed by the picture's own rows and columns."""
    picture = np.asarray(cleared(Image.open(path)))
    found = []
    for mine in figures_of(picture[..., 3] > 0):
        if mine.sum() < SMALLEST:
            continue

        only = picture.copy()
        only[~mine] = 0
        found.append(only)

    return found


def lengthened(figure, start, end, by):
    """What lies right of column `end` moves out by `by`, and the shaft from `start` to `end` runs on
    into the gap: a pole pushed forward through the hands."""
    out = figure.copy()
    out[:, end + by :] = figure[:, end : figure.shape[1] - by]
    shaft = figure[:, start:end]
    out[:, end : end + by] = np.tile(shaft, (1, by // shaft.shape[1] + 1, 1))[:, :by]

    return out


def cell_ink(tones, inks, crease):
    """A pixel's ink: the one most of it has, or its darkest if a crease runs across it."""
    counts = np.bincount(tones, minlength=len(inks.dark))
    if counts[inks.dark].sum() >= crease * counts.sum():
        return np.where(inks.dark, counts, -1).argmax()

    return (counts * inks.loud).argmax()


def edges(figure):
    """Its left, top, right and bottom edges on the canvas."""
    rows, columns = np.nonzero(figure[..., 3])

    return columns.min(), rows.min(), columns.max() + 1, rows.max() + 1


def turned(figure, degrees):
    """The figure turned round its own middle, before it is shrunk, so no pixel is smeared."""
    if not degrees:
        return figure

    left, top, right, bottom = edges(figure)
    middle = ((left + right) / 2, (top + bottom) / 2)

    return np.asarray(Image.fromarray(figure).rotate(degrees, Image.NEAREST, center=middle))


def shrunk(figure, spot, step, inks, crease=0.42, cover=0.5):
    """The figure with every `step` pixels made one, as a grid of its raider's inks, CLEAR where
    nothing is; with it, where in the grid the canvas's `spot` (x, floor) lies. A sole's outline
    lies under the floor line, and no outline is on the grid yet."""
    left, top, right, _ = edges(figure)
    ahead, up = int(np.ceil((spot[0] - left) / step)) + 1, int(np.ceil((spot[1] - top) / step)) + 1
    wide, below = ahead + int(np.ceil((right - spot[0]) / step)) + 1, BELOW
    index = inks.of(figure[:, left:right, :3])
    grid = np.full((up + below, wide), CLEAR)

    body = inside_outline(figure)
    for y in range(up + below):
        foot = spot[1] - RIM + (y - up + 1) * step
        band = slice(max(round(foot - step), 0), max(round(foot), 0))
        for x in range(wide):
            edge = spot[0] + (x - ahead) * step
            run = slice(max(round(edge), left), min(max(round(edge + step), left), right))
            inside = body[band, run]
            if inside.sum() >= cover * step * step:
                tones = index[band, slice(run.start - left, run.stop - left)][inside]
                grid[y, x] = cell_ink(tones, inks, crease)

    return grid, (ahead, up)


def painted(grid, inks):
    """The grid in its colours, with one dark pixel round everything, outside it; corners are left
    open as the other raiders' are. A pixel wider and higher on every side than the grid."""
    pad = np.pad(grid, 1, constant_values=CLEAR)
    solid = pad != CLEAR
    beside = np.zeros_like(solid)
    beside[1:] |= solid[:-1]
    beside[:-1] |= solid[1:]
    beside[:, 1:] |= solid[:, :-1]
    beside[:, :-1] |= solid[:, 1:]

    out = np.zeros((*pad.shape, 4), np.uint8)
    out[solid] = np.column_stack([inks.colours[pad[solid]], np.full(solid.sum(), 255)])
    out[beside & ~solid] = (*OUTLINE, 255)

    return Image.fromarray(out)
