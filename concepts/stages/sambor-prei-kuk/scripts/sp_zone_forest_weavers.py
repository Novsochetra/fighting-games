"""The weaver birds' nests on the liana over the Dry Forest's gully (sp_zone_forest_liana.py): three flasks of woven grass, each
with its chamber and the long sleeve the bird goes in by, swinging a little, and one painted bird at work: it sits on the
liana, clings to a sleeve, beats its wings, goes in and comes out.

    dress/fo-weavers-0..5.png   laid over `fo-liana`, on its own canvas and spot

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_weavers.py
"""
import numpy as np
from PIL import Image

from sp_painted import FLIP, animal
from sp_zone_forest_ink import canvas, put, saved
from sp_zone_forest_liana import HEIGHT, WIDTH

# dry grass as it bleaches, from the sun on it to the shade under a chamber
GRASS = ['f0dda0', 'd8b96e', 'b8944c', '94743c', '6c5836', '4c4a3a', '35423f']
# a sparrow's coat in the straw yellow of a weaver
BUFF = dict(sat=1.15, light=1.05, air=(214, 170, 84), share=0.25)
# (the column it is tied at, the row, how long its neck, its chamber's half width and half height, its sleeve's length,
# which side the sleeve hangs)
NESTS = [(66, 66, 5, 5.2, 7, 9, 1), (80, 58, 9, 6.4, 8.5, 14, -1), (92, 44, 4, 4.4, 6, 7, 1)]
# (how each nest is swung, what the bird does, its left column and its foot's row)
FRAMES = [
    ((0, 0, 0), 'sits', (37, 61)), ((0, 1, 0), 'looks', (37, 61)), ((1, 0, 0), 'clings', (75, 97)), ((0, 1, 1), 'beats', (75, 98)),
    ((0, 1, 0), 'goes_in', (72, 103)), ((1, 0, 1), None, None),
]


def birds():
    sits = animal('bc-life-birds', 8, box=(90, 0, 113, 19), width=11, **BUFF)
    clings = sits.transpose(Image.Transpose.ROTATE_270)

    return {'sits': sits, 'looks': sits.transpose(FLIP), 'clings': clings, 'beats': animal('bs-life-birds', 3, width=12, flip=True, **BUFF),
            'goes_in': clings.crop((0, clings.height - 5, clings.width, clings.height))}


def woven(array, x, y, light):
    """strands laid over and under one another: `light` from 0 in the sun to 6"""
    strand = ((x + y) % 4 == 0) - ((x - 2 * y) % 5 == 0)
    put(array, x, y, GRASS[int(np.clip(round(light + 0.9 * strand), 0, 6))])


def nest(array, shape, swing):
    at, row, neck, wide, tall, sleeve, side = shape
    middle = row + neck + tall
    for y in range(row, int(middle + tall + sleeve * 0.4) + 1):
        down = (y - middle) / tall
        half = wide * max(0, 1 - down ** 2) ** 0.5 if down > -0.35 else wide * 0.94 * max(0.14, (y - row) / (middle - 0.35 * tall - row)) ** 1.5
        shift = swing * (y - row) / (middle - row)
        for x in range(int(np.ceil(at + shift - half)), int(np.floor(at + shift + half)) + 1):
            across = (x - at - shift) / max(1, half)
            woven(array, x, y, 2.4 + 1.9 * across + 1.3 * max(-1, down))

    sleeved(array, shape, swing)


def sleeved(array, shape, swing):
    at, row, neck, wide, tall, sleeve, side = shape
    top = round(row + neck + tall * 1.5)
    at = round(at + swing + side * wide * 0.42)
    for y in range(top, top + round(tall * 0.5) + sleeve):
        for dx in range(-2, 3):
            woven(array, at + dx, y, 2.2 + 0.9 * dx + (y < top + 5))

    foot = top + round(tall * 0.5) + sleeve
    # its hem frays into single stalks
    for dx, long in ((-2, 2), (-1, 0), (0, 3), (1, 1), (2, 4)):
        for y in range(foot, foot + long):
            put(array, at + dx, y, GRASS[2 + (dx > 0)])


def bird(array, picture, spot):
    left, foot = spot
    rows = np.asarray(picture)
    seen = rows[..., 3] > 0
    array[foot + 1 - rows.shape[0]:foot + 1, left:left + rows.shape[1]][seen] = rows[seen]


def frame(swings, does, spot):
    array = canvas(WIDTH, HEIGHT)
    for shape, swing in zip(NESTS, swings):
        nest(array, shape, swing)

    if does:
        bird(array, birds()[does], spot)

    return array


if __name__ == '__main__':
    for number, pose in enumerate(FRAMES):
        saved(frame(*pose), f'dress/fo-weavers-{number}.png')
