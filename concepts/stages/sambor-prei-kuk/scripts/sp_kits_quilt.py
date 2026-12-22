"""Grows one seamless wall out of a painting: patches of it laid over each other on a sheet that wraps both
ways, every join cut where the two agree best, which is along the dark joints between the stones.
"""
import numpy as np
from scipy.signal import fftconvolve

def losses(source, wanted, known):
    # how far every place of the painting is from what already lies under the patch
    flip = lambda values: values[::-1, ::-1]
    match = lambda values, mask: fftconvolve(values, flip(mask), mode='valid')
    total = (known[..., None] * wanted**2).sum() + match((source**2).sum(axis=2), known)
    for channel in range(3):
        total = total - 2 * match(source[..., channel], known * wanted[..., channel])

    return np.maximum(total, 0) / max(1, known.sum())


def path(cost):
    # the cheapest way down a strip, one column a row
    paid = cost.copy()
    for y in range(1, len(paid)):
        before = np.pad(paid[y - 1], 1, constant_values=np.inf)
        paid[y] += np.minimum(np.minimum(before[:-2], before[1:-1]), before[2:])

    at = [int(paid[-1].argmin())]
    for y in range(len(paid) - 2, -1, -1):
        low = max(0, at[-1] - 1)
        at.append(low + int(paid[y, low:at[-1] + 2].argmin()))

    return np.array(at[::-1])


def side_mask(gap, overlap, turn):
    # True where the new patch shows: past the cheapest way through its overlap at one side
    turned = np.rot90(gap, turn)
    way = path(turned[:, :overlap])
    inside = np.arange(turned.shape[1])[None] >= way[:, None]

    return np.rot90(inside, -turn)


def patch_mask(gap, known, overlap):
    keep = np.ones_like(known, bool)
    for turn in range(4):
        side = np.rot90(known, turn)[:, :overlap]
        if side.mean() > 0.5:
            keep &= side_mask(gap, overlap, turn)

    return keep | ~known


def places(size, patch, overlap):
    count = max(1, round(size / (patch - overlap)))

    return [round(i * size / count) for i in range(count)]


def free_places(shape, patch, avoid):
    # 0 where a patch may be taken from, a wall of cost where it would hold part of a box to `avoid`
    used = np.zeros((shape[0] - patch[0] + 1, shape[1] - patch[1] + 1))
    for top, bottom, left, right in avoid:
        used[max(0, top - patch[0] + 1):bottom, max(0, left - patch[1] + 1):right] = 1e12

    return used


def quilted(source, size, patch=(52, 60), overlap=16, seed=1, avoid=(), choices=5):
    """`size` and `patch` are (height, width). The painting's light stays as it is: nothing is turned.
    A patch is taken from among the best few (`choices`), so no place of the painting comes up again and again."""
    random = np.random.default_rng(seed)
    source = source.astype(float)
    out, known = np.zeros((*size, 3)), np.zeros(size, bool)
    used = free_places(source.shape, patch, avoid)
    rows, columns = np.mgrid[:used.shape[0], :used.shape[1]]

    for top in places(size[0], patch[0], overlap):
        for left in places(size[1], patch[1], overlap):
            at = np.ix_((top + np.arange(patch[0])) % size[0], (left + np.arange(patch[1])) % size[1])
            loss = losses(source, out[at], known[at].astype(float)) if known.any() else np.ones_like(used)
            loss = loss + used
            best = np.argpartition(loss.ravel(), choices)[:choices]
            y, x = np.unravel_index(random.choice(best), loss.shape)
            used += np.median(loss[loss < 1e11]) * np.exp(-((rows - y)**2 + (columns - x)**2) / (2 * 14**2))

            new = source[y:y + patch[0], x:x + patch[1]]
            gap = ((new - out[at])**2).sum(axis=2)
            show = patch_mask(gap, known[at], overlap)
            out[at] = np.where(show[..., None], new, out[at])
            known[at] = True

    return out


def looped(strip, length, overlap=20, cost=None):
    """The stretch of a long strip (height, width, any) of about that length whose ends meet best, joined
    along the cheapest way down; its length stays a multiple of 16."""
    values = strip.astype(float)
    best = None
    for wide in range(length, length - 49, -16):
        for left in range(0, values.shape[1] - wide - overlap + 1):
            gap = ((values[:, left:left + overlap] - values[:, left + wide:left + wide + overlap])**2).sum(axis=2)
            paid = gap.mean() + (length - wide)
            if best is None or paid < best[0]:
                best = (paid, left, wide, gap)

    _, left, wide, gap = best
    out = values[:, left:left + wide].copy()
    way = path(gap)
    after = values[:, left + wide:left + wide + overlap]
    out[:, :overlap] = np.where((np.arange(overlap)[None] >= way[:, None])[..., None], out[:, :overlap], after)

    return out.astype(strip.dtype)
