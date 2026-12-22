"""Where a tall tree's trunk goes up into its crown: the crown's own shade lies on it in three steps, lower on the
side turned from the sun, and a bunch of leaves hangs before its lit half."""
import numpy as np

from sp_zone_forest_hems import drooped, lowest, ramp_of
from sp_zone_forest_ink import chances

# how far under the leaves each step of shade ends, and how much of the bark's own light it leaves
STEPS = [(22, 0.74), (15, 0.5), (8, 0.26)]
# the ends of leaves the shade is thrown by, a pair of columns after the next
RAGGED = np.array([0, 5, 2, 7, 1, 4])


def shaded(trunk, leaves, tones):
    """`trunk` and `leaves`: the same size, one behind the other. The sun is on the trunk's right"""
    out, cool = trunk.astype(float), np.array(tones[0], float)
    ys, xs = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    hem = lowest(leaves)
    columns = np.flatnonzero((trunk[..., 3] > 0)[hem.max()])
    left, right = columns.min(), columns.max()
    under = np.median(hem[left:right + 1])
    edge = under + 5 * (right - xs) / (right - left) + RAGGED[xs // 2 % len(RAGGED)]

    for reach, kept in STEPS:
        at = (ys < edge + reach - 5) & (out[..., 3] > 0)
        out[at, :3] = trunk[at, :3] * kept + cool * (1 - kept)

    return np.rint(out).astype(np.uint8)


def flapped(leaves, spot, tones, seed):
    """a bunch hanging `deep` under the crown's edge at column `x`"""
    out, (x, deep) = leaves.copy(), spot
    drooped(out, x, lowest(leaves)[x], 0.15, ramp_of(tones), chances(seed), deep)

    return out
