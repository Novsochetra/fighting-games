"""What hangs thin among the teeth of a fringe: roots, drips, rope ends and creepers."""
import numpy as np


def threads(under, spec, seed):
    """Roots or drips: a pixel wide, wandering, down from the foot of the teeth in `under`."""
    random = np.random.default_rng(seed)
    height, width = under.shape
    out = np.full_like(under, np.nan)
    count = round(width / spec['apart'])
    for i in range(count):
        x = (i + random.uniform(0.1, 0.9)) * width / count
        column = np.flatnonzero(~np.isnan(under[:, int(x) % width]))
        if len(column) < 6:
            continue

        start = column[-1] - 3
        end = min(height - 1, int(start + random.uniform(*spec['long'])))
        for y in range(start, end):
            x += random.choice((-1, 0, 0, 0, 1)) * spec.get('sway', 0.6)
            share = (y - start) / max(1, end - start)
            out[y, round(x) % width] = spec['tone'] - share * spec.get('fades', 1.2)

    return out


def creepers(size, spec, seed):
    """Creepers that come down in front of the teeth: a dark stem, a leaf to one side and then the
    other, smaller and darker toward the tip. Where each hangs is `spec['at']`."""
    width, height = size
    random = np.random.default_rng(seed)
    out = np.full((height, width), np.nan)
    for x, long in spec['at']:
        lean = random.uniform(-0.12, 0.12)
        for y in range(1, min(long, height)):
            column = x + round(lean * y + 0.8 * np.sin(y * 0.45 + x))
            share = y / long
            out[y, column % width] = 1.2
            if y % 2 == 0:
                side = 1 if (y // 2 + x) % 2 else -1
                out[y, (column + side) % width] = spec['tone'] - share * 1.4 + random.uniform(-0.4, 0.5)
                if share < 0.7:
                    out[y - 1, (column + side * 2) % width] = spec['tone'] + 0.7 - share * 1.4
                    out[y, (column + side * 2) % width] = 1.4

    return out
