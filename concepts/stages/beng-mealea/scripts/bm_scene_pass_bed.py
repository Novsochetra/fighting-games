"""The hole in the wall that the block over the last camp came half out of (bm_scene_pass_held.py): three of the wall's own
courses are missing there, each by a stone or two, and behind them is its core, laid of stones as great but never dressed.
The lamp beside it shines in from the right: its light lies on the core past the shade of the hole's right side, and on
the bed of the course under it.
"""
import numpy as np
from PIL import Image

from bm_kit_matter import noise, ramp
from bm_scene_pass_amber import STEPS, in_amber, steps_of

# the whole picture's size, and where the block stands in it
SIZE, STONE_AT = (56, 92), (12, 26)
# the lamp on the wall beside it, from the picture's own corner, and how far it reaches there
LAMP, REACH = (59, 46), 54
# the courses that are missing, from the row of one joint of the wall to the next, and how far each goes out past the
# block's own first and last column
BED = ((23, 37, 5, 1), (37, 47, 2, 2), (47, 59, 6, 1))
# the core's stones, from joint to joint of it: (left, top, right, foot, tone)
CORE_STONES = (
    (6, 22, 19, 33, 2), (19, 22, 34, 31, 1), (34, 22, 48, 35, 2), (6, 33, 14, 45, 1), (14, 33, 26, 42, 2), (26, 31, 38, 44, 3), (38, 35, 48, 47, 1),
    (6, 45, 20, 60, 2), (20, 42, 31, 52, 1), (31, 44, 43, 54, 2), (20, 52, 33, 60, 2), (33, 54, 48, 60, 1), (43, 47, 48, 54, 2),
)
CORE = ramp('#182840', '#243b5a', '#304d70', '#3d6088', '#4d759c', '#6690b0')
# the edge of the course under it
LIP = np.array([112, 146, 170])
# how much less of the lamp there is on the block's front than on the wall round it, and in the hole
ON_FRONT, INSIDE = 0.16, 0.2
# no stone here takes more of it than this: when the lamp burns low for a moment this does not
MOST = 5


def lamplit(rgb, solid, lamp, reach, less=0.0):
    """Stone in the lamp's own round, as the wall about it is (bm_scene_pass_reach.py)."""
    y, x = np.mgrid[0:rgb.shape[0], 0:rgb.shape[1]].astype(float)
    far = np.hypot(x - lamp[0], (y - lamp[1]) * np.where(y > lamp[1], 1.14, 0.94)) / reach
    step = steps_of(np.clip(1 - far - less, 0, 1) * solid)

    return in_amber(rgb, np.minimum(step, min(MOST, STEPS)))


def missing():
    """Where no wall is, and how many pixels in from the hole's right side and from its top each pixel of that lies."""
    out, from_right = np.zeros(SIZE[::-1], bool), np.zeros(SIZE[::-1], int)
    for first, last, left, right in BED:
        start, stop = STONE_AT[0] - left, STONE_AT[0] + 32 + right
        out[first:last, start:stop] = True
        from_right[first:last, start:stop] = np.arange(stop - start)[::-1]

    return out, from_right


def core():
    tones = np.zeros(SIZE[::-1])
    rough = noise(SIZE, (5, 3), 12) + 0.5 * noise(SIZE, (3, 2), 13)
    for left, top, right, foot, tone in CORE_STONES:
        part = np.s_[top:foot - 1, left:right - 1]
        tones[part] = tone + 0.8 * (rough[part] > 0.35) - 0.7 * (rough[part] < -0.55)
        tones[top, left + 1:right - 2] += 1
        tones[foot - 2, left:right - 1] -= 0.6

    return tones


def bed(empty):
    """The hole it came out of; what is still in it throws its shade there."""
    hole, from_right = missing()
    tones = core()
    from_top = np.cumsum(hole, 0)
    # the course over it and its right side keep the light off the core, the farther in the less
    tones -= 0.9 * (from_top < 6) + 0.6 * (from_top < 9) + 0.9 * (from_right < 4)
    if not empty:
        tones[STONE_AT[1] - 1:, STONE_AT[0] - 1:] = 0

    rgb = CORE[np.clip(tones.round(), 0, len(CORE) - 1).astype(int)].astype(float)
    lit = lamplit(rgb, hole & (from_top >= 6) & (from_right >= 4), LAMP, REACH, INSIDE)

    # the bed of the course under it looks up into the light
    foot = BED[-1][1] - 1
    lip = np.where(np.arange(SIZE[0])[:, None] % 13 == 7, CORE[1], LIP)
    lit[foot] = lamplit(np.broadcast_to(lip, (SIZE[1], SIZE[0], 3)).astype(float), hole, LAMP, REACH, 0.05)[foot]

    return Image.fromarray(np.dstack([lit.round(), hole * 255]).astype(np.uint8))
