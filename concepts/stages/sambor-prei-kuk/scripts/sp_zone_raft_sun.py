"""One sun over the Old Moat, from the upper left: round timber (a post, a snag, a trunk, its boughs) painted
again on its own grain, pale along its left side and blue-teal down its right, whatever light the
painting it was cut from stood in. Called by sp_rides.py (`passing`) and sp_zone_raft_trees.py.
"""
import numpy as np
from scipy import ndimage

from sp_layers_west_kit import image, rgba

# blue-teal shade to full sun
OLD_POST = [(24, 42, 54), (40, 56, 64), (64, 68, 66), (94, 86, 72), (128, 112, 88), (164, 146, 112), (200, 182, 142)]
SNAG = [(26, 46, 60), (44, 62, 70), (74, 76, 72), (108, 94, 74), (146, 124, 92), (184, 160, 118), (216, 194, 150)]
# where across a round thing the sun falls full, and how it falls away to either side
FULL = 0.2


def grain(values, solid, reach=2.2):
    """the painting's own cracks and knots, without its light: -1 to 1 round what lies about each pixel"""
    light = np.where(solid, values[..., :3] @ (0.3, 0.59, 0.11), 0.0)
    held = ndimage.gaussian_filter(solid.astype(float), reach)
    around = ndimage.gaussian_filter(light, reach) / np.maximum(held, 1e-6)

    return np.where(solid, np.clip((light - around) / 26, -1.4, 1.4), 0.0)


def across(solid):
    """how far each pixel lies from the left side of its own run (0) to the right one (1), and how wide the run is"""
    share, wide = np.zeros(solid.shape), np.ones(solid.shape)
    for y, row in enumerate(solid):
        edges = np.flatnonzero(np.diff(np.concatenate([[0], row.astype(int), [0]])))
        for start, end in zip(edges[::2], edges[1::2]):
            share[y, start:end] = (np.arange(end - start) + 0.5) / (end - start)
            wide[y, start:end] = end - start

    return share, wide


def falling(share, wide, most):
    """the tone of a round thing under the sun: nearly full from its left edge, then down into the shade"""
    past = np.clip((share - FULL) / (1 - FULL), 0, 1)
    toward = np.where(share < FULL, 1 - (FULL - share) * 1.1, 1 - past ** 0.85)

    # a twig two pixels wide has a lit side and a cool one, no more
    return np.where(wide < 3, np.where(share < 0.5, 0.72, 0.3), 0.06 + 0.9 * toward) * most


def furrowed(share, wide, seed):
    """long cracks that wander down the bark, each with its lit lip on the right"""
    rows = np.arange(len(share))[:, None]
    along = share * np.round(wide / 5) + 0.35 * np.sin(rows / 11 + seed) + 0.2 * np.sin(rows / 4.3 + seed * 2)
    part = along % 1
    broken = np.sin(rows / 6.5 + np.floor(along) * 2.4 + seed) > -0.55

    return np.where(broken & (wide > 7), np.where(part < 0.2, -1.3, np.where(part < 0.4, 0.6, 0)), 0)


def sunlit(picture, ramp, *, where=None, bite=1.0, wet=0, bark=0, seed=1):
    """`where`: the part of it that is timber; `wet`: rows at its foot the water keeps dark; `bark`: how deep its
    long cracks are"""
    values = rgba(picture)
    solid = values[..., 3] > 0
    timber = solid if where is None else solid & where
    share, wide = across(timber)
    tone = falling(share, wide, len(ramp) - 1) + grain(values, solid) * bite
    tone += furrowed(share, wide, seed) * bark
    if wet:
        rows = np.arange(len(values))[:, None]
        tone -= np.clip((rows - (len(values) - wet)) / wet, 0, 1) * 1.6

    steps = np.clip(np.rint(tone), 0, len(ramp) - 1).astype(int)
    values[timber, :3] = np.array(ramp, float)[steps][timber]

    return image(values)
