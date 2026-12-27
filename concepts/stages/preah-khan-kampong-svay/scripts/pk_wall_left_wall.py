"""The long wall behind the stair and the yard: whole stones of `wall-face-2` in the evening shade, large beside small, each in the
colour of its own kind."""
import numpy as np

import pk_wall_left_plan as plan
from pk_wall_left_dusk import DUSK_JOINTS, dusky
from pk_wall_painted_chinks import chinked
from pk_wall_painted_cut import FIRST, solid
from pk_wall_painted_lay import jointed, laid, rimmed
from pk_wall_painted_pieces import overgrown

# a column of the painted screen is so much less than an offset of the zone
COLUMN = 330
UNDER_THE_JAMB = 7


def by_row(_column, row):
    return np.interp(row, *plan.LIGHT_BY_ROW)


def on_screen(stones, aside=0):
    """Stones of the plan, by their offsets, on the columns of the painted screen."""
    return [(number, offset - COLUMN + aside, *more) for number, offset, *more in stones]


def moved_over(lines):
    """Lines of the plan, (name, mirrored, offset, row), on the columns of the painted screen."""
    return [(name, mirrored, offset - COLUMN, row) for name, mirrored, offset, row in lines]


def closed(on):
    """Its joints are dark up to the gate and down to the yard, which are laid over them, and a little way under the right jamb."""
    (left, top), (past, foot) = plan.GATE, plan.GATE_PAST
    hidden = np.zeros(on.shape[:2], bool)
    hidden[top + 4:foot, left + 3 - COLUMN - FIRST:past - UNDER_THE_JAMB - COLUMN - FIRST] = True
    step, tread = plan.STEP_AT_THE_GATE
    hidden[tread:, step - COLUMN - FIRST:past - UNDER_THE_JAMB - COLUMN - FIRST] = True
    hidden[foot:, :plan.EARTH_PAST - COLUMN - FIRST] = True
    out = on.copy()
    out[hidden] = 255
    out = jointed(out, DUSK_JOINTS)
    out[hidden] = on[hidden]

    return out


def painted_long():
    on, light = laid(on_screen(plan.LONG), by_row)
    light = np.where(solid(on), light, 0)
    on = closed(dusky(chinked(rimmed(on), on_screen(plan.LONG_CHINKS)), light))

    return overgrown(on, moved_over(plan.LONG_MOSS))
