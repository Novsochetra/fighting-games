"""The Lion Terrace's piers: two bare stumps of brick, sun-bleached, broken off short, nothing carved on them, to be
brought down on a lion. `sp_topples.py terracePier` stands one, fells it either way and leaves it in lumps.
"""
from sp_mason import COURSE, Look, Wall
from sp_mason_bricks import cored, laid
from sp_mason_wear import cracked, crowned, knocked_out, putlogs, stained, steps, weathered

WIDE, TALL, STANDS = 24, 74, 74

FACE = ['#263440', '#3b4650', '#574c4e', '#754f47', '#935e4a', '#ad7252', '#c48b66', '#d8a882', '#e9c8a2', '#f5e2c4']
CORE = ['#212d37', '#333a42', '#4e3e3e', '#683f38', '#80493a', '#985a43', '#ae6f50', '#c38964', '#d6a57e', '#e6c29c']
LOOK = Look(
    face=FACE, core=CORE, length=(6, 9), fade=0.1, uneven=0.5, seed=41,
    sides=[(0.2, 0.92, 0.84), (0.66, 0.74, 0.56), (1.0, 0.36, 0.2)],
    down=[(0.2, 0.94, 0.86), (0.6, 0.76, 0.54), (1.0, 0.36, 0.16)],
)
CROWN = [(0, 0), (6, 4), (11, 9), (15, 6), (19, 14)]
GRASS = [(2, 0, 5), (8, 4, 4), (16, 6, 4)]
RAGGED = [0, 0, 2, 1, 0, 1, 0, 2, 0, 0, 1, 0, 1, 2, 0]


def shaded_edge(y):
    course = (TALL - 1 - y) // COURSE

    return WIDE - round(course * 0.15) - RAGGED[course]


def wall(height=STANDS, lying=False):
    pier = laid(Wall(LOOK, WIDE, TALL, shaded_edge, lying=lying))
    cored(pier, {10: (10, 17), 9: (8, 19), 8: (9, 18), 7: (12, 17)})

    # bricks dug out of its foot on the side it leans to: it is about to go
    cored(pier, {3: (15, 20), 2: (12, 21), 1: (14, 22)})
    weathered(pier, seed=3, depth=0.5)
    knocked_out(pier, [(3, 6, 5)])

    putlogs(pier, [(4, 11)])
    stained(pier, [(12, 38, 2, 20)])
    cracked(pier, [(13, 40), (11, 48), (15, 56), (14, 60)])
    crowned(pier, steps(CROWN, WIDE))

    return pier
