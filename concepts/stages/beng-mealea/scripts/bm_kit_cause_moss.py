"""What grows on laid stones: moss in the crossings of the joints and moss that creeps over a kerb."""
import numpy as np

from bm_kit_cause_relief import DOWN, RIGHT, rim
from bm_kit_matter import noise


def crossings(labels, share, seed):
    """Where a level joint and an upright one meet: the damp gathers there. A share of them, in
    patches, so one stretch of wall is green and the next is bare; and how damp each one is."""
    height, width = labels.shape
    random = np.random.default_rng(seed)
    corner = (rim(labels, DOWN) == 1) & (rim(labels, RIGHT) == 1)
    spots = np.argwhere(corner)
    damp = noise((width, height), (56, 44), seed)[corner] + random.uniform(-0.25, 0.25, len(spots))
    wettest = np.argsort(-damp)[:round(share * len(spots))]

    return spots[wettest], np.linspace(1, 0.3, len(wettest)), random


def in_joints(labels, spec, seed):
    """Moss that fills a crossing and hangs from it in uneven locks: thick where the wall is wet, a
    few pixels where it is nearly dry."""
    height, width = labels.shape
    out = np.full(labels.shape, np.nan)
    spots, wet, random = crossings(labels, spec['share'], seed)
    for (y, x), damp in zip(spots, wet):
        left, right = np.maximum(1, (random.uniform(0.3, 1.2, 2) * damp * spec['wide']).round()).astype(int)
        locks = random.uniform(0.15, 1, left + right + 1)
        for i in range(-left, right + 1):
            near = 1 - abs(i) / (max(left, right) + 1)
            top = int(near > 0.5 and locks[i + left] > 0.4)
            foot = round(near * locks[i + left] * damp * spec['long'])
            for step in range(-top, foot + 1):
                tone = spec['light'] - (step + top) * 2.6 / (top + foot + 2) + random.uniform(-0.4, 0.4) - 0.1 * i
                out[(y + step) % height, (x + i) % width] = tone

    return out


def creeping(width, patches, seed, light=5.6, walk=16):
    """Moss over a kerb, never thicker than a finger: each patch is (its first column, how wide, how
    far its longest locks hang). Its foot is ragged all along and only its two ends are thin."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    for first, wide, hangs in patches:
        locks = random.uniform(0.1, 1, wide)
        locks = np.where(random.random(wide) < 0.45, np.roll(locks, 1), locks)
        swell = noise((32, 8), (5, 8), seed + first)[0]
        for i in range(wide):
            thin = min(1, (min(i, wide - 1 - i) + 0.6) / 2.5)
            foot, top = 1 + round(thin * locks[i] * hangs), -int(thin == 1 and swell[i % 32] > -0.1)
            for row in range(top, foot + 1):
                tone = light - (row - top) * 3.4 / max(4, foot - top) + random.normal(0, 0.35)
                out[walk + row, (first + i) % width] = tone

    return out
