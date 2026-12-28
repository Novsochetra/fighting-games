"""What age and water do to a wall: moss on the heads of its stones, a few stones of another colour,
and the green a waterline leaves."""
import numpy as np

from bc_kit_light import depths, slopes
from bc_kit_tones import around, noise, paint


def recoloured(picture, labels, tones, colours, share, seed):
    """A few of the stones in another ramp: an ochre one, a paler one, no two side by side."""
    random = np.random.default_rng(seed)
    count = labels.max() + 1
    beside = np.eye(count, dtype=bool)
    # stones meet across a joint, so their neighbours are looked for three pixels off
    for axis in (0, 1):
        other = np.roll(labels, 3, axis)
        beside[labels, other] = beside[other, labels] = True

    beside[0] = beside[:, 0] = False
    chosen = np.zeros(count, bool)
    for one in random.permutation(np.arange(1, count)):
        if chosen.sum() < share * count and not (beside[one] & chosen).any():
            chosen[one] = True

    out = picture.copy()
    mine = chosen[labels]
    out[mine] = paint(tones, colours)[mine]

    return out


def mossed(labels, spec, seed, only=None):
    """Moss in soft pads: thickest on the heads of the stones it chose, over the joints beside them."""
    height, width = labels.shape
    depth = depths(labels, 4)
    slope = slopes(depth, 3)
    pad = noise((width, height), spec['patch'], seed) + 0.5 * noise((width, height), (4, 3), seed + 1)
    line = np.full(labels.shape, float(spec['line']))
    line = line if only is None else line - only
    grown = pad + slope * 0.5 > line
    grown &= around(grown).sum(0) >= 3
    upper = grown & ~np.roll(grown, 1, 0)
    lower = grown & ~np.roll(grown, -1, 0)
    tones = spec['tone'] + slope * 1.6 + 0.9 * noise((width, height), (3, 2.4), seed + 2) + upper * 0.8 - lower * 1.4

    return np.where(grown, np.maximum(tones, 0), np.nan)


def under_water(size, line, spread, seed):
    """Where a wall has stood in water: all of it well under row `line`, patches of it round the line."""
    width, height = size
    rows = np.arange(height)[:, None]
    share = np.clip((rows - line) / spread, -1.2, 1.2)

    return share + 0.75 * noise(size, (13, 6), seed) + 0.35 * noise(size, (4, 3), seed + 1) > 0
