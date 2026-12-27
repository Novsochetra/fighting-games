"""The baray's old sluice under the landing: the small frame of `gate-ruin`, shorter, one of its corners broken off, and behind it
small stones in the dusk."""
import numpy as np

import pk_wall_left_plan as plan
from pk_wall_left_wall import COLUMN
from pk_wall_painted_cut import FIRST, GATE_RUIN, keyed, lay, sheet, solid
from pk_wall_painted_frames import framed
from pk_wall_painted_roof import SHADE, far_wall
from pk_wall_painted_worn import worn

# the frame and its opening, and the rows of it that are left out: the sluice is lower than a door
FRAME, OPENING, ROWS = (277, 8, 322, 58), (slice(12, 50), slice(12, 34)), np.r_[0:30, 42:50]
# the painted line round it, and how much light comes to the stones behind it
LINE, BEHIND = 52, 0.45
BROKEN = ('TR',)


def sluice():
    offset, row = plan.SLUICE
    on = far_wall([(number, first - COLUMN, top) for number, first, top in plan.IN_THE_SLUICE], lambda _column, _row: BEHIND)
    rows = slice(row + OPENING[0].start, row + len(ROWS))
    columns = slice(offset + OPENING[1].start - COLUMN - FIRST, offset + OPENING[1].stop - COLUMN - FIRST)
    inside = sheet()
    inside[rows, columns] = (*SHADE[0], 255)
    inside[rows, columns] = np.where(solid(on)[rows, columns][..., None], on[rows, columns], inside[rows, columns])

    raw = keyed(GATE_RUIN, FRAME)
    raw[OPENING] = 0

    return lay(inside, worn(framed(raw, LINE)[ROWS], BROKEN), offset - COLUMN, row)
