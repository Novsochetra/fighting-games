"""The thin ends of the leafy creepers that hang before the Fig Ruin. Grown leaf by leaf, left and right in
turn, they were a stem with even pegs, which is a peg ladder at play size: these bend, their leaves hang
down in clumps no two of which are alike, and they run out in a bare curled tip.
"""
import numpy as np
from PIL import Image

from sp_roots import DRY, LEAF, dot, leaf

STEM = (96, 82, 58)
# leaves that hang from their stalk: long ones to either side, short ones close to the stem, each with
# how far from the stem its picture starts
HANGING = {
    'L': (-3, ['..aa', '.abb', 'abb.', 'bbc.', '.c..']),
    'l': (-2, ['.ab', 'abb', 'bbc', '.c.']),
    'R': (0, ['ab..', '.abb', '.abb', '..bc', '...c']),
    'r': (0, ['ab.', 'abb', '.bc', '.c.']),
    'd': (-1, ['.a.', 'abb', 'abc', 'bbc', '.c.']),
}

# where each lets go of its curtain (left, right, first row), the bends of its stem as x and row, each leaf
# by the row it hangs from, and the curl of its tip as steps from the stem's last pixel
ENDS = [
    (DRY, (980, 1003, 52), [(992, 50), (989, 61), (994, 73), (991, 84)],
     ((53, 'L'), (54, 'r'), (57, 'R'), (58, 'l'), (67, 'l'), (69, 'r'), (72, 'd'), (79, 'l')),
     ((0, 1), (1, 2), (2, 2), (3, 1))),
    (LEAF, (298, 322, 62), [(307, 60), (304, 68), (308, 80)],
     ((61, 'R'), (62, 'l'), (64, 'd'), (71, 'L'), (74, 'r')),
     ((-1, 1), (-2, 1), (-3, 0))),
    (LEAF, (1488, 1522, 40), [(1507, 38), (1511, 48), (1506, 60), (1507, 67)],
     ((39, 'L'), (42, 'R'), (44, 'l'), (45, 'd'), (54, 'R'), (56, 'l'), (62, 'r')),
     ((1, 1), (2, 1))),
]


def end(values, tones, bends, leaves):
    across, down = zip(*bends)
    stem = {row: round(float(np.interp(row, down, across))) for row in range(down[0], down[-1] + 1)}
    for row, x in stem.items():
        dot(values, x, row, STEM)

    for row, name in leaves:
        shift, shape = HANGING[name]
        leaf(values, stem[row] + shift, row, shape, tones)

    return stem[down[-1]], down[-1]


def with_ends(image):
    values = np.asarray(image).copy()
    for tones, (left, right, top), bends, leaves, curl in ENDS:
        values[top:, left:right] = 0
        x, row = end(values, tones, bends, leaves)
        for dx, dy in curl:
            dot(values, x + dx, row + dy, STEM)

    return Image.fromarray(values, 'RGBA')
