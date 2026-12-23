"""The light of a blow in the locks of her hair that strike."""
import numpy as np

# how far in from its edge the light of a blow comes, from where it begins on a lock to where all of it is pale
BROADENS = (0, 0.5, 0.8, 1), (1.1, 1.6, 2.4, 6)


def flashed(tone, offset, along, half, flashes):
    """The light of a blow on the outer edge of a lock: a hair's breadth of it where it begins, broader and paler
    toward the tip, and at the last all of the lock."""
    if not flashes:
        return tone

    begins, whole, palest = flashes
    share = (along - begins) / (whole - begins)
    deep = np.interp(share, *BROADENS, left=0)
    inks = np.select([share > 0.8, share > 0.3], [palest, palest - 1], palest - 2)

    return np.where(offset > half - deep, inks, tone)
