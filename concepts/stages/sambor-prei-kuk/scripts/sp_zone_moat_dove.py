"""The moat's second dove, so no screen has one bird twice: settled down on the coping, looking the other way,
in the colours of `dress/dove-0`. dress/mo-dove-0..2.png: awake, her head drawn in, her tail lifted.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_dove.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_lib import GAME, rgb, stored

TONES = {
    '1': '#16262c', '2': '#43292c', '3': '#554041', '4': '#3f4b4f', '5': '#3b6070', '6': '#5f595c', '7': '#8e6458', '8': '#547781',
    '9': '#726f70', 'a': '#8a726a', 'b': '#ad6e5d', 'c': '#938b83', 'd': '#ab8575', 'e': '#ba9f95', 'f': '#f4c696',
}
AWAKE = [
    '...cc9...........',
    '..9c996..........',
    '..cc199..........',
    '.6cfffdb.........',
    '..effdbbb77......',
    '.effdbeddb7764...',
    '.dffdbcdac79664..',
    '.adffdaac96356884',
    '..3ddda76334.5c9.',
]
DRAWN_IN = [
    '.................',
    '.................',
    '...cc99..........',
    '..9c9969b........',
    '..cc399dbb77.....',
    '.6cffbeddb7764...',
    '.dffdbcdac79664..',
    '.adffdaac96356884',
    '..3ddda76334.5c9.',
]
TAIL_UP = [*AWAKE[:6], '.dffdbcdac7966889', '.adffdaac9635684c', '..3ddda76334.....']


if __name__ == '__main__':
    for AT, POSE in enumerate((AWAKE, DRAWN_IN, TAIL_UP)):
        OUT = np.zeros((len(POSE), len(POSE[0]), 4), np.uint8)
        for Y, LINE in enumerate(POSE):
            for X, MARK in enumerate(LINE):
                if MARK != '.':
                    OUT[Y, X] = (*rgb(TONES[MARK]), 255)
        stored(Image.fromarray(OUT, 'RGBA'), GAME / f'dress/mo-dove-{AT}.png')
