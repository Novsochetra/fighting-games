"""The cooking fire's smoke: Beng Mealea's own column of smoke, its soft edge made hard, in this zone's few colours.

    fx/yard-smoke-*.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_smoke.py
"""
import numpy as np
from PIL import Image, ImageFilter

from sd_art import CACHE, GAME, save, sheet
from sd_one_sheet import pixelized

FRAMES = [GAME / f'backdrops/beng-mealea/fx/smoke-{i}.png' for i in range(8)]
COLOURS = 5
# fainter than this it is left out
THIN = 60
# a ragged edge of single pixels is rounded off over this many
ROUND = 5


def hardened(path):
    smoke = Image.open(path).convert('RGBA')
    pixels = np.asarray(smoke.filter(ImageFilter.MedianFilter(ROUND))).copy()
    pixels[..., 3] = np.where(pixels[..., 3] > THIN, 255, 0)

    return Image.fromarray(pixels)


if __name__ == '__main__':
    smoke = [hardened(path) for path in FRAMES]
    done = pixelized('road-smoke', [(frame, frame.size) for frame in smoke], COLOURS)
    for i, frame in enumerate(done):
        save(frame, f'fx/yard-smoke-{i}.png')

    print(sheet(done, CACHE / 'look-smoke.png', scale=4, across=8))
