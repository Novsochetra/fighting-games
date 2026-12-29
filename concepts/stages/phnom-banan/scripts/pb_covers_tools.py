"""The ordered cover pictures on their own pixels, and how one is brought to the size of its box
without being resampled: whole columns and rows are taken out of its plain middle, and the parts that
are left are stacked again.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from pb_art import MISSION, painting, pieces
from pb_dress_day_tools import calm, specks
from pb_fit import folded

INK = (29, 22, 26, 255)

# the width that puts one drawn pixel on one pixel, and whether the sheet has two rows
SHEETS = {
    'covers-day': (543, False),
    'covers-cave': (543, False),
    'raider-boat': (540, False),
    'camp-things': (443, True),
    'hill-stones': (418, True),
}


@lru_cache(maxsize=None)
def things(sheet):
    width, rows = SHEETS[sheet]
    picture = painting(MISSION / 'chatgpt' / f'{sheet}.png', width=width)

    return tuple(pieces(picture, gap=4, smallest=80, rows=rows))


def thing(sheet, index):
    return things(sheet)[index].copy()


def without(picture, columns=(), rows=()):
    """The picture with the columns and rows of each (from, to) taken out."""
    values = np.asarray(picture)
    for axis, spans in ((0, rows), (1, columns)):
        gone = [at for low, high in spans for at in range(low, high)]
        values = np.delete(values, gone, axis=axis)

    return Image.fromarray(values)


def doubled(picture, rows=(), columns=()):
    """The picture with the named rows and columns painted twice, to make it that much longer."""
    values = np.asarray(picture)
    for axis, at in ((0, rows), (1, columns)):
        values = np.repeat(values, [2 if index in at else 1 for index in range(values.shape[axis])],
                           axis=axis)

    return Image.fromarray(values)


def placed(size, *layers):
    """A canvas of `size` with each (picture, x, y) laid on it in turn."""
    out = Image.new('RGBA', size)
    for picture, x, y in layers:
        left, top = max(0, -x), max(0, -y)
        out.alpha_composite(picture, (max(0, x), max(0, y)), (left, top))

    return out


def masked(picture, keep):
    """Only the pixels `keep(x, y)` holds for."""
    values = np.asarray(picture).copy()
    height, width = values.shape[:2]
    held = np.array([[keep(x, y) for x in range(width)] for y in range(height)])
    values[~held] = 0

    return Image.fromarray(values)


def shaped(picture, keep):
    """`masked`, with a dark line round what is left."""
    return lined(masked(picture, keep))


def lined(picture, ink=INK):
    """The outermost painted pixels turned to ink, where they are not dark already."""
    values = np.asarray(picture).copy()
    solid = np.pad(values[..., 3] > 0, 1)
    inner = solid[:-2, 1:-1] & solid[2:, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:]
    light = values[..., :3] @ np.array([0.3, 0.59, 0.11]) > 70
    values[solid[1:-1, 1:-1] & ~inner & light] = ink

    return Image.fromarray(values)


def settled(picture):
    """Sixteen colours, no plum or emerald, no loose specks; the canvas stays as it is."""
    return folded(specks(calm(picture), 3), 16)
