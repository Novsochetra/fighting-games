"""The boughs over the Dry Forest's road, the raiders' plank walks slung from three of them: each goes from
one crown into another by a few knees, thick and thin as it grew, its bark in long furrows that run with it,
its upper side in the sun and its belly teal, with knots, stubs and side twigs that end in leaves."""
import numpy as np

from sp_zone_forest_ink import put
from sp_zone_forest_leaves import COOL, SUNNY, hand, toned

BARK = ['161e29', '26323a', '3a3f3c', '57493a', '7a6038', 'a0824e', 'd0b47a']


def smoothed(points, steps=10):
    """its knees rounded a little: Catmull-Rom through the points, each (x, y, half its thickness)"""
    points = np.array(points, float)
    padded = np.vstack([2 * points[0] - points[1], points, 2 * points[-1] - points[-2]])
    out = []
    for a, b, c, d in zip(padded, padded[1:], padded[2:], padded[3:]):
        for t in np.arange(steps) / steps:
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))

    return np.array([*out, points[-1]])


def bark_tone(side, run, seed):
    """`side` from -1, the edge in the sun, to 1, the belly; `run` how far along the bough it is"""
    tone = 4.9 - 3.3 * (side + 1) / 2
    furrow = np.sin(side * 5.2 + 0.9 * np.sin(run / 9 + seed) + 0.5 * np.sin(run / 3.7 + seed * 3))

    return tone - (1.5 if furrow > 0.72 else 0) + (0.8 if furrow < -0.86 else 0) + (0.9 if side < -0.62 else 0)


def limb(array, points, seed):
    path = smoothed(points)
    steps = np.hypot(*np.diff(path[:, :2], axis=0).T)
    runs = np.concatenate([[0], np.cumsum(steps)])
    left, right = int(path[:, 0].min()) - 8, int(path[:, 0].max()) + 9
    for x in range(left, right):
        for y in range(array.shape[0]):
            i = int(np.hypot(path[:, 0] - x, path[:, 1] - y).argmin())
            near, far = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
            across = np.array([x, y]) - path[i, :2]
            ahead = (far - near)[:2] / max(0.01, np.hypot(*(far - near)[:2]))
            offset = ahead[0] * across[1] - ahead[1] * across[0]
            half = path[i, 2] * (1 + 0.1 * np.sin(runs[i] / 6.3 + seed))
            if np.hypot(*across) > half + 0.9:
                continue

            edge = np.hypot(*across) > half
            tone = 0 if edge else int(np.clip(round(bark_tone(offset / half, runs[i], seed)), 1, 6))
            put(array, x, y, BARK[tone])


def knot(array, x, y):
    """where a side limb broke off long ago: a ring of bark round a dark hollow"""
    for dx, dy, tone in ((0, 0, 0), (1, 0, 0), (0, 1, 1), (1, 1, 1), (-1, 0, 5), (0, -1, 6), (1, -1, 5), (-1, 1, 4), (2, 0, 3), (2, 1, 2), (0, 2, 2), (1, 2, 2)):
        put(array, x + dx, y + dy, BARK[tone])


def twig(array, start, end, chance, *, tone=4, long=8.0):
    """a side twig, bowed, with a hand of leaves at its end and one on its way"""
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0))
    bow = 2 if x1 > x0 else -2
    for i in range(steps + 1):
        t = i / steps
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + bow * np.sin(np.pi * t)
        put(array, round(x), round(y), BARK[5])
        put(array, round(x), round(y) + 1, BARK[2])
        if t < 0.4:
            put(array, round(x), round(y) + 2, BARK[1])

    way = np.arctan2(y1 - y0, x1 - x0)
    side = SUNNY if x1 < x0 else COOL
    hand(array, ((x0 + 2 * x1) / 3, (y0 + 2 * y1) / 3), toned(side, tone - 1), chance, down=way * 0.5 + np.pi / 4, long=long - 1.5, spread=3)
    hand(array, (x1, y1), toned(side, tone), chance, down=way * 0.6 + np.pi / 5, long=long - 0.5)
