"""The small feathers one of Krut's great ones comes apart into (`krutPlumes`, `krutPlumesB`): each rocks down in its own time, lies there a moment and is gone from
its quill to its tip. PixelLab painted one of them at every slant of its rocking, and how it goes (`pixellab/feather/plume-*`); here they are only chosen by
their slant, mirrored, moved and laid over each other.

    ~/flux3-env/bin/python pk_pixellab_plumes.py
"""
from functools import cache

import numpy as np

from pk_pixellab_feather import ends, put
from pk_pixellab_strips import coloured, inks, packed, painted, without_specks
from pk_wall_painted_cut import solid

# the great feather's own, without its black and its palest gold: these strike nobody, so they are quieter than those that do
DOWN = inks('#340e18', '#561219', '#721718', '#922019', '#b02e1c', '#c4702c', '#de963a', '#f6bc52')
SIZE, FRAMES, FLOOR = (112, 76), 32, 72
SLANTS, SPECK = 17, 2
# steeper than this, one turned down by a quarter hangs its tip a little, which none of the painted ones does
STEEP = 70
# how far they lean at each end of a swing, and how soon they have tipped over from how they came off the shaft
LEANS, TIPS_OVER = 44, 0.3
LIES, GOES = 6, 6
# where each lets go, from the middle of the floor up, and at which slant; after how many frames; how many it falls; how many swings it has; how far it swings to
# each side; and how far it is blown, most of it at first, so that they part at once and do not touch again
FALLS = {
    'krutPlumes': [
        {'at': (2, 47), 'stood': 59, 'waits': 0, 'falls': 20, 'swings': 3, 'rocks': 6, 'blown': -8, 'mirrored': True},
        {'at': (3, 36), 'stood': 58, 'waits': 0, 'falls': 16, 'swings': 2, 'rocks': 5, 'blown': 34, 'mirrored': False},
        {'at': (-3, 28), 'stood': 82, 'waits': 0, 'falls': 10, 'swings': 1, 'rocks': 5, 'blown': -29, 'mirrored': True},
    ],
    'krutPlumesB': [
        {'at': (-2, 43), 'stood': 74, 'waits': 0, 'falls': 20, 'swings': 3, 'rocks': 5, 'blown': -5, 'mirrored': True},
        {'at': (-3, 36), 'stood': 66, 'waits': 0, 'falls': 13, 'swings': 2, 'rocks': 6, 'blown': 29, 'mirrored': False},
    ],
}


@cache
def plume(name):
    return without_specks(coloured(painted(f'feather/plume-{name}'), DOWN), SPECK)


def lean(piece):
    """Degrees by which the tip is over the quill."""
    quill, tip = ends(piece)

    return np.degrees(np.arctan2(quill[1] - tip[1], tip[0] - quill[0]))


@cache
def slants():
    pieces = [plume(number) for number in range(SLANTS)]
    pieces += [np.rot90(piece, -1) for piece in pieces if lean(piece) > STEEP]

    return [(lean(piece), piece) for piece in pieces]


def rocking(one, share):
    """It hangs at each end of a swing, the end it moves towards lifted, and falls in between; it comes down level."""
    turn = np.pi * one['swings'] * (share - 1)
    first = np.pi * -one['swings']
    fallen = (0.6 * (turn - first) + 0.2 * (np.sin(2 * turn) - np.sin(2 * first))) / (0.6 * -first)
    swing = np.sin(turn) * (-1 if one['mirrored'] else 1)
    steep = np.clip(1 - share / TIPS_OVER, 0, 1)
    wanted = LEANS * swing * (1 - steep) + one['stood'] * steep
    piece = min(slants(), key=lambda slant: abs(slant[0] - wanted))[1]
    x = one['at'][0] + one['blown'] * share * (2 - share) + one['rocks'] * np.sin(turn)

    return piece, x, one['at'][1] * (1 - fallen)


def drawn(one, frame):
    since = frame - one['waits']
    lain = since - one['falls']
    if lain >= LIES + GOES:
        return None

    if lain < 0:
        piece, x, up = rocking(one, max(since, 0) / one['falls'])
        middle = np.mean(ends(piece), 0)
    else:
        piece, x, up = plume(f'lies-{max(lain - LIES + 1, 0)}'), one['at'][0] + one['blown'], 0
        middle = np.mean(ends(plume('lies-0')), 0)

    lowest = np.nonzero(solid(piece))[0].max()
    y = FLOOR if lain >= 0 else min(FLOOR, FLOOR - up + lowest - middle[1])
    across = middle[0]
    if one['mirrored']:
        piece, across = piece[:, ::-1], piece.shape[1] - 1 - across

    return put(piece, SIZE, ((across, lowest), (SIZE[0] / 2 + x, y)))


def falling(ones, frame):
    canvas = np.zeros((SIZE[1], SIZE[0], 4))
    for piece in (drawn(one, frame) for one in ones):
        if piece is not None:
            canvas[solid(piece)] = piece[solid(piece)]

    return canvas


if __name__ == '__main__':
    for name, ones in FALLS.items():
        packed(name, [falling(ones, frame) for frame in range(FRAMES)])
