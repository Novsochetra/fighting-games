"""Roots that hang from broken ground: stout ones with rootlets off them, fine ones like thread."""
import numpy as np


def strand(out, spot, long, wide, look, random):
    """One root down from `spot`, lit on its left, thinner and darker toward its tip."""
    top, x = spot
    height, width = out.shape
    lean, sway, phase = random.uniform(-0.22, 0.22), random.uniform(0.6, 1.8), random.uniform(0, 6)
    forks = set(np.cumsum(random.integers(3, 8, 9))) if wide > 1 else set()
    way = random.choice((-1, 1))
    for step in range(min(long, height - top)):
        share = step / long
        column = round(x + lean * step + sway * (np.sin(step * 0.26 + phase) - np.sin(phase)))
        thick = max(1, round(wide * (1 - share) ** 0.7))
        for i in range(thick):
            dark = 1.9 if thick > 1 and i == thick - 1 else 0
            out[top + step, (column + i) % width] = look['tone'] - share * look['fades'] - i * 0.7 - dark

        if step in forks and share < 0.85:
            way = -way
            rootlet(out, (top + step, column), way * random.uniform(0.35, 0.8), 3 + round((1 - share) * random.integers(5, 14)), look)


def rootlet(out, spot, slope, long, look):
    """A thin one off a stout one: out to its side at first, then down as the rest."""
    y, x = spot
    height, width = out.shape
    for step in range(1, min(long, height - y)):
        away = slope * step * (1.25 - 0.5 * step / long)
        out[y + step, round(x + away) % width] = look['tone'] - 1.0 - step * 0.13


def roots(size, strands, look, seed):
    """`strands` are (where, how long, how thick); `look` has the `tone` and how much it `fades`."""
    width, height = size
    random = np.random.default_rng(seed)
    out = np.full((height, width), np.nan)
    for x, long, wide in strands:
        strand(out, (int(random.integers(0, 3)), x), long, wide, look, random)

    return out
