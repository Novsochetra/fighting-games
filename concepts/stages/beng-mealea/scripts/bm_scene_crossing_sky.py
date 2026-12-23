"""The sky of the crossing: a washed morning blue with the glow of a low sun in it."""
import numpy as np

from bm_glow import threshold
from bm_inks import SKY
from bm_kit_matter import noise
from bm_scene_crossing_parts import SHORE, picture

WIDE = 440
RAMP = SKY['moat']
# the row where each colour of the ramp is itself
HEIGHTS = (-2, 42, 80, 107, 124, 135, 146)
# where the sun is, out of sight behind its own light, and how far that reaches
SUN, REACH = (6, 98), (232, 104)


def air(width=WIDE, height=SHORE + 4):
    """The ramp's own colours in long level bands that break up into each other, paler and warmer in a
    round about the sun."""
    waves = noise((width, height), (110, 7), 3) * 9 + noise((width, height), (30, 3), 4) * 4
    y, x = np.mgrid[0:height, 0:width]
    ragged = noise((width, height), (46, 9), 5) * 0.09 + noise((width, height), (15, 3), 6) * 0.05
    near = np.clip(1 - np.hypot((x - SUN[0]) / REACH[0], (y - SUN[1]) / REACH[1]) + ragged, 0, 1)
    rows = y + waves + near ** 1.2 * 66
    step = np.interp(rows, HEIGHTS, np.arange(len(HEIGHTS)))
    whole = np.floor(step).astype(int)
    share = np.clip((step - whole - 0.44) / 0.12, 0, 1)
    pick = np.clip(whole + (threshold(height, width) < share), 0, len(RAMP) - 1)

    return picture(RAMP[pick], np.ones((height, width), bool))


def sky(width=WIDE):
    return air(width)
