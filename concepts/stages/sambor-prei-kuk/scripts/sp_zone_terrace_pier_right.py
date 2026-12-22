"""The Lion Terrace's right pier, no copy of the left one (sp_zone_terrace_pier.py): a thicker, shorter stump whose
broken crown stands highest at its shaded side, with its raw core bare from the crown down and one long crack to its
foot. Nothing carved on it either. It leans and falls to the left, so its foot is dug out on that side.

`STANDING` is the wall as the game shows it; `FELLED` the same wall seen in a mirror, for the last half of its fall:
the game draws that strip turned round (`left` in sambor-prei-kuk-topples.js), its upper side in the sun.
"""
from dataclasses import replace
from types import SimpleNamespace

from sp_mason import COURSE, Wall
from sp_mason_bricks import cored, laid
from sp_mason_wear import cracked, crowned, knocked_out, putlogs, stained, steps, weathered
from sp_zone_terrace_pier import CORE, FACE, LOOK

WIDE, TALL = 28, 65
CLAY = replace(LOOK, length=(7, 11), uneven=0.7, seed=77)
CROWN = [(0, 16), (4, 10), (9, 13), (13, 5), (18, 0), (24, 3)]
GRASS = [(2, 15, 4), (11, 12, 5), (20, 1, 4)]
RAGGED = [0, 1, 0, 0, 2, 0, 1, 1, 0, 2, 0, 1, 0]


def across(start, end, mirrored):
    return (WIDE - end, WIDE - start) if mirrored else (start, end)


def wall(mirrored, lying=False):
    def edge(y):
        course = (TALL - 1 - y) // COURSE

        return WIDE - round(course * 0.12) - RAGGED[course]

    def spans(courses):
        return {number: across(*span, mirrored) for number, span in courses.items()}

    pier = laid(Wall(CLAY, WIDE, TALL, edge, lying=lying))
    cored(pier, spans({12: (15, 24), 11: (9, 22), 10: (6, 21), 9: (8, 17), 8: (10, 15)}))
    # dug out at its foot on the left, where it is about to go
    cored(pier, spans({3: (4, 9), 2: (2, 12), 1: (3, 10)}))
    weathered(pier, seed=8, depth=0.5)
    knocked_out(pier, [(across(20, 25, mirrored)[0], 5, 5)])
    putlogs(pier, [(across(20, 24, mirrored)[0], 7)])
    stained(pier, [(across(17, 19, mirrored)[0], 34, 2, 18)])
    path = [(12, 14), (15, 26), (13, 36), (17, 47), (16, 58)]
    cracked(pier, [(WIDE - 1 - x if mirrored else x, y) for x, y in path])
    tops = steps(CROWN, WIDE)
    crowned(pier, tops[::-1] if mirrored else tops)

    return pier


def shell(mirrored):
    return SimpleNamespace(
        WIDE=WIDE, TALL=TALL, STANDS=TALL, FACE=FACE, CORE=CORE,
        GRASS=[(WIDE - 1 - x if mirrored else x, y, tall) for x, y, tall in GRASS],
        wall=lambda height=TALL, lying=False: wall(mirrored, lying),
    )


STANDING, FELLED = shell(False), shell(True)
