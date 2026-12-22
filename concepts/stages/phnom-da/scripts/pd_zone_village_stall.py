"""The market's stall, a perch over the first fight: boards one stands on, a rolled mat left on them, a
striped cloth hung from their edge."""
import numpy as np

from pd_kit_atlas import CELL
from pd_kit_village import top
from pd_zone_village_market import CLOTH_PALE, CLOTH_RED
from pd_zone_village_matter import INK, blank, box, cane, glow_on, lay

# the rows of the rolled mat over the walk line, and those of the boards from there down, their shade the last
MAT = 5
RACK = 6
MATTING = [(74, 58, 42), (124, 100, 64), (168, 140, 92), (202, 176, 122)]


def rolled_mat(wide=19):
    """The seller's sleeping mat, rolled and tied twice, its loose edge along it."""
    canvas = blank(wide, MAT)
    for row, level in enumerate((2, 3, 2, 1, 0)):
        inset = row in (0, 4)
        box(canvas, inset, row, wide - inset, row + 1, MATTING[level])
        for x in range(2 + row % 2, wide - 2, 3):
            canvas[row, x] = (*MATTING[max(0, level - 1)], 255)
    for x in (4, wide - 6):
        box(canvas, x, 0, x + 1, MAT, CLOTH_RED[2])
        box(canvas, x + 1, 0, x + 2, MAT, CLOTH_RED[1])
    box(canvas, 0, 1, 1, 4, INK)
    box(canvas, wide - 1, 1, wide, 4, INK)

    return canvas


def rack(wide):
    """The stall's roof one stands on: the decks' own boards end on, a row thinner than theirs."""
    boards = top(wide, 163)[CELL:CELL + 7]
    canvas = np.concatenate([boards[:3], boards[4:6], boards[6:]])
    canvas[RACK - 1] = (*INK, 255)
    box(canvas, 0, 0, 1, RACK, INK)
    box(canvas, wide - 1, 0, wide, RACK, INK)

    return canvas


def awning(width=80, over=1, drop=48):
    """The stall's frame: boards laid over it to stand on, a striped cloth hung from their edge. Here is
    the cloth's upper half; the whole of it, moving, lies over this (`pd_zone_village_wind.py`)."""
    canvas = blank(width + over * 2, drop)
    wide = canvas.shape[1]
    for left in (over + 3, wide - over - 8):
        cane(canvas, left, RACK, left + 4, drop, 4, 12)
        box(canvas, left - 1, RACK, left, drop, INK)
        box(canvas, left + 4, RACK, left + 5, drop, INK)
    for x in range(1, wide - 1):
        ramp = CLOTH_RED if (x - 1) // 16 % 2 == 0 else CLOTH_PALE
        box(canvas, x, RACK, x + 1, RACK + 4, ramp[2 - (x > wide * 0.66)])
    lay(canvas, rack(wide), 0, 0)
    # the lantern hung in the left bay: its light on the post beside it
    glow_on(canvas, (17, 24), 26, 0.55)

    return lay(np.concatenate([blank(wide, MAT), canvas]), rolled_mat(), wide - 23, 0)
