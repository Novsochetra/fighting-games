"""What rain and roots have done to the eight-sided tower's sunlit side: bricks gone from it, one crack down from its
cornice, streaks under the ledges. Thin and upright all of it, as a broad stain on the pale side reads as a figure.
Called by sp_zone_raft_tower_door.py.
"""
import numpy as np

from sp_zone_raft_tower import FRONT, LEFT, MOSS, RIGHT

# bricks gone: (first column from the middle, row, how wide, its side)
GONE = [
    (-28, 55, 3, LEFT), (-19, 58, 4, LEFT), (-33, 70, 4, LEFT), (-25, 88, 4, LEFT), (-32, 91, 3, LEFT), (-20, 79, 3, LEFT), (-23, 37, 3, LEFT),
    (-17, 26, 3, LEFT), (7, 40, 3, FRONT), (12, 88, 3, FRONT), (25, 57, 4, RIGHT), (31, 76, 3, RIGHT), (19, 86, 4, RIGHT),
]
# the crack: the column it is in, step by step down from the cornice, two rows a step
CRACK, CRACK_TOP = [-27, -27, -26, -27, -28, -28, -27, -26, -26, -25, -26, -27, -27, -28, -27, -26], 58
# streaks: (column, first row, how long)
STREAKS = [(-34, 52, 17), (-33, 52, 11), (-22, 52, 13), (-31, 52, 8), (-18, 52, 9), (-27, 35, 6), (-20, 22, 5), (-12, 11, 4), (16, 52, 12), (28, 52, 14)]


def weathered(out):
    for left, row, wide, side in GONE:
        for dx in range(left, left + wide):
            # the hollow a brick leaves: dark under the one over it, the sun on the one it lay on
            out.put(dx, row, side, 4.4 if dx < left + wide - 1 else 3.4)
            out.put(dx, row + 1, side, 3.4 if dx < left + wide - 1 else 2.6)
            out.put(dx, row + 2, side, 0)

    for step, dx in enumerate(CRACK):
        for row in (CRACK_TOP + step * 2, CRACK_TOP + step * 2 + 1):
            out.put(dx, row, LEFT, 4 if step % 4 else 3.2)
            out.put(dx + 1, row, LEFT, 0.2)

    for down in (3, 9, 10, 21):
        # a fern or two has a hold in it
        dx = CRACK[down // 2]
        for i in (-1, 0, 1):
            out.put(dx + i, CRACK_TOP + down + abs(i), MOSS, 1 + (i > 0))

    for dx, top, long in STREAKS:
        for i in range(long):
            if (i * 7 + dx) % 6 or i < 3:
                out.shade(dx, top + i, 1.1 * (1 - i / long) + 0.3)
