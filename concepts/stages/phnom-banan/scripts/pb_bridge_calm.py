"""Three planes for the Sangker bridge, as pb_river_calm.py makes them for the Riverbank: what is far is pale and cool,
and what is laden on the bridge gives up its orange and its shine, so that the walked bamboo is the brightest line. Run
before pb_bridge.py; the first pictures are kept in the cache.

    ~/flux3-env/bin/python -B pb_bridge_calm.py
"""
import shutil

import numpy as np
from PIL import Image

from pb_art import BACKDROPS, CACHE
from pb_river_calm import HAZE, dull, moved, toward

LIGHT = np.array([0.3, 0.59, 0.11])
# the basket on its feet and the heap it leaves, among the breakables
BASKET, CELL = (4, 5), 48
SHEET = BACKDROPS.parents[1] / 'sprites/lake/pb-breakables.png'


def straw(colours):
    """painted straw, clay and planks: dulled, with a little of their gold left, and drawn down under the walked line"""
    return dull(colours) * 0.64 + colours * 0.26


def cloth(colours):
    """the same round the red of a cloth, which only fades"""
    red, green, blue = colours.T
    dyed = (red > 150) & (red > green * 1.7)
    faded = colours * 0.5 + (colours @ LIGHT)[:, None] * 0.3 + np.array([38, 14, 10])

    return np.where(dyed[:, None], faded, straw(colours))


def painted_hull(colours):
    """the blue of a hull stays, a little greyer"""
    red, _, blue = colours.T
    is_blue = blue > red + 10
    grey = (colours @ LIGHT)[:, None]

    return np.where(is_blue[:, None], colours * 0.7 + grey * 0.26, straw(colours))


def lamplit(colours):
    """the house's thatch and posts weather; the lamp's glow on its wall stays, less red"""
    red, green, _ = colours.T
    glow = red > green * 1.6

    return np.where(glow[:, None], colours * np.array([0.72, 0.8, 0.86]) + np.array([4, 6, 6]), straw(colours))


LADEN = {'dress/br-house': lamplit, 'dress/br-matboat': painted_hull, 'dress/br-sampan': painted_hull, 'dress/br-cargo': cloth,
         **{f'dress/{name}': straw for name in ('br-stall', 'br-jars', 'br-dugout', 'br-barge', 'fish-rack', 'hide-fish-baskets',
                                                'pier-stump-tall')}}
FAR = {'br-far': toward(HAZE, 0.3, 0.8), 'br-mid': toward(HAZE, 0.32, 0.8),
       **{f'hill-br-{step}': toward(HAZE, 0.18, 0.86) for step in range(1, 13)}}


def basket():
    first = CACHE / 'busy-pb-breakables.png'
    if not first.exists():
        shutil.copy(SHEET, first)
    before = np.asarray(Image.open(first).convert('RGBA'))
    pixels = np.asarray(Image.open(SHEET).convert('RGBA')).copy()
    for frame in BASKET:
        part = (slice(None), slice(frame * CELL, (frame + 1) * CELL))
        cell = before[part].copy()
        solid = cell[..., 3] > 0
        cell[solid, :3] = np.clip(dull(cell[solid][:, :3].astype(float)) * 0.92, 0, 255).round()
        pixels[part] = cell
    Image.fromarray(pixels).save(SHEET, optimize=True)


if __name__ == '__main__':
    for picture, change in {**LADEN, **FAR}.items():
        moved(picture, change)
    basket()
