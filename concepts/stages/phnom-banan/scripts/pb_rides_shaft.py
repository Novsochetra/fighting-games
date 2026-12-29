"""A shaft through the hill, cut open: rock in the hero's own plane on both sides, and the wall behind him
in between, further back and darker. Rows count down from the picture's top."""
import numpy as np

from pb_kit_cave_matter import line, noise
from pb_kit_deep_edges import jagged

FACING_LIGHT = ((0, 1, 2, 4, 7), (2.2, 1.3, 0.6, 0.2, 0))
FACING_DARK = ((0, 1, 2, 4, 8, 13), (-3.0, -2.2, -1.5, -0.9, -0.5, 0))


def edge_of(height, places, seed, rough=5):
    """Where one side of the opening stands on every row: through `places` ([row, x]), broken by the
    rock's own ledges of every size."""
    rows, columns = zip(*places)
    way = np.interp(np.arange(height), rows, columns)
    broken = jagged(height, seed, (3, 5, 8, 13, 21), (1.2, 6), False) * rough
    steps = line(height, 23, seed + 1) * rough * 0.8

    return way + broken + steps


def bulged(height, places, seed, reach=7):
    """The same for stone that ran: it swells out and draws in again, bulge under bulge, no two alike."""
    random = np.random.default_rng(seed)
    rows, columns = zip(*places)
    swell = []
    while len(swell) < height:
        long = int(random.choice((13, 18, 24, 31, 40)))
        along = (np.arange(long) + 0.5) / long
        swell += list(-np.abs(along * 2 - 0.8).clip(0, 1.2) ** 3 * reach * random.uniform(0.5, 1.2))

    return np.interp(np.arange(height), rows, columns), np.array(swell[:height]) + line(height, 6, seed + 1) * 1.2 + reach / 2


def side_of(height, places, seed, hand, runs):
    """One side of the opening, its limestone bulging and its slate broken: `runs` says row by row
    where the stone is of the kind that ran."""
    way, swell = bulged(height, places, seed + 3)

    return np.where(runs, way + hand * swell, edge_of(height, places, seed))


def jutting(edge, juts, hand):
    """Shelves standing out of a side: [row, how far, how many rows its underside takes to fall back].
    `hand` is 1 for the left side, whose shelves stand out to the right, and -1 for the other."""
    out = edge.copy()
    rows = np.arange(len(edge))
    for row, reach, thick in juts:
        share = (rows - row) / thick
        shelf = np.where((share >= 0) & (share < 1), reach * np.clip(1 - share, 0, 1) ** 0.7, 0)
        out = out + hand * shelf

    return out.round().astype(int)


def opening(size, left, right):
    """The mask of the way up: between the two edges, row by row."""
    x = np.arange(size[0])[None]

    return (x >= left[:, None]) & (x < right[:, None])


def run_into(mask, axis, step, reach):
    """How far each pixel is from the mask's side one way along an axis: 0 beside it, `reach` far off."""
    out = np.full(mask.shape, float(reach))
    moved = mask
    for far in range(reach):
        moved = shifted(moved, axis, step)
        out = np.where(moved & (out == reach), far, out)

    return out


def shifted(mask, axis, step):
    out = np.zeros_like(mask)
    near, away = [slice(None)] * 2, [slice(None)] * 2
    near[axis] = slice(max(0, step), mask.shape[axis] + min(0, step))
    away[axis] = slice(max(0, -step), mask.shape[axis] + min(0, -step))
    out[tuple(near)] = mask[tuple(away)]

    return out


def sides(tones, open_):
    """Rock beside the opening: its edges lit where they look up or to the left, dark where they look
    right or down."""
    tones = tones + np.interp(run_into(open_, 1, -1, 14), *FACING_DARK)
    tones += np.interp(run_into(open_, 1, 1, 14), *FACING_LIGHT)
    tones += np.interp(run_into(open_, 0, 1, 6), (0, 1, 2, 3), (2.0, 1.0, 0.3, 0))

    return tones - np.interp(run_into(open_, 0, -1, 9), (0, 1, 3, 8), (2.4, 1.7, 0.8, 0))


def behind(tones, open_, deep=1.5, calm=0.72, reach=26):
    """The wall behind him: calmer, further down its ramp, under the shade the near rock throws on it."""
    tones = (tones - 3) * calm + 3 - deep
    rock = ~open_
    shade = np.zeros(tones.shape)
    for step in range(1, reach + 1):
        thrown = shifted(shifted(rock, 1, step), 0, step // 2)
        shade = np.maximum(shade, np.where(thrown, 1.25 * (1 - step / (reach + 2)), 0))

    near = np.interp(run_into(rock, 1, -1, 8), (0, 1, 3, 7), (0.9, 0.6, 0.3, 0))

    return tones - np.maximum(shade, near)


def band(size, low, high, seed, rough=16, slope=0):
    """Rows `low` to `high`, both ends broken and `slope`d across: where one rock takes over from the next."""
    y = np.arange(size[1])[:, None] + (np.arange(size[0]) - size[0] / 2)[None] * slope
    wave = noise(size, (110, 60), seed) * rough + noise(size, (17, 11), seed + 1) * min(rough, 20) * 0.4

    return (y + wave >= low) & (y + wave < high)


def overlaid(tones, upper, deep=7):
    """Rock that lies over other rock: the shade it throws under its edge, and the edge's own light."""
    tones = tones - np.where(~upper, np.interp(run_into(upper, 0, 1, deep), (0, 1, 3, deep - 1), (2.6, 1.9, 1.0, 0)), 0)

    return tones - np.where(upper, np.interp(run_into(~upper, 0, -1, 4), (0, 1, 2, 3), (1.6, 0.7, 0.2, 0)), 0)


def laid_edge(height, seed, reach=5):
    """The end of a wall of courses: every stone ends where it likes."""
    random = np.random.default_rng(seed)
    out = []
    while len(out) < height:
        out += [int(random.integers(-reach, reach + 1))] * int(random.integers(8, 17))

    return np.array(out[:height])
