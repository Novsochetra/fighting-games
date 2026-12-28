"""Fig roots: round limbs that wander, fork and thin out, pale on the side the light comes from, dark
along the other, their bark in long broken streaks. Drawn in tones of the root's ramp, 0 its outline."""
import numpy as np

from bc_kit_shade_matter import LIGHT


def limb(out, points, thick, random, wrap_down=False):
    """One limb along `points`, `thick` its radius at each of them."""
    height, width = out.shape
    best = {}
    streak = random.uniform(-1, 1, (len(points) // 9 + 2, 5))
    for point, ((x, y), radius) in enumerate(zip(points, thick)):
        reach = int(radius) + 2
        for row in range(int(y) - reach, int(y) + reach + 1):
            for column in range(int(x) - reach, int(x) + reach + 1):
                dx, dy = column + 0.5 - x, row + 0.5 - y
                deep = radius + 0.5 - np.hypot(dx, dy)
                if deep > best.get((row, column), (0,))[0]:
                    best[row, column] = deep, (dx * LIGHT[0] + dy * LIGHT[1]) / (radius + 0.5), point

    for (row, column), (deep, turn, point) in best.items():
        if not wrap_down and not 0 <= row < height:
            continue
        if deep < 1 and turn < 0.35:
            tone = 0.2 if turn < -0.1 else 1.0
        else:
            tone = 3.0 + turn * 1.9 + (streak[point // 9, int((turn + 1) * 2.4) % 5] * 0.9 if thick[point] > 1.4 else 0)
        out[row % height, column % width] = tone

    return out


def wander(start, heading, long, random, bend=0.16, pull=0.05):
    """The points of a limb from `start`, half a pixel apart: it keeps its way, swerves a little and
    turns back toward straight down (`pull`)."""
    points, (x, y), drift = [], start, 0.0
    for _ in range(int(long * 2)):
        points.append((x, y))
        drift = drift * 0.93 + random.normal(0, bend) * 0.28
        heading += drift * 0.5 + (np.pi / 2 - heading) * pull * 0.5
        x, y = x + np.cos(heading) * 0.5, y + np.sin(heading) * 0.5

    return points


def root(out, start, spec, random, wrap_down=False):
    """A limb with its forks, the thin ones laid first. `spec`: long, thick (its radius), heading, forks."""
    long, thick = spec['long'], spec['thick']
    points = [point for point in wander(start, spec.get('heading', np.pi / 2), long, random, spec.get('bend', 0.16), spec.get('pull', 0.05)) if point[1] < spec.get('until', 9999)]
    share = np.linspace(0, 1, len(points))
    radius = np.maximum(0.45, thick * (1 - share ** 1.5 * 0.85))
    for _ in range(spec.get('forks', 0)):
        at = int(random.uniform(0.2, 0.7) * len(points))
        side = random.choice((-1, 1))
        own = dict(long=long * random.uniform(0.3, 0.6), until=spec.get('until', 9999), thick=radius[at] * random.uniform(0.45, 0.7), heading=np.pi / 2 - side * random.uniform(0.4, 0.9),
                   bend=spec.get('bend', 0.16), pull=spec.get('pull', 0.05), forks=max(0, spec['forks'] - 2))
        root(out, points[at], own, random, wrap_down)

    return limb(out, points, radius, random, wrap_down)
