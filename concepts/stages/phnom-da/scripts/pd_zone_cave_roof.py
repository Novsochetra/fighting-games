"""The Cave's roof going on up out of the zone for the rides that leave it and come down into it: the same
stones on the world's columns, as dark on the screen's first row as the zone's own shade has them there,
lighter as they rise, and ending in a ledge of whole stones before the shaft's (`pd_rides_lip.py`)."""
import re

import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_rides_lip import ledge
from pd_zone_cave_light import on_the_line


ZONE = 6108
SPEC = BACKDROPS.parents[2] / 'src/data/missions/specs/21-phnom-da-cave-rock.js'
# how the game darkens a roof upward from its underside (`strip-depth.js`, the kit's `depthMax` and its shade)
SHADE, MOST, EASES, REACH = np.array((32, 27, 29), float), 0.56, (24, 72), 6


def duskily(up, x, world, reach=74, power=1.2):
    """The zone's shade carried up from its first row, colour by colour, gone `reach` rows over it."""
    first = on_the_line(x[0] + world - ZONE)[None]

    return first + (1 - first) * np.clip(up / reach, 0, 1)[..., None] ** power


def undersides():
    """The row each 16 px of the zone's roof ends on, NaN where it is open."""
    roofs = SPEC.read_text().split('export const CAVE_ROOF')[1].split('].map')[0]
    rows = np.full(72 + REACH * 2, np.nan)
    for first, last, rise in re.findall(r'\[(\d+), (\d+), (\d+)\]', roofs):
        rows[int(first) + REACH : int(last) + REACH] = 184 - int(rise)

    return rows


def deepened(offsets):
    """How far the game's own shade has come over the stone on the screen's first row: the thicker the roof, the more."""
    rows, near = undersides(), REACH + 1 - np.abs(np.arange(-REACH, REACH + 1))
    alphas = []
    for block in range(REACH, len(rows) - REACH):
        around = rows[block - REACH : block + REACH + 1]
        there = np.isfinite(around)
        deep = (around[there] * near[there]).sum() / max(near[there].sum(), 1)
        alphas.append(MOST * np.clip((deep - EASES[0]) / (EASES[1] - EASES[0]), 0, 1))
    each = np.repeat(alphas, 16)
    smooth = np.convolve(np.pad(each, 12, mode='edge'), np.ones(25) / 25, 'valid')

    return smooth[np.clip(np.asarray(offsets) - 4, 0, len(smooth) - 1)]


def roof(up, x, world, seed=101, tall=62):
    """`up` and `x` are every pixel's rows over the screen's first and its screen column, `world` the
    world's column on the screen's first."""
    fill = np.asarray(Image.open(BACKDROPS / 'fill-pd-cave.png').convert('RGB')).astype(float)
    stones = fill[(-up) % fill.shape[0], (x + world) % fill.shape[1]]
    under = (deepened(x[0] + world - ZONE)[None] * np.clip(1 - up / 60, 0, 1))[..., None]
    stones = stones * (1 - under) + SHADE * under
    pixels = np.dstack([stones * duskily(up, x, world), np.full(up.shape, 255.0)])

    return ledge(pixels, up, x, world, tall, seed)
