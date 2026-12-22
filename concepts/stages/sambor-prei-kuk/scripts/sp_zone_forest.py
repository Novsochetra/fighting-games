"""The Dry Forest's own small pieces, drawn a pixel at a time in the colours of what they lie beside:

    dress/fo-chips.png    the raiders' felling axe on the pale chips at the dead tree's foot
    dress/fo-puddle.png   standing water on the creek's floor under the roots, the lantern in it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest.py
"""
import random
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops/sambor-prei-kuk/dress'

# the dead tree's own bleached wood and umber shade (sp_zone_forest_bark.py), the haft's brown and the
# steel of the axes the raiders carry
WOOD = ['f2e3b6', 'e2cf9f', 'b8a47c', 'a0906c']
WOOD_SHADE = ['706a52', '4b4d40', '2a2e2c']
HAFT = ['b6734e', '905e42', '613c31']
STEEL = ['dcc4a4', '7b6a63', '463735', '302221']
SHADOW = ('182830', 118)
CRUMBS = ['8c743a', 'c47c54', 'a05830']
# the creek's water: the forest's shade, the moat's teal, the sky's pale line and the lamp's amber
WATER = ['16262c', '24484c', '3a6a68', '4a7a70']
SHINE = ['c8c8a0', 'e8e0b8', 'fff8dc']
AMBER = ['ffb050', 'ffe2a0']


def rgba(hex_colour, alpha=255):
    return [int(hex_colour[i:i + 2], 16) for i in (0, 2, 4)] + [alpha]


def put(array, x, y, colour, alpha=255):
    if 0 <= y < array.shape[0] and 0 <= x < array.shape[1]:
        array[y, x] = rgba(colour, alpha)


def shadow_under(array, rows):
    """the two rows of cover every standing piece lies on, under whatever it holds"""
    height, width = array.shape[:2]
    solid = array[: height - rows, :, 3].max(axis=0) > 0
    for x in np.nonzero(solid)[0]:
        for y in range(height - rows, height):
            if array[y, x, 3] == 0 and 1 <= x < width - 1:
                put(array, x, y, *SHADOW)


def chip(array, x, y, length, chance):
    for i in range(length):
        put(array, x + i, y, WOOD[min(i, 1) if i < length - 1 else 2])

    put(array, x + length - 1, y + 1, chance.choice(WOOD_SHADE))
    if length > 2:
        put(array, x + 1, y + 1, WOOD[3])


def axe(array, x, y):
    """a felling axe lying, its haft rising to the left, its head turned up to the sun"""
    for i in range(17):
        hx, hy = x + i, y - i // 6
        put(array, hx, hy, HAFT[0] if i % 5 else HAFT[1])
        put(array, hx, hy + 1, HAFT[2])

    head = [(0, -3, 1), (0, -2, 1), (1, -3, 0), (1, -2, 1), (1, -1, 2), (2, -2, 2), (2, -1, 2), (2, 0, 3)]
    for dx, dy, tone in head:
        put(array, x + 17 + dx, y - 2 + dy, STEEL[tone])

    put(array, x + 16, y - 4, STEEL[0])
    put(array, x + 16, y - 5, STEEL[1])


def chips():
    chance = random.Random(22)
    array = np.zeros((10, 42, 4), np.uint8)
    for _ in range(24):
        x, y = min(chance.randint(1, 37), chance.randint(1, 37)), chance.choice([4, 5, 6, 6, 7, 7])
        chip(array, x, y, chance.choice([2, 2, 3, 4]), chance)

    axe(array, 12, 6)
    for x in range(2, 40, 5):
        put(array, x + chance.randint(0, 2), 7, chance.choice(CRUMBS))

    shadow_under(array, 2)

    return array


def puddle(width=48, height=6):
    """still water lying in a dip of the floor, seen from the side: a flat pale face that takes the
    sky, deepening under it to the dark of the roots, the lantern drawn down in it"""
    array = np.zeros((height, width, 4), np.uint8)
    middle = (width - 1) / 2
    for x in range(width):
        reach = 1 - ((x - middle) / middle) ** 2
        deep = max(1, round(reach * (height - 1)))
        put(array, x, 0, SHINE[0] if 2 < x < width - 3 else WATER[2])
        for y in range(1, deep + 1):
            put(array, x, y, WATER[max(0, 3 - y)] if y < deep else WATER[0])

    for x in range(5, width - 5, 6):
        put(array, x, 0, SHINE[1 + (x // 6) % 2])

    lamp = round(middle) + 6
    for dy, tone in ((0, 1), (1, 0), (2, 0)):
        put(array, lamp, dy, AMBER[tone])

    put(array, lamp - 1, 0, AMBER[0])
    put(array, lamp + 1, 0, AMBER[0])

    return array


def saved(array, name):
    Image.fromarray(array, 'RGBA').save(OUT / f'{name}.png', optimize=True)
    print(f'{name}: {array.shape[1]} x {array.shape[0]}')


if __name__ == '__main__':
    saved(chips(), 'fo-chips')
    saved(puddle(), 'fo-puddle')
