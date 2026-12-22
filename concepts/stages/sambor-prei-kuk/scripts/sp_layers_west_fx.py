"""What moves in the western zones' air, into fx/: shafts of dust that all lean one way, sun through leaves
on the ground, the low dust that drifts, and the birds that fly across, a few wing beats each.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_west_fx.py [name ...]
"""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import GAME, save
from sp_layers_west_kit import FOLDER, image, turned
from sp_zone_ravine_birds import flying

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
SUN = (255, 226, 164)
# every shaft of the mission leans this far right for a row down
SLOPE = 0.45


def dithered(cover, levels=14):
    height, width = cover.shape
    threshold = BAYER[np.arange(height)[:, None] % 4, np.arange(width)[None] % 4]
    level = np.floor(cover * levels)

    return np.clip((level + (threshold < cover * levels - level)) / levels, 0, 1)


def light(cover, colour=SUN):
    # added onto the picture by the game: black adds nothing
    values = np.array(colour)[None, None] * dithered(np.clip(cover, 0, 1))[..., None]

    return image(np.dstack([values, np.where(values.max(axis=2) > 0, 255, 0)]))


def shaft(wide, rows, seed, spread=0.35):
    # a few rays side by side in one shaft, wider and thinner toward the ground, dust standing in them
    rng = np.random.default_rng(seed)
    width = int(wide * (1 + spread) + rows * SLOPE) + 8
    ys, xs = np.mgrid[0:rows, 0:width]
    down = ys / rows
    along = (xs - 4 - ys * SLOPE) / (wide * (1 + spread * down))
    rays = sum(strength * np.exp(-((along - at) / size) ** 2)
               for at, size, strength in ((0.3, 0.16, 0.9), (0.55, 0.1, 0.6), (0.78, 0.09, 0.75)))

    rays *= np.clip(along * 5, 0, 1) * np.clip((1 - along) * 5, 0, 1)
    fade = np.clip(down * 5, 0, 1) * (1 - down) ** 0.7
    dust = ndimage.gaussian_filter(rng.random((rows, width)), (5, 3))
    dust = (dust - dust.min()) / np.ptp(dust)

    return light(rays * fade * (0.55 + 0.6 * dust))


def dapple(width, rows, seed):
    # round spots of sun seen on edge: flat, apart, brightest in the middle of the patch
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:rows, 0:width]
    cover = np.zeros((rows, width))
    for i in range(width // 9):
        x, y = (i + rng.uniform(0.2, 0.8)) * 9, rng.uniform(1.5, rows - 2)
        reach = rng.uniform(1.6, 4.4)
        inside = np.hypot((xs - x) / reach, (ys - y) / max(0.7, reach * 0.36))
        cover += np.where(inside < 0.6, 1, np.where(inside < 1.1, 0.5, 0)) * rng.uniform(0.5, 1)

    return light(np.minimum(cover, 1) * np.clip(1.5 - np.abs(xs / width - 0.5) * 2.6, 0, 1))


def low_dust(width, rows, seed, tones=((206, 188, 146), (226, 210, 168), (240, 228, 192))):
    # a bank of dust in three flat tones, thicker at its foot; the noise turns round, so its ends meet.
    # Its layer is laid on thin (`alpha`), so no pixel here is half clear
    rng = np.random.default_rng(seed)
    cover = np.zeros((rows, width))
    for size, strength in ((30, 1.0), (13, 0.7), (6, 0.35)):
        cloud = ndimage.gaussian_filter(rng.random((rows, width)), (size / 4.5, size), mode=('nearest', 'wrap'))
        cover += strength * (cloud - cloud.mean()) / cloud.std()

    down = np.linspace(0, 1, rows)[:, None]
    threshold = BAYER[np.arange(rows)[:, None] % 4, np.arange(width)[None] % 4]
    cover = cover * 0.24 + down * 1.5 - 0.72 + (threshold - 0.5) * 0.16
    values = np.zeros((rows, width, 4))
    for level, tone in zip((0, 0.32, 0.7), tones):
        values[cover > level] = (*tone, 255)

    return image(values)


# where the front dust lies, round a strip 1344 long: (its middle, half its width, how high it stands)
BANKS = [(60, 96, 15), (212, 64, 9), (366, 118, 20), (560, 70, 12), (742, 88, 17), (884, 46, 8), (1040, 124, 21), (1238, 74, 13)]


def dust_banks(width, rows, seed, tones=((206, 188, 146), (226, 210, 168), (240, 228, 192))):
    # low banks apart from each other, each worn thin at its top and both its ends: a strip that ran on
    # showed as a pale ruled box over the stone it lay on
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:rows, 0:width]
    noise = ndimage.gaussian_filter(rng.random((rows, width)), (2, 9), mode=('nearest', 'wrap'))
    noise = (noise - noise.mean()) / noise.std()
    cover = np.full((rows, width), -9.0)
    for middle, half, tall in BANKS:
        along = ((xs - middle + width / 2) % width - width / 2) / half
        crest = rows - tall * np.clip(1 - along ** 2, 0, 1) ** 1.3 - 2.2 * noise * (np.abs(along) < 1)
        cover = np.maximum(cover, np.where(np.abs(along) < 1, (ys - crest) / 9 - 0.9 * np.abs(along) ** 3, -9))

    threshold = BAYER[ys % 4, xs % 4]
    values = np.zeros((rows, width, 4))
    for level, tone in zip((0, 0.75, 1.5), tones):
        values[cover - level > threshold] = (*tone, 255)

    return image(values)


def egret(beat, frames=4):
    # the moat's own egrets, turned to face right as every flying picture does
    flock = Image.open(GAME / 'sprites/lake/sp-egret.png').convert('RGBA')
    wide = flock.width // frames

    return turned(flock.crop((beat * wide, 0, (beat + 1) * wide, flock.height)))


FX = {
    'shaft-wide': lambda: shaft(46, 190, 3),
    'shaft-thin': lambda: shaft(20, 170, 8),
    'dapple-long': lambda: dapple(90, 10, 4),
    'dapple-short': lambda: dapple(52, 8, 9),
    **{f'hornbill-{i}': (lambda i=i: flying(i)) for i in range(3)},
    **{f'egret-fly-{i}': (lambda i=i: egret(i)) for i in range(4)},
}

# drifting layers, each twice as wide as its noise turns round in
DUST = {
    'dust-low-back': lambda: low_dust(1008, 46, 21),
    'dust-low-front': lambda: dust_banks(1344, 34, 22),
}

if __name__ == '__main__':
    for name in sys.argv[1:] or [*FX, *DUST]:
        done = {**FX, **DUST}[name]()
        save(done, f'{FOLDER}/{name}.png' if name in DUST else f'{FOLDER}/fx/{name}.png', 48)
        print(name, done.size)
