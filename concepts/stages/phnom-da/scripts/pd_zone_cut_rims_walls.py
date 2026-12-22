"""What the lightning does to the Laterite Cut's back walls while it lasts: the rim of each lip and a faint
sheen down the face under it, where nothing of the road stands before them."""
import numpy as np

from pd_hill_kit import picture_of
from pd_zone_cut_rims import PALE, broken_line, rim, solid

# what stands before the yard's wall, in the wall's own columns (offset 596 is its column 0) and rows:
# the spur and the ramp, the wedges on their trestle, the smith's hollow, his bench, the stack, the yard and
# the end wall; the lightning lights none of the wall behind them
YARD_LEFT = 596
BEFORE_YARD = [(596, 744, 70, 216), (730, 758, 88, 216), (816, 880, 78, 216), (752, 1042, 118, 216),
               (944, 1042, 82, 216), (1042, 1132, 150, 216), (1132, 1156, 68, 216)]
# the face under each lip answers a little too: this share of the rim's light at the lip, none so far down
SHEEN, SHEEN_REACH = 0.36, 58


def sheened(picture, name):
    """The rim of a wall with a faint sheen down the face under it."""
    mask = solid(name)
    lip = np.where(mask.any(0), mask.argmax(0), mask.shape[0])
    depth = np.arange(mask.shape[0])[:, None] - lip[None]
    face = mask * np.clip(1 - depth / SHEEN_REACH, 0, 1) * SHEEN * 255
    picture[..., :3] = PALE
    picture[..., 3] = np.maximum(picture[..., 3], face)

    return picture


# what of the gully's wall stands clear: right of the jar's shelf, left of the fig, over the trunk
GULLY_LEFT = 170
GULLY_CLEAR = (242, 392, 118)


def gully_rim():
    """`cut-rim-gully`, no larger than what of the wall is seen."""
    name = 'dress/cut-wall-gully'
    left, right, foot = GULLY_CLEAR
    picture = sheened(np.asarray(rim(name, None, 1)).astype(float), name)

    return picture_of(picture[:foot, left - GULLY_LEFT:right - GULLY_LEFT])


def yard_rim():
    name = 'dress/cut-wall-yard'
    picture = np.asarray(rim(name, None, 1)).astype(float)
    picture[..., 3] = broken_line(picture[..., 3], 4)
    picture = sheened(picture, name)
    for left, right, top, foot in BEFORE_YARD:
        picture[top:foot, left - YARD_LEFT:right - YARD_LEFT] = 0

    return picture_of(picture)


def wall_rims():
    return {'cut-rim-yard': yard_rim(), 'cut-rim-gully': gully_rim()}
