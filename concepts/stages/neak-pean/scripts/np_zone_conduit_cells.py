"""The Conduit's paintings on their own game pixels. Pixelize finds each picture's grid; it is asked for
all its colours, and only then are few kept, the rare ones too: its own short palette turned the lamp in
the drain red and the moss orange. A picture whose grid is exact to the pixel is read cell by cell.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import MISSION, labelled, painting

FOLDERS = [MISSION / 'chatgpt/rework', MISSION / 'chatgpt']
ALL = 256
PASSES = 24


def path_of(name):
    return next(folder / f'{name}.png' for folder in FOLDERS if (folder / f'{name}.png').exists())


def few(pixels, colours):
    """Onto `colours` colours of its own: k-means, each colour weighed by the root of its count."""
    solid = pixels[..., 3] > 0
    flat = pixels[solid][:, :3].astype(float)
    kinds, inverse, counts = np.unique((flat // 4).astype(int), axis=0, return_inverse=True, return_counts=True)
    values, weight = kinds * 4.0 + 2, np.sqrt(counts)
    chosen = [values[weight.argmax()]]
    away = ((values - chosen[0]) ** 2).sum(1)
    for _ in range(min(colours, len(values)) - 1):
        chosen.append(values[(away * weight).argmax()])
        away = np.minimum(away, ((values - chosen[-1]) ** 2).sum(1))

    palette = np.array(chosen)
    for _ in range(PASSES):
        near = ((values[:, None] - palette[None]) ** 2).sum(2).argmin(1)
        for i in np.unique(near):
            palette[i] = np.average(values[near == i], axis=0, weights=weight[near == i])

    out = np.zeros_like(pixels)
    out[solid, :3] = palette[near[inverse.ravel()]].round()
    out[solid, 3] = 255

    return out


def without_crumbs(pixels, smallest=7):
    """A root's last dashes and the backdrop's stray cells are no part of anything."""
    labels, count = labelled(pixels[..., 3] > 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    pixels = pixels.copy()
    pixels[sizes[labels] < smallest] = 0

    return pixels


@lru_cache(maxsize=None)
def art(name, width, colours=40, keyed=True):
    """(row, column, four values) of the painting `name`, `width` game pixels across."""
    pixels = few(np.asarray(painting(str(path_of(name)), width, ALL, keyed)), colours)

    return without_crumbs(pixels) if keyed else pixels


@lru_cache(maxsize=None)
def cells(name, size, colours=40):
    """The same for a picture whose every game pixel is `size` picture pixels from its first corner on."""
    rgb = np.asarray(Image.open(path_of(name)).convert('RGB')).astype(int)
    tall, wide = rgb.shape[0] // size, rgb.shape[1] // size
    grid = rgb[:tall * size, :wide * size].reshape(tall, size, wide, size, 3).transpose(0, 2, 1, 3, 4)
    middle = np.median(grid[:, :, 1:size - 1, 1:size - 1].reshape(tall, wide, -1, 3), 2)
    red, green, blue = np.moveaxis(middle, -1, 0)
    pink = (red > green + 60) & (blue > green + 45)

    return without_crumbs(few(np.dstack([middle, np.where(pink, 0, 255)]).astype(np.uint8), colours))
