"""The last length of the causeway, where the raiders camp. A vault stood here: its crown has fallen in, so between
the quay with their fire and the slab that still hangs from its pier one bay lies open to the lake, a landing just
over the water on its floor, and past that the landing's own head. Offsets are from the zone's wall."""
import numpy as np

from bm_scene_causeway_block import lay, stone
from bm_scene_causeway_body import WATER, beams, bracket, column, head, lip, shaft
from bm_scene_causeway_bond import gone, laid, rooted
from bm_scene_causeway_green import moss
from bm_scene_causeway_growth import ROW, COLUMN

ODD = dict(ink='odd_stone')


def at(offsets):
    return [(COLUMN(left), *rest) for left, *rest in offsets]


def courses(sheet, rows, shade=2):
    """Rows of (top, how tall, tone, its stones), the upper ones first; a course that is set back lies in the shade of
    the one over it, `shade` rows of it."""
    for row, tall, tone, stones in rows:
        laid(sheet, row, tall, at(stones), tone)
        for left, wide, *own in stones:
            if own and own[0].get('under'):
                lay(sheet, np.full((shade, wide - 1), 0.7), (COLUMN(left), row), 'stone')


# the quay: a length of the slab, open under its left end, and the great blocks of the vault's west springing, whose
# upper courses step out over the bay
QUAY = (
    (142, 9, 3.6, ((812, 13, dict(tone=0.3)), (825, 22, dict(tone=-0.5, chipped=4)))),
    (150, 9, 3.4, ((813, 9, ODD), (822, 19, dict(tone=-0.6, chipped=3)))),
    (158, 11, 3.2, ((811, 16), (827, 8, dict(tone=-0.8)))),
    (175, 9, 2.9, ((799, 14, dict(tone=-0.6)), (813, 20, dict(tone=-0.3)))),
    (184, 10, 3.0, ((804, 21, ODD), (825, 7, dict(tone=-0.8)))),
    (194, 9, 2.6, ((802, 12), (814, 17, dict(tone=-0.4)))),
)
# the pier the slab hangs from, its courses stepping out on both sides, further and whole over the bay, broken short
# over the open water
PIER = (
    (151, 9, 2.7, ((868, 17, dict(chipped=4)), (885, 25, dict(tone=-0.5, chipped=4)))),
    (159, 9, 3.0, ((876, 14, dict(chipped=3)), (890, 13, ODD | dict(chipped=3)))),
    (167, 8, 3.2, ((884, 13, dict(chipped=2)),)),
    (174, 11, 3.7, ((889, 21, dict(tall=1)),)),
    (184, 9, 3.4, ((888, 9, ODD), (897, 14, dict(tone=-0.8)))),
    (192, 11, 3.2, ((889, 20),)),
)
# the sand-coloured stones of its core, where its end broke away: (left, row, wide, tall)
CORE = ((905, 152, 9, 7), (900, 159, 7, 6))
# the floor of the bay, slab by slab: (left, wide, how much it has sunk), and the drums it came down on
LANDING = ((826, 21, 0), (847, 13, 1), (860, 27, 0), (887, 16, 0), (903, 14, 0), (917, 17, 0))
DRUMS = ((830, 15, 'odd_stone'), (852, 11, 'stone'), (869, 13, 'stone'), (890, 18, 'stone'), (916, 12, 'odd_stone'))
# moss over its edge, and where the deck and the slab over it throw their shade: from, to
GREEN = ((833, 842, 4), (866, 874, 3))
SHADED = ((827, 851), (858, 913))
# the head of the old landing past the bay, level with the raiders' stage that leans on it: two courses under its
# paving, stepped back over the open water on the stage's side
HEAD = (
    (191, 9, 3.4, ((935, 13, dict(tone=0.3, chipped=3)), (948, 21, dict(tone=-0.3)))),
    (199, 10, 2.9, ((933, 17, ODD), (950, 14, dict(tone=-0.4)))),
)


def quay(sheet):
    column(sheet, COLUMN(785), 180, brackets=(1,), steps=((9, 7),))
    beams(sheet, COLUMN(775), COLUMN(806), ROW(16) + 6, 181, (13, 19))
    courses(sheet, QUAY)
    lip(sheet, COLUMN(771), COLUMN(831), ROW(16), (16, 25))
    bracket(sheet, COLUMN(777), 176, -1, ((6, 7),))


def hanging_slab(sheet):
    courses(sheet, PIER)
    for left, row, wide, tall in CORE:
        stone(sheet, (COLUMN(left), row, wide, tall), 2.1, 'odd_stone', chips=2)

    lip(sheet, COLUMN(879), COLUMN(918), ROW(40), (15, 24))
    # its broken end: the face gone in steps, the last stone tipped
    for row, left in ((149, 916), (150, 915), (151, 913), (152, 912)):
        gone(sheet, (COLUMN(left), row, COLUMN(920), row + 1))

    for points, thick in ((((909, 145), (913, 152), (911, 163), (915, 176)), 3), (((911, 156), (906, 165), (908, 171)), 2)):
        rooted(sheet, [(COLUMN(x), y) for x, y in points], thick)


def landing_head(sheet):
    courses(sheet, HEAD)
    lip(sheet, COLUMN(933), COLUMN(969), ROW(0), (17, 19))


def landing(sheet):
    """Great slabs side by side on the drums that came down with them, a hand over the water. Laid when the green is
    on the stones, as a wader's way has to be seen: its lit edge runs from end to end, a dark gap between two."""
    row = ROW(-8)
    for left, wide, ink in DRUMS:
        stone(sheet, (COLUMN(left), row + 6, wide, 12), 2.2, ink, chips=1, lit=0.6)

    for i, (left, wide, sunk) in enumerate(LANDING):
        ink = 'odd_stone' if i in (1, 4) else 'stone'
        stone(sheet, (COLUMN(left), row, wide, 8), 3.9, ink, chips=1)
        lay(sheet, np.full((1, wide - 1), 5 if sunk else 6), (COLUMN(left), row), ink)
        lay(sheet, np.full((1, wide - 1), 4.4 if sunk else 5), (COLUMN(left), row + 1), ink)
        lay(sheet, np.full((2, wide - 1), 1.8), (COLUMN(left), row + 5), 'moss')
        lay(sheet, np.full((7, 1), 0.3), (COLUMN(left + wide) - 1, row + 1), 'stone')

    for left, right, deep in GREEN:
        moss(sheet, COLUMN(left), COLUMN(right), row, deep)

    # what stands over it keeps the sun off its middle
    for left, right in SHADED:
        part = sheet.tone[row + 1:row + 6, COLUMN(left):COLUMN(right)]
        part -= 1.3


def camp(sheet):
    """The bare column in the breach, then the quay, the bay with the slab over it, and the landing's head."""
    shaft(sheet, COLUMN(748), head(sheet, COLUMN(748), ROW(8), 20), WATER, 16, split=5)
    quay(sheet)
    hanging_slab(sheet)
    landing_head(sheet)
