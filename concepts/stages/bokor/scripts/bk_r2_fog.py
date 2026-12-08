"""Round 2's fog for the cable ride, written to art/r2/: the fog band the car passes through
(ride-fog-band.png), soft at a billowed top and foot with no thin wisps, which read as hairlines,
and the cloud floor the car rides over (ride-fog-floor.png), a billowed top rising and falling
along the screen, a soft shoulder, then 0.9 cover to its foot, with a few low humps standing above
the bank. Both are 768 wide and wrap. It also writes v-r2-fog.png, both on a blue-grey ground at
2x, to the folder it is run from. bk_r2_pieces.py draws an earlier ride-fog-band.png: run this one
after it, as this band is the one kept.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_r2_fog.py
"""
import random
from pathlib import Path

import numpy as np
from PIL import Image

ART = Path(__file__).resolve().parents[1] / 'art/r2'
WIDTH = 768
ACROSS = np.arange(WIDTH)[None, :].astype(float)
STEPS = 32


def wave(seed, amplitude):
    # whole waves across the width, so the edge wraps
    rng = random.Random(seed)
    total = np.zeros((1, WIDTH))
    for count in (1, 2, 3, 5, 8, 13):
        swing = rng.uniform(0.5, 1)
        offset = rng.uniform(0, 6.28)
        total = total + swing * np.sin(2 * np.pi * count * ACROSS / WIDTH + offset) / count ** 0.6

    return total * amplitude


def fog_colour(height, down):
    shade = np.clip(down / height, 0, 1)

    return (np.array([238, 243, 242])[None, None, :] * (1 - shade[..., None] * 0.6)
            + np.array([205, 218, 220])[None, None, :] * (shade[..., None] * 0.6))


def eased(share):
    return 0.5 - 0.5 * np.cos(np.pi * share)


def band():
    height = 120
    down = np.arange(height)[:, None].astype(float)
    top = 24 + wave(1, 6)
    foot = 96 + wave(2, 6)
    cover = eased(np.minimum(np.clip((down - top) / 24, 0, 1), np.clip((foot - down) / 24, 0, 1)))

    colour = np.broadcast_to(fog_colour(height, down), (height, WIDTH, 3)).astype('uint8')
    alpha = (np.round(cover * 0.9 * STEPS) / STEPS * 255).astype('uint8')

    return Image.fromarray(np.dstack([colour, alpha]), 'RGBA')


def add_humps(cover, top, down):
    rng = random.Random(3)
    for _ in range(9):
        centre_x = rng.uniform(0, WIDTH)
        reach_x = rng.uniform(40, 90)
        reach_y = rng.uniform(6, 10)
        centre_y = float(top[0, int(centre_x) % WIDTH]) + 6
        for shift in (-WIDTH, 0, WIDTH):
            distance = ((ACROSS - (centre_x + shift)) / reach_x) ** 2 + ((down - centre_y) / reach_y) ** 2
            cover = np.maximum(cover, np.clip(1 - distance, 0, 1) ** 0.7 * 0.75)

    return cover


def floor():
    height = 112
    down = np.arange(height)[:, None].astype(float)
    top = 12 + wave(5, 5)
    cover = eased(np.clip((down - top) / 20, 0, 1)) * 0.9
    cover = add_humps(cover, top, down)

    colour = np.broadcast_to(fog_colour(height, down * 0.5), (height, WIDTH, 3)).astype('uint8')
    alpha = (np.round(cover * STEPS) / STEPS * 255).astype('uint8')

    return Image.fromarray(np.dstack([colour, alpha]), 'RGBA')


def main():
    fog_band = band()
    fog_band.save(ART / 'ride-fog-band.png')
    fog_floor = floor()
    fog_floor.save(ART / 'ride-fog-floor.png')

    ground = Image.new('RGBA', (WIDTH, 250), (70, 95, 110, 255))
    ground.alpha_composite(fog_band, (0, 0))
    ground.alpha_composite(fog_floor, (0, 130))
    ground.convert('RGB').resize((1536, 500), Image.NEAREST).save('v-r2-fog.png')


if __name__ == '__main__':
    main()
