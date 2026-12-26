"""What grows on the lips of the Laterite Cut's walls, no two alike side by side: tufts of grass each of a width of its
own with bare stone between, moss under some lips and none under others, a root down the face. A wall ends on its own
joints, so each of them looks for the stone it grows on. Columns are offsets in the zone."""
import random

import numpy as np

from pd_hill_kit import picture_of, rgba
from pd_zone_cut_quarry_marks import clumped
from pd_zone_cut_stone import grassy

ROOT = [(58, 30, 22), (92, 54, 36), (126, 82, 54), (156, 108, 72)]
# the first and the last column of every tuft on the yard's wall
TUFTS = [(610, 622), (650, 665), (688, 706), (710, 728), (741, 766), (831, 843), (862, 879), (1002, 1018), (1050, 1080),
         (1104, 1116), (1116, 1136), (1138, 1156)]
# the lips so far down stay bare
BARE = 105
# `(column, long, seed)`
ROOTS = [(1099, 40, 5), (850, 23, 8)]
# a lip narrower than this is a corner, and nothing roots on it
NARROW = 5


def lips(wall, first=0, last=None):
    """Where the wall's stone begins between two columns, as `(left, right, top)` for every level run of it."""
    solid = np.asarray(wall.getchannel('A'))[:, first:last] > 0
    tops = np.where(solid.any(0), solid.argmax(0), -1)
    edges = [0, *(np.flatnonzero(np.diff(tops)) + 1), len(tops)]

    return [(first + left, first + right, int(tops[left])) for left, right in zip(edges, edges[1:])
            if tops[left] >= 0 and right - left >= NARROW]


def root(picture, x, top, long, seed):
    """A root over the wall's broken top, hanging down its face and thinning out."""
    pixels = rgba(picture)
    rng = np.random.default_rng(seed)
    column = x
    for row in range(top, top + long):
        column += rng.choice((-1, 0, 0, 0, 1))
        wide = 2 if row < top + long * 0.6 else 1
        for step in range(wide):
            pixels[row, column + step] = (*ROOT[3 - step - (row > top + long * 0.8)], 255)
        pixels[row, column - 1, :3] *= 0.7

    return picture_of(pixels)


def rooted(wall, roots, left):
    """Roots over the wall's top, each from the first stone under it."""
    tops = np.asarray(wall.getchannel('A')).argmax(0)
    for x, long, seed in roots:
        wall = root(wall, x - left, int(tops[x - left]), long, seed)

    return wall


def mossy_lips(wall):
    return clumped(wall, [lip for lip in lips(wall) if lip[2] < BARE], 11)


def overgrown(wall, left):
    tufts = [lip for first, last in TUFTS for lip in lips(wall, first - left, last - left)]

    return grassy(rooted(wall, ROOTS, left), tufts, random.Random(19), rest=0)
