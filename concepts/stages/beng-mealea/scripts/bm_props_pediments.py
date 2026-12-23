"""Where the gables of the temple ended up: one leaning on what fell before it, one split where the vault
let it drop, and the broken tips of others."""
import numpy as np

from bm_props_gables import gable_slab, split
from bm_props_hides import rubble
from bm_props_matter import blank
from bm_props_parts import shaded
from bm_props_worn import bitten, overgrown, shouldered, stained, sunlit


def gable_leaning():
    """A door's gable that slid off and came to rest on four blocks, whole but for one corner."""
    out = blank(52, 44)
    rubble(out, [(2, 28, 20, 16), (28, 26, 20, 18), (14, 30, 20, 14)], 3)
    shaded(out, (0, 24, 52, 44), 0.24)
    gable_slab(out, (8, 38), (22, 9), (45, 35))
    overgrown(out, (12, 17), (8, 6.5), 4)
    stained(out, 17, 24, 11, 3)
    stained(out, 35, 25, 9, 5)
    rubble(out, [(0, 36, 13, 8), (38, 35, 14, 9), (12, 38, 14, 6), (25, 37, 14, 7)], 11, odd=(1,))

    return shouldered(sunlit(out, 6, 0.4), 0, 9, 8, deep=2)


def gable_fallen():
    """The same stone where it hit the floor: split from its tip down, one half slid lower."""
    out = blank(52, 42)
    rubble(out, [(6, 24, 18, 16), (26, 26, 20, 15)], 5)
    shaded(out, (0, 20, 52, 42), 0.24)
    gable_slab(out, (7, 33), (30, 8), (44, 32), flower=0.66)
    split(out, 27, 0.12, 4)
    overgrown(out, (15, 18), (7, 6), 6)
    stained(out, 18, 26, 6, 3)
    rubble(out, [(0, 33, 12, 9), (41, 33, 11, 9), (11, 36, 15, 6), (25, 37, 17, 5)], 23, odd=(1,))

    return shouldered(sunlit(out, 5, 0.4), 0, 9, 6, deep=2)


# the ends of its break, its tip between them, how many flames a side, and the stones it came down on
TIPS = (
    ((5, 31), (13, 10), (33, 24), (2, 3), [(13, 23, 10, 5), (22, 21, 13, 7), (0, 24, 8, 4)]),
    ((3, 24), (23, 10), (31, 31), (3, 2), [(12, 23, 10, 5), (1, 21, 13, 7), (28, 24, 8, 4)]),
)


def gable_tip(kind=0):
    """The top third of a gable, tilted on a stone where it landed, its foot a raw break."""
    out = blank(36, 28)
    left, tip, right, leaves, stones = TIPS[kind]
    gable_slab(out, left, tip, right, leaves=leaves, flower=0, seed=5 + kind)
    overgrown(out, ((8, 22), (9, 21))[kind], (4, 4), 3)
    x = np.arange(36)
    foot = np.interp(x, (0, 9, 14, 20, 27, 35), ((27, 28, 25, 26, 23, 24), (24, 23, 26, 25, 28, 27))[kind])
    bitten(out, np.arange(28)[:, None] >= foot[None])

    return sunlit(rubble(out, stones, 61, odd=(1,)), 4 + kind, 0.4)
