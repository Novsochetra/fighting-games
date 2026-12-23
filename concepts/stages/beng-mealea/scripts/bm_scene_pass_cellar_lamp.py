"""The lamp of the first cellar, which nobody guards: the raiders' clay bowl set down on the end of a stone that was
broken off in the wall, and not on one of the boards they put up for the lamps they do guard.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_cellar_lamp.py
"""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, save

BOARD = 'dress/pass-lamp-shelf-dark.png'
# the bowl's rows in the picture with the board
BOWL = 15
TONES = {'l': '#192532', 'p': '#394f62', 'o': '#4e6678', 'n': '#698491', 'm': '#92a9ac', 'q': '#283a4d', 'g': '#7d8f5c', 'k': '#54683f'}
STONE = (
    '.llllllllllllllll.',
    'lmmgmmnmmmmmgmmnnl',
    'lngknnnnnlnnknnool',
    'lnnnnonnnlonnnoopl',
    'lnoooooonnlooooopl',
    'lpooopooooloopoppl',
    'lppppplpppppppppl.',
    '.llllloooppppqll..',
    '.....lopppppqql...',
    '......lpppqqll....',
    '.......lllll......',
)


def colour(tone):
    return [int(tone[i:i + 2], 16) for i in (1, 3, 5)] + [255]


def lamp():
    out = np.asarray(Image.open(home_of(BACKDROPS / BOARD)).convert('RGBA')).copy()
    out[BOWL:] = 0
    for row, tones in enumerate(STONE):
        for column, tone in enumerate(tones):
            if tone != '.':
                out[BOWL + row, column] = colour(TONES[tone])

    return Image.fromarray(out)


if __name__ == '__main__':
    print(save(lamp(), 'backdrops/beng-mealea/dress/pass-lamp-cellar.png'))
