"""The sheet of the lake's single things, `baray-parts`. It was painted at another size than asked: `baray-parts-1-own` and
`baray-arch-own` are the same paintings on their own pixels, one of them a pixel of the game."""
from functools import cache

import numpy as np
from PIL import Image

from pk_wall_painted_cut import PAINTINGS, keyed

PARTS, ARCH = 'baray-parts-1-own', 'baray-arch-own'
# what is on the sheet; the painting `baray-arch-own` has only the old landing
BOXES = {'boat': (6, 12, 170, 72), 'devil': (308, 6, 369, 112), 'drain': (158, 72, 218, 113), 'steps': (104, 115, 255, 148),
         'bank': (5, 156, 367, 200), 'tongue': (5, 86, 121, 121)}


@cache
def own(name):
    return np.array(Image.open(PAINTINGS / f'{name}.png').convert('RGB')).astype(float)


def part(name):
    return keyed(own(PARTS), BOXES[name])
