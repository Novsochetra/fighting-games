"""What a gust drives along the floor of the Garuda Court (`fx/gust-bank-storm-0` to `-7`, `-tail-` and `-low-`, and each turned for a gust
to the right, `-storm-turned-`): the low billows at the foot of the two painted storms, one before the other, which roll by whole pixels.

    ~/flux3-env/bin/python pk_court_painted_gust.py
"""
import numpy as np
from PIL import Image

from pk_court_painted_gale_parts import thinned, tongue
from pk_court_painted_storm_bank import FX, without_hairs
from pk_wall_painted_cut import flip, lay_on, solid

FRAMES = 8
# each: its size, and what lies in it from the back to the front: a tongue, the column it begins on, how many rows over the floor, how much
# of it has gone, how far it rolls out and back, and where in the beat it is. None is higher than a hero's shins, or it is a brown rock
BANKS = {
    'gust-bank': ((178, 12), (('claw', 27, 2, 0, 3, 4), ('horn', 84, 1, 0, 2, 1), ('small', 100, 0, 0, 2, 5), ('reed', 1, 0, 0, 2, 0),
                              ('heel', 56, 0, 0, 2, 2), ('dart', 126, 0, 0, 2, 6))),
    'gust-tail': ((104, 11), (('dart', 24, 1, 0, 2, 3), ('horn', 0, 0, 0, 3, 0), ('claw', 58, 0, 0, 2, 5))),
    'gust-low': ((188, 9), (('dart', 0, 0, 0.2, 2, 0), ('small', 48, 0, 0.1, 3, 2), ('reed', 80, 0, 0.3, 2, 5),
                            ('heel', 134, 0, 0.2, 3, 6))),
}


def picture(size, parts, turn):
    on = np.zeros((size[1], size[0], 4))
    for name, column, over, share, rolls, beat in parts:
        piece = thinned(tongue(name), share)
        rows = np.flatnonzero(solid(piece).any(1))
        # no more of a tongue is over the floor than there is room for
        foot = min(rows[-1] + 1, rows[0] + size[1] - over)
        out = round(rolls * np.cos(2 * np.pi * (turn + beat) / FRAMES))
        lay_on(on, piece, column + out, size[1] - over - foot)

    return without_hairs(on)


if __name__ == '__main__':
    for name, (size, parts) in BANKS.items():
        for turn in range(FRAMES):
            art = picture(size, parts, turn).round().astype(np.uint8)
            art[~solid(art)] = 0
            for way, one in (('', art), ('-turned', flip(art))):
                Image.fromarray(one).save(FX / f'{name}-storm{way}-{turn}.png', optimize=True)
