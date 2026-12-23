"""The causeway's first length: out over the water on its columns, down where they gave way, and up to the end that
broke off over the first breach. Its long stones are laid one by one, no two alike and none in line with the paving
over it. Offsets are from the zone's wall."""
import numpy as np

from bm_scene_causeway_block import lay, stone
from bm_scene_causeway_body import beams, column, lip, pier
from bm_scene_causeway_bond import gone
from bm_scene_causeway_camp import ODD, courses
from bm_scene_causeway_growth import ROW, COLUMN

SMALL = ((11, 6), (6, 5))
# the long stones under the paving, on the columns: (row, how tall, tone, ((left, wide, its own), ...))
OUTWARD = (
    (166, 11, 3.0, (
        (52, 17, dict(tone=0.5)), (69, 23, dict(tone=-0.2)), (92, 9, ODD | dict(tone=-0.3)), (110, 21, dict(tone=-0.4, chipped=4)),
        (131, 11, ODD | dict(tone=-0.5)), (142, 12, dict(tone=-0.8)),
    )),
)
RISING = (
    (166, 11, 2.9, (
        (244, 13, dict(tone=0.5)), (257, 25, dict(tone=0.1)), (282, 10, ODD), (292, 17, dict(tone=-0.6)),
    )),
)
# the broken end is two courses thick, the lower one set back
TIP = (
    (158, 8, 3.4, ((307, 19, dict(tone=0.2)), (326, 13, ODD | dict(chipped=4)))),
    (165, 8, 2.7, ((306, 10, ODD), (316, 17, dict(tone=-0.3, chipped=4)))),
)
# the drums and slabs the sunken floor came down on: (left, row, wide, tall, tone, ink)
FALLEN = (
    (166, 188, 20, 10, 3.0, 'stone'), (187, 191, 10, 8, 2.6, 'odd_stone'), (203, 188, 13, 10, 2.8, 'stone'),
    (217, 190, 18, 9, 2.4, 'stone'),
)


def first_length(sheet):
    for middle in (80, 126):
        column(sheet, COLUMN(middle), 175, steps=SMALL)

    pier(sheet, COLUMN(142), COLUMN(156), 182, tones=(3.4, 2.6), ragged=2)
    courses(sheet, OUTWARD)
    # a corner of the long stones has broken away between its two columns
    for row, left, right in ((173, 98, 112), (170, 101, 111), (168, 103, 109)):
        gone(sheet, (COLUMN(left), row, COLUMN(right), 177))
        lay(sheet, np.full((1, right - left), 0.5), (COLUMN(left), row - 1), 'stone')

    lip(sheet, COLUMN(52), COLUMN(150), ROW(24))
    sunken(sheet)
    column(sheet, COLUMN(255), 176, steps=SMALL)
    column(sheet, COLUMN(293), 176, brackets=(1,), steps=SMALL)
    courses(sheet, RISING)
    lip(sheet, COLUMN(244), COLUMN(309), ROW(24))
    column(sheet, COLUMN(322), 171, wide=17, brackets=(1,), steps=SMALL)
    courses(sheet, TIP)
    lip(sheet, COLUMN(307), COLUMN(343), ROW(32), (16, 21))


def sunken(sheet):
    """Slabs lying on the drums they came down on."""
    for left, row, wide, tall, tone, ink in FALLEN:
        stone(sheet, (COLUMN(left), row, wide, tall), tone, ink, chips=3)

    beams(sheet, COLUMN(158), COLUMN(232), ROW(8) + 6, 189, (15, 26))
    lip(sheet, COLUMN(163), COLUMN(229), ROW(8), (14, 24))
    for left, right in ((148, 165), (227, 245)):
        courses(sheet, ((ROW(16) + 6, 13, 3.0, ((left, right - left, {}),)),))
        lip(sheet, COLUMN(left), COLUMN(right), ROW(16), (15, 18))
