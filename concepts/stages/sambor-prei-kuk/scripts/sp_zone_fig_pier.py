"""The Fig Ruin's pier: the last bare brick of a gateway, ochre under the green light, its top long broken off,
nothing carved on it. A fig holds it by the foot (`sp_zone_fig_pier_roots.py`). `sp_topples.py pier` stands it, fells it and lays it across
the split: all of them are this one wall.
"""
from sp_mason import COURSE, Look, Wall
from sp_mason_bricks import cored, laid
from sp_mason_growth import moss
from sp_mason_wear import back_wall, cracked, crowned, knocked_out, putlogs, stained, steps, weathered
from sp_zone_fig_pier_roots import held

WIDE, TALL, STANDS = 34, 142, 92
SPARE = 138

FACE = ['#1f3138', '#304648', '#47504a', '#64523e', '#866243', '#a77c4e', '#c39860', '#d8b478', '#e9ce98', '#f5e4ba']
CORE = ['#1b2930', '#2c383a', '#48392f', '#643f30', '#7f4f36', '#985f40', '#ae744c', '#c48c5e', '#d8a678', '#e8c498']
LOOK = Look(
    face=FACE, core=CORE, length=(6, 9), fade=0.12, uneven=0.5, seed=31,
    sides=[(0.18, 0.92, 0.84), (0.66, 0.74, 0.55), (1.0, 0.36, 0.18)],
    down=[(0.18, 0.94, 0.86), (0.5, 0.76, 0.52), (1.0, 0.36, 0.14)],
    rim=dict(lit=(100, 82, 67), dark=(31, 49, 56)),
)
CROWN = [(0, 0), (6, 7), (10, 5), (14, 17), (19, 28), (23, 22)]
BEHIND = [(0, 60), (13, 10), (17, 15), (22, 60)]
GRASS = [(2, 0, 6), (8, 7, 5), (12, 5, 4), (24, 22, 6), (15, 58, 4)]
RAGGED = [0, 0, 1, 0, 1, 0, 0, 1, 0, 2, 0, 1, 0, 0, 1, 0, 2, 1, 0, 0, 1, 0, 1, 0, 0, 1, 2, 0, 1]
BURST = [0, 0, 0, 0, 0, 2, 4, 6, 5, 8, 9, 7, 5, 6, 8, 6, 4, 3, 5, 3, 0]


def spans(first, edges):
    return {first - i: edge for i, edge in enumerate(edges)}


def shaded_edge(y):
    course = (TALL - 1 - y) // COURSE

    return WIDE - 4 - round(course * 0.12) - RAGGED[course]


def missing(wall):
    top = TALL // COURSE
    cored(wall, spans(top - 7, [(14, 22), (11, 24), (9, 23), (11, 25), (15, 22)]))
    cored(wall, spans(top - 14, [(6, 12), (4, 15), (7, 14)]))


def worn(wall):
    weathered(wall, seed=14, depth=0.6)
    top = TALL // COURSE
    knocked_out(wall, [(4, top - 6, 5), (20, top - 14, 5)])
    putlogs(wall, [(5, top - 11)])
    stained(wall, [(14, 62, 3, 24), (6, 46, 2, 22), (20, 60, 2, 26)])
    cracked(wall, [(18, 62), (21, 72), (19, 84), (23, 100), (22, 122)])


def mossed(wall):
    foot = wall.height - 1
    moss(wall, [(3, foot - 38, 7, 3), (16, foot - 33, 8, 3), (0, foot - 20, 5, 3)], seed=5)


def wall(height=STANDS, lying=False):
    """the pier, `height` tall; `lying` with the sun as it falls on it once it is down"""
    pier = laid(Wall(LOOK, WIDE, TALL, shaded_edge, lying=lying))
    missing(pier)
    worn(pier)
    crowned(pier, steps(CROWN, WIDE))
    back_wall(pier, BEHIND, 22)
    pier.without(SPARE - (TALL - height), SPARE)
    mossed(pier)

    return pier


def bedded(canvas, foot, angle):
    held(canvas, foot, angle)
