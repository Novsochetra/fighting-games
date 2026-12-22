"""Egrets on their way over the moat, small and far, in the open line they fly in: fx/mo-skein-0..3.png, each bird
on a beat of its own. White over the blue, and next to nothing over a white cloud: a flock of dark marks
crossed one there and drew two eyes and a mouth on it.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_skein.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_lib import GAME, rgb, stored

# the near egret's own colours (fx/egret-fly): lit, white, shade, far wing, legs; and its bill
TONES = {'l': '#fffcee', 'c': '#eee8d4', 's': '#ccccc2', 'd': '#96a4a6', 'k': '#60747c', 'b': '#c8a060'}
# wings up, half down, down, half up; facing right, the body on the same row of each
BEATS = [
    [
        '..ll...d..',
        '...ll.ds..',
        '...lllds..',
        '....lls...',
        'kksclllllb',
        '...ssdd...',
        '..........',
        '..........',
    ],
    [
        '..........',
        '..........',
        '.lll...dd.',
        '..cllldd..',
        'kksclllllb',
        '...ssdd...',
        '..........',
        '..........',
    ],
    [
        '..........',
        '..........',
        '..........',
        '..........',
        'kksclllllb',
        '...clsdd..',
        '..ccs..d..',
        '..cs......',
    ],
    [
        '..........',
        '..........',
        '..........',
        '...cll....',
        'kkcclllllb',
        '.ccs.sddd.',
        'cs........',
        '..........',
    ],
]
# where each flies from the picture's corner and which beat it is on; the last has fallen behind
LINE = [(80, 18, 0), (66, 13, 3), (53, 12, 1), (39, 7, 2), (26, 5, 0), (6, 0, 3)]
SIZE = (92, 28)


def skein(beat):
    out = np.zeros((SIZE[1], SIZE[0], 4), np.uint8)
    for left, top, start in LINE:
        at = (beat + start) % 4
        # each stroke down lifts it a row
        top += at != 2
        for y, line in enumerate(BEATS[at]):
            for x, mark in enumerate(line):
                if mark != '.':
                    out[top + y, left + x] = (*rgb(TONES[mark]), 255)

    return Image.fromarray(out, 'RGBA')


if __name__ == '__main__':
    for BEAT in range(4):
        stored(skein(BEAT), GAME / f'fx/mo-skein-{BEAT}.png')
