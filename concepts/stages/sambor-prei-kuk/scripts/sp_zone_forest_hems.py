"""The lower edge of a tall tree's crown: the painting it is cut from ended there on one ruled row. Hands of its
own leaves droop from it at uneven depths and wide bites of light go up into it."""
import numpy as np
from scipy import ndimage

from sp_zone_forest_ink import chances
from sp_zone_forest_leaves import hand


def ramp_of(tones, steps=8):
    """the crown's own three tones as steps from its shade to its light"""
    low, middle, high = np.array(tones, float)
    shares = np.linspace(0, 1, steps)
    colours = [low + (middle - low) * t * 2 if t < 0.5 else middle + (high - middle) * (t * 2 - 1) for t in shares]

    return [''.join(f'{int(round(v)):02x}' for v in colour) for colour in colours]


def lowest(array):
    """the lowest row of leaves in each column, -1 where there are none"""
    solid = array[..., 3] > 0

    return np.where(solid.any(axis=0), array.shape[0] - 1 - solid[::-1].argmax(axis=0), -1)


def bitten(array, x, wide, tall):
    """light coming up into the edge, narrower as it goes"""
    bottom = lowest(array)[max(0, x - wide):x + wide + 1].max()
    for up in range(tall):
        half = max(0, round(wide * (1 - up / tall) ** 0.7))
        array[bottom - up, max(0, x - half):x + half + 1] = 0


# a gap thinner than this over the hem is no bite: with sky behind it, it is a mark hung in the crown
THIN = 4


def slits(array):
    """gaps in the leaves that are shut in on every side, or are a few columns wide from their mouth up"""
    solid = np.pad(array[..., 3] > 0, THIN)
    shut = ndimage.binary_fill_holes(solid) & ~solid
    narrow = ndimage.binary_closing(solid, np.ones((1, THIN + 1))) & ~solid
    # with leaves over it: a gap between two bunches that hang is the hem's own
    roofed = np.logical_or.accumulate(solid, axis=0)

    return (shut | (narrow & roofed))[THIN:-THIN, THIN:-THIN]


def closed(array, ramp, chance):
    gaps = slits(array)
    leaves = array.copy()
    for y, x in np.argwhere(gaps):
        if (x + 2 * y) % 5 == 0:
            tone = chance.choice([1, 2, 2, 3])
            hand(leaves, (int(x), int(y) - 2), (ramp[tone], ramp[tone + 1]), chance, long=chance.uniform(3.5, 5), spread=3.4)

    under = gaps & (leaves[..., 3] == 0)
    leaves[under] = [int(ramp[1][i:i + 2], 16) for i in (0, 2, 4)] + [255]

    return np.where(gaps[..., None], leaves, array)


# how far one bunch after the next hangs: never two alike side by side, or the hem reads as one row again
DEPTHS = [2, 13, 5, 0, 16, 7, 1, 10]


def drooped(array, x, edge, share, ramp, chance, deep):
    """a bunch hanging under the edge at a column: hands one under the next, in the crown's own shade"""
    deep *= 1 - 0.6 * abs(share)
    for back in range(int(deep) + 5, -1, -4):
        tone = int(np.clip(round(1.7 - 1.1 * share + back * 0.14 + chance.uniform(-0.7, 0.7)), 0, 4))
        spot = (x + chance.uniform(-2.5, 2.5), edge - 6 + deep - back)
        hand(array, (spot[0] + 1, spot[1] + 1), (ramp[0], ramp[0]), chance, long=4.5, spread=3.4)
        hand(array, spot, (ramp[tone], ramp[tone + 1]), chance, down=np.pi / 2 - 0.4 * share, long=chance.uniform(4, 6), spread=3.4)


def crumbs_gone(array):
    labels, count = ndimage.label(array[..., 3] > 0, np.ones((3, 3)))
    small = np.flatnonzero(np.bincount(labels.ravel(), minlength=count + 1) < 16)
    array[np.isin(labels, small[small > 0])] = 0

    return array


def hemmed(array, tones, seed):
    """`array` with rows to spare under its leaves: one in three spots along the edge goes up as a bite, from
    the rest a bunch droops"""
    chance, ramp = chances(seed), ramp_of(tones)
    width = array.shape[1]
    edge, middle = lowest(array), width / 2
    x, turn = 9, seed
    while x < width - 9:
        share = (x - middle) / middle
        if chance.random() < 0.36 and abs(share) < 0.86:
            bitten(array, x, chance.randint(2, 4), chance.randint(7, 13))
        else:
            drooped(array, x, edge[x], share, ramp, chance, DEPTHS[turn % len(DEPTHS)])
            turn += 1

        x += chance.randint(6, 10)

    return closed(crumbs_gone(array), ramp, chance)
