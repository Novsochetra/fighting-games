"""What grows on the lips of the Laterite Cut's yard wall, no two alike side by side: tufts of grass each of a
width of its own with bare stone between, moss under some lips and none under others, a root down the face over
the smith's hollow. Columns are offsets in the zone."""
import random

from pd_zone_cut_quarry_marks import clumped
from pd_zone_cut_stone import grassy
from pd_zone_cut_yard import root

# `(left, right, row)` of every tuft
TUFTS = [(610, 622, 86), (650, 665, 45), (688, 706, 30), (710, 728, 45), (741, 766, 56), (831, 843, 59), (862, 879, 59),
         (1002, 1018, 126), (1050, 1080, 92), (1104, 1116, 92), (1116, 1136, 62), (1138, 1156, 30)]
# the lips the rain keeps bare, by their rows, and every one so far down
RINSED, BARE = (72, 74), 105
# `(column, row, long, seed)`
ROOTS = [(1097, 109, 40, 5), (850, 58, 23, 8)]


def from_left(places, left):
    return [(start - left, end - left, row) for start, end, row in places]


def mossy_lips(wall, steps, left):
    return clumped(wall, from_left([step for step in steps if step[2] < BARE and step[2] not in RINSED], left), 11)


def overgrown(wall, left):
    for x, top, long, seed in ROOTS:
        wall = root(wall, x - left, top, long, seed)

    return grassy(wall, from_left(TUFTS, left), random.Random(19), rest=0)
