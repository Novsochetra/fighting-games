"""The hipped palm-leaf roof of the stall on the old canal's far stage, flat from the side, light from the
left, its hem free for the wind."""
import numpy as np

from pd_back_water_fields import tones
from pd_zone_canal_roofs import PLANK

PALM = tones('1c211f', '30372f', '474c3b', '625f45', '7d7855', '9f9a70')
# ridge and eave of the hipped roof on the far stage's picture: first and last column, and their rows
RIDGE, EAVE = (70, 118), (59, 128)
ROOF_ROWS = (12, 35)


def palm_roof(pixels, lean=0):
    """The stall's roof on a far stage's frame: three courses of palm leaf on a clear pitch, wet and
    dark, in place of the thatch box; its hem is blown `lean` px to the right."""
    top, foot = ROOF_ROWS
    pixels[:foot - 4, EAVE[0] - 1:] = 0
    chance = np.random.default_rng(31)
    ragged = chance.integers(0, 4, 128)
    for row in range(top, foot + 3):
        share = min(1, (row - top) / (foot - top))
        left = round(RIDGE[0] + (EAVE[0] - RIDGE[0]) * share)
        right = round(RIDGE[1] + (EAVE[1] - RIDGE[1]) * share)
        for column in range(left, right):
            if row >= foot and ragged[column] < row - foot + 1:
                continue

            blown = min(column + max(0, row - foot + 3) * lean // 3, pixels.shape[1] - 1)
            pixels[row, blown] = (*leaf_tone(row - top, column, (left, right), ragged), 255)

    pixels[top, RIDGE[0] - 1:RIDGE[1] + 1] = (*PLANK[3], 255)
    pixels[top + 1, RIDGE[0] - 1:RIDGE[1] + 1] = (*PLANK[1], 255)


def leaf_tone(down, column, edges, ragged):
    course = (down + ragged[column] // 2) % 8
    if course == 7 and (column * 3 + ragged[column]) % 5:
        return PALM[0]

    if column - edges[0] < 2:
        return PALM[5]

    blade = (column * 5 + ragged[column]) % 4
    lit = 1 if column - edges[0] < (edges[1] - edges[0]) * 0.36 else 0

    return PALM[min(5, 1 + lit + (2 if course < 2 else 1 if blade else 0))]
