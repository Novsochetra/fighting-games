"""The naga's long body, the causeway's rail (`dress/moat-rail-right`): a round stone rope of scales
on short square posts, the lake seen between them, and at every end the raw break where the rest of it went into the
moat."""
import numpy as np

from bm_props_matter import grounded
from bm_scene_causeway_block import Sheet, lay, outlined, stone
from bm_scene_causeway_green import moss, mossed

THICK = 11
ROUND = ((0, 0.14, 0.4, 0.7, 1), (6.4, 5.6, 4.2, 2.8, 1.4))
# how far in from its longest each row of a break lies: in blocks, as a slope of single pixels beads its dark line
BREAK = (5, 5, 5, 2, 2, 2, 2, 0, 0, 0, 3)


def body(sheet, left, right, top):
    """A length of it, broken at both ends."""
    for x in range(left, right):
        for i in range(THICK):
            if left + BREAK[-1 - i] <= x < right - BREAK[i]:
                sheet.put(top + i, x, scale(sheet, x, i, top), 'stone')

    for i in range(THICK):
        # what broke is paler than what the rain has had for a thousand years
        raw = 4.8 if i < 7 else 3.6
        lay(sheet, np.array([[raw, raw - 1.4]]), (left + BREAK[-1 - i], top + i), 'odd_stone')
        lay(sheet, np.array([[raw - 2.6, raw - 1.8]]), (right - BREAK[i] - 2, top + i), 'odd_stone')


def scale(sheet, x, i, row):
    """Rows of small scales, each with a lit back and a dark hem, worn smooth in places."""
    tone = np.interp(i / (THICK - 1), *ROUND)
    if sheet.patch[row + i, x] > 0.7:
        return tone + 0.5

    line, along = i // 3, (x + (i // 3 % 2) * 3) % 6
    hem = (i % 3 == 2 and along in (2, 3, 4)) or (i % 3 == 1 and along in (1, 5)) or (i % 3 == 0 and along == 0)

    return tone - (1.5 if hem and line < 3 else 0) + (0.7 if along == 3 and i % 3 == 0 else 0)


def post(sheet, middle, top, foot, look):
    """A square post under it: a wider bed, its shaft, its foot."""
    wide, ink = look
    left = middle - wide // 2
    stone(sheet, (left + 1, top + 3, wide - 1, foot - top - 5), 3.6, ink, chips=1)
    stone(sheet, (left - 1, top, wide + 3, 4), 4.0, ink, chips=1)
    stone(sheet, (left - 1, foot - 4, wide + 3, 5), 3.8, ink, chips=2)


def lump(sheet, left, foot, size, ink='stone'):
    """What fell: a piece of it lying on the paving."""
    wide, tall = size
    stone(sheet, (left, foot - tall, wide, tall), 3.9, ink, chips=3, alone=True)


def finished(sheet, soft):
    mossed(sheet, (0, 0, sheet.tone.shape[1], sheet.tone.shape[0]), 0.85)
    for left, right, row, deep in soft:
        moss(sheet, left, right, row, deep)

    return grounded(outlined(sheet.painted()), 'moat')


def short_rail():
    """The next length after the great hood's own: two posts, and between the hood and it what fell out."""
    sheet = Sheet(62, 30, 47)
    lump(sheet, 1, 29, (9, 7))
    lump(sheet, 8, 29, (6, 4), 'odd_stone')
    body(sheet, 14, 52, 3)
    for middle, look in ((24, (8, 'odd_stone')), (42, (9, 'stone'))):
        post(sheet, middle, 14, 29, look)

    lump(sheet, 52, 29, (8, 6), 'odd_stone')

    return finished(sheet, ((33, 45, 3, 5),))
