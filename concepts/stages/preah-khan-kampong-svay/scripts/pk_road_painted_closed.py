"""Closes the last gaps of the road's painted ground, world 0 to 1152 and 1602 to 1728: where a slab is worn at a corner that is walked
on, or a stone at the side of a step, the game's own red tile shows through, a pixel or two of it. At a corner the slab goes on, and
at a side its dark joint is seen. It goes over the pictures the other scripts have made, so it is run after any of them.

    ~/flux3-env/bin/python pk_road_painted_closed.py
"""
import numpy as np
from PIL import Image

from pk_road_painted_stones import JOINT
from pk_sheet import OUT, picture_of
from pk_wall_painted_cut import solid
from pk_wall_painted_save import written

# from which column of the world on the ground is so high on the screen
WALKED = (
    (0, 184), (304, 176), (320, 168), (336, 160), (400, 192), (544, 184), (560, 152), (592, 120), (608, 184), (640, 192), (672, 200),
    (864, 192), (880, 184), (896, 160), (928, 184), (944, 192), (960, 200), (992, 176), (1024, 144), (1136, 160), (1152, 216),
    (1602, 104), (1696, 112), (1728, 216),
)
FOOT = 216
# each picture's first column and row, in the order in which the lists lay them
LAID = {
    'way': (0, 184), 'old-bank': (412, 128), 'low-way': (396, 192), 'steps': (302, 160), 'bridge': (592, 120), 'fallen': (860, 160),
    'pier': (943, 136), 'bed': (604, 184), 'cliff': (543, 120), 'bank': (990, 144), 'dike-end': (1602, 102),
}
# so many rows of a slab are its corner, and no gap is wider than that
CORNER, WIDEST = 3, 4


def of(name):
    return np.array(Image.open(OUT / 'road' / f'painted-{name}.png').convert('RGBA')).astype(float)


def floors():
    columns = np.arange(WALKED[-1][0])

    return np.array([row for _, row in WALKED])[np.searchsorted([column for column, _ in WALKED], columns, 'right') - 1]


def gaps(pictures, floor):
    """Which picture closes which gap: the last one laid that has a pixel of its own beside it."""
    covered = np.arange(FOOT)[:, None] < floor
    for name, piece in pictures.items():
        left, top = LAID[name]
        seen = covered[top:top + piece.shape[0], left:left + piece.shape[1]]
        seen |= solid(piece)[:seen.shape[0], :seen.shape[1]]
    for row, column in np.argwhere(~covered):
        for name in reversed(pictures):
            beside = nearest(pictures[name], row - LAID[name][1], column - LAID[name][0])
            if beside is not None:
                yield name, row, column, beside
                break


def nearest(piece, row, column):
    if not (0 <= row < piece.shape[0] and 0 <= column < piece.shape[1]):
        return None
    for step in range(1, WIDEST + 1):
        for beside in (column - step, column + step):
            if 0 <= beside < piece.shape[1] and piece[row, beside, 3]:
                return piece[row, beside].copy()

    return None


if __name__ == '__main__':
    pictures, floor = {name: of(name) for name in LAID}, floors()
    closing = list(gaps(pictures, floor))
    for name, row, column, beside in closing:
        left, top = LAID[name]
        corner = row < floor[column] + CORNER
        pictures[name][row - top, column - left] = beside if corner else (*JOINT[0], 255)
    for name in {name for name, *_ in closing}:
        written(picture_of(pictures[name]), OUT / 'road' / f'painted-{name}.png')
    print(f'{len(closing)} pixels closed')
