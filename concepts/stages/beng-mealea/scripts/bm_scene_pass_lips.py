"""Where a root comes out of the roof: a course of the vault's own broken stones over its head, each a little
lower or higher than the next, and the root out of the joint between two of them."""
import numpy as np

from bm_props_matter import blank, lay
from bm_scene_pass_cellar import stone

# how far the stones reach up into the vault, for a picture that hangs from its underside (`lift`)
LIP = 8


def lip(width, joints, seed, base=0.26):
    """Stones from joint to joint, `width` across, their feet ragged; dark, as what hangs is turned from the day."""
    random = np.random.default_rng(seed)
    out = blank(width, LIP + 6)
    ends = [int(round(x)) for x in sorted(joints) if 4 < x < width - 4]
    first = max(0, (ends[0] if ends else width // 2) - int(random.integers(9, 14)))
    last = min(width, (ends[-1] if ends else width // 2) + int(random.integers(9, 14)))
    edges = [first, *ends, last]
    for i, (left, right) in enumerate(zip(edges, edges[1:])):
        if right - left < 4:
            continue

        foot = LIP + int(random.integers(-1, 5))
        stone(out, (left, int(random.integers(0, 3)) if i % 2 else 0, right, foot), base + 0.05 * (i % 2), seed + i)
        # a corner gone
        out.light[foot - 2:foot, right - 2:right], out.ink[foot - 2:foot, right - 2:right] = np.nan, ''

    return out


def under_stone(roots, joints, seed):
    """The roots with that course over them: as much taller as it is."""
    out = blank(roots.width, roots.height + LIP - 2)
    lay(out, roots, 0, LIP - 2)

    return lay(out, lip(roots.width, joints, seed), 0, 0)
