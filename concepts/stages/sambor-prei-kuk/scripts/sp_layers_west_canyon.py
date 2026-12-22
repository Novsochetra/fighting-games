"""Cuts for the Ravine: two trees out of the painted ravine picture (`sp-mock-ravine`), and rock taken from the painted far wall, broken into mesas, cliff wings and terraces.
"""
from functools import cache

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import painting, snapped
from sp_layers_west_kit import image, rgba
from sp_layers_west_mock import drawn_round

RAVINE = 'sp-mock-ravine'
# a loose raw line round each tree that stands against the flat sky, its foot drawn close
TREES = {
    'leafy': [(730, 20), (936, 20), (936, 176), (862, 186), (858, 236), (882, 268), (880, 284), (792, 284), (806, 262),
              (816, 240), (814, 190), (730, 170)],
    'bare': [(900, 96), (1074, 96), (1074, 206), (1004, 216), (1000, 262), (960, 262), (956, 214), (900, 206)],
}
WALL = 'sp-ravine-back'


@cache
def ravine():
    return np.asarray(painting(RAVINE)).astype(float)


def rim_tree(name):
    # the sky behind them is one flat colour, the branches' own shade far from it
    values = ravine()
    sky = np.median(values[:12].reshape(-1, 3), axis=0)
    solid = drawn_round(TREES[name], (values.shape[1], values.shape[0]))
    solid &= np.sqrt(((values - sky) ** 2).sum(axis=2)) > 62
    labels, _ = ndimage.label(solid, np.ones((3, 3)))
    solid = labels == np.bincount(labels[labels > 0]).argmax()
    cut = Image.fromarray(np.dstack([values, solid * 255]).astype(np.uint8), 'RGBA')

    return cut.crop(cut.getchannel('A').getbbox())


@cache
def cliff():
    # the painted wall on its own pixels: grass and roots over red courses, boulders at its foot
    return Image.fromarray(snapped(WALL)[0], 'RGB').convert('RGBA')


def ledged(picture, reach, side, seed, step=11):
    # a cliff's end stands back ledge by ledge toward its top, each ledge's corner knocked off
    values, rng = rgba(picture), np.random.default_rng(seed)
    height, width = values.shape[:2]
    back = 0
    for top in range(height - step, -step, -step):
        back += int(rng.integers(0, 2 * reach * step // height + 2))
        for row in range(max(0, top), min(height, top + step)):
            gone = back + max(0, 3 - (row - top)) + int(rng.integers(0, 2))
            span = slice(0, gone) if side == 'left' else slice(max(0, width - gone), width)
            values[row, span] = 0

    return image(values)
