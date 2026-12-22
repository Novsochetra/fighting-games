"""Light for the last four zones, drawn in whole steps with an ordered dither and never blurred: beams
of day with dust in them, halos, pools on a floor and dapple. Bright on black: the game adds them.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_east_light.py [name ...]
"""
import sys

import numpy as np
from PIL import Image

from sp_art import GAME
from sp_life import doves

FX = GAME / 'backdrops/sambor-prei-kuk/fx'
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
STEPS = 9

LEAF = [(150, 160, 60), (244, 236, 150)]
DAY = [(64, 104, 136), (206, 232, 244)]
LAMP = [(196, 92, 24), (255, 208, 120)]
NOON = [(190, 176, 120), (255, 250, 224)]


def stepped(strength, colours, grit=0.9):
    # `strength` 0 to 1 in whole steps, the edge between two steps broken by a dither
    height, width = strength.shape
    grain = np.tile(BAYER, (height // 4 + 1, width // 4 + 1))[:height, :width]
    level = np.floor(np.clip(strength, 0, 1) * STEPS + grain * grit) / STEPS
    low, high = (np.array(colour, float) for colour in colours)
    out = (low + (high - low) * level[..., None]) * level[..., None]

    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8), 'RGB')


def beam(size, top, foot, colours, *, slant=0.0, seed=1, power=1.0):
    # a shaft `top` wide where it enters, `foot` wide where it lands, made of streaks, dust in it
    width, height = size
    dice = np.random.default_rng(seed)
    y, x = np.mgrid[0:height, 0:width].astype(float)
    down = y / height
    wide = top + (foot - top) * down
    middle = top / 2 + max(0, (width - foot - 2)) * (down if slant else 0) + (0 if slant else (width - top) / 2)
    across = (x - middle) / (wide / 2)
    body = np.clip(1.25 - np.abs(across) ** 2 * 1.25, 0, 1)
    streaks = sum(np.sin(across * k + p) for k, p in zip(dice.uniform(3, 14, 4), dice.uniform(0, 6, 4))) / 4
    strength = body * (0.72 + 0.28 * streaks) * (1 - 0.6 * down ** 1.3) * np.clip((height - y) / 26, 0, 1) * power
    motes = (dice.random((height, width)) > 0.985) & (body > 0.25)
    strength = strength + motes * 0.3 * body

    # a beam crosses pictures full of detail, where a dither would read as a net
    return stepped(strength, colours, 0.25)


def halo(across, down, colours, power=1.0, curve=1.6):
    y, x = np.mgrid[0:down, 0:across].astype(float)
    far = np.hypot((x + 0.5) / across * 2 - 1, (y + 0.5) / down * 2 - 1)

    return stepped(np.clip(1 - far, 0, 1) ** curve * power, colours)


def dapple(width, height, seed, colours):
    # sun through leaves on a floor seen edge-on: flat broken discs, brightest in the middle
    dice = np.random.default_rng(seed)
    y, x = np.mgrid[0:height, 0:width].astype(float)
    strength = np.zeros((height, width))
    for _ in range(width // 5):
        at, row = dice.normal(width / 2, width / 5), dice.uniform(1, height - 1)
        reach = dice.uniform(3, 8)
        spot = 1 - np.hypot((x - at) / reach, (y - row) / 1.6)
        strength = np.maximum(strength, np.clip(spot, 0, 1) ** 0.6 * (1 - abs(at / width - 0.5)))

    return stepped(strength, colours)


FIG = {
    'fig-fan': lambda: fan((300, 190), LEAF),
    'fig-beam': lambda: beam((120, 176), 34, 58, LEAF, slant=1, seed=5),
    'fig-dapple-a': lambda: dapple(96, 9, 3, LEAF),
    'fig-dapple-b': lambda: dapple(64, 9, 8, LEAF),
    'lamp-halo': lambda: halo(64, 64, LAMP, 0.9),
    'candle-halo': lambda: halo(36, 36, LAMP, 0.9),
    'lamp-pool': lambda: halo(72, 12, LAMP, 0.9, 0.9),
}


def fan(size, colours):
    # three beams side by side from one break in the leaves, no two alike
    whole = np.zeros((size[1], size[0], 3), np.uint8)
    for x, wide, foot, seed, power in ((0, 22, 40, 2, 0.8), (52, 40, 66, 5, 1.0), (128, 14, 26, 9, 0.7)):
        one = np.asarray(beam((170, size[1]), wide, foot, colours, slant=1, seed=seed, power=power))
        whole[:, x:x + 170] = np.maximum(whole[:, x:x + 170], one)

    return Image.fromarray(whole)


DIG = {
    'dig-day-wide': lambda: beam((150, 176), 84, 124, DAY, slant=1, seed=11, power=0.95),
    'dig-day': lambda: beam((96, 176), 40, 66, DAY, slant=1, seed=14, power=0.95),
    'dig-day-pool': lambda: halo(112, 12, DAY, 0.8, 0.8),
}


def wash(size, colours, power):
    # one soft fall of light over a whole sky, in steps too small to see: a dither lay on the open sky as a net
    width, height = size
    y, x = np.mgrid[0:height, 0:width].astype(float)
    far = np.hypot((x + 0.5) / width * 2 - 1, (y + 0.5) / height * 2 - 1)
    strength = np.round(np.clip(1 - far, 0, 1) * power * 96) / 96
    low, high = (np.array(colour, float) for colour in colours)
    out = (low + (high - low) * strength[..., None]) * strength[..., None]

    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8), 'RGB')


TERRACE = {
    # noon stands almost overhead: broad steep falls of light, hardly slanted
    'noon-fall': lambda: beam((190, 190), 96, 150, NOON, slant=1, seed=23, power=0.7),
    'calm-wash': lambda: wash((420, 200), [(150, 104, 48), (255, 224, 160)], 0.55),
}


LIGHTS = {**FIG, **DIG, **TERRACE}


if __name__ == '__main__':
    FX.mkdir(parents=True, exist_ok=True)
    for name in [name for name in sys.argv[1:] if name in LIGHTS] or LIGHTS:
        LIGHTS[name]().quantize(64 if name == 'calm-wash' else 32).convert('RGB').save(FX / f'{name}.png', optimize=True)

    if not sys.argv[1:] or 'doves' in sys.argv:
        flying = doves()
        for at, pose in enumerate(('dove-2', 'dove-3', 'dove-4')):
            flying[pose].save(FX / f'dove-fly-{at}.png', optimize=True)
