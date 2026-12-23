"""Leaves in clumps, each a ragged round lit from the upper left, the hindmost first: crowns, bushes and
the leaf roof of the Rubble Field. Drawn as light, 0 to 1, NaN where the air is."""
import numpy as np


def clump(light, spot, random, contrast=0.2, squash=0.72):
    """`spot`: (x, y, radius, how light). Its edge is scalloped, a leaf to every three pixels or so."""
    x0, y0, radius, lift = spot
    height, width = light.shape
    left, right = int(max(0, x0 - radius - 3)), int(min(width, x0 + radius + 4))
    top, bottom = int(max(0, y0 - radius - 3)), int(min(height, y0 + radius + 4))
    if left >= right or top >= bottom:
        return

    y, x = np.mgrid[top:bottom, left:right]
    across, down = (x - x0) / radius, (y - y0) / (radius * squash)
    angle = np.arctan2(down, across)
    leaves = max(5, round(radius * 1.1))
    turn, wide = random.uniform(0, 6.28), random.uniform(0, 6.28)
    edge = 0.88 + 0.12 * np.abs(np.sin(angle * leaves / 2 + turn)) + 0.07 * np.sin(angle * 2 + wide)
    far = np.hypot(across, down) / edge
    inside = far <= 1
    lit = -(across * 0.55 + down * 0.83)
    tone = lift + contrast * lit
    tone[far > 0.86] -= np.where(lit > 0, -0.05, 0.1)[far > 0.86]
    tone += strokes(tone.shape, max(3, round(radius * radius * 0.16)), random) * np.where(lit > -0.1, 1, 0.6)
    light[top:bottom, left:right][inside] = np.clip(tone, 0, 1)[inside]


def strokes(shape, count, random):
    """Single leaves, two or three pixels long and slanting down, half of them lit."""
    height, width = shape
    out = np.zeros(shape)
    for y, x, lit in zip(random.integers(0, height, count), random.integers(0, width, count), random.random(count)):
        side = 1 if random.random() < 0.6 else -1
        for i in range(random.integers(2, 4)):
            if 0 <= x + side * i < width and y + i // 2 < height:
                out[y + i // 2, x + side * i] = 0.13 if lit > 0.45 else -0.13

    return out


def leafy(width, height, spots, seed, contrast=0.2):
    light = np.full((height, width), np.nan)
    random = np.random.default_rng(seed)
    for spot in spots:
        clump(light, spot, random, contrast)

    return light


def heaped(random, box, radius, light, count):
    """Clumps thrown in a box (left, top, right, bottom), low and dark ones behind, high and light ones
    before: `radius` and `light` are (least, most)."""
    left, top, right, bottom = box
    x, y = random.uniform(left, right, count), random.uniform(top, bottom, count)
    up = 1 - (y - top) / max(1, bottom - top)
    order = np.argsort(up + random.uniform(-0.25, 0.25, count))
    size = random.uniform(*radius, count)

    return [(x[i], y[i], size[i], light[0] + (light[1] - light[0]) * up[i]) for i in order]


def bank(width, height, tops, seed, radius=(6, 12), light=(0.1, 0.6), thick=0.16):
    """A hedge whose top follows `tops` [(x, row), ...], solid down to the picture's foot."""
    random = np.random.default_rng(seed)
    xs, rows = zip(*tops)
    top_at = lambda x: np.interp(x, xs, rows)
    count = int(width * (height - min(rows)) * thick / radius[0])
    x = random.uniform(-6, width + 6, count)
    down = random.beta(1, 1.6, count)
    y = top_at(x) + radius[0] * 0.8 + down * (height - top_at(x))
    order = np.argsort(down + random.uniform(-0.12, 0.12, count))[::-1]
    size = random.uniform(*radius, count)
    spots = [(x[i], y[i], size[i], light[1] - (light[1] - light[0]) * min(1, down[i] * 1.8)) for i in order]
    under = leafy(width, height, spots, seed)
    rows_of = np.arange(height)[:, None]
    filled = np.isnan(under) & (rows_of > top_at(np.arange(width))[None] + radius[1] * 1.5)
    under[filled] = light[0]

    return under
