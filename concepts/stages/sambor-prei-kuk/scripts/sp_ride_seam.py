"""Where the Fig Ruin's brick ends in the shaft under it: whole bricks have come away along its foot, over the
laterite the temple stands on, and roots are let down from what is left, so what stands in the earth starts
behind it and no line runs across the shaft.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_zone_fig_draw import BARK, root

# the rows it ends at from left to right, evenly spaced, a long way and a short one in turn, and how far
# out of that line a single brick may still hold or be gone
ENDS = [168, 184, 160, 188, 172, 150, 180, 162, 186, 170, 178]
HOLDS = 7
DARK = (24, 32, 38)
MORTAR = 49
# over this row no brick has gone
WHOLE = 136


def bond_of(raw):
    """which brick each pixel of the wall is of: moss runs from brick to brick over the mortar, so they are told
    apart by their cores"""
    face = np.asarray(raw)[..., :3].mean(axis=2) > MORTAR
    cores, count = ndimage.label(ndimage.binary_erosion(face, np.ones((5, 3)), border_value=1))
    near = ndimage.distance_transform_edt(cores == 0, return_distances=False, return_indices=True)

    return np.where(face, cores[tuple(near)], 0), count


def held_bricks(raw, rng):
    """what is left of the wall: whole bricks of its own bond and the mortar between them"""
    width = raw.shape[1]
    bricks, count = bond_of(raw)
    ends = np.interp(np.arange(width), np.linspace(0, width - 1, len(ENDS)), ENDS)
    kept = np.zeros(count + 1, bool)
    for number, (row, column) in enumerate(ndimage.center_of_mass(bricks > 0, bricks, range(1, count + 1)), 1):
        kept[number] = row < ends[int(column)] - 4 + rng.uniform(-HOLDS, HOLDS)

    solid = kept[bricks]
    solid[:WHOLE] = True
    joined = ndimage.binary_closing(np.pad(solid, 4, mode='edge'), np.ones((5, 5)))[4:-4, 4:-4]

    held = ndimage.binary_fill_holes(ndimage.binary_dilation(joined | solid))
    # nothing holds a brick that has lost its neighbours
    parts, _ = ndimage.label(held)

    return parts == parts[0, 0]


def fringe(sheet, edge, rng):
    """roots let down in knots of two to four from a few places of the edge, bent, no two of a length"""
    x = int(rng.integers(8, 20))
    while x < len(edge) - 12:
        for _ in range(int(rng.integers(2, 5))):
            at = min(len(edge) - 2, x + int(rng.integers(-5, 6)))
            top, long, aside = edge[x] - 5, int(rng.integers(9, 40)), rng.uniform(-9, 9)
            thick = rng.uniform(0.7, 1.9)
            middle = (at + aside * rng.uniform(0.1, 0.9), top + long * rng.uniform(0.35, 0.6), thick * 0.8)
            root(sheet, [(x, top, thick), middle, (at + aside, top + long, 0.6)], rng, BARK)

        x += int(rng.integers(34, 66))


def seamed(under, brickwork, raw, light, seed=8):
    """`under` with the brick over it, both already in the shaft's light; `raw` is that brick before it, and
    `light` the share of its own colour what is drawn here keeps on each pixel"""
    rng = np.random.default_rng(seed)
    out, over = np.asarray(under).copy(), np.asarray(brickwork)
    held = np.zeros(out.shape[:2], bool)
    held[:len(raw)] = held_bricks(raw, rng)
    # its shade on what is under it, down and to the right
    shade = np.zeros_like(held)
    for down, aside in ((1, 0), (2, 1), (3, 1), (4, 2)):
        shade |= np.roll(np.roll(held, down, axis=0), aside, axis=1)

    out[shade & ~held, :3] = (out[shade & ~held, :3] * 0.6).astype(np.uint8)
    out[held] = over[held]
    drawn = np.zeros_like(out)
    fringe(drawn, held.shape[0] - np.argmax(held[::-1], axis=0), rng)
    solid = drawn[..., 3] > 0
    keep = light[..., None] * 0.86
    drawn[..., :3] = drawn[..., :3] * keep + np.array(DARK) * (1 - keep)
    out[solid] = drawn[solid]

    return Image.fromarray(out, 'RGBA')
