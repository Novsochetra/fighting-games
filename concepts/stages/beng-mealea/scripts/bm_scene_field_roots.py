"""A silk-cotton giant drawn root by root: a trunk that goes up out of the picture, ribs that swell out
of it into roots and pour over the ground. Drawn as light, 0 to 1, so one drawing serves any plane."""
import numpy as np

from bm_kit_matter import noise

CLEAR = np.nan


def curve(points, step=0.5):
    """A smooth line through its points (Catmull-Rom), as many places as it is pixels long."""
    points = np.asarray(points, float)
    ends = np.concatenate([[2 * points[0] - points[1]], points, [2 * points[-1] - points[-2]]])
    out = []
    for before, one, other, after in zip(ends, ends[1:], ends[2:], ends[3:]):
        count = max(2, int(np.hypot(*(other - one)[:2]) / step))
        share = np.linspace(0, 1, count, endpoint=False)[:, None]
        out.append(0.5 * (2 * one + (other - before) * share + (2 * before - 5 * one + 4 * other - after) * share ** 2
                          + (3 * one - before - 3 * other + after) * share ** 3))

    return np.concatenate([*out, points[-1:]])


def limb(light, points, seed, base=0.6, contrast=0.34, grain=0.09, ink=0.0, flow=False):
    """A root or a rib: `points` are (x, y, half its width). Lit from the upper left, bark in streaks
    along it, a dark line on the side the light leaves, none if `ink` is None. With `flow` each streak runs on into the next, so a
    thick one that lies slantwise shows no cuts across it."""
    line = curve(points)
    height, width = light.shape
    reach = line[:, 2].max() + 2
    top, bottom = int(max(0, line[:, 1].min() - reach)), int(min(height, line[:, 1].max() + reach + 1))
    left, right = int(max(0, line[:, 0].min() - reach)), int(min(width, line[:, 0].max() + reach + 1))
    if top >= bottom or left >= right:
        return light

    y, x = np.mgrid[top:bottom, left:right]
    away = np.full(x.shape, np.inf)
    place = np.zeros(x.shape, int)
    for start in range(0, len(line), 64):
        part = line[start:start + 64]
        far = np.hypot(x[..., None] - part[:, 0], y[..., None] - part[:, 1]) - part[:, 2]
        best = far.argmin(-1)
        least = np.take_along_axis(far, best[..., None], -1)[..., 0]
        nearer = least < away
        away[nearer], place[nearer] = least[nearer], best[nearer] + start

    ahead = np.gradient(line[:, :2], axis=0)
    ahead /= np.maximum(np.hypot(*ahead.T), 1e-6)[:, None]
    half = np.maximum(line[place, 2], 0.6)
    across = np.stack([-ahead[place, 1], ahead[place, 0]])
    side = ((x - line[place, 0]) * across[0] + (y - line[place, 1]) * across[1]) / half
    lit = side * (across[0] * -0.72 + across[1] * -0.7)
    lane = np.clip((side * 4 + 4).round().astype(int), 0, 8)
    streak = np.random.default_rng(seed).uniform(-1, 1, (len(line) // 14 + 3, 9))
    bark = streak[place // 14, lane]
    if flow:
        on = place % 14 / 14
        bark = bark * (1 - on) + streak[place // 14 + 1, lane] * on

    tone = base + contrast * lit + grain * bark
    if ink is not None:
        tone[(away > -1.0) & (lit < -0.25)] = ink

    inside = away <= 0
    light[top:bottom, left:right][inside] = np.clip(tone[inside], 0, 1)

    return light


def giant(width, height, trunk, roots, seed, base=0.6):
    """`trunk`: (x at the top, x at the foot, half its width, the row of its foot). `roots`: (how high
    over the foot it leaves the trunk, how far out it goes, half its width, how far under the foot it
    ends), the hindmost first."""
    light = np.full((height, width), CLEAR)
    random = np.random.default_rng(seed)
    at_top, at_foot, half, foot = trunk
    lean = lambda y: at_top + (at_foot - at_top) * (y / foot)
    behind, before = roots[:len(roots) // 2], roots[len(roots) // 2:]

    def root(number, spec):
        rise, out, thick, sink = spec
        start = foot - rise
        side = np.sign(out)
        inner = lean(start) + side * max(0, half - thick) * min(1, abs(out) / (2.5 * half))
        knee = random.uniform(0.2, 0.3)
        points = [
            (inner, start - rise * 0.7, thick * 0.7), (inner + out * 0.05, start, thick),
            (inner + out * knee, foot - rise * 0.36, thick * 0.95),
            (inner + out * 0.6, foot - rise * 0.08 + sink * 0.4, thick * 0.75),
            (lean(foot) + out, foot + sink, max(1.2, thick * 0.35)),
        ]
        limb(light, points, seed * 31 + number, base - (0.12 if number < len(behind) else 0.0))

    for number, spec in enumerate(behind):
        root(number, spec)

    stem = [(lean(y), y, half * (1 + 0.16 * max(0, (y / foot) - 0.5))) for y in np.linspace(-8, foot - 6, 7)]
    limb(light, stem, seed, base, grain=0.12)
    for number, spec in enumerate(before, len(behind)):
        root(number, spec)

    return weathered(light, seed)


def weathered(light, seed):
    """Paler and darker patches of bark, longer than they are wide."""
    height, width = light.shape
    patch = noise((width, height), (9, 22), seed)
    ring = noise((width, height), (30, 3), seed + 1)
    light = light + 0.1 * np.round(patch * 1.6) / 1.6
    light = np.where(ring > 0.72, light - 0.12, light)

    return np.clip(light, 0, 1)
