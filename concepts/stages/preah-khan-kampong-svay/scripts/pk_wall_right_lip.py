"""The hall's floor, broken long ago, that he falls on through (`fall-lip`): one long slab on either side of the hole, whole
stones of the painted wall under them, the topmost further in than its slab, and between them nothing but the dark, into
which the last stones of the far wall hang."""
import numpy as np

from pk_wall_painted_cut import FIRST, lay_on, solid
from pk_wall_painted_edges import edged, quiet
from pk_wall_painted_lay import jointed, picked
from pk_wall_painted_pieces import coping
from pk_wall_painted_tones import JOINTS, RAMPS, kinds
from pk_wall_right_courses import WORLD
from pk_wall_right_hall import end
from pk_wall_right_scene import DUSK, RAY
from pk_wall_right_tones import swapped
from pk_wall_right_walls import BESIDE

# the hole: its first column on the road, the first row of the picture on the screen, its size
LEFT, TOP, WIDTH, HIGH = 4647, 190, 98, 76
# the picture goes on past either side of the hole, the same on both as it is drawn by its middle: at the left it has the stone
# that reaches in under the slab whole. From the row under the slab on, what is no stone is joint in the columns of the kit's own
# end, so that none of that shows
PAST, UNDER_THE_SLAB, KIT_ENDS = 14, 14, slice(-6, 2)
# the slabs, and the stones under them: number, column and row of the hole. Then the rows the zone's wall end is laid in
SLABS = (('a', 0, 0), ('u', 77, 0))
STONES = ((26, -13, 14, 8, 0), (25, -3, 35, 0, 2), (72, -4, 59), (-16, 69, 14), (-33, 72, 43), (65, 84, 56))
# the far wall's last stones, each with a foot of its own, and the tones of it they have there: the last step of the ray falls on
# the first
HANGING = ((29, 25, 7, RAY), (45, 53, 4, DUSK[1:]), (35, 70, 7, DUSK[1:]))
WALL_END = slice(11, 42)
# the picture of the shaft begins on this row of the lip; over it is the dark, from this row on.
SHAFT_ROW, DARK_FROM = 26, 6
DARK = (37, 28, 21)


def in_the_hall(number, tones):
    """A stone of the plain wall in three tones of the hall's."""
    return swapped(quiet(picked(number)), RAMPS[kinds()[abs(number)]][1:4], tones)


def lip():
    room = 60
    on = np.zeros((HIGH, WIDTH + 2 * room, 4))
    for number, column, row, *longer in STONES:
        piece = edged(picked(number, *longer))
        piece[..., :3] *= BESIDE
        lay_on(on, piece, column + room, row)
    for name, column, row in SLABS:
        lay_on(on, coping(name), column + room, row)
    on = jointed(on)
    beside = on[UNDER_THE_SLAB:, room + KIT_ENDS.start:room + KIT_ENDS.stop]
    beside[~solid(beside)] = (*JOINTS[1], 255)
    past = on[:, room - PAST:room]
    on = on[:, room:room + WIDTH]
    first = LEFT - WORLD - FIRST
    lay_on(on, end()[TOP + WALL_END.start:TOP + WALL_END.stop, first:first + WIDTH], 0, WALL_END.start)

    behind = np.zeros_like(on)
    behind[DARK_FROM:SHAFT_ROW] = (*DARK, 255)
    for number, column, row, tones in HANGING:
        lay_on(behind, in_the_hall(number, tones), column, row)
    behind[solid(on)] = on[solid(on)]

    return np.concatenate([past, behind, np.zeros_like(past)], 1)
