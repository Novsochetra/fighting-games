"""The fireflies that have found the ledge under the rim of the shaft, and the light that moves on its basin: each goes
a way of its own round the white flowers, and is out for a while of every turn.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_hoist_glow.py

`ride/hoist-glow-0..7`, on the shaft's columns from LEFT and its rows from TOP.
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_scene_hoist_moon import BASIN, LEDGE

LEFT, TOP, SIZE, FRAMES = 478, 92, (116, 78), 8
CORE, ROUND, FAINT = (246, 255, 196), (196, 232, 120), (120, 178, 104)
GLINT = (239, 255, 240)
COUNT = 13


def ways(seed=4):
    """Each one's middle, how wide and how tall its round is, and where on it and in its glowing it sets off."""
    random = np.random.default_rng(seed)
    out = []
    for i in range(COUNT):
        near = i % 3 > 0
        x = random.normal(548, 20) if near else random.uniform(LEFT + 12, LEFT + SIZE[0] - 12)
        y = random.normal(136, 7) if near else random.uniform(TOP + 10, 132)
        out.append((x, y, random.uniform(2, 7), random.uniform(1.5, 4), random.uniform(0, 6.28), int(random.integers(FRAMES)), random.choice((-1, 1))))

    return out


def glow(frame):
    pixels = np.zeros((SIZE[1], SIZE[0], 4), np.uint8)
    turn = frame / FRAMES * 2 * np.pi
    for x, y, wide, tall, start, lit_at, way in ways():
        column = round(x + wide * np.cos(start + turn * way)) - LEFT
        row = round(min(LEDGE - 3, y + tall * np.sin(start * 1.3 + turn * way))) - TOP
        bright = (1, 1, 0.7, 0.4, 0, 0, 0.4, 0.8)[(frame + lit_at) % FRAMES]
        if not bright or not (2 <= column < SIZE[0] - 2 and 2 <= row < SIZE[1] - 2):
            continue

        for across, down in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            pixels[row + down, column + across] = (*(ROUND if bright > 0.6 else FAINT), 150 if bright > 0.6 else 90)

        if bright == 1:
            for across, down in ((-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, 1), (1, -1), (-1, 1)):
                pixels[row + down, column + across] = (*FAINT, 70)

        pixels[row, column] = (*CORE, 255) if bright > 0.6 else (*ROUND, 230)

    for i, (at, long) in enumerate(((5, 4), (12, 6), (19, 3))):
        shift = (0, 1, 2, 1, 0, -1, -2, -1)[(frame + i * 3) % FRAMES]
        row, column = LEDGE - TOP + 1 + i % 2, BASIN[0] - LEFT + at + shift
        pixels[row, column:column + long - (frame + i) % 2] = (*GLINT, 210)

    return Image.fromarray(pixels)


if __name__ == '__main__':
    for frame in range(FRAMES):
        print(save(glow(frame), f'backdrops/beng-mealea/ride/hoist-glow-{frame}.png', most=40, soft=True))
