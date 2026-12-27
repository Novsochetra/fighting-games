"""What is seen through the wide door of the gate (`pk_wall_right_frame.py`): the short passage and the smaller door at its end, in
which the evening stands."""
import numpy as np

from pk_wall_painted_cut import FIRST, GATE_SCENE, cut, flip, lay, solid
from pk_wall_painted_frames import framed
from pk_wall_painted_roof import SHADE, far_wall
from pk_wall_painted_stones import is_moss
from pk_wall_painted_tones import toned
from pk_wall_painted_worn import worn
from pk_wall_right_courses import PASSAGE, WORLD, on_screen

# the smaller door: its box and its opening in the scene, the columns and rows it keeps
SMALL, SMALL_OPEN = (187, 142, 220, 185), (slice(8, 43), slice(8, 26))
# the painted joint round it is no lighter than this, and beside its jambs a little of the wall is in the box
LINE, WALL_BESIDE = 38, ((slice(8, 43), slice(0, 2)), (slice(8, 43), slice(31, 33)))
SMALL_COLUMNS, SMALL_ROWS, SMALL_AT = np.r_[0:20, 19:15:-1, 20:33], np.r_[0:22, 25:43], (4574, 144)
BROKEN = ('TL',)
# the passage's floor in the scene, its middle slab longer, and the light of the small door on it
FLOOR, FLOOR_LONGER, FLOOR_AT = (174, 184, 231, 193), np.r_[0:28, 27:20:-1, 28:57], (4560, 183)
FLOOR_TONES = ((40, 28, 22), (72, 48, 33), (104, 70, 44), (138, 92, 52), (184, 124, 64), (226, 160, 84))
FLOOR_LIGHTS = (42, 63, 88, 127, 196)
# a tuft that grows between the floor and the wall there, on either side: its box in the scene, and (world column, row)
TUFT, TUFTS_AT = (176, 180, 185, 185), ((4562, 179), (4613, 179))
TUFT_TONES, TUFT_LIGHTS = ((52, 40, 20), (86, 66, 24), (124, 94, 32), (160, 120, 44)), (46, 62, 84)
# the passage: whatever of it is no stone is joint
WITHIN = (slice(137, 192), slice(4560, 4624))
# where the light of the small door comes from, and how far it warms the stones beside it
DOORWAY, WARMS = (4592, 176), (30, 34)


def at(on, piece, world, row):
    return lay(on, piece, world - WORLD, row)


def warm(column, row):
    """The nearer to the small door, the more of its light."""
    away = np.hypot((column + WORLD - DOORWAY[0]) / WARMS[0], (row - DOORWAY[1]) / WARMS[1])

    return min(max(1.5 - away, 0), 1)


def passage():
    on = far_wall(on_screen(PASSAGE), warm)
    inside = on[WITHIN[0], slice(WITHIN[1].start - WORLD - FIRST, WITHIN[1].stop - WORLD - FIRST)]
    inside[~solid(inside)] = (*SHADE[0], 255)
    raw = cut(GATE_SCENE, SMALL)
    for beside in WALL_BESIDE:
        raw[beside] = (0, 0, 0, 255)
    raw[SMALL_OPEN] = 0
    small = framed(raw, LINE)[SMALL_ROWS][:, SMALL_COLUMNS]
    column, row = SMALL_AT
    high, wide = small.shape[:2]
    behind = on[row:row + high, column - WORLD - FIRST:column - WORLD - FIRST + wide]
    behind[:] = np.where(solid(small)[..., None], (*SHADE[0], 255), 0)
    at(on, worn(small, BROKEN), *SMALL_AT)
    at(on, toned(cut(GATE_SCENE, FLOOR), FLOOR_TONES, FLOOR_LIGHTS, 0)[:, FLOOR_LONGER], *FLOOR_AT)
    tuft = toned(cut(GATE_SCENE, TUFT, is_moss), TUFT_TONES, TUFT_LIGHTS, 0)
    for mirrored, place in enumerate(TUFTS_AT):
        at(on, flip(tuft) if mirrored else tuft, *place)

    return on
