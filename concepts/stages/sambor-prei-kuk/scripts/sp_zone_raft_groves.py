"""The trees of the old moat's far wood that the painting cut or left flat: the two beside the first shrine grown
afresh behind it, whole on both sides, and blades drawn into the dark between the fan palms' crowns.
Called by sp_layers_west_raft.py and sp_zone_raft_isles.py.
"""
import numpy as np
from scipy import ndimage

from sp_layers_west_kit import image, rgba
from sp_zone_raft_bushes import OLIVE, lump, tone_of
from sp_zone_raft_leaves import put, settled

# columns of air added on the first shrine's left, for the side of its tree that the painting's edge cut off
MARGIN = 10
# where the second shrine starts, and the first one's right-hand tree still reaches: (first row, last row, column)
SECOND, REACH = 62, (22, 56, 68)
# (middle x and y, half width, half height, tone) from the painting's own edge
LOST = [(1, 47, 7, 5, 1.7), (-1, 39, 5, 4, 2.9), (0, 45, 6, 4, 3.3), (-4, 49, 4, 3, 2.3), (-5, 43, 3, 2, 3.0), (4, 34, 5, 3, 3.4)]
# leaves that hang out of the level underside of the crowns: (x, row, how long)
SPRAYS = [(-5, 52, 4), (-1, 53, 5), (4, 54, 3), (6, 55, 4), (48, 52, 4), (53, 53, 3), (58, 54, 5), (62, 55, 3), (65, 52, 4)]


def shrines(towers):
    """the two shrines of the painting, each with its own trees whole: a tree of the first reaches over the second"""
    values = rgba(towers)
    rows, columns = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    first, last, side = REACH

    red, green = values[..., 0], values[..., 1]
    leaves = (rows >= first) & (rows <= last) & (columns >= SECOND) & (columns < side) & (green > red - 24)
    hers = (columns < SECOND) | leaves
    one, other = values.copy(), values.copy()
    one[~hers] = 0
    other[hers] = 0

    return mended(one[:, :side]), image(other[:, SECOND:])


def mended(values):
    # a leaf or two in from the cut goes, and the lost side of the crown is grown behind what is left
    values = np.pad(values, ((0, 0), (MARGIN, 0), (0, 0)))
    values[30:56, MARGIN:MARGIN + 1] = 0
    out, rng = np.zeros_like(values), np.random.default_rng(17)
    for x, y, wide, tall, tone in LOST:
        lump(out, (x + MARGIN, y, wide, tall, tone), OLIVE, rng)

    for x, y, long in SPRAYS:
        for i in range(long):
            put(out, x + MARGIN + (i % 3 == 1), y + i, tone_of(OLIVE, 2.2 - i * 0.3))
            put(out, x + MARGIN + (i % 3 == 1) + 1, y + i, tone_of(OLIVE, 1.2)) if i < long - 2 else None

    picture = image(settled(out))
    picture.alpha_composite(image(values))

    return picture


def bladed(palms, crowns, least=26):
    """`crowns`: the middle of each crown. Where its shade is one flat dark patch, blades are drawn out through it from
    the nearest crown, each a tone or two lighter and ending in the open"""
    values = rgba(palms)
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    solid = values[..., 3] > 0
    dark = solid & (light < np.percentile(light[solid], 24))
    flat = ndimage.binary_opening(dark, np.ones((3, 3)))
    labels, count = ndimage.label(flat)
    ys, xs = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    near = np.argmin([np.hypot(xs - x, ys - y) for x, y in crowns], axis=0)
    for number in range(1, count + 1):
        patch = labels == number
        if patch.sum() < least:
            continue

        grown = ndimage.binary_dilation(patch, iterations=1) & dark
        middle = np.array(crowns, float)[near[grown]]
        dx, dy = xs[grown] - middle[:, 0], ys[grown] - middle[:, 1]
        ray = np.arctan2(dy, dx) * 8
        far = np.hypot(dx, dy)
        rib, beside = np.abs(ray % 2 - 1) < 0.3, np.abs(ray % 2 - 1) < 0.62
        fading = (np.floor(ray / 2) * 5 + far) % 11 < 8
        tones = np.where(rib & fading, 4, np.where(beside & fading, 2, 1))
        values[grown, :3] = np.array(OLIVE, float)[tones]

    return image(values)
