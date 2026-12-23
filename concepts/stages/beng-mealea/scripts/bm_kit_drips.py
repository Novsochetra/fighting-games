"""What runs down over an edge in smooth folds (wet moss, mud, lime), and what comes to a point under
one (roots, corbel tips, drips of either)."""
import numpy as np

from bm_kit_matter import noise

WALK = 16


def lobes(width, random, wrap):
    """How far the skin runs down in each column, and how far across its own lobe the column is:
    broad folds, a few of them drawn out into a drip."""
    long, across = np.full(width, 3.0), np.zeros(width)
    x = random.uniform(-2, 2)
    while x < width + 3:
        half = random.uniform(2.2, 5.5)
        reach = random.uniform(5, 8.5)
        for middle, wide, deep in ((x, half, reach), (x + random.uniform(-0.6, 0.6) * half, 1.3, reach + random.choice((0, 0, 2, 4, 6)))):
            far = np.arange(width) + 0.5 - middle
            far = (far + width / 2) % width - width / 2 if wrap else far
            fold = deep * np.sqrt(np.maximum(0, 1 - np.abs(far / wide) ** 2.6))
            across = np.where(fold > long, far / wide, across)
            long = np.maximum(long, fold)

        x += half * random.uniform(1.3, 1.9)

    return long, across


def skin(width, seed, ends='', folds=lobes):
    """A smooth skin over the walk line, run down in folds: each lit on its left, banded where it
    grew, darkest where it ends."""
    random = np.random.default_rng(seed)
    long, across = folds(width, random, not ends)
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            long[order][:4] += (5, 4, 3, 1)

    crown = np.maximum(noise((64, 8), (10, 8), seed + 2)[0][:width] * 0.9 + 0.5, 0).round().astype(int)
    bands = noise((64, 32), (9, 2.2), seed + 5)[:, :width]

    out = np.full((32, width), np.nan)
    for x in range(width):
        near = min([9] + [x] * ('l' in ends) + [width - 1 - x] * ('r' in ends))
        top, foot = WALK - crown[x] + max(0, 2 - near), WALK + int(round(long[x]))
        rows = np.arange(top, foot)
        depth = np.maximum(0, rows - WALK - 1) / 7
        out[rows, x] = 4.0 - 1.5 * depth + bands[rows, x] * 0.9 - (rows > WALK + 1) * across[x] * 0.9
        out[top, x] = 5.0
        out[foot - 1, x] = min(out[foot - 1, x] - 1, 1.2)

    return out


def cone(tones, spec, random):
    """One point: straight-sided, a pixel or two at its tip, lit down its left, ribbed."""
    height, width = tones.shape
    x, long, half, base = spec
    bend = random.uniform(-1.2, 1.2)
    for y in range(min(height, int(long))):
        share = y / long
        wide = half * (1 - share) ** 0.75 + 0.35
        middle = x + bend * share + np.sin(y * 0.7 + x) * 0.25
        for column in range(int(np.floor(middle - wide)), int(np.ceil(middle + wide)) + 1):
            across = (column + 0.5 - middle) / wide
            if abs(across) > 1:
                continue

            rib = 0.35 * np.sin(column * 1.9 + x * 3)
            tone = base - across * 1.1 - share * 1.3 + rib + random.normal(0, 0.18)
            tones[y, column % width] = 0.8 if across > 1 - 1.1 / wide else tone


# how far apart, how long, how wide by half and how light the points of each rank are
RANKS = ((8, (9, 15), (2.0, 3.4), 2.0), (15, (15, 23), (2.8, 4.4), 2.7), (26, (22, 31), (3.2, 5.0), 3.1))
FRONT = ((43, (12, 25), (1.5, 2.6), 3.6),)


def ranked(target, ranks, random):
    width = target.shape[1]
    for apart, longs, halves, base in ranks:
        count = round(width / apart)
        for i in range(count):
            x = (i + random.uniform(0.05, 0.95)) * width / count
            cone(target, (x, random.uniform(*longs), random.uniform(*halves), base + random.normal(0, 0.25)), random)


def spikes(size, seed, ranks=RANKS, front=FRONT):
    """A strip of points in two layers of tones: the matter they grow from with its own, and a few of
    another matter to paint in front of them."""
    width, height = size
    random = np.random.default_rng(seed)
    behind, before = np.full((height, width), np.nan), np.full((height, width), np.nan)
    brow = 5 + noise((width, 8), (12, 8), seed)[0] * 2.6
    rough = noise((width, 32), (5, 4), seed + 1)
    for x in range(width):
        rows = np.arange(max(0, round(1.4 + rough[0, x] * 2.6)), round(brow[x]))
        behind[rows, x] = 2.4 + rough[rows, x] * 0.9 - rows * 0.12

    ranked(behind, ranks, random)
    ranked(before, front, random)

    return behind, before
