"""What the last water laps round a leg with (`fx/leg-laps`): short strokes of light out of the two paintings of the lake, laid over
the leg where it goes into the water, so it does not end in one level line. Three ways of laying them, side by side.

    ~/flux3-env/bin/python pk_baray_painted_laps.py
"""
import numpy as np

from pk_baray_painted_isle import SCENE
from pk_baray_painted_tones import kept
from pk_baray_painted_water import LAKE, OPEN, POOL_ROW, STROKES, toned, water
from pk_wall_painted_cut import painting

# each way: the painting, the row and the first column of a stroke there and how long it is, and where it is laid from the leg's
# middle and the water's first row
WAYS = (
    ((LAKE, 161, 98, 5, -7, -2), (SCENE, 162, 141, 9, -1, -1), (LAKE, 180, 226, 11, -9, 0), (LAKE, 170, 226, 8, 4, 1)),
    ((SCENE, 169, 106, 5, 2, -2), (LAKE, 163, 140, 8, -8, -1), (LAKE, 189, 214, 12, -3, 0), (LAKE, 160, 154, 6, -10, 1)),
    ((LAKE, 160, 154, 6, -4, -2), (LAKE, 170, 226, 8, 1, -1), (SCENE, 162, 141, 9, -8, 0), (LAKE, 207, 196, 12, -2, 1)),
)
# a picture's size, where the leg's middle and the water's first row are in it, and how much of its light a stroke keeps
WIDE, HIGH, MIDDLE, SURFACE, SHINE = 26, 4, 13, 2, 2.0
# the open water of each painting, which a row's own colour is found in
WATERS = {LAKE: STROKES, SCENE: OPEN}


def stroke(name, row, column, long, to):
    """One painted stroke on the water of the row it is laid on."""
    first, past = WATERS[name]
    own = toned(painting(name)[row:row + 1, first:past], row)[0, column - first:column - first + long, :3]
    away = own - water(np.array([row]))[0]

    return np.clip(water(np.array([to]))[0] + away * SHINE, 0, 255)


def laps(way, surface=POOL_ROW):
    on = np.zeros((HIGH, WIDE, 4))
    for name, row, column, long, aside, under in way:
        left, at = MIDDLE + aside, SURFACE + under
        on[at, left:left + long] = np.column_stack([stroke(name, row, column, long, surface + under), np.full(long, 255.0)])

    return on


if __name__ == '__main__':
    sheet = np.concatenate([laps(way) for way in WAYS], 1)
    kept('leg-laps', sheet, 12, rounds=0, folder='fx')
