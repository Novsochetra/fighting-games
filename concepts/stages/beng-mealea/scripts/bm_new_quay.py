"""The outer gate with the great tree on it and its quay, off the finished screen `landing-a`: one picture of the
scene (`crossing-gate`), from the quay's first stone on. The quay is painted higher than the game has it, and its
steps are a row or two lower than ours: each stretch goes to its own floor."""
import numpy as np
from scipy import ndimage

from bm_new_front import front
from bm_new_sheet import saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
FROM, HEIGHT = 97, 216
# the whole picture down, until the terrace lies on its floor
DOWN = 11
# (columns, the painted floor's row, ours)
FLOORS = [
    ((97, 112), 163, 184), ((112, 128), 163, 176), ((128, 144), 156, 168), ((144, 304), 149, 160),
    ((304, 320), 155, 168), ((320, 336), 163, 176), ((336, 384), 166, 184),
]
# over a floor that goes further down, this many painted rows are drawn out to follow it
GIVES = 26
# the trunk goes on up between two rows that look alike
CROWN = (18, 50)
LEAVES_TO = 145
# the crown runs off the painting: of its last boughs, this many columns, only whole tufts of leaves stay, each
# with this much of the dark round it
BOUGHS, LIT, ROUND = 64, 150, 3
CRUMB = 100


def leafed(painted):
    # the key's last salmon dots on leaves and twigs take the nearest leaf's own tone
    solid = painted[..., 3] > 0
    rim = solid & ~ndimage.binary_erosion(solid, iterations=4, border_value=1)
    red, green, blue = (painted[..., i] for i in range(3))
    salmon = rim & (red > green + 44) & (blue > green * 0.55)
    salmon[LEAVES_TO:] = False
    nearest = ndimage.distance_transform_edt(~solid | salmon, return_indices=True)[1]
    painted[salmon] = painted[tuple(axis[salmon] for axis in nearest)]

    return painted


def tufted(whole):
    boughs = whole[:LEAVES_TO, -BOUGHS:]
    lit = (boughs[..., 3] > 0) & (boughs[..., :3].sum(axis=2) > LIT)
    marks, _ = ndimage.label(lit, np.ones((3, 3)))
    cut_off = np.unique(marks[:, -ROUND - 1 :])
    tufts = lit & ~np.isin(marks, cut_off[cut_off > 0])
    # the nearer the painting's edge, the closer the dark round a tuft
    reach = np.interp(np.arange(BOUGHS), [0, BOUGHS * 0.6, BOUGHS], [40, ROUND, ROUND - 1])
    boughs[ndimage.distance_transform_edt(~tufts) > reach] = 0
    loose, _ = ndimage.label(whole[..., 3] > 0)
    whole[np.bincount(loose.ravel())[loose] < CRUMB] = 0

    return whole


def longer_trunk(painted):
    rows = range(*CROWN)
    price = [np.abs(painted[row, 24:] - painted[row - DOWN, 24:]).sum() for row in rows]
    row = rows[int(np.argmin(price))]

    return np.concatenate([painted[:row], painted[row - DOWN : row], painted[row:]])


def floored(tall, columns, painted_floor, floor):
    part = tall[:, slice(*columns)]
    at, more = painted_floor + DOWN, floor - painted_floor - DOWN
    drawn = at - GIVES + (np.arange(GIVES + more) * GIVES / (GIVES + more)).astype(int)

    return np.concatenate([part[: at - GIVES], part[drawn], part[at:]])[:HEIGHT]


def quay():
    tall = longer_trunk(leafed(front('landing')))
    lengths = [floored(tall, *floor) for floor in FLOORS]
    # left of the first step there is only air over the floor
    lengths[0][: FLOORS[0][2] - 2] = 0

    return tufted(np.concatenate(lengths, axis=1))


if __name__ == '__main__':
    saved(quay(), f'{GAME}/crossing-gate.png')
