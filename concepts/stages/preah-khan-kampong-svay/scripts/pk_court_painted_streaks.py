"""A few torn streaks of the storm on their way over it (`court/storm-streaks`): whole ones of `court/storm-evening`, cut out along their
own light and laid far apart on a sheet that joins on at its ends, each on the row it is painted on.

    ~/flux3-env/bin/python pk_court_painted_streaks.py
"""
import numpy as np
from PIL import Image

from pk_sheet import OUT as GAME
from pk_sheet import regions
from pk_wall_painted_cut import LUMA, lay_on
from pk_wall_painted_save import save

WIDE, HIGH = 640, 56
# a streak is so much lighter than the storm within so many rows and columns of it
STANDS_OUT, NEAR = 6, (7, 16)
# the column and row of the storm each begins at, and the column of the sheet it is laid on
STREAKS = ((133, 6, 40), (195, 21, 190), (460, 29, 300), (223, 0, 420), (154, 38, 560))


def spread(values, rows, columns):
    """The mean round every pixel."""
    padded = np.pad(values, ((rows, rows), (columns, columns)), mode='edge')
    for axis, reach in ((0, rows), (1, columns)):
        total = np.cumsum(np.insert(padded, 0, 0, axis=axis), axis=axis)
        size = 2 * reach + 1
        padded = (np.take(total, range(size, total.shape[axis]), axis) - np.take(total, range(total.shape[axis] - size), axis)) / size

    return padded


def streaks():
    storm = np.array(Image.open(GAME / 'court/storm-evening.png').convert('RGB')).astype(float)
    light, on = storm @ LUMA, np.zeros((HIGH, WIDE, 4))
    stands_out = light - spread(light, *NEAR) > STANDS_OUT
    found = {(left, top): (right, foot) for left, top, right, foot, _count in regions(stands_out, join=1)}
    for left, top, column in STREAKS:
        right, foot = found[left, top]
        piece = np.dstack([storm, stands_out * 255.0])[top:foot, left:right]
        lay_on(on, piece, column, top)

    return on


if __name__ == '__main__':
    save('storm-streaks', streaks(), 26, 'court')
