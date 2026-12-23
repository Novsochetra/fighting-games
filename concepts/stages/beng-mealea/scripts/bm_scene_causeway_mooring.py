"""The last pillar of the old landing, behind the ferry's stage (`decks/moat-mooring`): a square shaft of worn blocks
under a wide moulded bed one can stand on, the raiders' rope round it. Its foot goes down behind the boards."""
import numpy as np

from bm_scene_causeway_block import Sheet, lay, outlined, stone
from bm_scene_causeway_bond import gone, rooted
from bm_scene_causeway_green import creeper, moss, mossed, tuft

WALK, WIDE, TALL = 3, 34, 43
# (left, top, wide, tall, tone, ink, how chipped)
SHAFT = (
    (8, 14, 18, 8, 3.4, 'stone', 1), (7, 22, 12, 9, 3.6, 'odd_stone', 2), (19, 22, 8, 9, 2.7, 'stone', 2),
    (8, 31, 19, 7, 3.2, 'stone', 3), (7, 38, 9, 6, 3.4, 'stone', 1), (16, 38, 11, 6, 2.6, 'odd_stone', 1),
)


def bed(sheet):
    """Its head: a slab with the sun on it, a roll, and a narrower course in their shade."""
    stone(sheet, (3, WALK, 29, 6), 4.0, chips=1, alone=True)
    lay(sheet, np.full((1, 26), 6.0), (4, WALK), 'stone')
    lay(sheet, np.full((1, 27), 5.0), (4, WALK + 1), 'stone')
    stone(sheet, (5, WALK + 5, 25, 4), 3.2, 'odd_stone', chips=0, alone=True)
    lay(sheet, np.full((1, 24), 1.2), (5, WALK + 5), 'odd_stone')
    stone(sheet, (7, WALK + 8, 21, 4), 2.6, chips=0, alone=True)
    lay(sheet, np.full((1, 20), 1.0), (7, WALK + 8), 'stone')
    # a corner of it lies in the moat
    for row, left in ((WALK, 28), (WALK + 1, 28), (WALK + 2, 29), (WALK + 3, 29)):
        gone(sheet, (left, row, 33, row + 1))


def rope(sheet, row):
    """Three turns, an end hanging from their knot."""
    for turn in range(3):
        for x in range(7, 27):
            light = 1 - 0.55 * (x - 7) / 19
            sheet.put(row + turn * 2, x, (4.8 if (x + turn) % 3 else 3.2) * light + 0.6, 'rope')
            sheet.put(row + turn * 2 + 1, x, (3 if (x + turn) % 3 else 1.8) * light, 'rope')

    knot = np.array([[np.nan, 4.6, 4, np.nan], [4.8, 3.2, 4.2, 2], [4, 4.4, 2.6, 1.6], [np.nan, 2.6, 2, np.nan]])
    lay(sheet, knot, (11, row), 'rope')
    for step in range(9):
        sheet.put(row + 4 + step, 12 + step // 4, 4.4 if step % 2 else 3, 'rope')
        sheet.put(row + 4 + step, 13 + step // 4, 1.6, 'rope')


def mooring():
    sheet = Sheet(WIDE, TALL, 63)
    for left, top, wide, tall, tone, ink, chips in SHAFT:
        stone(sheet, (left, top, wide, tall), tone, ink, chips=chips, lit=0.9)

    bed(sheet)
    mossed(sheet, (3, WALK + 2, 31, TALL), 0.86)
    rope(sheet, 28)
    rooted(sheet, [(23, WALK + 1), (26, WALK + 9), (24, 22), (26, 36)], 3)
    moss(sheet, 15, 26, WALK, 5)
    tuft(sheet, 21, WALK, 5, 4, 3)
    creeper(sheet, 5, WALK + 7, 13, 3)

    return outlined(sheet.painted())
