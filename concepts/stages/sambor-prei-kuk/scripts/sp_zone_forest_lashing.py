"""What tells a raiders' crate from a plain square: a palm rope hauled round it off its middle, knotted on its lid with
the ends let down its front, and the damp of the boat it came in, up its boards from the floor. Laid on the crate of
`sp_jars.py`."""
import numpy as np

HEMP = [(58, 62, 60), (112, 92, 62), (160, 132, 86), (204, 178, 124), (230, 210, 160)]
# the shade the rope throws on the boards to its right, and how high the damp stands at each column
THROWN = 0.6
DAMP = [2, 3, 3, 5, 6, 6, 7, 6, 8, 9, 8, 7, 9, 10, 9, 8, 6, 7, 5, 4]
WET = np.array([0.74, 0.86, 0.9])
# the knot over the lid's lit edge, and its two ends: (columns aside, rows down, tone)
KNOT = [(-1, -1, 3), (0, -1, 4), (1, -1, 3), (2, -1, 2), (-2, 0, 3), (-1, 0, 4), (0, 0, 2), (1, 0, 4), (2, 0, 2), (3, 0, 1), (-1, 1, 1), (2, 1, 1)]
ENDS = [[(-2, 1), (-3, 2), (-3, 3), (-3, 4), (-4, 5), (-4, 6), (-4, 7)], [(3, 1), (4, 2), (4, 3), (5, 4), (5, 5)]]


def damp(values, left, foot):
    for i, tall in enumerate(DAMP):
        column = values[foot - 4 - tall:foot - 4, left + 4 + i, :3]
        column *= WET


def lashed(values, corner, foot, at=16):
    """`corner`: the crate's upper left; the rope goes down `at` columns in"""
    left, top = corner
    damp(values, left, foot)
    x = left + at
    values[top:foot, x + 2, :3] *= THROWN
    for y in range(top, foot):
        twist = (y - top) % 4
        values[y, x] = (*HEMP[(4, 3, 2, 3)[twist]], 255)
        values[y, x + 1] = (*HEMP[(2, 1, 3, 2)[twist]], 255)
        values[y, x - 1, :3] *= 0.86

    for end in ENDS:
        for i, (dx, dy) in enumerate(end):
            values[top + dy, x + dx] = (*HEMP[4 if i == len(end) - 1 else 3 if i % 2 else 2], 255)
            values[top + dy, x + dx + 1, :3] *= THROWN

    for dx, dy, tone in KNOT:
        values[top + dy, x + dx] = (*HEMP[tone], 255)
