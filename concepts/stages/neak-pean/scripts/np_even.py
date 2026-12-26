"""A painting whose squares are nearly, but not quite, on one grid (a chat's picture drifts by half a square from
one side to the other): each square's own colour, read where it is even. A field of small offsets, one for each
block of squares and never far from its neighbours', finds the middle of every square. Each square gives one
pixel, so an eye of two squares stays an eye of two pixels.

    from np_even import even
    temple = even('il-sanctuary', 219)      # of chatgpt/rework/, that many squares across, its backdrop clear
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import MISSION, cleared

LIGHT = np.array([0.3, 0.59, 0.11])
# squares to a block; how many of the painting's pixels a block may lie off the grid; the share of a square that is
# read; how dear it is for a block to lie elsewhere than its neighbours do
BLOCK, REACH, CORE, HOLD, ROUNDS = 10, 4, 0.36, 0.5, 12
OFFSETS = np.array([(x, y) for x in range(-REACH, REACH + 1) for y in range(-REACH, REACH + 1)], float)


def summed(values):
    return np.pad(values.cumsum(0).cumsum(1), ((1, 0), (1, 0)))


def ends(count, square, offset, most):
    middle = (np.arange(count) + 0.5) * square + offset

    return [np.clip(np.round(middle + side * square * CORE), 0, most).astype(int) for side in (-1, 1)]


def unrest(light, shape, square):
    """For each offset, how much the light changes inside each square laid there."""
    once, twice = summed(light), summed(light * light)
    found = []
    for x, y in OFFSETS:
        top, foot = ends(shape[0], square, y, light.shape[0])
        left, right = ends(shape[1], square, x, light.shape[1])
        size = np.maximum((foot - top)[:, None] * (right - left)[None], 1)
        first, second = ((one[foot][:, right] - one[top][:, right] - one[foot][:, left] + one[top][:, left]) / size
                         for one in (once, twice))
        found.append(np.sqrt(np.maximum(second - first * first, 0)))

    return np.stack(found)


def blocks(restless):
    """The same for each block, with half a block of its neighbours round it."""
    tall, wide = (-(-size // BLOCK) for size in restless.shape[1:])
    half = BLOCK // 2

    return np.array([[restless[:, max(y * BLOCK - half, 0):(y + 1) * BLOCK + half,
                               max(x * BLOCK - half, 0):(x + 1) * BLOCK + half].mean((1, 2))
                      for x in range(wide)] for y in range(tall)])


def field(cost):
    """Each block's offset: where its squares are evenest, held by its neighbours'."""
    tall, wide = cost.shape[:2]
    laid = np.tile(OFFSETS[cost.sum((0, 1)).argmin()], (tall, wide, 1))
    for _ in range(ROUNDS):
        for y, x in np.ndindex(tall, wide):
            near = [laid[row, column] for row, column in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1))
                    if 0 <= row < tall and 0 <= column < wide]
            away = ((OFFSETS - np.mean(near, 0)) ** 2).sum(1)
            laid[y, x] = OFFSETS[(cost[y, x] + away * HOLD).argmin()]

    return laid


def spread(laid, shape):
    parts = [Image.fromarray(laid[..., axis].astype(np.float32)).resize(shape[::-1], Image.BILINEAR) for axis in (0, 1)]

    return np.dstack([np.asarray(part) for part in parts])


def colour_of(cell):
    solid = cell[cell[:, 3] > 0]
    if len(solid) * 2 <= len(cell):
        return 0

    return (*np.median(solid[:, :3], axis=0), 255)


@lru_cache(maxsize=None)
def even(name, wide):
    painted = Image.open(MISSION / 'chatgpt/rework' / f'{name}.png').convert('RGB')
    square = painted.width / wide
    shape = (round(painted.height / square), wide)
    offsets = spread(field(blocks(unrest(np.asarray(painted) @ LIGHT, shape, square))), shape)
    pixels = np.asarray(cleared(painted)).astype(float)
    core = square * CORE
    out = np.zeros((*shape, 4), np.uint8)
    for y, x in np.ndindex(shape):
        across, down = (x + 0.5) * square + offsets[y, x, 0], (y + 0.5) * square + offsets[y, x, 1]
        top, foot, left, right = (max(round(at), 0) for at in (down - core, down + core, across - core, across + core))
        out[y, x] = colour_of(pixels[top:foot, left:right].reshape(-1, 4)) if foot > top and right > left else 0

    return Image.fromarray(out)
