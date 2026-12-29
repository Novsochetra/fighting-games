"""The Riverbank's far side made pale and cool, and its fresh wood dull, so that the eye finds the road at once; the ground
itself is painted (pb_painted_kit.py). Each colour of a picture is only moved to
another, so its pixels stay as painted. Run once, after pb_true_pixels.py; it keeps what it began from in the cache.

    ~/flux3-env/bin/python -B pb_river_calm.py
"""
import shutil

import numpy as np
from PIL import Image

from pb_art import BACKDROPS, CACHE

HAZE = np.array([196, 214, 214])


def toward(aim, share, contrast=1.0):
    """every colour a share of the way to `aim`, its light and dark first drawn together about the middle"""
    def moved(colours):
        middle = colours.mean(0)
        return (middle + (colours - middle) * contrast) * (1 - share) + aim * share

    return moved


def dull(colours):
    """fresh green and orange weather to old straw, and the white shine goes off them"""
    grey = colours @ np.array([0.3, 0.59, 0.11])
    worn = grey[:, None] * np.array([1.06, 0.98, 0.76])
    shine = np.clip((grey - 150) / 105, 0, 1)[:, None]

    return (colours * 0.42 + worn * 0.58) * (1 - 0.2 * shine)


WOOD = {name: dull for name in ('dress/hide-bamboo', 'dress/hide-ox-cart')}
FAR = {'river-far': toward(HAZE, 0.3, 0.8), 'river-shore': toward(HAZE, 0.34, 0.8),
       'river-standing': toward(HAZE, 0.4, 0.75)}


def moved(name, change):
    path, first = BACKDROPS / f'{name}.png', CACHE / f'busy-{name}.png'
    first.parent.mkdir(parents=True, exist_ok=True)
    if not first.exists():
        shutil.copy(path, first)

    pixels = np.asarray(Image.open(first).convert('RGBA')).copy()
    solid = pixels[..., 3] > 0
    colours, index = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    pixels[solid, :3] = np.clip(change(colours.astype(float)), 0, 255).round()[index.ravel()]
    Image.fromarray(pixels).save(path, optimize=True)


if __name__ == '__main__':
    for name, change in {**FAR, **WOOD}.items():
        moved(name, change)
