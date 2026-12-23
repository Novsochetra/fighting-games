"""Dry grass that grows out of a joint and hangs over the edge of a walk line, a clump here and there, every blade
one stroke that bends its own way."""
import numpy as np


def blade(tones, root, way, long, light):
    """From its root out over the edge and down, pale where it bends over."""
    column, row = root
    for step in range(long):
        share = step / max(1, long - 1)
        x = round(column + way * long * 0.75 * share ** 0.7)
        y = round(row + long * 0.62 * share ** 1.9)
        tones[y % len(tones), x % tones.shape[1]] = np.interp(share, (0, 0.45, 1), (light - 1.7, light, light - 0.9))


def straw(ground, places, seed):
    """`places` are (column, the walk line's row, how many blades, how long the longest is, which way the wind left them)."""
    random = np.random.default_rng(seed)
    tones = np.full(ground.solid.shape, np.nan)
    for column, row, count, long, way in places:
        walk = ground.beside(ground.tops, column, row)
        if walk is None:
            continue

        at = ground.at(column)
        for i in range(count):
            bend = way * random.uniform(0.25, 1.1) if i else -way * 0.5
            blade(tones, (at, walk + 3), bend, int(long * random.uniform(0.5, 1)) + 2, 3 + (i % 3) * 0.6)
            at += int(random.integers(1, 4))

    return tones
