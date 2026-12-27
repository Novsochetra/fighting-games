"""The two posts the raft's rope runs between (`sprites/lake/pk-ferry-post-near`, `-far`, in the frames the game knows), both from
the sheet `moat-landing-parts-own`: the old tree trunk, shorter by whole rows of its plain grain, and the one with the drum, on which
the rope's own rows go round as the raft comes.

    ~/flux3-env/bin/python pk_moat_painted_posts.py
"""
import numpy as np

from pk_moat_painted_keep import ASSETS, kept
from pk_moat_painted_own import PARTS, cut
from pk_moat_painted_tones import WOOD, graded
from pk_wall_painted_cut import LUMA, lay_on
from pk_wall_painted_fitted import without

LAKE, TONES = ASSETS / 'sprites' / 'lake', 14
# the trunk on the sheet and its frame; its plain rows over the rope and under it, and how many of each go, so that the rope leaves it
# on the frame's row 18
NEAR, NEAR_FRAME, NEAR_AT = (13, 8, 35, 80), (55, 33), 10
OVER, UNDER = ((6, 16), 6), ((38, 72), 11)
# the other one, a column in from the frame's edge, as that is the edge of the screen half way over; three columns of its axle go. The
# rope on the drum by its rows and columns in that box
FAR, FAR_FRAME, FAR_AT, AXLE = (52, 8, 90, 81), (73, 36), 1, slice(34, 37)
ROPE, FRAMES = (slice(12, 36), slice(14, 27)), 6


def shorter(piece, rows, by):
    first, past = rows

    return np.concatenate([piece[:first], without(piece[first:past], by), piece[past:]])


def near():
    art = shorter(shorter(cut(PARTS, NEAR), *UNDER), *OVER)

    return lay_on(np.zeros((*NEAR_FRAME, 4)), graded(art, WOOD, TONES, rounds=0), NEAR_AT, 0)


def far(frame):
    """The light on the drum stays where it is; the rope's own strands go up under it."""
    art = np.delete(cut(PARTS, FAR), AXLE, 1)
    rope = art[ROPE][..., :3]
    light = np.median(rope @ LUMA, 1)[:, None, None]
    high = len(rope) // FRAMES
    art[ROPE][..., :3] = np.roll(rope / light, -frame * high, 0) * light

    return lay_on(np.zeros((*FAR_FRAME, 4)), graded(art, WOOD, TONES, rounds=0), FAR_AT, 0)


if __name__ == '__main__':
    kept('pk-ferry-post-near', near(), folder=LAKE)
    kept('pk-ferry-post-far', np.concatenate([far(frame) for frame in range(FRAMES)], 1), folder=LAKE)
