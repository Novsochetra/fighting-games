"""The dark moss in the holes between the small stones of the heap."""
import numpy as np

from bm_kit_matter import noise


def in_gaps(field, spec, seed):
    """Dark moss in the holes between the small stones, and a little of it over their upper edges."""
    height, width = field['stone'].shape
    size = (width, height)
    wet = noise(size, spec['patch'], seed)
    small = field['stone'] < field['first']
    hole = small & (field['near'] < 1.0) & (wet > spec['dry'] - 0.05)
    cap = small & ~hole & (np.roll(hole, 1, 0) | (np.roll(hole, 2, 0) & (wet > 0.25))) & (wet > spec['dry'])
    speckle = noise(size, (2, 2), seed + 3)

    return np.where(cap, 2.3 + speckle, np.where(hole, 0.9 + speckle * 0.9, np.nan))
