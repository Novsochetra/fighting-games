"""What grows in the scenery of the last four zones: the painted hedge's bushes one by one, leaf masses
that hang, roots hanging free, and trees far off as nothing but their shapes in the haze.
"""
from functools import lru_cache

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_layers_east import cut, numbers, picture

BUSHES = [
    ('terrace-mid', (60, 452, 600, 672)),
    ('terrace-mid', (720, 440, 1300, 672)),
    ('terrace-mid', (1230, 445, 1568, 672)),
]


@lru_cache(maxsize=None)
def bush(which):
    # one of the painted hedge's three bushes, without the brick wall that stands behind them
    piece = cut(*BUSHES[which], loose=True)
    values = np.asarray(piece).copy()
    red, green, blue = (values[..., i].astype(float) for i in range(3))
    brick = (green < 0.56 * red) & (red > 74) & (blue > 0.24 * red)
    leaves = ndimage.binary_opening((values[..., 3] > 0) & ~brick, np.ones((2, 2)))
    labels, count = ndimage.label(leaves, np.ones((3, 3)))
    sizes = ndimage.sum(leaves, labels, range(1, count + 1))
    whole = ndimage.binary_fill_holes(np.isin(labels, 1 + np.nonzero(sizes > 120)[0]))
    values[~whole] = 0

    return Image.fromarray(values, 'RGBA')


# what is left over a bush of the wall it was painted before: left, top, right and foot of each scrap
SCRAPS = {0: [(44, 0, 62, 10)], 1: [(20, 0, 65, 15)], 2: [(18, 0, 112, 5), (98, 0, 112, 14), (18, 0, 41, 8)]}


def leaves_only(which):
    values = np.asarray(bush(which)).copy()
    for left, top, right, foot in SCRAPS[which]:
        for x in range(left, right):
            values[top:foot + (x * 7 // 3 % 5 if foot > 12 else 0), x] = 0

    return Image.fromarray(values, 'RGBA')


def leafy_ends(piece, seed, deep=11):
    # the painting's straight sides taken off a bush in sprays of leaves, each spray in to a tip of its own
    dice = np.random.default_rng(seed)
    values = np.asarray(piece).copy()
    height, width = values.shape[:2]
    for side in (1, -1):
        y = -int(dice.integers(0, 6))
        while y < height:
            tall, reach = int(dice.integers(6, 13)), int(dice.integers(0, deep))
            for row in range(max(0, y), min(height, y + tall)):
                back = abs(row - y - tall * 0.4) / tall * 9
                gone = max(1, min(width // 3, round(reach + back + dice.uniform(-0.8, 0.8))))
                values[row, slice(0, gone) if side > 0 else slice(width - gone, width)] = 0

            y += tall

    return Image.fromarray(values, 'RGBA')


def drooping(piece, seed, deep=16):
    # a leaf mass's straight foot cut into hanging lobes of unlike width, chewed at the edge, in shade
    dice = np.random.default_rng(seed)
    values = np.asarray(piece).copy()
    height, width = values.shape[:2]
    lobes = np.zeros(width)
    x = 0
    while x < width:
        lobe = int(dice.integers(9, 26))
        at = np.linspace(-1, 1, lobe)[: width - x]
        lobes[x:x + lobe] = deep * (0.25 + 0.75 * at ** 2) * dice.uniform(0.5, 1) + dice.uniform(0, deep * 0.4)
        x += lobe

    solid = values[..., 3] > 0
    ends = np.where(solid.any(axis=0), height - solid[::-1].argmax(axis=0), 0)
    ends = ends - np.rint(lobes + dice.integers(-1, 2, width)).astype(int)
    y = np.arange(height)[:, None]
    values[y >= ends[None]] = 0
    foot = (y >= ends[None] - 4) & (y < ends[None]) & (values[..., 3] > 0)
    values[foot, :3] = (values[foot, :3] * 0.6).astype(np.uint8)

    return Image.fromarray(values, 'RGBA')


def strands(width, longest, seed, colours, thick=3):
    # roots hanging free: lit on the left, thinning to one pixel, each with its own slow bend
    dice = np.random.default_rng(seed)
    dark, plain, lit = colours
    out = np.zeros((longest, width + 12, 4), np.uint8)
    for x in np.sort(dice.uniform(3, width + 6, max(3, round(width / 5)))):
        length = int(longest * dice.uniform(0.35, 1) * (1 - 0.35 * abs(x - width / 2) / (width / 2 + 6)))
        bend, phase, body = dice.uniform(0.6, 2), dice.uniform(0, 6), dice.integers(1, thick + 1)
        for y in range(length):
            left = round(x + bend * np.sin(y / 13 + phase))
            wide = body if y < length * 0.7 else max(1, body - 1) if y < length * 0.9 else 1
            for i, tone in enumerate({1: [plain], 2: [lit, dark], 3: [lit, plain, dark], 4: [lit, plain, plain, dark]}[wide]):
                out[y, min(max(left + i, 0), width + 11)] = (*tone, 255)

    return Image.fromarray(out, 'RGBA')


def recoloured(piece, colours):
    # by lightness alone onto a few colours, dark to light: silhouettes, mist, one root colour for all
    values = numbers(piece)
    solid = values[..., 3] > 0
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    ranks = np.quantile(light[solid], np.linspace(0, 1, len(colours) + 1)[1:-1]) if solid.any() else []
    values[..., :3] = np.array(colours, float)[np.digitize(light, ranks)]

    return picture(values * solid[..., None])
