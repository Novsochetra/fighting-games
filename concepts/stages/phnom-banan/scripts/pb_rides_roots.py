"""The roots that hold the umber rock under the well and hang down the fall's folds."""
import numpy as np

from pb_kit_cave_matter import ramp
from pb_rides_draw import ROOT, coloured, limb

FAR = ramp('#16262b', '#22302f', '#383a34', '#504c40', '#6a604d', '#86795f', '#a29474')


def grown(random, spot, half, turn, long, depth=0):
    """One root and all that leave it: it wanders, thins, and parts more often the thinner it is."""
    x, y = spot
    points, out = [(x, y, half)], []
    gone, lean = 0, turn
    while gone < long:
        step = random.uniform(9, 16)
        lean = np.clip(lean + random.normal(0, 0.03) - lean * 0.12, -0.2, 0.2)
        x, y = x + np.sin(lean * 2 * np.pi) * step, y + np.cos(lean * 2 * np.pi) * step
        gone += step
        here = half * max(0, 1 - gone / long) ** 0.8 + 0.5
        points.append((x, y, here))
        if depth < 3 and here > 1.3 and random.random() < 0.42 - depth * 0.08:
            away = lean + random.choice((-1, 1)) * random.uniform(0.06, 0.13)
            out += grown(random, (x, y), here * random.uniform(0.45, 0.75), away, (long - gone) * random.uniform(0.6, 1) + 14, depth + 1)

    return out + ([points] if len(points) > 2 else [])


def roots(size, spots, plane='near'):
    """A picture of roots, each hung from its spot: [x, row, half width, lean in turns, length, seed]."""
    tones = np.full((size[1], size[0]), np.nan)
    for x, row, half, turn, long, seed in spots:
        ways = grown(np.random.default_rng(seed), (x, row), half, turn, long)
        for i, points in enumerate(sorted(ways, key=lambda one: one[0][2])):
            limb(tones, points, 3.3 - 0.5 * (points[0][2] < 2), seed + i)

    return coloured(tones, FAR if plane == 'far' else ROOT)
