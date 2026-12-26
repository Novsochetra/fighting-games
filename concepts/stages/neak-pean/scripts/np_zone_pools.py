"""Cuts the scene of the Four Pools from its paintings: `pool-*` layers, its pieces in dress/ and its decks
in decks/. `air` and `shade` are light, laid over what the others made, so `shade` comes last.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_pools.py [part ...]
"""
import importlib
import sys

import numpy as np

from np_layers_temple_kit import image, light_of, pixels, written
from np_touch import lay_again

PARTS = ('kit', 'forest', 'stand', 'air', 'stone', 'walls', 'vault', 'decks', 'lotus', 'covers', 'heads', 'spouts', 'camp', 'garden', 'front', 'damp', 'shade')


def without_plum(picture):
    """The paintings' plum shadows in the garden's own shade, as light as they were."""
    values = pixels(picture)
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    most, least = np.maximum(np.maximum(red, green), blue), np.minimum(np.minimum(red, green), blue)
    plum = (green == least) & (most - least > most * 0.12) & (blue > green + (red - green) * 0.22)
    light = light_of(values.astype(float))[..., None]
    brown = (red > blue)[..., None]
    shade = np.where(brown, light * (1.16, 0.95, 0.76), light * (0.76, 1.08, 1.06))
    values[plum, :3] = np.clip(shade[plum], 0, 255)

    return image(values)


if __name__ == '__main__':
    for part in sys.argv[1:] or PARTS:
        layers = importlib.import_module(f'np_zone_pools_{part}').layers()
        written({name: without_plum(picture) for name, picture in layers.items()})
        lay_again(f'backdrops/neak-pean/{name}.png' for name in layers)
