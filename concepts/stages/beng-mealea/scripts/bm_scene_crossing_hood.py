"""The naga of the causeway's far end, gone down where the raft puts off (`dress/crossing-naga`): its fan of seven stone
heads still stands up out of the moat, gone over a little to one side, the coil under it lies awash, and further on one
more length of the rail shows its back. The heads are drawn as the causeway's are (bm_scene_causeway_hoods.py)."""
import numpy as np

from bm_inks import SUN
from bm_scene_causeway_block import INK, Sheet, outlined
from bm_scene_causeway_green import moss, mossed
from bm_scene_causeway_hoods import GREAT, Hood, across_of, body, head, lone
from bm_scene_crossing_drowned import drowned
from bm_scene_crossing_parts import aired, sunlit

WIDE, TALL = 152, 112
# the row the water stands on, how far the fan has gone over, in turns, and where its root is now
LINE, OVER, ROOT = 94, 0.022, (44, 66)
# it is the greater one: so many times the size of the causeway's
GREATER = 1.4
# the coil from the throat down and along the water, and the length of the rail past it: how thick they are there
COIL, THICK = ((44, 66), (40, 73), (42, 80), (52, 86), (69, 91), (90, 97)), (9, 10.4, 11, 10.4, 9.4, 8.6)
RAIL, SLIM = ((104, 101), (120, 94), (140, 88)), (8.8, 8.6, 8.4)
# the head that has lost its bud: which one, and how far from its tip the neck is still whole
LOST, LEFT_AT = 1, 17
# moss on its back: from, to, how deep; and the row over which it is all heads
GREEN, HEADS = ((62, 76, 5), (112, 126, 5)), 74


def turned(spot):
    """A place of the causeway's hood, as it lies here."""
    angle = OVER * 2 * np.pi
    x, y = np.subtract(spot, (28, 41)) * GREATER

    return ROOT[0] + x * np.cos(angle) - y * np.sin(angle), ROOT[1] + x * np.sin(angle) + y * np.cos(angle)


def naga():
    sheet = Sheet(WIDE, TALL, 51)
    for number, (tip, root, half, long) in enumerate(GREAT.heads):
        new = head(sheet, turned(tip), turned(root), half * GREATER, long * GREATER, GREAT.plates)
        if number == LOST:
            broken(sheet, new, turned(tip), turned(root))

    for spine, thick in ((COIL, THICK), (RAIL, SLIM)):
        body(sheet, Hood((WIDE, TALL), (), spine, thick, (), (), 0, (), 1, scaled=True, scale=(10, 5)))

    snapped(sheet)
    mossed(sheet, (0, COIL[1][1], WIDE, TALL), 0.8)
    for left, right, deep in GREEN:
        top = HEADS + np.flatnonzero(sheet.solid[HEADS:, (left + right) // 2])[0]
        moss(sheet, left, right, top, deep)

    sheet.tone[lone(sheet.solid)] = np.nan
    picture = sunlit(outlined(sheet.painted()), SUN['moat'], 0.2, 1)

    return aired(drowned(picture, LINE, 12), 0.1)


def broken(sheet, mask, tip, root):
    """Its bud is gone and the neck ends in two steps, raw on its edge."""
    rows, columns = np.mgrid[0:TALL, 0:WIDE]
    down, off, *_ = across_of(tip, root, np.stack([columns, rows], -1).astype(float))
    left = down - np.where(off > 0, LEFT_AT, LEFT_AT + 4)
    sheet.tone[mask & (left < 0)] = np.nan
    raw = mask & (left >= 0) & (left < 2)
    sheet.tone[raw], sheet.ink[raw] = np.where(left < 1, 5, 3.8)[raw], INK['odd_stone']


def snapped(sheet):
    """The rail's end, broken off in blocks, raw inside."""
    for row in range(HEADS, TALL):
        end = 142 - (0, 0, 0, 3, 3, 3, 5, 5, 5, 2, 2, 2)[row % 12]
        sheet.tone[row, end + 1:] = np.nan
        for x, tone in ((end, 4.6), (end - 1, 3.4)):
            if sheet.solid[row, x]:
                sheet.tone[row, x], sheet.ink[row, x] = tone, INK['odd_stone']


if __name__ == '__main__':
    import sys
    naga().save(sys.argv[1])
