"""The lions' paintings at their own pixels: one art pixel read out of each painted block, the
magenta cleared, every picture of one lion in one small palette (sp_lions.py puts it all together).

A picture here is a 2D array of palette numbers, CLEAR where nothing is painted.
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.cluster.vq import kmeans2

PAINTINGS = Path.home() / 'ComfyUI-Shared/output/sambor-prei-kuk'
CLEAR = 255
PITCH = 8
# the leap is painted on a grid that wanders between 5 and 8 pixels a block
LOOSE = (5, 8, 6.73)


def painting(name):
    return np.asarray(Image.open(PAINTINGS / f'sp-boss-{name}_00001_.png').convert('RGB')).astype(int)


def is_magenta(rgb):
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]

    return (red > 120) & (blue > 90) & (green < 100) & (red - green > 70) & (blue - green > 45)


def loose_cuts(edges):
    """Cuts across a picture whose blocks are not all one size, each where the painted edges are
    strongest, found by going back over the best sum of edges."""
    low, high, usual = LOOSE
    strength = np.concatenate([[0], edges / edges.max(), [0]])
    best = np.full(len(strength), -np.inf)
    came_from = np.zeros(len(strength), int)
    best[:high] = strength[:high]
    for x in range(low, len(strength)):
        for step in range(low, min(high, x) + 1):
            value = best[x - step] + strength[x] - 0.02 * (1 + (step - usual) ** 2)
            if value > best[x]:
                best[x], came_from[x] = value, x - step

    x = len(best) - high + int(best[-high:].argmax())
    cuts = [x]
    while came_from[x] > 0:
        x = came_from[x]
        cuts.append(x)

    return cuts[::-1]


def cuts_of(rgb, loose):
    if not loose:
        return [list(range(0, size + 1, PITCH)) for size in rgb.shape[:2]]

    down, across = (np.abs(np.diff(rgb, axis=axis)).sum(2) > 50 for axis in (0, 1))

    return loose_cuts(down.sum(1).astype(float)), loose_cuts(across.sum(0).astype(float))


def native(name, loose=False):
    """(rgb, solid) of a painting at its own pixels, cut to its paint."""
    rgb = painting(name)
    rows, columns = cuts_of(rgb, loose)
    art = np.zeros((len(rows) - 1, len(columns) - 1, 3), int)
    for j, i in np.ndindex(art.shape[:2]):
        block = rgb[rows[j] + 1:rows[j + 1] - 1, columns[i] + 1:columns[i + 1] - 1].reshape(-1, 3)
        middle = np.median(block, axis=0)
        art[j, i] = block[np.abs(block - middle).sum(1).argmin()]

    solid = ~is_magenta(art)
    parts, count = ndimage.label(solid)
    solid = parts == 1 + np.argmax(ndimage.sum(solid, parts, range(1, count + 1)))
    down, across = (np.flatnonzero(solid.any(axis=axis)) for axis in (1, 0))
    box = np.s_[down[0]:down[-1] + 1, across[0]:across[-1] + 1]

    return defringed(art[box], solid[box]), solid[box]


def defringed(rgb, solid):
    """Edge pixels the key bled into take the colour of their nearest clean neighbour."""
    red, green, blue = (rgb[..., i] for i in range(3))
    tinted = solid & (red > green + 25) & (blue > green + 12) & (red > 85)
    edge = solid & ndimage.binary_dilation(~solid, np.ones((3, 3)), iterations=2, border_value=1)
    bled = tinted & edge
    nearest = ndimage.distance_transform_edt(bled | ~solid, return_distances=False, return_indices=True)

    return rgb[tuple(nearest)]


def lab(rgb):
    value = np.asarray(rgb, float) / 255
    linear = np.where(value > 0.04045, ((value + 0.055) / 1.055) ** 2.4, value / 12.92)
    xyz = linear @ np.array([[0.4124, 0.2126, 0.0193], [0.3576, 0.7152, 0.1192], [0.1805, 0.0722, 0.9505]])
    xyz /= (0.9505, 1.0, 1.089)
    root = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)

    return np.stack([116 * root[..., 1] - 16, 500 * (root[..., 0] - root[..., 1]), 200 * (root[..., 1] - root[..., 2])], -1)


def palette_of(pictures, count, kept):
    """`count` colours: the ones asked for by name, and the paintings' own for the rest."""
    colors = np.concatenate([rgb[solid] for rgb, solid in pictures])
    centers, labels = kmeans2(lab(colors), count - len(kept), iter=40, minit='++', seed=7)
    found = [np.median(colors[labels == i], axis=0) for i in range(len(centers)) if (labels == i).any()]
    # dark to light, so the ramps are easy to read in the palette
    found.sort(key=lambda color: lab(color)[0])

    return np.array([*found, *kept]).round().astype(np.uint8)


def nearest(rgb, palette):
    distance = ((lab(rgb)[..., None, :] - lab(palette)) ** 2).sum(-1)

    return distance.argmin(-1).astype(np.uint8)


def indexed(picture, palette):
    rgb, solid = picture

    return np.where(solid, nearest(rgb, palette), CLEAR).astype(np.uint8)
