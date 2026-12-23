"""The great root of the hoist's shaft: one trunk from the rim to the hall, and where it goes up between two stones of the
rim it parts, a strand into each joint and the thinnest over their faces."""
import numpy as np

from bm_props_lines import grow
from bm_props_matter import blank
from bm_scene_hoist_beams import RIM_TALL, RIM_TOP
from bm_scene_hoist_light import in_gloom, painted, unplummed
from bm_scene_hoist_parts import TALL, WIDE
from bm_scene_pass_roots import trunk

# over this row of the shaft it is only strands
PARTS = 101
# them, as (its way on the shaft, how thick): the middle one is as thick as the trunk where it leaves it
FORKS = (
    (((452, 112), (448, 100), (445, 91), (442, 81), (435, 71)), (13, 1.4)), (((445, 103), (434, 92), (424, 87), (414, 78), (410, 66)), (7, 1.2)),
    (((449, 104), (457, 95), (468, 91), (474, 80), (482, 74)), (6, 1.2)), (((446, 97), (452, 84), (460, 76), (463, 66)), (3.6, 1)),
)


def under_the_rim(out, rows=(62, 96, 140), shares=(0.2, 0.46, 1)):
    """What comes down from the court comes out of the dark between its stones."""
    root = out.ink == 'root'
    out.light[root] = (out.light * np.interp(np.arange(out.height)[:, None], rows, shares))[root]

    return out


def great_root():
    """The trunk, on the shaft's own columns and rows. It stands out before the stones, so the evening has it sooner."""
    return in_gloom(painted(under_the_rim(trunk(blank(WIDE, TALL), 0, 0), (62, 100, 118), (0.3, 0.84, 1))))


def parted():
    """What of it lies over the rim, on that one's rows: the same trunk to its last row, so the two are one."""
    strands = blank(WIDE, RIM_TALL + 12)
    for i, (way, thick) in enumerate(FORKS):
        grow(strands, [(x, y - RIM_TOP) for x, y in way], thick, 90 + i, base=0.5 - 0.05 * (i > 0), swell=0.24)

    # below that the trunk itself is all there is
    strands.light[PARTS + 8 - RIM_TOP:] = np.nan
    above = in_gloom(painted_there(strands))[:RIM_TALL]
    below = great_root()[RIM_TOP:RIM_TOP + RIM_TALL]
    below[:PARTS - RIM_TOP] = 0

    return unplummed(np.where(above[..., 3:] > 0, above, below))


def painted_there(strands):
    """Drawn on the rim's rows, but in the colours of the shaft's."""
    tall = blank(WIDE, TALL)
    rows = slice(RIM_TOP, RIM_TOP + strands.height)
    tall.light[rows], tall.ink[rows] = strands.light, strands.ink

    return painted(tall)[rows]
