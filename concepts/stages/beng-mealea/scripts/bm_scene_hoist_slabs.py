"""A great block of the vault as it lies in the hoist's shaft: tilted like the heap round it, its top in the light, the
side that turns from the shaft dark, split where it struck, and moss in what the split holds."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_pass_heap import tilted

# how much of a block's width is the side that turns away, and how dark that is
SIDE, DARK = 0.3, 0.56


def fallen(box, light, seed):
    out = tilted(box, light, seed)
    solid = ~np.isnan(out.light)
    random = np.random.default_rng(seed + 50)
    grain = noise((out.width, out.height), (6, 4), seed)
    out.light[solid] = np.clip(out.light + 0.14 * (grain - 0.5), 0.05, 0.9)[solid]
    for row in range(out.height):
        there = np.flatnonzero(solid[row])
        if len(there) < 8:
            continue

        # the arris between the two faces wanders, as it is chipped
        arris = there[-1] - round(len(there) * SIDE) + round(2 * grain[row, 0])
        out.light[row, arris + 1:there[-1]] *= DARK
        out.light[row, arris] = 0.7

    split(out, solid, random)

    return out


def split(out, solid, random):
    """One crack from the top edge down, a lit lip at its left, its lower end lost."""
    column = int(out.width * random.uniform(0.3, 0.5))
    rows = np.flatnonzero(solid[:, column])
    for row in range(rows[0], rows[0] + round(len(rows) * 0.7)):
        if not solid[row, column - 2:column + 2].all():
            continue

        out.light[row, column] = 0.05
        if row % 4 != 1:
            out.light[row, column - 1] = 0.78

        if row < rows[0] + 7:
            out.light[row, column + 1], out.ink[row, column + 1] = 0.5, 'moss'

        column += int(random.integers(-1, 2))
