"""A small figure made whole again: what the cut left loose about it goes, and the pin holes in it close.

    from np_whole import whole
    frame = whole(frame)
"""
from collections import Counter

import numpy as np
from PIL import Image

from np_art import labelled

LOOSE, HOLE = 3, 2


def small_ones(mask, most):
    labels, count = labelled(mask)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)

    return mask & (sizes[labels] <= most)


def beside(pixels, y, x):
    """The colour most of a pixel's solid neighbours have."""
    block = pixels[max(y - 1, 0):y + 2, max(x - 1, 0):x + 2].reshape(-1, 4)
    near = Counter(tuple(int(part) for part in pixel) for pixel in block if pixel[3])

    return near.most_common(1)[0][0] if near else (0, 0, 0, 0)


def whole(picture, loose=LOOSE, hole=HOLE):
    pixels = np.asarray(picture.convert('RGBA')).copy()
    pixels[small_ones(pixels[..., 3] > 0, loose)] = 0
    for y, x in np.argwhere(small_ones(pixels[..., 3] == 0, hole)):
        pixels[y, x] = beside(pixels, y, x)

    return Image.fromarray(pixels)
