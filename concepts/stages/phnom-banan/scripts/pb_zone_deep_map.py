"""Where everything of the Deep stands, in px from the zone's left wall and rows of the screen: the
same numbers as `specs/26-phnom-banan-deep*.js`. Change the road there, then here, and draw it again.
"""
PAD, BLOCK, ROAD = 4, 16, 184
TALL = 216
LEFT, RIGHT = -300, 1152


def at(block):
    return block * BLOCK + PAD


# the roof's underside: from block, rise; None is open
ROOF = [(-20, 152), (-1, 168), (0, None), (5, 176), (6, 160), (8, 144), (13, 152), (17, 136), (20, 160), (22, 176),
        (30, 168), (32, 152), (38, 136), (41, 144), (45, 128), (51, 144), (55, 168), (58, 176), (62, 168), (64, 176),
        (65, None), (72, None)]


def runs(table):
    return [(at(block), at(following[0]), rise) for (block, rise), following in zip(table, table[1:])]


def row_of(rise):
    return ROAD - rise
