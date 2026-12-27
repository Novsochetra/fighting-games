"""The old gate of the long wall as `wall-things-left` has it, shut long ago with the wall's own stones: tall jambs, one lintel,
a shelf with four lamps, and on top one half of a leaf crown."""
import numpy as np

import pk_wall_left_plan as plan
from pk_wall_left_dusk import DUSK_JOINTS, dusky, filled
from pk_wall_left_tones import carved, evened, of_the_sheet, sandy, unlined
from pk_wall_left_wall import COLUMN, on_screen
from pk_wall_painted_cut import FIRST, lay, lay_on, sheet, solid
from pk_wall_painted_lamp import FLAME
from pk_wall_painted_lay import hung, jointed
from pk_wall_painted_stones import grown
from pk_wall_painted_tones import toned
from pk_wall_painted_worn import worn

GATE = (8, 8, 88, 92)
# its lintel is painted as three blocks. Here it is two, a short one and a long one: their columns, and the joint between them
LINTEL, RIM, LINTELS = slice(0, 13), 2, (np.r_[0:24], np.r_[30:53, 52:41:-1, 60:80])
# a jamb is painted as four blocks of one height. Here it is a tall stone and a low one: its columns, and the painted rows of
# each, without the joints between them
JAMBS = (
    (slice(3, 19), (np.r_[14:30, 34:47, 46:41:-1, 51:64, 63:58:-1], np.r_[69:80, 79:77:-1, 80:84])),
    (slice(61, 77), (np.r_[14:30, 29:26:-1, 27:30, 36:39], np.r_[34:47, 46:43:-1, 51:64, 69:77, 76:73:-1, 77:83])),
)
JAMBS_FROM, SANDSTONE_LIGHTS, SANDSTONE_CALM = 14, (44, 80, 108, 120, 132, 160), (2, 2)
# the shelf reaches into the wall at both its ends, and so has no feet here: its rows and columns, and the first of the gate it lies on
SHELF, SHELF_AT = (slice(43, 50), slice(21, 61)), 44
# what shuts it stands a little back: so much of its painted light, and how much more the flames give, in flat steps
SHUT_LIGHT, BY_THE_FLAMES, STEPS = 0.45, 0.4, 3
# these of the stones that shut it lie over the jamb's inner edge, by so many columns
OVER_A_JAMB, BY = (-20, 25), 2
CROWN = (133, 9, 164, 45)
LAMPS, FLAME_ROWS, FLAME_COLUMNS = (260, 9, 289, 18), 5, ((1, 6), (8, 13), (16, 21), (23, 28))
# the painted bowls touch: these columns between them stay open
BETWEEN = (7, 14, 21)
FLAME_LIGHTS = (105, 150, 185, 228)
# the lamps are of light clay, or nobody would see bowls before the red wall
CLAY, CLAY_LIGHTS = ((44, 26, 20), (120, 72, 46), (176, 116, 72), (216, 158, 104)), (34, 62, 100)


def stone_of(raw):
    return sandy(raw, SANDSTONE_LIGHTS, SANDSTONE_CALM)


def by_the_flames(on):
    """How much light falls on each pixel between the jambs."""
    (offset, row), (reach, tall) = plan.FLAMES, plan.FLAMES_REACH
    rows, columns = np.mgrid[:on.shape[0], :on.shape[1]]
    near = 1 - np.hypot((columns + FIRST + COLUMN - offset) / reach, (rows - row) / tall)

    return SHUT_LIGHT + np.ceil(np.clip(near, 0, 1) * STEPS) / STEPS * BY_THE_FLAMES


def shut():
    """The stones between the jambs, in the wall's own light and a little more of it by the flames."""
    on = sheet()
    first, past = plan.GATE[0] + JAMBS[0][0].start + 1, plan.GATE[0] + JAMBS[1][0].stop - 1
    behind = (slice(plan.GATE[1] + 4, plan.GATE_PAST[1]), slice(first - COLUMN - FIRST, past - COLUMN - FIRST))
    stones = hung(on_screen(plan.SHUT))
    on[behind] = filled(dusky(stones, by_the_flames(stones)))[behind]

    return on


def jamb(raw, blocks):
    upper, lower = [stone_of(raw[rows]) for rows in blocks]
    for corner in (upper[-1:, [0, -1]], lower[:1, [0, -1]]):
        corner[:] = 0

    return np.concatenate([upper, np.zeros((1, *upper.shape[1:])), lower])


def lintel(raw):
    """Its light edge is its first row: the painted rim over that goes."""
    left, right = [unlined(stone_of(raw[LINTEL][:, columns])) for columns in LINTELS]
    out = np.concatenate([left, np.zeros((len(left), 1, 4)), right], 1)
    out[:RIM] = 0

    return evened(worn(out, ('TL', 'BL', 'TR', 'BR')))


def shelf(raw):
    return lay_on(np.zeros_like(raw), evened(unlined(stone_of(raw[SHELF]))), SHELF[1].start, SHELF_AT)


def painted_closed():
    raw = of_the_sheet(GATE)
    offset, row = plan.GATE
    on = shut()
    for columns, blocks in JAMBS:
        lay(on, jamb(raw[:, columns], blocks), offset - COLUMN + columns.start, row + JAMBS_FROM)
    over = hung(on_screen([line for line in plan.SHUT if line[0] in OVER_A_JAMB]))
    over = dusky(over, by_the_flames(over))
    over[~grown(solid(between(raw)), BY)] = 0
    on[solid(over)] = over[solid(over)]
    lay(on, shelf(raw), offset - COLUMN, row)
    lay(on, lintel(raw), offset - COLUMN, row)

    return jointed(on, DUSK_JOINTS)


def between(raw):
    """The opening between the jambs."""
    (left, _), (right, _) = JAMBS
    offset, row = plan.GATE
    opening = np.full((len(raw) - JAMBS_FROM, right.start - left.stop, 4), 255.0)

    return lay(sheet(), opening, offset - COLUMN + left.stop, row + JAMBS_FROM)


def painted_crown():
    offset, row = plan.CROWN

    return lay(sheet(), carved(of_the_sheet(CROWN)), offset - COLUMN, row)


def lamps(turn=0):
    """Four lamps, whose four flames change places."""
    whole = of_the_sheet(LAMPS)
    out = toned(whole, CLAY, CLAY_LIGHTS, 0)
    out[:FLAME_ROWS] = out[:, BETWEEN] = 0
    lit = toned(whole[:FLAME_ROWS], FLAME, FLAME_LIGHTS, 0)
    for i, (first, past) in enumerate(FLAME_COLUMNS):
        start, end = FLAME_COLUMNS[(i + turn) % len(FLAME_COLUMNS)]
        out[:FLAME_ROWS, first:past] = lit[:, start:end]

    return out
