"""The three steps from the sluice up to the great tree's bank, laid course by course out of the bank's own
painted stones, as they stand there after their ageing, so that the bank runs out in a stair and no other
painting begins beside it."""
import numpy as np

import np_zone_edge_bank as bank
import np_zone_edge_turf as turf
from np_zone_edge_wall import at_world

# whole stones of the bank, each with its joint round it: (left, top, right, foot) in the bank's painting
STONES = {
    'long': (72, 123, 90, 133), 'plain': (77, 108, 93, 118), 'low': (86, 117, 98, 124), 'pale': (11, 121, 23, 131),
    'mossy': (89, 127, 104, 137), 'round': (173, 115, 185, 126), 'lit': (191, 112, 203, 120), 'damp': (175, 127, 189, 136),
}
# from the lowest course up: (row of its top, offset of its outer edge, its stones); each course ends under the bank
COURSES = [
    (168, 451, ('long', 'mossy', 'round', 'damp')),
    (160, 467, ('plain', 'pale', 'low')),
    (152, 467, ('plain', 'long', 'round')),
    (144, 483, ('damp', 'plain')),
    (136, 483, ('long', 'lit')),
]
# the steps' box on the road, and the row their lowest course goes over into the wall's under them
LEFT, RIGHT, FOOT = 451, 512, 182
FLOORS = [(452, 168), (468, 152), (484, 136), (500, 120)]
JOINT = (38, 28, 25)


def over_steps():
    """What of the bank and its hanging lock lies before the steps."""
    held = bank.held()
    out = np.zeros((272, 1536), bool)
    x = at_world(bank.OFFSET)
    out[bank.TOP:bank.TOP + held.shape[0], x:x + held.shape[1]] = held
    # its own tooth there stands in the sun of an open top, which the steps' stones have not
    out[:FLOORS[1][1], :at_world(FLOORS[-1][0])] = False
    lock = turf.locks('l')[4]
    row, left = 120 - turf.mat(lock, 0.85), at_world(500) - 2
    out[row:row + lock.shape[0], left:left + lock.shape[1]] |= lock[..., 3] > 0

    return out


def laid(canvas):
    before = over_steps()
    box = np.zeros_like(before)
    for i, (offset, row) in enumerate(FLOORS):
        end = FLOORS[i + 1][0] if i + 1 < len(FLOORS) else RIGHT
        box[row:FOOT, at_world(offset):at_world(end)] = True

    clear = np.zeros_like(before)
    clear[128:FOOT, at_world(LEFT) - 2:at_world(RIGHT)] = True
    aged = canvas.copy()
    canvas[clear & ~before] = 0
    canvas[box & ~before & (aged[..., 3] > 0)] = (*JOINT, 255)

    for row, offset, stones in COURSES:
        x = at_world(offset)
        for name in stones:
            left, top, right, foot = STONES[name]
            first = bank.TOP + top, at_world(bank.OFFSET) + left
            stone = aged[first[0]:first[0] + foot - top, first[1]:first[1] + right - left]
            part = canvas[row - 1:row - 1 + foot - top, x:x + right - left]
            free = (stone[..., 3] > 0) & ~before[row - 1:row - 1 + foot - top, x:x + right - left]
            part[free] = stone[free]
            x += right - left - 1
