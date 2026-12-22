"""The weaver birds' nests on the liana over the Dry Forest's gully (sp_zone_forest_liana.py): three flasks of woven grass, each
with its chamber and the long sleeve the bird goes in by, swinging a little, and one bird at work: it sits on the liana,
clings to a sleeve, beats its wings, goes in and comes out.

    dress/fo-weavers-0..5.png   laid over `fo-liana`, on its own canvas and spot

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_weavers.py
"""
import numpy as np

from sp_zone_forest_ink import canvas, outlined, put, saved
from sp_zone_forest_liana import HEIGHT, WIDTH

# dry grass as it bleaches, from the sun on it to the shade under a chamber
GRASS = ['f0dda0', 'd8b96e', 'b8944c', '94743c', '6c5836', '4c4a3a', '35423f']
# (the column it is tied at, the row, how long its neck, its chamber's half width and half height, its sleeve's length,
# which side the sleeve hangs)
NESTS = [(66, 66, 5, 5.2, 7, 9, 1), (80, 58, 9, 6.4, 8.5, 14, -1), (92, 44, 4, 4.4, 6, 7, 1)]
INKS = {'y': 'f0c850', 'g': 'c89a38', 'b': '7e5a34', 'd': '4a3626', 'k': '20262a', 'c': 'e0b868', 'w': 'a87c48', 't': '5c4630'}
# the bird, 11 wide: on the liana, clinging, its wings out
PERCHED = ['...yyyy....', '.kkykyyb...', '...kyygbb..', '...ccybwwb.', '...cccgbwbd', '....cccg.dt', '.....k.....']
CLINGING = ['.....yy....', '...kkkyy...', '....cyyb...', '....ccbwb..', '....ccbwd..', '.....cdd...', '......td...', '.......t...']
BEATING = ['w....yy..w.', 'bw.kkkyybwb', '.bwwcyybww.', '..bwccbbw..', '....cccb...', '.....cdd...', '......td...', '.......t...']
GOING_IN = ['....cbd....', '....dbd....', '.....td....', '.....t.d...']
# (how each nest is swung, the bird, its left column and its first row)
FRAMES = [
    ((0, 0, 0), PERCHED, (38, 54)), ((0, 1, 0), PERCHED, (38, 55)), ((1, 0, 0), CLINGING, (76, 88)), ((0, 1, 1), BEATING, (76, 89)),
    ((0, 1, 0), GOING_IN, (71, 97)), ((1, 0, 1), None, None),
]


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


def bird(array, rows, spot):
    drawn = canvas(WIDTH, HEIGHT)
    for dy, row in enumerate(rows):
        for dx, ink in enumerate(row):
            if ink != '.':
                put(drawn, spot[0] + dx, spot[1] + dy, INKS[ink])

    outlined(drawn, INKS['d'])
    seen = drawn[..., 3] > 0
    array[seen] = drawn[seen]


def frame(swings, rows, spot):
    array = canvas(WIDTH, HEIGHT)
    for shape, swing in zip(NESTS, swings):
        nest(array, shape, swing)

    if rows:
        bird(array, rows, spot)

    return array


if __name__ == '__main__':
    for number, pose in enumerate(FRAMES):
        saved(frame(*pose), f'dress/fo-weavers-{number}.png')
