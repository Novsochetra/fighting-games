"""The well's throat under the island, `ride/np-well-throat`, in front of the raft: at the left a near wall,
at the right the masonry that closes in under the paving, one stair of corbels seen from below with the great
tree's root over it and an offering niche in it; and on the paving the bed of the lake (np_rides_bed.py).
From ChatGPT's paintings: the masonry is `rework/d-throat-b`, the paving over the near wall `rework/d-throat`,
and the stones that pass close at both edges of the screen `rework/d-sides`."""
import numpy as np
from PIL import Image

from np_art import grown, labelled
from np_rides_bed import OVER, lake_bed
from np_rides_edges import INK, aged, outlined, warmed
from np_rides_matter import saved
from np_rides_paint import GREY, calmed, whole
from np_rides_throat_foot import near_wall
from np_touch_source import mended

WIDE, TALL = 384, 300
# how far the masonry stands left of where it was painted, the first column of it, and the row under which its
# hanging stones stand free of the near wall
MOVED, MASONRY, HANGS = 3, 100, 236
# the paving over the near wall at the left, its last stone's end laid at the opening's edge
PAVING, OPENS = (0, 50, 49), 17
# the stones that pass at both edges, from the top down: `(strip, first course, last)`; no root of theirs is cut
LEFT, RIGHT = ((0, 0, 9), (2, 0, 3)), ((3, 0, 9), (1, 5, 9))
# what hangs by nothing
SPECK = 60
# a gap in the masonry smaller than this is a dark joint, no window on the water
PEEPHOLE = 90
# the stone stands in front of the sunlit wall, in the shade of the paving
SHADE, NEAR = np.array((0.76, 0.8, 0.84)), np.array((0.5, 0.55, 0.58))


def laid(canvas, piece, left, top):
    """`piece` over the canvas, cut off at its edges."""
    rows = slice(max(0, top), min(len(canvas), top + len(piece)))
    columns = slice(max(0, left), min(WIDE, left + piece.shape[1]))
    part = piece[rows.start - top:rows.stop - top, columns.start - left:columns.stop - left]
    solid = part[..., 3] > 0
    canvas[rows, columns][solid] = part[solid]


def shaded(piece, light):
    out = piece.astype(float)
    out[..., :3] = np.clip(out[..., :3] * light, 0, 255)

    return out


def unhaired(painted):
    """Without the root hairs that are nothing but outline at this size: ink with no wood or stone beside it."""
    solid = painted[..., 3] > 0
    lit = solid & (painted[..., :3] @ GREY > INK)
    out = painted.copy()
    out[solid & ~grown(lit, 1)] = 0

    return out


# as dark as its black line is, and the brown that takes its place
EDGE_DARK, EDGE = 40, np.array((58, 43, 34))


def stones(name):
    """A painting of the throat in the well's own light."""
    painted = whole(name, WIDE, 32, keyed=True)
    painted[..., :3] = calmed(warmed(painted, 0.85), 18)[..., :3]

    return shaded(unhaired(painted), SHADE)


def masonry():
    out = np.zeros((TALL, WIDE, 4))
    laid(out, stones('d-throat-b')[:, MASONRY:], MASONRY - MOVED, 0)

    return out


def close_joint(canvas, foot):
    """The dark between the masonry and the near wall at the right, wherever the two do not touch."""
    solid = canvas[..., 3] > 0
    for row in range(foot):
        gap = np.flatnonzero(~solid[row, 330:]) + 330
        canvas[row, gap] = (14, 20, 24, 255)


def soft_edged(out):
    """The painter's black line along its hanging underside, two deep, in a dark brown of its own stone."""
    solid = out[..., 3] > 0
    clear = ~solid
    near = clear.copy()
    for _ in range(2):
        near = near | np.roll(near, 1, 0) | np.roll(near, -1, 0) | np.roll(near, 1, 1) | np.roll(near, -1, 1)

    dark = solid & near & (out[..., :3] @ GREY < EDGE_DARK)
    out[dark, :3] = np.where(np.roll(clear, -1, 0)[dark][:, None], EDGE * 0.8, EDGE)

    return out


def throat():
    out = masonry()
    laid(out, near_wall(LEFT, TALL - 20, OPENS + 2, NEAR), OPENS - 30, 20)
    top, foot, end = PAVING
    laid(out, stones('d-throat')[top:foot, :end], OPENS - end, top)
    laid(out, near_wall(RIGHT, TALL, 32, NEAR)[:, ::-1], WIDE - 32, 0)
    close_joint(out, HANGS)
    labels = labelled(out[..., 3] > 0)[0]
    out[(np.bincount(labels.ravel()) < SPECK)[labels]] = 0
    gaps = labelled(out[..., 3] == 0)[0]
    out[((np.bincount(gaps.ravel()) < PEEPHOLE)[gaps]) & (out[..., 3] == 0)] = (14, 20, 24, 255)

    return soft_edged(outlined(aged(out)))


def build():
    out = np.concatenate([np.zeros((OVER, WIDE, 4)), throat()])
    laid(out, lake_bed(), 0, 0)
    whole_one = mended(Image.fromarray(out.clip(0, 255).round().astype(np.uint8)), 'throat')
    saved(whole_one, 'np-well-throat', 96)
