"""The leaves that fall in every zone, in six moments of one slow turn (`rework/o-leaves-fall`): a broad fig leaf
gone olive and a narrow one gone to straw. The last moment, curled up, is also how one lies.

    fx/air-turn-<fig|dry>-<0..5>

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_air_leaves.py
"""
import numpy as np
from PIL import Image

import np_cells
from np_art import MISSION, save

SHEET = MISSION / 'chatgpt/rework/o-leaves-fall.png'
CELL, LARGE = 24, 2000
# straw in the light, straw, olive, brown and the two shades, as the painter laid them
TONES = np.array(((212, 182, 122), (190, 152, 94), (166, 142, 74), (146, 92, 56), (122, 100, 52), (92, 66, 38)))
WEIGHTS = (1, 1, 1, 1, 1, 1, 1)
MOMENTS = 6
# what the morning over the lake makes of them, and the brown each has in place of the painter's red one
LOOKS = {'fig': ((0.84, 0.94, 0.84), (128, 108, 58)), 'dry': ((0.98, 1.0, 0.86), (144, 108, 64))}
BROWN = 3
SIZE = 10


def centred(pixels):
    out = Image.new('RGBA', (SIZE, SIZE))
    out.paste(Image.fromarray(pixels), ((SIZE - pixels.shape[1]) // 2, (SIZE - pixels.shape[0]) // 2))

    return out


def build():
    drawn = np_cells.things(np_cells.toned(SHEET, TONES), LARGE, rows=2)
    out = {}
    for row, (kind, (light, brown)) in enumerate(LOOKS.items()):
        tones = TONES.copy()
        tones[BROWN] = brown
        moments = [np_cells.painted(np_cells.reduced(one, CELL, WEIGHTS), tones * np.array(light))
                   for one in drawn[row * MOMENTS:(row + 1) * MOMENTS]]
        out.update({f'air-turn-{kind}-{i}': centred(one) for i, one in enumerate(moments)})

    return out


if __name__ == '__main__':
    pictures = build()
    for name, picture in pictures.items():
        save(picture, f'fx/{name}.png')

    print(len(pictures), 'leaves')
