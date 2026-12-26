"""The small paintings of the False Naga (its drones, its shots, its shape in the deep) made small just as its
own sheet is (np_false_naga_cut.py): every pixel is one square cell of the painting and takes a colour the
painter put in it. Nothing is drawn, mended or averaged here.

    from np_false_naga_small import figures, small, strip
"""
import numpy as np
from PIL import Image

from np_art import grown, labelled
from np_false_naga_cut import opened, read, start_of
from np_painted_colours import painted_colours


def figures(name, near=2, least=400):
    """Each thing on a painting alone, row by row from the left, as (its picture, the corner of its box)."""
    rgb, solid = opened(name)
    labels, count = labelled(grown(solid[::2, ::2], near))
    found = []
    for label in range(1, count + 1):
        mine = np.kron(labels == label, np.ones((2, 2), bool)) & solid
        rows, columns = np.nonzero(mine)
        if len(rows) < least:
            continue

        box = (slice(rows.min(), rows.max() + 1), slice(columns.min(), columns.max() + 1))
        out = np.dstack([rgb, np.where(mine, 255, 0)]).astype(np.uint8)
        found.append((out[box], (int(columns.min()), int(rows.min()))))

    middle = rgb.shape[0] / 2

    return sorted(found, key=lambda one: (one[1][1] + one[0].shape[0] / 2 > middle, one[1][0]))


def small(found, step, colours, spots):
    """Every figure with a cell of `step` to a pixel, in `colours` of the painter's in all. `spots` are the
    points on the painting, one a figure, that fall in the middle of a cell: a pupil stays one dark pixel.
    Each comes back as (its pixels, the pixel its spot is in)."""
    palette = painted_colours([picture for picture, _ in found], colours)
    table = np.reshape(palette.getpalette()[:colours * 3], (-1, 3))
    out = []
    for (picture, corner), spot in zip(found, spots):
        inside = [at - edge - step / 2 for at, edge in zip(spot, corner)]
        start = start_of(*inside, step)
        near = np.asarray(Image.fromarray(picture).convert('RGB').quantize(palette=palette, dither=Image.Dither.NONE))
        index = read(np.where(picture[..., 3] > 0, near.astype(int) + 1, 0), table, step, start)
        pixels = np.zeros((*index.shape, 4), np.uint8)
        pixels[index > 0] = np.column_stack([table[index[index > 0] - 1], np.full((index > 0).sum(), 255)])
        out.append((pixels, tuple(round((part - first) / step) for part, first in zip(inside, start))))

    return out


def strip(cut, size, anchor, aside=None):
    """The figures side by side in frames of `size`, the spot of each `aside` of the anchor by (across, down)."""
    wide, tall = size
    out = np.zeros((tall, wide * len(cut), 4), np.uint8)
    for i, (pixels, spot) in enumerate(cut):
        rows, columns = np.nonzero(pixels[..., 3])
        across, down = (at + (aside[i][axis] if aside else 0) for axis, at in enumerate(anchor))
        out[rows - spot[1] + down, columns - spot[0] + across + i * wide] = pixels[rows, columns]

    return Image.fromarray(out)
