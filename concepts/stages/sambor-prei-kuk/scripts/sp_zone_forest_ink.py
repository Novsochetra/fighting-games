"""The Dry Forest's own inks and the few ways its pieces are laid with them, a pixel at a time."""
import random
from pathlib import Path

import numpy as np
from PIL import Image

ART = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops/sambor-prei-kuk'

# the kit's own tones (fill-, mat-, fringe-sp-forest.png), so a piece set into its ground is of it:
# laterite from its lit cream to its dark rust, the grey stones, the cool teal of its shade, the
# near black of its gaps, and its dry grass
LIT = ['e1cd8d', 'dad8a5', 'd0b47a', 'ceb486']
RUST = ['d08c4b', 'bb6f3e', '975338', '7e4834', '6b4031', '59382f', '4a322f', '402728', '342529']
STONE = ['ceb486', 'aa9769', '997e5a', '7a6856', '605649', '4a4442']
TEAL = ['484d4c', '33484e', '2b3b43', '232d39', '161e29', '0e161d']
GRASS = ['e1cd8d', 'd0b47a', 'be9c54', '9c9652', '7a6038', '5c5436']
ROOT = ['ceb486', 'aa9769', '967858', '7a6856', '5c5436']
WOOD = ['d0b47a', 'be9c54', '967858', '7a6038', '5c5436', '402728']
SHADOW = ('161e29', 110)


def rgba(colour, alpha=255):
    return [int(colour[i:i + 2], 16) for i in (0, 2, 4)] + [alpha]


def canvas(width, height):
    return np.zeros((height, width, 4), np.uint8)


def put(array, x, y, colour, alpha=255):
    if 0 <= y < array.shape[0] and 0 <= x < array.shape[1]:
        array[y, x] = rgba(colour, alpha)


def is_solid(array, x, y):
    return 0 <= y < array.shape[0] and 0 <= x < array.shape[1] and array[y, x, 3] > 0


def outlined(array, colour='0e161d', sides=((0, 1), (0, -1), (1, 0), (-1, 0))):
    """a dark line round whatever is drawn, outside it"""
    solid = array[..., 3] > 0
    # with a margin, or what touches one edge of the picture is outlined on the other
    apart = np.pad(solid, 1)
    ring = np.zeros_like(apart)
    for dx, dy in sides:
        ring |= np.roll(np.roll(apart, dy, axis=0), dx, axis=1)

    array[ring[1:-1, 1:-1] & ~solid] = rgba(colour)

    return array


def stroke(array, points, colour, chance=None, skip=0.0):
    for x, y in points:
        if chance is None or chance.random() >= skip:
            put(array, round(x), round(y), colour)


def wavy(start, length, chance, lean=0.0):
    """a root or a blade hanging down, wandering a little as it goes"""
    x, y = start
    points = []
    for i in range(length):
        points.append((x, y + i))
        if chance.random() < 0.3:
            x += chance.choice([-1, 1]) if not lean else (1 if chance.random() < lean else -1)

    return points


def blade(array, x, y, height, chance, down=False):
    """a dry grass blade, standing up from (x, y) or hanging down from it, lit along its tip"""
    step = 1 if down else -1
    bend = chance.choice([-1, 0, 0, 1])
    for i in range(height):
        tone = GRASS[1] if i > height * 0.6 else GRASS[2 + (i * 3 // max(1, height))]
        put(array, x + (bend if i > height // 2 else 0), y + step * i, tone)


def shadow_under(array, rows):
    """the two rows of cover a standing piece lies on"""
    height, width = array.shape[:2]
    solid = array[: height - rows, :, 3].max(axis=0) > 0
    for x in np.nonzero(solid)[0]:
        for y in range(height - rows, height):
            if array[y, x, 3] == 0 and 1 <= x < width - 1:
                put(array, int(x), y, *SHADOW)


def saved(array, path):
    path = ART / path
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(array, 'RGBA').save(path, optimize=True)
    print(f'{path.name}: {array.shape[1]} x {array.shape[0]}')


def chances(seed):
    return random.Random(seed)
