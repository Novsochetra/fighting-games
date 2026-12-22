"""The top of the Fig Ruin's seep (`fx/fi-seep-top.png`, from col 25 to col 38, its first row the water's own top line)
and the fig leaf that comes down through the light over it (`fx/fi-leaf-0..3.png`).

The game draws a pool's top as one pale line. Here it is broken: gone in the vaults' shade but for the lamp's
gold, in uneven runs under the sky, and let down a row or two where a pier, the shore, the reeds, a root or
the bank stands in it.

    python3 sp_zone_fig_seep.py [--look]
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice, save
from sp_zone_fig_draw import blank, dot, looked, only_looking

FROM, SIZE = 404, (208, 6)
BODY, DEEP, WET = (74, 124, 114), (58, 102, 98), (54, 66, 68)
PALE = [(206, 208, 172), (158, 186, 158), (110, 154, 138)]
DIM = [(116, 156, 138), (92, 138, 124), (66, 112, 106)]
GOLD = [(238, 190, 112), (190, 156, 100)]
# where the sky is over it, where a lamp's light lies on it, and what stands in it: the middle and half the width
OPEN = (548, 612)
LAMPLIT = [(492, 11), (602, 5)]
STANDING = [(404, 8), (460, 8), (541, 7), (567, 12), (594, 3), (609, 4)]


def dip(x):
    """how many rows the water lies lower at `x`: two against what stands in it, none two steps off"""
    near = min(abs(x - at) - half for at, half in STANDING)

    return 2 if near <= 0 else 1 if near <= 2 else 0


def runs(rng):
    """the line as uneven lengths, each of one brightness: 0 is bare water"""
    x = 0
    while x < SIZE[0]:
        long, kind = int(rng.integers(3, 15)), int(rng.choice(4, p=(0.34, 0.2, 0.24, 0.22)))
        for i in range(x, min(SIZE[0], x + long)):
            yield i, kind

        x += long


def tone_of(x, kind, rng):
    for at, reach in LAMPLIT:
        away = abs(x - at) / reach
        if away < 1 and rng.random() > away * 0.8:
            return GOLD[0 if away < 0.4 else 1]

    if not kind:
        return None

    return (PALE if OPEN[0] <= x < OPEN[1] else DIM)[kind - 1]


def top():
    rng, values = dice('fi-seep-top'), blank(*SIZE)
    for i, kind in runs(rng):
        x = FROM + i
        low, tone = dip(x), tone_of(x, kind, rng)
        for y in range(low):
            dot(values, i, y, WET)

        dot(values, i, low, tone or BODY)
        # its own shade right under the line, broken too
        if tone and rng.random() < 0.8:
            dot(values, i, low + 1, DEEP)

    return Image.fromarray(values, 'RGBA')


LEAF = {'l': (244, 204, 112), 'm': (208, 142, 66), 'd': (142, 88, 50), 's': (76, 60, 48)}
# broad to us, tipped, edge on, tipped the other way: each on its own side of the swing
TURNS = [
    (0, ['..ll...', '.llmm..', 'llmmmd.', '.mmmdds', '..dd...']),
    (2, ['.......', '.lll...', 'lmmmdd.', '..mddds', '.......']),
    (4, ['.......', '.......', 'llmmdds', '.......', '.......']),
    (2, ['...lls.', '..lmmd.', '.lmmd..', 'lmmd...', '.dd....']),
]


def leaf(swing, rows):
    values = blank(12, 5)
    for y, row in enumerate(rows):
        for x, mark in enumerate(row):
            if mark != '.':
                dot(values, x + swing, y, LEAF[mark])

    return Image.fromarray(values, 'RGBA')


def main():
    made = {'fi-seep-top': top(), **{f'fi-leaf-{step}': leaf(*turn) for step, turn in enumerate(TURNS)}}
    looked(made, 6)
    if not only_looking():
        for name, image in made.items():
            save(image, name, 'fx')

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
