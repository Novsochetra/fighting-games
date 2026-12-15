"""The lamp lift's shaft, drawn at the game's pixel as one picture (round-5 review row 14): the
painted rock was one tile stacked and turned, so the same lit niche stood in a lattice, the middle
panel was mirrored and the two vines were one vine twice. Now the wall is laid stone by stone
(kr_wall.py's stones, every piece its own), deep in the hill's shade, with two plain iron rails, four
niches of different sizes at uneven heights, two different vines and an old iron bracket.
"""
import numpy as np
from PIL import Image

import kr_wall

WIDTH, HEIGHT = 384, 832
RAILS = (150, 234)
SHADE = np.array([0.72, 0.8, 0.84])
# (left, top, width, height) of each niche; its flame stands at its foot's middle
NICHES = [(48, 54, 18, 24), (302, 172, 22, 28), (84, 314, 20, 26), (282, 442, 18, 22)]
VINES = [(28, 0, 150, 3), (356, 236, 120, 7)]


def wall(seed=5):
    rng = np.random.default_rng(seed)
    out = np.zeros((HEIGHT, WIDTH, 4))
    courses = ['fill1', 'fill2', 'deep']
    for row in range(0, HEIGHT, kr_wall.BLOCK):
        course = courses[int(rng.integers(0, 3))]
        for col in range(0, WIDTH, kr_wall.BLOCK * 2):
            piece = np.asarray(kr_wall.cell(course, int(rng.integers(0, 10 ** 6)), 0.9, course == 'deep', width=kr_wall.BLOCK * 2)).astype(float)
            out[row:row + kr_wall.BLOCK, col:col + kr_wall.BLOCK * 2] = piece[:min(kr_wall.BLOCK, HEIGHT - row)]
    out[..., :3] *= SHADE

    return out


def rails(values):
    for x in RAILS:
        values[:, x - 3:x + 4, :3] = (24, 34, 40)
        values[:, x - 2:x + 2, :3] = (58, 66, 70)
        values[:, x - 1, :3] = (110, 120, 122)
        for y in range(40, HEIGHT, 96):
            values[y:y + 3, x - 5:x + 6, :3] = (40, 46, 50)
            values[y, x - 5:x + 6, :3] = (96, 104, 106)


def niche(values, box):
    # an arched hollow cut in the rock, its lintel lit, a candle burning at its foot
    left, top, width, height = box
    for y in range(top, top + height):
        for x in range(left, left + width):
            arch = (y - top) < width / 2 and ((x - left - width / 2 + 0.5) ** 2 + (y - top - width / 2) ** 2) > (width / 2) ** 2
            if not arch:
                values[y, x, :3] = (12, 18, 24) if x > left + 1 else (8, 12, 16)
    values[top + height - 1, left:left + width, :3] = (60, 70, 76)
    middle = left + width // 2
    values[top + height - 6:top + height - 1, middle - 1:middle + 1, :3] = (220, 204, 160)
    values[top + height - 8:top + height - 6, middle - 1, :3] = (255, 196, 90)
    values[top + height - 9, middle - 1, :3] = (255, 236, 170)


def vine(values, rng, start):
    x, top, length, phase = start
    for y in range(top, min(HEIGHT, top + length)):
        x += int(rng.choice([-1, 0, 0, 0, 1]))
        values[y, x, :3] = (30, 64, 48)
        values[y, x + 1, :3] = (46, 92, 62)
        if (y + phase) % 7 == 0:
            side = -2 if (y // 7) % 2 else 2
            values[y - 1:y + 1, x + side:x + side + 2, :3] = (70, 128, 80)


def bracket(values, x=270, y=120):
    # an old iron bracket bolted to the wall, a short chain off it
    values[y:y + 3, x:x + 12, :3] = (34, 38, 42)
    values[y, x:x + 12, :3] = (92, 98, 100)
    for i in range(8):
        values[y + 3 + i, x + 10 - i, :3] = (34, 38, 42)
    for i in range(12):
        values[y + 3 + i, x + 2, :3] = (60, 64, 66) if i % 2 else (96, 100, 100)


def shaft():
    rng = np.random.default_rng(9)
    values = wall()
    rails(values)
    for box in NICHES:
        niche(values, box)
    for start in VINES:
        vine(values, rng, list(start))
    bracket(values)
    values[..., 3] = 255

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8)).convert('RGB')


def flames():
    # where each niche's flame burns, for the shaft layer's `lights`
    return [[left + width // 2 - 1, top + height - 8] for left, top, width, height in NICHES]
