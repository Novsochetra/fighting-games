"""The moat ground's own stones, each cut whole out of its fill, and what is heaped and walled up with them:
the banks at the water, the quay, the drain and the fallen arch, so all of it is the same stone as the road.
"""
from functools import cache

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_zone_moat_lib import FILL, rgb

MORTAR = ('#1b2431', '#14202a', '#15212c', '#141e2a')
JOINT = '#14202a'
WET = np.array((0.5, 0.62, 0.68))


def opened(solid, reach):
    return ndimage.binary_dilation(solid, iterations=reach)


@cache
def cut_stones():
    """every stone that stands whole in the fill, with its middle colour"""
    values = np.asarray(Image.open(FILL).convert('RGBA')).astype(int)
    mortar = np.any([(values[..., :3] == rgb(tone)).all(axis=2) for tone in MORTAR], axis=0)
    cores, count = ndimage.label(ndimage.binary_erosion(~mortar, iterations=2))
    out = []
    for i, box in enumerate(ndimage.find_objects(cores), 1):
        rows, columns = (slice(max(0, side.start - 3), side.stop + 3) for side in box)
        others = opened((cores[rows, columns] > 0) & (cores[rows, columns] != i), 1)
        own = cores[rows, columns] == i
        for _ in range(3):
            own = opened(own, 1) & ~mortar[rows, columns] & ~others

        own = ndimage.binary_fill_holes(own)
        ys, xs = np.nonzero(own)
        height, width = np.ptp(ys) + 1, np.ptp(xs) + 1
        if not (10 <= height <= 22 and 14 <= width <= 40 and own.sum() > 0.8 * height * width):
            continue

        stone = np.dstack([values[rows, columns, :3], own * 255]).astype(np.float64)
        stone[~own] = 0
        out.append(stone[ys.min():ys.max() + 1, xs.min():xs.max() + 1])

    return out


def is_red(stone):
    red, _, blue = np.median(stone[stone[..., 3] > 0][:, :3], axis=0)

    return red > blue + 12


def stones(kind):
    """`red` the laterite, lightest first, or `grey` the pale worn blocks"""
    chosen = [stone for stone in cut_stones() if is_red(stone) == (kind == 'red')]

    return sorted(chosen, key=lambda stone: -stone[stone[..., 3] > 0][:, :3].mean())


def cropped(stone, width=None, height=None):
    """a stone made shorter through its plain middle, so its worn corners stay"""
    for axis, wanted in ((1, width), (0, height)):
        size = stone.shape[axis]
        if wanted and wanted < size:
            keep = [*range((wanted + 1) // 2), *range(size - wanted // 2, size)]
            stone = np.take(stone, keep, axis=axis)

    return stone


def toned(stone, light=1.0):
    out = stone.copy()
    out[..., :3] = np.clip(out[..., :3] * light, 0, 255)

    return out


def laid(canvas, stone, at, joint=True):
    """a stone with its upper left corner at `at`, a dark joint round it where it lies on others"""
    x, y = at
    height, width = canvas.shape[:2]
    if joint:
        grown = np.pad(stone[..., 3] > 0, 1)
        edge = opened(grown, 1) & ~grown
        for dy, dx in zip(*np.nonzero(edge)):
            row, column = y + dy - 1, x + dx - 1
            if 0 <= row < height and 0 <= column < width and canvas[row, column, 3] > 0:
                canvas[row, column, :3] = rgb(JOINT)

    top, left = max(0, -y), max(0, -x)
    part = stone[top:height - y, left:width - x]
    solid = part[..., 3] > 0
    target = canvas[y + top:y + top + part.shape[0], x + left:x + left + part.shape[1]]
    target[solid] = part[solid]


def wetted(values, surface, deep=6):
    """dark where the water has been: from a ragged line over the surface down"""
    rng = np.random.default_rng(values.shape[1])
    for x in range(values.shape[1]):
        top = surface - 2 - int(rng.integers(0, 3))
        solid = values[top:surface + deep, x, 3] > 0
        values[top:surface + deep, x, :3][solid] *= WET


def walled(width, height, seed, light=1.0, grey=0.25):
    """a face of the ground's stones laid in uneven courses, right to the edges of its box"""
    rng = np.random.default_rng(seed)
    out = np.zeros((height, width, 4))
    out[...] = (*rgb(JOINT), 255)
    y = -int(rng.integers(0, 5))
    while y < height:
        course = int(rng.integers(11, 15))
        x = -int(rng.integers(0, 14))
        while x < width:
            some = stones('grey' if rng.random() < grey else 'red')
            stone = some[int(rng.integers(0, len(some)))]
            stone = cropped(stone, int(rng.integers(14, 27)), course - 1)
            laid(out, toned(stone, light), (x, y + int(rng.integers(0, 2))), joint=False)
            x += stone.shape[1] + 1

        y += course

    return out
