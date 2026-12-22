"""The lookout in the bridge's rain tree, seen flat from its gable end like every other house: the painted
one shows its long side too, so that side comes off and the trunk behind it is made whole."""
import numpy as np

from pd_back_water_kit import picture_of, pixels_of
from pd_back_water_pieces import thing

WIDTH = 268
INK = (10, 9, 16)
# where the hut stands in the tree's picture, and in it: the gable's right board from the ridge to the eave,
# the wall's right edge, the deck's first row
LEFT, TOP, RIGHT, FOOT = 84, 125, 174, 183
RIDGE, EAVE = (37, 17), (52, 36)
WALL, DECK = 49, 53
# the trunk's own left side behind the hut, row by row, and how far to its right the side wall hid it
BARK = ((13, 20, 28, 36, 46, 57), (52, 57, 61, 63, 62, 59))
HIDDEN = 5
WINDOW = (34, 35, 42, 46)
LAMPLIT = [(112, 66, 46), (178, 106, 58), (232, 158, 78)]


def board_at(row):
    """The first column outside the gable's right board."""
    share = np.clip((row - RIDGE[1]) / (EAVE[1] - RIDGE[1]), 0, 1)

    return round(RIDGE[0] + (EAVE[0] - RIDGE[0]) * share) + 2


def side_taken_off(hut):
    for row in range(13, DECK):
        gable = 39 if row < RIDGE[1] else board_at(row) if row <= EAVE[1] else WALL
        bark = round(np.interp(row, *BARK))
        whole = hut[row].copy()
        hut[row, gable:bark] = 0
        hut[row, bark:bark + HIDDEN] = whole[bark + HIDDEN:bark + 2 * HIDDEN]
        hut[row, bark:bark + 2] = (*INK, 255)
        if row >= RIDGE[1]:
            hut[row, gable] = (*INK, 255)
    # what is left of its ridge, in the air
    hut[10:13, 41:48] = 0

    return hut


def lamp_in(hut):
    left, top, right, foot = WINDOW
    y, x = np.mgrid[top:foot, left:right]
    level = np.clip(2 - np.hypot(x - 39, y - 42) // 3, 0, 2).astype(int)
    level[:, 4] = 0
    hut[top:foot, left:right, :3] = np.array(LAMPLIT)[level]


def lookout_tree():
    tree = pixels_of(thing('raintree', WIDTH))
    hut = tree[TOP:FOOT, LEFT:RIGHT]
    side_taken_off(hut)
    lamp_in(hut)

    return picture_of(tree)
