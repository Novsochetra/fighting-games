"""The Ravine's great tower, all that is left of one: a bare brick shell with nothing carved on it, pale
orange, eight sided, so its near side stands between a lit one and one in teal shade. Its facing has come
away in great patches and the raw red core shows; it is low and broad, split at its top into two horns with the
sky and its own far side between them. A forked trunk and a short strut hold it (`sp_zone_ravine_props.py`).

`sp_topples.py tower` stands it, fells it and lays it across the ravine: all of them are this one wall.
"""
from sp_mason import COURSE, Look, Wall
from sp_mason_bricks import cored, laid
from sp_mason_growth import root
from sp_mason_wear import back_wall, cracked, crowned, knocked_out, putlogs, stained, steps, weathered

WIDE, TALL, STANDS = 56, 140, 92
# the courses the standing one is without, as it is seen from further off: they lie just over its foot
SPARE = 130

FACE = ['#22323c', '#33454e', '#54484a', '#7c4e40', '#a5613f', '#c67c4c', '#dd9a62', '#efb880', '#f8d3a2', '#fde9c6']
CORE = ['#1c2a34', '#2e353e', '#50393a', '#743f36', '#944c36', '#ae5c3c', '#c2704a', '#d28c5e', '#e2aa7c', '#efca9e']
LOOK = Look(
    face=FACE, core=CORE, length=(7, 10), fade=0.1, seed=11,
    sides=[(0.2, 0.94, 0.87), (0.7, 0.74, 0.58), (1.0, 0.36, 0.2)],
    down=[(0.18, 0.95, 0.88), (0.56, 0.76, 0.54), (1.0, 0.36, 0.12)],
)
CROWN = [(0, 7), (5, 2), (10, 0), (16, 5), (19, 14), (22, 25), (25, 34), (29, 30), (32, 20), (35, 12), (39, 8), (45, 11), (50, 20)]
BEHIND = [(0, 60), (19, 23), (23, 17), (27, 21), (31, 60)]
GRASS = [(8, 2, 6), (12, 0, 5), (27, 33, 4), (41, 8, 6), (46, 12, 4), (30, 65, 4), (15, 90, 4)]
# the last of it, still standing where it breaks off as it falls: (rows, outline)
BROKEN_OFF = (10, [(0, 4), (7, 1), (15, 4), (23, 7), (31, 3), (38, 5), (45, 2), (51, 4)])
# how far its shaded side stands in at each course from the foot, on top of its slow taper
RAGGED = [0, 2, 1, 0, 1, 0, 0, 2, 0, 1, 1, 0, 2, 1, 0, 0, 1, 0, 2, 0, 1, 0, 1, 2, 0, 1, 0, 1]
# how thick it is once it lies, course by course from its foot: broken off short on the near lip, thin over
# the middle where most burst out of it
THICK = [11, 17, 26, 31, 28, 30, 26, 27, 22, 24, 18, 20, 16, 14, 18, 15, 19, 16, 20, 22, 19, 25, 23, 28, 24, 26, 17, 11]
# the holes struck right through it, the ravine's light in them: {course: (from, to) under its walk line}
HOLES = {4: (13, 19), 5: (10, 21), 6: (12, 18), 12: (6, 11), 13: (6, 10), 20: (8, 14), 21: (7, 17), 22: (10, 15)}
# bricks standing up out of its walk line, or gone from it, by course
UNEVEN = {2: 2, 5: -1, 6: -2, 9: 1, 12: -1, 15: 2, 16: 1, 19: -2, 20: -1, 23: 1}


def spans(first, edges):
    return {first - i: edge for i, edge in enumerate(edges)}


def shaded_edge(y):
    course = (TALL - 1 - y) // COURSE

    return WIDE - round(course * 0.34) - RAGGED[course]


BURST = [max(0, shaded_edge(TALL - 1 - course * COURSE) - thick) for course, thick in enumerate(THICK)]


def missing(wall):
    top = TALL // COURSE
    # from the breach in its crown half way down its near side, and round into the shaded one
    cored(wall, spans(top - 7, [(24, 33), (20, 37), (17, 37), (15, 41), (17, 42), (16, 38), (21, 36), (24, 32)]))
    # low on the lit side, the brick the raiders have been at, and a bite of the shaded edge
    cored(wall, spans(top - 15, [(7, 13), (5, 18), (5, 21), (9, 23), (12, 17)]))
    cored(wall, spans(top - 16, [(43, 49), (41, 50), (44, 50)]), depth=1.0)


def worn(wall):
    weathered(wall, seed=5, depth=0.7)
    top = TALL // COURSE
    knocked_out(wall, [(33, top - 17, 5), (3, top - 6, 4), (37, top - 21, 6), (40, top - 5, 5)])
    putlogs(wall, [(6, top - 11), (36, top - 12)])
    stained(wall, [(25, 66, 3, 24), (38, 60, 2, 26), (4, 40, 2, 18), (16, 92, 3, 14)])
    cracked(wall, [(27, 34), (30, 42), (28, 48)])
    cracked(wall, [(25, 72), (29, 80), (27, 88), (33, 98), (35, 116), (40, 138)])


def wall(height=STANDS, lying=False):
    """the tower, `height` tall; `lying` with the sun as it falls on it once it is down"""
    shell = laid(Wall(LOOK, WIDE, TALL, shaded_edge, lying=lying))
    missing(shell)
    worn(shell)
    crowned(shell, steps(CROWN, WIDE))
    back_wall(shell, BEHIND, 31)
    root(shell, [(9, 6), (8, 18), (10, 30), (8, 46)], seed=3)
    root(shell, [(42, 9), (44, 22), (43, 40)], seed=4, wide=1)
    shell.without(SPARE - (TALL - height), SPARE)

    return shell
