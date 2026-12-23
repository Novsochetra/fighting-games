"""Blocks off the gate house's cornice where they came down at its corner (`decks/moat-fallen`), a step up to its eave:
one that still has its moulding lies across two others, and a small one has come to rest on its corner against them."""
import numpy as np

from bm_scene_causeway_block import Sheet, lay, outlined, stone
from bm_scene_causeway_green import moss, mossed, tuft

WIDE, TALL, WALK = 43, 32, 4
# the cornice block (left, wide, tall), its profile from the top down: how light each of its bands is, how far each is
# set back from the block's end
CORNICE = (9, 27, 13)
BANDS = ((6.6, 0), (5.4, 0), (4.2, 0), (1.0, 1), (4.8, 1), (3.6, 2), (3.4, 2), (3.2, 2), (3.4, 2), (1.2, 3), (3.0, 3), (2.2, 3), (1.2, 3))
# the small one: its middle, how wide and tall, how far it is turned
CORNER = ((5.5, 25.2), 11, 8, 0.6)


def turned(sheet, middle, wide, tall, by, ink):
    """A block that is not level: each pixel by where it lies in the block's own square, its upper faces in the sun."""
    y, x = np.mgrid[0:TALL, 0:WIDE]
    along = (x - middle[0]) * np.cos(by) + (y - middle[1]) * np.sin(by)
    down = (y - middle[1]) * np.cos(by) - (x - middle[0]) * np.sin(by)
    inside = (abs(along) <= wide / 2) & (abs(down) <= tall / 2)
    tone = np.where(sheet.patch > 0.5, 4, 3.3)
    tone = np.where(down < -tall / 2 + 1.3, 6, np.where(along < -wide / 2 + 1.3, 4.6, tone))
    tone = np.where((down > tall / 2 - 1.3) | (along > wide / 2 - 1.3), 1.7, tone)
    lay(sheet, np.where(inside, tone, np.nan), (0, 0), ink)


def cornice(sheet):
    left, wide, _ = CORNICE
    for i, (tone, back) in enumerate(BANDS):
        # its right end broke off, raggedly, further in the lower it is
        end = wide - (0, 0, 1, 3, 2, 2, 4, 6, 5, 7, 6, 8, 9)[i]
        row = np.full(end - back, tone)
        row[0] = min(6.4, tone + 1.2)
        row[-1] = max(0.8, tone - 1.8)
        lay(sheet, row[None], (left + back, WALK + i), 'stone')

    # the string of buds in its hollow band, worn away toward the break
    for x in range(left + 4, left + 17, 4):
        lay(sheet, np.array([[5.2, 4.6], [2.2, 1.4]]), (x, WALK + 6), 'stone')


def fallen():
    sheet = Sheet(WIDE, TALL, 23)
    foot = WALK + CORNICE[2]
    lay(sheet, np.full((TALL - foot, 22), 0.6), (12, foot), 'stone')
    stone(sheet, (10, foot, 15, TALL - foot + 1), 3.3, 'odd_stone', chips=2, alone=True)
    stone(sheet, (26, foot + 2, 16, TALL - foot - 1), 3.0, chips=3, alone=True)
    turned(sheet, *CORNER, 'stone')
    cornice(sheet)

    mossed(sheet, (9, WALK, 21, WALK + 5), 0.7)
    moss(sheet, 10, 18, WALK, 4)
    moss(sheet, 32, 41, foot + 2, 4)

    # an old crack down the one that bears the weight
    for i, x in enumerate((17, 17, 18, 18, 17, 18, 19)):
        lay(sheet, np.array([[1.6, 4.4]]), (x, foot + 1 + i), 'odd_stone')

    tuft(sheet, 26, TALL - 1, 5, 5, 3)

    return outlined(sheet.painted())
