"""What broke on the tower's plinth, on the court's door only: a corner knocked off the upper tread, a
stone of the ledge gone down, one of its face fallen out with a fern in the hole. Rows and columns are
the sprite's own, two to a pixel of the scene."""
import random

import numpy as np

from pd_zone_court_ink import dot, hexed

LEDGE, FOOT = 229, 262
# the ledge's stone that went down: its columns and by how much; the shade on it, and its two joints
SUNK, DOWN = (126, 147), 2
GAP, CRACK = ((78, 66, 62), (112, 97, 86)), (80, 68, 64)
# the stone gone from the face: columns, rows under the ledge
FALLEN = (172, 190, 11, 17)
HOLLOW = hexed('#1f1a22', '#2c242b', '#40343a')
CHIP = ((0, 6), (1, 5), (2, 4), (3, 2), (4, 1))
TREAD = 32
FERN = hexed('#363f22', '#565f2a', '#878a45')


def chipped_tread(values):
    for row, wide in CHIP:
        values[LEDGE + row, TREAD:TREAD + wide] = 0
        values[LEDGE + row, TREAD + wide:TREAD + wide + 2, :3] = (206, 150, 104)


def sunk_stone(values):
    left, right = SUNK
    course = values[LEDGE:LEDGE + 11, left:right].copy()
    values[LEDGE + DOWN:LEDGE + 11, left:right] = course[:-DOWN]
    values[LEDGE:LEDGE + DOWN, left:right, :3] = np.array(GAP)[:, None]
    for x in (left, right - 1):
        values[LEDGE:LEDGE + 11, x, :3] = CRACK


def fallen_stone(values):
    """Out of the face: the dark it left, the course over it lit on its lower edge, a fern in it."""
    left, right, first, last = FALLEN
    for row in range(LEDGE + first, LEDGE + last):
        for x in range(left, right):
            ragged = (x * 7 + row * 5) % 4
            if left + ragged // 2 <= x < right - ragged // 3:
                depth = 0 if row < LEDGE + first + 3 else 1 if row < LEDGE + last - 1 else 2
                values[row, x, :3] = HOLLOW[depth]
    fern(values, left + 2, LEDGE + last - 1)


# how far the clump hangs under each of its columns, from the left
HANGS = (2, 1, 5, 3, 9, 7, 3, 2, 4, 3, 12, 8, 4, 5, 2, 1)
HEAPS = (0, 1, 3, 2, 4, 5, 4, 2, 3, 2, 4, 3, 1, 2, 0, 0)


def fern(values, x, y):
    """A clump grown out of the hole and hanging over the course below, as the kerb's own do."""
    rng = random.Random(4)
    for i, (hangs, heaps) in enumerate(zip(HANGS, HEAPS)):
        for row in range(-heaps, hangs):
            tone = 2 if row < -heaps + 1 + i % 2 else 0 if row > hangs - 3 or rng.random() < 0.38 else 1
            dot(values, x + i, y + row, FERN[tone])


def weathered(values):
    values = values[:FOOT].copy()
    chipped_tread(values)
    sunk_stone(values)
    fallen_stone(values)

    return values
