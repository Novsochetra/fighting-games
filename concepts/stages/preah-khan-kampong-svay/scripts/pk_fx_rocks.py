"""Where the Boulder Thrower's stone will come down on this road (assets/sprites/fx, a pixel to a world pixel): `pkMark`, the shade it
throws there, small, middle and wide, each with its rim dull and then bright. The stone itself is `pk_pixellab_stone.py`'s.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_fx_rocks.py
"""
import numpy as np
from PIL import Image

from pk_strip import strip

MARK = (37, 7)
SHADE, RIM = (52, 34, 30), ((158, 58, 34), (236, 96, 46))


def mark(half, high, bright):
    """The shade of a stone overhead, flat and a little uneven at its ends, in a rim of broken strokes that run on along its edge
    from the dull picture to the bright one, whose dash at each end runs out."""
    cell, middle, row = np.zeros((*MARK[::-1], 4), np.uint8), MARK[0] // 2, MARK[1] // 2
    rng, ink = np.random.default_rng(half), RIM[int(bright)]
    y, x = np.mgrid[:MARK[1], :MARK[0]]
    uneven = np.repeat(rng.uniform(-0.8, 0.8, MARK[1]), MARK[0]).reshape(MARK[::-1])
    lies = np.hypot((x - middle + uneven) / (half - 1.5), (y - row) / (high - 1)) <= 1
    beside = np.pad(lies, 1)
    edge = (beside[:-2, 1:-1] | beside[2:, 1:-1] | beside[1:-1, :-2] | beside[1:-1, 2:]) & ~lies
    along = np.where(y < row, x, MARK[0] * 2 - x)
    strokes = edge & ((along + 3 * bright) % 7 < 5)
    cell[lies] = [*SHADE, 255]
    cell[strokes] = [*ink, 255]

    # and a dash off each end, so that it reads from afar
    for side in (-1, 1):
        for out in range(1 + bright, 3 + bright):
            cell[row, middle + side * min(half + out, middle)] = [*ink, 255]

    return Image.fromarray(cell, 'RGBA')


if __name__ == '__main__':
    strip('pkMark', [mark(half, high, bright) for half, high in ((8, 2.4), (12, 2.9), (15, 3.4)) for bright in (False, True)])
