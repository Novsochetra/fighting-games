"""Loose rock for the Ravine (`dress/ra-*.png`): single stones out of the painted rock its ground is laid from,
each with its own joint for an outline, so what lies on the rims is what the rims are made of; the falls they
lie in, no two alike; and the one round boulder, its lit side and its foot drawn sharp.
"""
from functools import cache

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import GAME
from sp_dress_kit import grounded, trimmed
from sp_layers_west_kit import image, rgba, strip, toned, turned
from sp_zone_ravine_planes import planed

ART = GAME / 'backdrops/sambor-prei-kuk'
# a spot inside each stone of `fill-sp-ravine.png`
SEEDS = {
    'peak': (124, 38), 'dome': (40, 69), 'wedge': (281, 67), 'hump': (360, 38), 'block': (446, 75), 'crag': (89, 68),
    'long': (383, 81), 'chip': (66, 37), 'flat': (325, 67), 'low': (328, 40), 'nub': (196, 34), 'plank': (131, 71),
}
JOINT = 62
# a stone its painter ended on one upright line, broken anew: which one, and how many columns its side has lost for
# each few rows from its top down
BROKEN = {
    'shard': ('block', ((3, 15), (2, 12), (4, 13), (3, 9), (5, 7), (2, 8), (4, 4), (3, 2), (2, 3), (9, 0))),
}
# the round boulder's steps: its sunlit side, then its shaded one
LIT = np.array([(58, 40, 42), (112, 62, 48), (152, 86, 54), (190, 114, 68), (216, 150, 94), (240, 202, 148)], float)
SHADED = np.array([(26, 38, 48), (36, 52, 62), (50, 70, 80), (66, 88, 96)], float)
CRACKS = [[(26, 6), (30, 12), (27, 19), (31, 25)], [(44, 14), (41, 21), (45, 29), (43, 35)], [(18, 22), (23, 27), (21, 33)]]


@cache
def laid_rock():
    values = rgba(Image.open(ART / 'fill-sp-ravine.png'))
    light = values[..., :3] @ np.array([0.3, 0.59, 0.11])
    labels, _ = ndimage.label(ndimage.binary_opening(light > JOINT, np.ones((2, 2))))

    return values, labels


def broken_off(picture, losses):
    """its upright side stepped in, each step with the outline the whole stone has"""
    values = rgba(picture)
    lost = np.repeat([gone for _, gone in losses], [rows for rows, _ in losses])[:len(values)]
    values[np.arange(values.shape[1])[None] >= (values.shape[1] - lost)[:, None]] = 0
    solid = values[..., 3] > 0
    edge = solid & ~ndimage.binary_erosion(np.pad(solid, 1), ndimage.generate_binary_structure(2, 1))[1:-1, 1:-1]
    edge[:, :values.shape[1] // 2] = False
    values[edge, :3] = SHADED[0]

    return trimmed(image(values))


@cache
def stone(name):
    if name in BROKEN:
        whole, losses = BROKEN[name]

        return broken_off(stone(whole), losses)

    values, labels = laid_rock()
    x, y = SEEDS[name]
    mask = ndimage.binary_fill_holes(ndimage.binary_dilation(labels == labels[y, x], np.ones((3, 3))))
    cut = values.copy()
    cut[~mask] = 0
    cut[mask, 3] = 255

    return trimmed(image(cut))


def heap(stones, floor):
    """(name, x, foot row, turned) from the back to the front; the ones behind a little into the shade, and
    what goes under row `floor` sunk in the ground."""
    laid = []
    for i, (name, x, foot, over) in enumerate(stones):
        one = planed(turned(stone(name)) if over else stone(name), i * 7 + x)
        laid.append((toned(one, 0.86 if i < len(stones) - 2 else 1, 1), x, foot))

    values = rgba(trimmed(strip(120, laid, height=floor)))
    values[-1, values[-1, :, 3] > 0, :3] = SHADED[0]

    return image(values)


def boulder():
    """Its painted form kept, in the ground's own colours: a step for each part of it, cracks, a dark foot."""
    whole = Image.open(ART / 'dress/ra-boulder.png').convert('RGBA')
    values = rgba(whole.crop((9, 0, whole.width - 9, whole.height - 3)))
    solid = values[..., 3] > 0
    solid = ndimage.binary_opening(solid, np.ones((5, 5)))
    light = ndimage.gaussian_filter(values[..., :3].mean(axis=2), 0.6)
    rows, columns = np.indices(light.shape)
    turned_away = values[..., 2] > values[..., 0] - 8
    turned_away = ndimage.binary_opening(turned_away, np.ones((2, 2))) & (columns > 28)
    steps = np.clip(np.digitize(light, np.percentile(light[solid], [8, 26, 48, 72, 90])), 0, 5)
    out = np.where(turned_away[..., None], SHADED[np.clip(steps, 0, 3)], LIT[steps])
    for crack in CRACKS:
        for (x0, y0), (x1, y1) in zip(crack, crack[1:]):
            for y in range(y0, y1):
                x = round(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
                out[y, x], out[y, x + 1] = SHADED[0], out[y, x + 1] * 0.5 + LIT[4] * 0.5

    up = solid & ~np.roll(solid, 1, axis=0)
    out[up & (columns < 34)] = LIT[5]
    out[solid & ~ndimage.binary_erosion(solid, np.ones((3, 3))) & ~up] = SHADED[0]

    return trimmed(image(np.dstack([out, solid * 255])))


# (the stones, the row they are sunk from)
FALLS = {
    # a slab come off the rim, broken in two, the one half leaning on the other, its crumbs run out past it
    'ra-slab-fall': ([
        ('shard', 34, 42, False), ('nub', 77, 53, False), ('chip', 61, 49, True), ('hump', 0, 50, True), ('nub', 44, 50, False),
    ], 48),
    'ra-crag': ([('peak', 26, 41, True), ('crag', 0, 47, False), ('chip', 40, 43, False)], 42),
    'ra-stone': ([('low', 0, 33, False)], 32),
    'ra-stones-low': ([('dome', 0, 31, False), ('nub', 32, 32, True)], 31),
    'ra-stones-wedge': ([('wedge', 8, 33, True), ('nub', 0, 32, False)], 31),
    'ra-stones-flat': ([('flat', 14, 32, True), ('low', 0, 33, False)], 32),
}


# what the second wave comes up from behind: blocks off the rims, come down one on another
COVER = ([('hump', 6, 34, True), ('peak', 14, 23, False), ('low', 0, 43, False), ('shard', 24, 44, True)], 42)


def boulders():
    return grounded(heap(*COVER), 'ra', 'boulders', thick=1.2)


def build():
    made = {name: heap(*fall) for name, fall in FALLS.items()}
    made['ra-boulder-lit'] = boulder()

    return {name: grounded(one, 'ra', name) for name, one in made.items()}
