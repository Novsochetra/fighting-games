"""The minnow a shoal is made of, in the water's own colours, facing right.

    fx/shoal-fish-0..1   9 x 4   a silver minnow, its tail up and down
    fx/shoal-fish-2      9 x 4   the same as it turns over in the light
"""
import numpy as np
from PIL import Image

from bc_water_floor import build as floor
from bc_water_tools import keep_all

MINNOW = {
    'h': (228, 240, 214), 'b': (150, 188, 168), 'd': (30, 78, 80), 'e': (14, 50, 56), 't': (96, 138, 124),
    'w': (246, 248, 230),
}
MINNOWS = [
    ['t...ddd..', '.tddbbbd.', '..bhhhbeb', '.t..bbb..'],
    ['....ddd..', 'ttddbbbd.', '..bhhhbeb', '....bbb..'],
    ['....ddd..', 'ttbhhhbd.', '..wwwwheb', '....hhb..'],
]


def minnow(rows):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, name in enumerate(row):
            if name != '.':
                out[y, x] = (*MINNOW[name], 255)

    return Image.fromarray(out)


if __name__ == '__main__':
    keep_all({**floor(), **{f'shoal-fish-{i}': minnow(rows) for i, rows in enumerate(MINNOWS)}})
    print('floor and fish written')
