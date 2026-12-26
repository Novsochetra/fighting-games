"""The small living things of the Ravine in its own light: the road's hare and stacked wood with their black lines
gone blue-teal and no lone dots (`ra-hare-*`, `ra-wood`), and the ants' road along a root with its bark on
(`ra-ants-*`).
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_ant_roads import ants_on
from sp_art import GAME
from sp_layers_west_kit import image, rgba

DRESS = GAME / 'backdrops/sambor-prei-kuk/dress'
DEEP = np.array([30, 46, 56], float)
SHARED = {'hare': 2}
BARK = np.array([(34, 48, 56), (70, 66, 62), (108, 88, 70), (146, 118, 90), (190, 160, 120), (222, 196, 154)], float)
STRAW = np.array([(150, 108, 58), (206, 164, 92), (238, 208, 138)], float)
# the root the ants go along: its top row and how thick it is, by column
ROOT = [(0, 10, 1), (4, 8, 2), (9, 7, 4), (15, 7, 5), (21, 8, 5), (27, 8, 5), (33, 9, 5), (38, 10, 4), (43, 11, 3), (47, 12, 2), (50, 13, 1)]
KNUCKLES = [(12, 2), (30, 2)]
TUFTS = [6, 19, 20, 34, 45]


def unblackened(values):
    """every line under the light of the darkest rock goes to the ravine's own shade, crumbs of it go"""
    solid = values[..., 3] > 0
    dark = solid & (values[..., :3].max(axis=2) < 34)
    kept = solid & ~dark
    touching = ndimage.convolve(kept.astype(int), np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), mode='constant')

    values[dark, :3] = DEEP
    values[dark & (touching == 0)] = 0
    labels, count = ndimage.label(values[..., 3] > 0, np.ones((3, 3)))
    for i in range(1, count + 1):
        if (labels == i).sum() < 5:
            values[labels == i] = 0

    return values


def borrowed(name):
    return rgba(Image.open(DRESS / f'{name}.png').convert('RGBA'))


def root(wide=51, tall=17):
    values, chance = np.zeros((tall, wide, 4), float), np.random.default_rng(6)
    columns = [spot[0] for spot in ROOT]
    tops = [round(np.interp(x, columns, [spot[1] for spot in ROOT])) for x in range(wide)]
    for x in range(wide):
        thick = round(np.interp(x, columns, [spot[2] for spot in ROOT]))
        swell = max((more - abs(x - at) // 2 for at, more in KNUCKLES), default=0)
        tops[x] -= max(0, min(1, swell))
        for down in range(thick + max(0, swell)):
            share = down / max(1, thick)
            crack = (x * 3 + down * 7) % 13 == 0 or (x + down) % 17 == 5
            tone = 4.8 - 4.2 * share + chance.uniform(-0.6, 0.6) - (2.2 if crack and down else 0)
            values[tops[x] + down, x] = (*BARK[int(np.clip(round(tone), 0, 5))], 255)

    return values, tops


def tufted(values, tops):
    """straw grown over it, and the ground's up against its end"""
    for i, at in enumerate(TUFTS):
        for blade, lean in enumerate((-1, 0, 1)):
            for up in range(0 if lean == 0 else 2, 4 + (i * 2 + blade) % 3):
                x, y = at + blade + (lean if up > 2 else 0), tops[min(50, at)] + 3 - up
                if 0 <= x < values.shape[1] and 0 <= y < values.shape[0]:
                    values[y, x] = (*STRAW[min(2, up // 2)], 255)


def ants(beat):
    values, tops = root()
    tufted(values, tops)

    return ants_on(image(values), tops, beat)


def build():
    calm = {f'ra-{name}-{i}': image(unblackened(borrowed(f'{name}-{i}'))) for name, count in SHARED.items() for i in range(count)}

    return {**calm, 'ra-wood': image(unblackened(borrowed('rd-wood'))), **{f'ra-ants-{beat}': ants(beat) for beat in range(4)}}
