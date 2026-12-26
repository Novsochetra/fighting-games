"""Where the drain's jade roof meets the well's round chamber: the roof's own broken blocks stand before the
chamber's first stones, and three more of them, cut from the same roof, reach over into its light at uneven
lengths, so that no upright line parts the two paintings."""
import numpy as np

from np_rides_paint import GREY
from np_zone_conduit_stone import LEFT, picture

# the offset of the chamber's first column on the road, and its row at the screen's top (np_rides_chamber.py)
STANDS, OVER = 994, 25
# how far down the roof reaches over it
ROOF = 48
# blocks at the roof's end, `(offset, row, offset after, row after)`, and where each stands again: its last column
# in the chamber's picture and its first row on the screen
BLOCKS = (((994, 26, 1013, 42), 12, 1), ((996, 20, 1004, 27), 7, 14), ((982, 42, 994, 49), 13, 42))
# the chamber's day on what reaches in to it: from which column on, over how many, and its colour on their faces
DAY_FROM, DAY_OVER, DAY = 3, 16, np.array((1.5, 1.16, 0.66))
# what they throw on the stones right under them, row by row
THROWN = (0.55, 0.72, 0.88)


def warmed_in(values, columns):
    """Stone in the hall's jade at its left end, in the chamber's gold at its right one."""
    share = np.clip((columns - DAY_FROM) / DAY_OVER, 0, 1)[None, :, None]
    grey = (values[..., :3] @ GREY)[..., None]
    out = values.copy()
    out[..., :3] = np.clip(values[..., :3] * (1 - share) + grey * DAY * share, 0, 255)

    return out


def toothed(shown):
    roof = np.asarray(picture()).astype(float)
    out = shown.copy()
    ends = roof[:ROOF, STANDS - LEFT:STANDS - LEFT + shown.shape[1]]
    ends = warmed_in(ends, np.arange(ends.shape[1]))
    out[OVER:OVER + ROOF, :ends.shape[1]][ends[..., 3] > 0] = ends[ends[..., 3] > 0]
    placed = np.zeros(out.shape[:2], bool)
    placed[OVER:OVER + ROOF, :ends.shape[1]] = ends[..., 3] > 0

    for (left, top, right, foot), last, row in BLOCKS:
        block = roof[top:foot, left - LEFT:right - LEFT]
        wide = min(last + 1, right - left)
        block = warmed_in(block[:, -wide:], np.arange(last + 1 - wide, last + 1))
        spot = out[OVER + row:OVER + row + foot - top, last + 1 - wide:last + 1]
        spot[block[..., 3] > 0] = block[block[..., 3] > 0]
        placed[OVER + row:OVER + row + foot - top, last + 1 - wide:last + 1] |= block[..., 3] > 0

    for down, share in enumerate(THROWN, 1):
        under = np.roll(placed, down, 0) & ~placed
        placed |= under
        out[under, :3] *= share

    return out
