"""The edges of the flowstone kit: the folds a side bulges in, an underside and the corners. All of it is
the wall's own stone in the wall's own light: bright along the left and the rims, teal on the right and
under. A side covers no more of the wall than it must, so the wall runs on into it.
"""
import numpy as np

from pb_kit_cave_matter import line, noise
from pb_kit_shrine_pad import hang

CELL, HALF = 16, 8
# how the rows of a side fall into bulges, one after the other, the longest over a cell and a half
BULGES = (31, 12, 40, 21, 7, 17)
LEFT = ((0, 1, 2, 4, 7), (7.6, 7.0, 6.1, 5.4, 4.9))
RIGHT = ((0, 1, 2, 4, 7), (1.1, 1.8, 2.5, 3.3, 4.0))


def bulges(lengths, random):
    """For each row of a side: how far in the outline lies, from its bulge, and where along it the row is."""
    back, part, cut = [], [], []
    for long in lengths:
        along = (np.arange(long) + 0.5) / long
        most = min(3.4, long * 0.25) * random.uniform(0.6, 1)
        back.append(most * np.abs(along * 2 - 0.86).clip(0, 1) ** 3)
        part.append(along)
        cut += [0] * (long - 1) + [random.uniform(0.3, 1)]

    return np.concatenate(back), np.concatenate(part), np.array(cut)


def side(which, lengths, seed, deep=5.5):
    """A side sixteen wide, its folds one under the other, clear past what the rim covers."""
    random = np.random.default_rng(seed)
    back, part, cut = bulges(lengths, random)
    height = len(part)
    back = (back + line(height, 5, seed) * 0.6).round().clip(0, 4).astype(int)
    inward = (deep + line(height, 6, seed + 1) * 1.8 + line(height, 19, seed + 3) * 1.5).round().astype(int)

    x = np.arange(CELL)[None] if which == 'l' else CELL - 1 - np.arange(CELL)[None]
    far = x - back[:, None]
    tones = np.interp(far, *(LEFT if which == 'l' else RIGHT))
    tones += np.interp(part, (0, 0.2, 0.6, 1), (-0.2, 0.4, 0, -0.9))[:, None]
    tones += noise((32, max(height, 32)), (3, 14), seed + 2)[:height, :CELL] * 0.5
    for y in np.flatnonzero(cut):
        crease(tones, far, y, cut[y], which)

    return np.where((far >= 0) & (far < inward[:, None]), tones, np.nan)


def crease(tones, far, y, strength, which):
    """Where a bulge ends the dark curls in under it, sinking as it goes, and is gone in a few pixels."""
    for step in range(1 + int(strength * 6)):
        row = min(len(tones) - 1, y + step // 3)
        mark = far[row] == step
        tones[row, mark] = 1.2 + step * 0.35
        if which == 'l' and row:
            tones[row - 1, far[row - 1] == step] += 0.7


def foot(width, seed):
    """An underside: the stone ends in low folds, each darker toward its foot."""
    deep = 12 + hang(width, seed, 0.4, 3).round().clip(0, 3).astype(int)
    rows = np.arange(CELL)[:, None]
    up = deep[None] - rows
    tones = np.interp(up, (0, 1, 2, 4, 6), (0.8, 1.3, 2.1, 3.0, 3.9))
    start = 11 + (line(width, 4, seed + 2) * 2 + line(width, 13, seed + 4) * 1.5).round().clip(-3, 1)

    return np.where((up >= 0) & (rows >= start[None]), tones, np.nan)
