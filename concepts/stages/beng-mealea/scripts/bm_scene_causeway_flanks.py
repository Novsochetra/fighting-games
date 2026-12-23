"""The causeway's bare sides, laid stone by stone: the stair up off the bank, the terrace's broken west wall
with the root that is taking it apart, and the way down on its other side. Offsets are from the zone's wall."""
import numpy as np

from bm_scene_causeway_block import INK, lay, stone
from bm_scene_causeway_body import bracket, lip
from bm_scene_causeway_bond import corbelled, laid, rooted
from bm_scene_causeway_growth import ROW, COLUMN

ODD = dict(ink='odd_stone')
SET_BACK = dict(tone=-1.3)


def at(offsets):
    return [(COLUMN(left), *rest) for left, *rest in offsets]


def stair(sheet):
    """Three treads whose stones pass under the next one up; one has slid out, one has lost its corner."""
    laid(sheet, 167, 9, at([(36, 18)]), 3.6)
    laid(sheet, 175, 10, at([(20, 23), (43, 12, ODD)]), 3.7)
    laid(sheet, 184, 10, at([(1, 12), (13, 17, ODD | dict(chipped=5)), (30, 25, dict(tone=-0.5))]), 3.4)
    laid(sheet, 193, 12, at([(0, 21, dict(down=1)), (21, 15), (36, 17, dict(tone=0.3))]), 3.0)
    # the one that slid out: its own shade under it, and a dark gap where it was
    lay(sheet, np.full((1, 17), 0.4), (COLUMN(36), 193), 'stone')
    stone(sheet, (COLUMN(44), 185, 13, 9), 3.9, chips=2)
    lay(sheet, np.full((2, 12), 0.6), (COLUMN(45), 194), 'stone')
    for left, right, rise in ((3, 21, 8), (19, 37, 16), (35, 53, 24)):
        lip(sheet, COLUMN(left), COLUMN(right), ROW(rise), (right - left, right - left))


# (left, wide) of each course of the west wall, its last stones toothed into the dark of the first vault
WEST = (
    (147, 11, 3.9, ((424, 13), (437, 21, ODD), (458, 17), (475, 14, dict(tone=-0.9)))),
    (157, 9, 2.3, ((428, 19), (447, 12), (459, 22), (481, 11, dict(tone=-0.3)))),
    (165, 12, 3.7, ((421, 17, dict(down=2, tone=0.4)), (441, 26, ODD | dict(chipped=1)), (467, 12, dict(tone=-0.4)), (479, 8, dict(tone=-1.2)))),
    (176, 11, 3.4, ((424, 18), (442, 21), (463, 12), (475, 17, dict(tone=-1.2)))),
    (186, 10, 3.2, ((423, 14, ODD), (437, 14), (451, 20), (471, 12, dict(tone=-0.6)), (483, 6, dict(tone=-1.4)))),
    (195, 9, 3.0, ((425, 20), (445, 18), (463, 13), (476, 14, dict(tone=-1)))),
)
GATE = (446, (174, 204), 8)
# the root under the fallen stones, and where it forks over the wall
ROOTS = (
    (((468, 146), (471, 158), (466, 172), (469, 186), (474, 200)), 4),
    (((469, 160), (463, 170), (458, 176), (459, 192)), 2),
    (((470, 156), (477, 168), (480, 182)), 2),
)


def west_wall(sheet):
    for row, tall, tone, stones in WEST:
        laid(sheet, row, tall, at(stones), tone)
        # what lies on a course that is set back throws its shade over it
        if tone < 3:
            lay(sheet, np.full((2, COLUMN(490) - COLUMN(428)), 0.7), (COLUMN(428), row), 'stone')

    lay(sheet, np.full((4, 3), 0.5), (COLUMN(438), 167), 'stone')
    corbelled(sheet, COLUMN(GATE[0]), GATE[1], GATE[2])


def west_roots(sheet):
    for points, thick in ROOTS:
        rooted(sheet, [(COLUMN(x), y) for x, y in points], thick)


def down(sheet):
    """The terrace's steps to the old span: the stones of each run on under the next."""
    laid(sheet, 158, 10, at([(659, 19)]), 3.7)
    laid(sheet, 167, 11, at([(658, 13), (671, 23, ODD)]), 3.5)
    laid(sheet, 177, 11, at([(660, 21, dict(tone=0.3)), (681, 13, dict(tone=-0.7)), (694, 11, dict(tone=-0.8, down=1))]), 3.4)
    laid(sheet, 187, 10, at([(659, 14), (673, 17, dict(tone=-0.2)), (690, 13, ODD | dict(tone=-0.8, chipped=5))]), 3.1)
    laid(sheet, 196, 9, at([(660, 25, ODD), (685, 16, dict(tone=-0.4))]), 2.8)
    lip(sheet, COLUMN(659), COLUMN(678), ROW(32), (19, 19))
    lip(sheet, COLUMN(676), COLUMN(694), ROW(24), (18, 18))
    bracket(sheet, COLUMN(702), ROW(9), 1, ((7, 8),))
    lip(sheet, COLUMN(692), COLUMN(711), ROW(16), (19, 19))
