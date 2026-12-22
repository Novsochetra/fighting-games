"""The thin roots that lie on the Dig's bare brick (sp_zone_dig_piers.py, sp_zone_dig_store.py)."""
import numpy as np


def vine(values, points, tones, wide=2, seed=1):
    """A root over the face through `points` (x, y), bending as it goes and thinning to one dark pixel that turns
    aside at its tip, lit on its left, a thin shade beside it, a hair or two off it."""
    random = np.random.default_rng(seed)
    rows = [(y, x0 + (x1 - x0) * (y - y0) / max(1, y1 - y0))
            for (x0, y0), (x1, y1) in zip(points, points[1:]) for y in range(y0, y1)]
    aside = 1 if random.random() < 0.5 else -1
    hairs = set(random.integers(len(rows) // 5, len(rows), 1 + len(rows) // 30).tolist())
    for i, (y, x) in enumerate(rows):
        share, last = i / len(rows), max(0, i - len(rows) + 7)
        left = int(round(x + 1.3 * np.sin(y / 6.0 + seed) + 0.6 * np.sin(y / 2.3 + seed * 2) + aside * last * 0.6))
        across = max(1, wide - int(share > 0.3) - int(share > 0.7))
        tone = int(share > 0.45) + int(share > 0.8)
        strand(values, (y, left), across, tones[tone:] or tones[-1:])
        if i in hairs:
            for reach in range(1, int(random.integers(3, 7))):
                strand(values, (y + reach, left - aside * reach), 1, tones[-1:])


def strand(values, at, across, tones):
    """One row of it, lit first, its shade on the pixel after it; nothing past the face it lies on."""
    (y, left), (height, width) = at, values.shape[:2]
    for j in range(across + 1):
        if 0 <= y < height and 0 <= left + j < width and values[y, left + j, 3]:
            if j == across:
                values[y, left + j, :3] *= 0.68
            else:
                values[y, left + j, :3] = tones[min(j, len(tones) - 1)]
