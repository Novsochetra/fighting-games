"""What one crosses the first breach by: the column that still stands in it, down through the water, its head
broken, and the raiders' float moored to it, new boards on three canes."""
import numpy as np

from bm_scene_causeway_block import Sheet, lay, outlined, stone
from bm_scene_causeway_body import shaft
from bm_scene_causeway_green import moss, mossed, tuft, wet

WALK = 3
CANE = np.array([1.6, 4.6, 5.2, 3.8, 2.6, 1.4])


def broken_column():
    """26 wide, its walk line on row `WALK`, its foot 8 rows under the moat's."""
    sheet = Sheet(26, 47, 31)
    shaft(sheet, 13, WALK + 9, 47, 17, split=7)

    # its head: what is left of a wide bed, one end of it gone
    stone(sheet, (2, WALK, 22, 6), 4.2, chips=1, alone=True)
    lay(sheet, np.full((1, 20), 6.0), (3, WALK), 'stone')
    stone(sheet, (4, WALK + 5, 17, 5), 2.6, 'odd_stone', chips=3)

    sheet.tone[WALK + 2:WALK + 6, 21:] = np.nan
    sheet.tone[WALK + 4:WALK + 7, 2:4] = np.nan
    mossed(sheet, (2, WALK + 2, 24, 44), 0.8)
    wet(sheet, water=37, reach=7)
    moss(sheet, 13, 21, WALK, 5)

    # the float's rope, twice round it
    for row, tones in ((28, (4.6, 3, 4.2, 2.6)), (30, (3, 4.4, 2.6, 3.8))):
        for x in range(4, 22):
            sheet.put(row, x, tones[x % 4], 'rope')
            sheet.put(row + 1, x, 0.8, 'rope')

    tuft(sheet, 20, WALK, 5, 5, 3)

    return outlined(sheet.painted())


def float_of_canes(wide=38, side=12):
    """The float, its walk line on its third row; the rope to the column hangs from its right end."""
    sheet = Sheet(wide + side * 2, 17, 17)
    left, right = side, side + wide
    for row, (start, end) in ((10, (left - 3, right - 3)), (6, (left + 1, right + 1))):
        lay(sheet, np.repeat(CANE[:, None], end - start, 1), (start, row), 'bamboo')
        for x in range(start + 7, end - 4, 12):
            lay(sheet, np.array([[1.2], [5.6], [5.6], [4.8], [3.4], [1.2]]), (x, row), 'bamboo')

        lay(sheet, np.array([[2.6, 1.2], [1, 0.6], [2.2, 1.2]]), (end - 3, row + 2), 'bamboo')

    boards(sheet, left, right)
    for x in (left + 7, right - 10):
        for row in range(2, 16):
            lay(sheet, np.array([[4.4, 3, 1.4] if row % 2 else [3, 4.6, 1]]), (x, row), 'rope')

    mooring(sheet, right)

    return outlined(sheet.painted())


def boards(sheet, left, right):
    """The ends of its boards, no two as wide, one with a corner gone."""
    x = left
    for wide in (6, 5, 7, 4, 6, 5, 5):
        wide = min(wide, right - x)
        face = np.array([5.8, 4.6, 3.8, 3.2, 0.8])[:, None] + np.zeros((5, wide))
        face[:, -1] = 0.8
        lay(sheet, face, (x, 2), 'new_timber')
        x += wide


def mooring(sheet, right):
    for step in range(10):
        sag = round(2 + 5 * (1 - ((step - 5) / 5) ** 2) * 0.7)
        sheet.put(sag + 2, right + step, 4 if step % 2 else 2.6, 'rope')


