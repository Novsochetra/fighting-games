"""The wide door of the gate as `gate-scene` has it, in the sandstone of the walks: its joints are the painting's own, and its
faces have the patches the copings have."""
import numpy as np

from pk_wall_painted_cut import GATE_SCENE, GATE_THINGS, LUMA, cut, keyed, lay, lay_on, sheet, solid
from pk_wall_painted_edges import toned_as
from pk_wall_painted_lay import jointed
from pk_wall_painted_pieces import SANDSTONE
from pk_wall_painted_sheets import neighbours
from pk_wall_painted_tones import JOINTS, toned
from pk_wall_right_courses import WORLD
from pk_wall_right_scene import lines

# the door in the scene: its box, and the light each next tone of its stone begins at
WIDE, LIGHTS = (155, 115, 248, 194), (60, 92, 108, 124, 146, 175)
# a joint is far darker than the grain, and longer
JOINT, LONG = 0.74, 7
# its lintel: the rows, and the columns of its two blocks on either side of its one painted joint. The right one has five plain
# columns twice, so that the jambs stand on the kit's
LINTEL, LEFT_BLOCK, RIGHT_BLOCK = slice(0, 13), np.r_[0:29], np.r_[31:60, 54:93]
# each jamb: its columns, the rows it keeps, as it is shorter here, no block of it as high as the one beside it, and where it stands
JAMBS = ((slice(1, 19), np.r_[13:42, 50:67, 71:79], 1), (slice(76, 93), np.r_[13:45, 53:67, 71:79], 81))
DOOR_AT, SILL_AT, FOOT = (4543, 125), (4543, 192), 13
# the threshold of the sheet, its middle slab longer
SILL, SILL_LONGER, SILL_LIGHTS = (9, 78, 106, 86), np.r_[0:60, 55:97], (50, 80, 100, 118, 140, 178)
# the light on an upper edge: one tone under that of what he walks on
EDGE = 5


def worked():
    """The painting's grain goes, its joints stay."""
    raw = cut(GATE_SCENE, WIDE)
    light = raw[..., :3] @ LUMA
    middle = np.median(neighbours(np.pad(light, 1, mode='edge'), 1), 0)[1:-1, 1:-1]
    out = toned(np.dstack([middle, middle, middle, raw[..., 3]]), SANDSTONE['sand'], LIGHTS, rounds=2, least=2)
    out[lines(light, 0, JOINT, LONG) | lines(light, 1, JOINT, LONG), :3] = JOINTS[1]

    return out


def sunlit(piece):
    """The light on its first row, and what the second has of it."""
    top = solid(piece) & (np.arange(len(piece)) < 1)[:, None]
    piece = toned_as(piece, top, lambda _tone: EDGE, SANDSTONE)

    return toned_as(piece, np.roll(top, 1, 0), lambda tone: min(tone + 1, EDGE), SANDSTONE)


def lintel(whole):
    """Its joint to the wall on its left is its own first column."""
    on = np.zeros((FOOT, len(LEFT_BLOCK) + len(RIGHT_BLOCK) + 3, 4))
    lay_on(on, sunlit(whole[LINTEL][:, LEFT_BLOCK]), 1, 0)
    lay_on(on, sunlit(whole[LINTEL][:, RIGHT_BLOCK]), len(LEFT_BLOCK) + 2, 0)
    on = jointed(on)
    on[:, 0] = (*JOINTS[1], 255)

    return on


def sill():
    """Its two last rows are one dark edge, as those of the copings."""
    piece = toned(keyed(GATE_THINGS, SILL), SANDSTONE['sand'], SILL_LIGHTS)[:, SILL_LONGER]
    piece[-2:][solid(piece[-2:]), :3] = SANDSTONE['sand'][0]

    return piece


def frame():
    whole, on = worked(), sheet()
    column, row = DOOR_AT[0] - WORLD, DOOR_AT[1]
    lay(on, lintel(whole), column - 1, row)
    for columns, rows, at in JAMBS:
        lay(on, whole[rows, columns], column + at, row + FOOT)

    return lay(on, sill(), SILL_AT[0] - WORLD, SILL_AT[1])
