"""The top of the far stub tower in the moat's middle wood (`moat-mid.png`), laid pixel by pixel in that layer's own
colours: its last storey broken open, the sunny west wall still standing in a tooth, the east one a stump, dry grass
in the bowl between. The painting it is cut from has a tree on it, and the ravine and the fig have theirs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_shard.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_lib import GAME, rgb, stored

# a ledge's edge in the sun, lit coping, sunlit brick, brick, its joints, shade, deep shade; straw in the sun and in shade
TONES = {
    'C': '#c5d2bf', 'c': '#c8b589', 'p': '#b29571', 'k': '#a57c6a', 'f': '#917165', 'a': '#7e6a63', 'j': '#69605c', 'd': '#565d5d',
    'u': '#4d5454', 's': '#adb08b', 'q': '#9fa382', 'n': '#a28f6f', 'm': '#8e9979',
}
# the picture's column and row its first mark stands on
LEFT, TOP = 248, 82
SHARD = [
    '.......s...................',
    '......sqs...cpp............',
    '.....ccpqcp.ppkd...........',
    '.....pkkpkkcpkkfd..........',
    '.....pkfkkpkkffajd.........',
    '.....pfkkfkkfkfaad.........',
    '....cCCcppppkkffaddd.......',
    '....jddjjddjjdaajdu........',
    '....ppkfkkfkffaad..........',
    '....pkkfkkffkfaajd.........',
    '....pkfkkfjkkffaaddu.......',
    '...cppkkfkkfkffaajdduu.....',
    '...cCCcppppkkkffaaddu......',
    '...jddjddjjddjjaaddduu.....',
    '...ppkfjkkfjkffaajddduu....',
    '...pkkfkkffkkffajaddduus...',
    '..ccpkkpkkjkkffaajddduqsn..',
    '..cppfkkfkkffkfaajddccppkd.',
    '..pkkkpkkpfkkffjaaddpkkffad',
    '.cCCcppccpppkkffajdcCCppkfd',
]
# what of the tree and the old top is taken away: rows down to here, between these columns
CLEAR = (236, 290, TOP + len(SHARD))


def broken_top(path):
    values = np.asarray(Image.open(path).convert('RGBA')).copy()
    left, right, bottom = CLEAR
    values[:bottom, left:right] = 0
    for y, line in enumerate(SHARD):
        for x, mark in enumerate(line):
            if mark != '.':
                values[TOP + y, LEFT + x] = (*rgb(TONES[mark]), 255)

    stored(Image.fromarray(values, 'RGBA'), path)


if __name__ == '__main__':
    broken_top(GAME / 'moat-mid.png')
