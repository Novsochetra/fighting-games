"""Bokor's light sprites, written to art/: a lamp's and a candle's round halo (fx-halo-amber,
fx-halo-candle), a flat pool of light on the floor in amber and in cool daylight (fx-pool-amber,
fx-pool-cool), the cone under a lamp (fx-cone-amber) and a shaft of daylight (fx-shaft-cool). Each
is one colour with a cover stepped to a few levels and ordered-dithered between them, so no hard
rim shows. It also writes v-fx.png, all six on a dark ground at 3x, to the folder it is run from.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_light_sprites.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

ART = Path(__file__).resolve().parents[1] / 'art'
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
LEVELS = 6
AMBER = (255, 210, 122)
COOL = (206, 232, 226)


def dithered(cover):
    height, width = cover.shape
    threshold = BAYER[np.arange(height)[:, None] % 4, np.arange(width)[None, :] % 4]
    level = np.floor(cover * LEVELS)
    between = cover * LEVELS - level

    return (level / LEVELS + np.where(threshold < between, 1 / LEVELS, 0)).clip(0, 1)


def light(cover, colour, name, peak):
    height, width = cover.shape
    values = np.zeros((height, width, 4), 'uint8')
    values[..., :3] = colour
    values[..., 3] = (dithered(cover) * peak * 255).astype('uint8')
    image = Image.fromarray(values, 'RGBA')
    image.save(ART / name)

    return image


def halo(size, power):
    rows, columns = np.mgrid[0:size, 0:size]
    centre = (size - 1) / 2
    distance = np.hypot(columns - centre, rows - centre) / (size / 2)

    return np.clip(1 - distance, 0, 1) ** power


def pool(width, height, power):
    rows, columns = np.mgrid[0:height, 0:width]
    distance = np.hypot((columns - (width - 1) / 2) / (width / 2), (rows - (height - 1) / 2) / (height / 2))

    return np.clip(1 - distance, 0, 1) ** power


def cone(width, height, top, rise=0.35):
    # narrow at the lamp, wide at the floor, brighter toward the floor
    rows, columns = np.mgrid[0:height, 0:width]
    down = rows / (height - 1)
    half = (top + (width - top) * down) / 2
    side = np.clip(1 - np.abs(columns - (width - 1) / 2) / np.maximum(half, 0.5), 0, 1)

    return side ** 1.2 * (rise + (1 - rise) * down ** 1.5)


def preview(lights):
    ground = Image.new('RGBA', (400, 180), (40, 60, 66, 255))
    for i, image in enumerate(lights):
        ground.alpha_composite(image, (8 + i * 66, 8))

    ground.convert('RGB').resize((1200, 540), Image.NEAREST).save('v-fx.png')


def main():
    halo_amber = light(halo(64, 2.2), AMBER, 'fx-halo-amber.png', 0.55)
    halo_candle = light(halo(24, 2.0), AMBER, 'fx-halo-candle.png', 0.55)
    pool_amber = light(pool(60, 14, 1.4), AMBER, 'fx-pool-amber.png', 0.5)
    pool_cool = light(pool(60, 14, 1.4), COOL, 'fx-pool-cool.png', 0.45)
    cone_amber = light(cone(48, 80, 10), AMBER, 'fx-cone-amber.png', 0.42)
    shaft_cool = light(cone(72, 160, 36, rise=0.55), COOL, 'fx-shaft-cool.png', 0.38)

    preview([halo_amber, halo_candle, pool_amber, cone_amber, shaft_cool, pool_cool])


if __name__ == '__main__':
    main()
