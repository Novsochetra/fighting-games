"""The end of the old dike over the lake (`road/painted-dike-end`), world 1602 to 1744: the dike of the locked screen goes on in whole
stones of the same two paintings, and where its face came down long ago the broken place of `road-bridge-parts` is, a few big dim
stones behind it. Its foot stands in the lake's mud. From world 1728 on the game draws the lake's old landing over it, whose one whole
stone lies over both (`pk_baray_painted_stage.py`).

    ~/flux3-env/bin/python pk_road_painted_end.py
"""
import numpy as np

from pk_baray_painted_laid import HIGH, clay
from pk_baray_painted_plates import plate
from pk_road_painted_dike import FOOT, RIGHT, laid as dike
from pk_road_painted_masonry import laid, lay_stone, picked, walled
from pk_road_painted_stones import JOINT, toned
from pk_wall_painted_cut import flip, lay_on, mended, solid
from pk_wall_painted_save import save
from pk_wall_painted_stones import moved

# columns and rows of the locked screen, as in the dike: world 1152 on
PAST, TOP = 592, 102
STONES = (
    ('10', 'brown', 453, 117), ('54', 'umber', 506, 117), ('56', 'rust', 500, 135), ('29', 'brown', 522, 135), ('34', 'brown', 549, 124, -5),
    ('57', 'sand', 460, 139), ('s31', 'umber', 484, 138), ('42', 'brown', 446, 157), ('41', 'rust', 456, 177), ('52', 'umber', 456, 195),
    ('31', 'umber', 496, 203),
)
FLAGS = (('4', 473, 104), ('-0', 513, 104), ('6', 543, 112))
# where the broken place lies. Of its sheet (columns 327 to 410, rows 106 to 170) it has the stones that are lighter than its back, in
# the tones of the sample, but for the two a creeper hangs over: a whole one lies there
BROKEN, BROKEN_AT = 'broken-place', (474, 138)
WHOLE = (('71', 'rust', 473, 150, 0, 2),)
# behind it no wall was ever meant to be seen: a few big stones, no joint of theirs over another
BEHIND = (('28', 'umber', 491, 149), ('38', 'brown', 531, 153), ('34', 'brown', 486, 170), ('66', 'umber', 517, 171))
DIM, DIM_AT = ((29, 21, 19), (43, 30, 24), (56, 39, 29), (67, 47, 34), (84, 59, 41)), (36, 58, 74, 90, 116)
# the lake's bank is heaped against the dike's foot, under the first plates that the game lays there: a few small ones of its own (as in
# its lists: name, column, row, turned over), so much clay to their left and over them, and the shadow at its edge. The first column
# of the lake's zone and the first row of its bank
HEAP = (('last', 560, 166, False), ('fan', 553, 178, False), ('bud', 549, 191, True), ('spur', 541, 207, False), ('crumb', 560, 199, False))
CLAY, SHADOW, LAKE, BANK = (4, 3), 2, 600, 160
CLOSED = ((450, 107, 544, 216), (544, 116, PAST, 216))


def behind(on):
    for name, kind, column, row in BEHIND:
        lay_stone(on, toned(picked(name, kind), DIM, DIM_AT), column, row)


def spread(mask, back, up):
    return np.any([moved(mask, (-over, -before)) for over in range(up + 1) for before in range(back + 1)], 0)


def in_the_mud(on):
    plates = np.zeros((HIGH, PAST, 4))
    for name, column, row, turned in HEAP:
        lay_on(plates, flip(plate(name)) if turned else plate(name), column, row - BANK)
    heap = np.logical_or.accumulate(spread(solid(plates), *CLAY), 1)
    mud = lay_on(clay(heap, -LAKE), plates, 0, 0)
    place = on[BANK:BANK + HIGH, :PAST]
    place[spread(solid(mud), SHADOW, SHADOW)] = (*JOINT[0], 255)
    lay_on(place, mud, 0, 0)


def end():
    on = np.zeros((FOOT + 60, PAST + 60, 4))
    before = dike()
    on[:FOOT, :before.shape[1]] = before
    laid(on, STONES, FLAGS)
    behind(on)
    lay_on(on, mended(BROKEN), *BROKEN_AT)
    laid(on, WHOLE)
    in_the_mud(on)

    return walled(on, CLOSED)[TOP:FOOT, RIGHT:PAST]


if __name__ == '__main__':
    save('painted-dike-end', end(), 60, 'road')
