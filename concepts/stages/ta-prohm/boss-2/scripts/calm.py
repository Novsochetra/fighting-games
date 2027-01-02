"""No pixel alone: after Pixelize, a lone pixel whose neighbour has nearly its colour is grain and takes that colour. One that
is far from all its neighbours is a painted glint or line and stays. No colour is added. The Gravity Warden was cleaned so too."""
import numpy as np
from PIL import Image

GRAIN, PASSES = 0.08, 3
LIGHTNESS = np.array([[0.4122, 0.2119, 0.0883], [0.5363, 0.6807, 0.2817], [0.0514, 0.1074, 0.63]])
SIGHT = np.array([[0.2105, 1.978, 0.0259], [0.7936, -2.4286, 0.7828], [-0.0041, 0.4506, -0.8087]])


def as_seen(colours):
    """colours as far apart as an eye sees them (oklab)"""
    part = colours / 255
    line = np.where(part <= 0.04045, part / 12.92, ((part + 0.055) / 1.055) ** 2.4)

    return np.cbrt(line @ LIGHTNESS) @ SIGHT


def beside(index):
    padded = np.pad(index, 1, constant_values=-1)

    return np.stack([padded[:-2, 1:-1], padded[2:, 1:-1], padded[1:-1, :-2], padded[1:-1, 2:]])


def alone(index):
    return (index >= 0) & ~(beside(index) == index).any(0)


def indexed(picture):
    pixels = np.asarray(picture.convert('RGBA'))
    solid = pixels[..., 3] > 0
    index = np.full(solid.shape, -1)
    colours, index[solid] = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)

    return pixels, colours, index


def calm(picture, grain=GRAIN):
    pixels, colours, index = indexed(picture)
    seen = as_seen(colours.astype(float))
    for _ in range(PASSES):
        near = beside(index)
        for y, x in np.argwhere(alone(index)):
            found = near[:, y, x][near[:, y, x] >= 0]
            far = np.sqrt(((seen[found] - seen[index[y, x]]) ** 2).sum(-1))
            if len(found) and far.min() <= grain:
                index[y, x] = found[far.argmin()]

    out = pixels.copy()
    out[index >= 0, :3] = colours[index[index >= 0]]

    return Image.fromarray(out)


def share_alone(picture):
    _, _, index = indexed(picture)

    return alone(index).sum() / max(1, (index >= 0).sum())
