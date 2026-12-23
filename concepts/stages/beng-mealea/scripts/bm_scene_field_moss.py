"""How moss grows on the fallen stones of the Rubble Field, never twice the same: a cushion over an edge, a sheet that
slid down a face, a few long threads, and the beards under an edge with the air below them."""
import numpy as np

from bm_kit_matter import noise


def dab(light, x, y, tone):
    if 0 <= y < light.shape[0] and 0 <= x < light.shape[1]:
        light[y, x] = tone


def hang(light, x, top, long, pale):
    """One strand: it bends into the day over its edge, and is the darker the further it hangs."""
    for step in range(long):
        share = step / max(long, 5)
        dab(light, x, top + step, (0.9, 0.76, 0.6, 0.42, 0.26)[min(4, int(share * 5))] + pale * (step > 0))


def tufts(random, wide):
    """The strands of a beard hang in tufts: each (its first strand, how many, how long it is, 0 to 1)."""
    out, x = [], 0
    while x < wide:
        count = int(random.integers(2, 6))
        out.append((x, min(count, wide - x), random.uniform(0.25, 1)))
        # now and then the edge shows between two of them
        x += count + int(random.random() < 0.3)

    longest = max(range(len(out)), key=lambda i: out[i][2])

    return [(first, count, 1.0 if i == longest else share) for i, (first, count, share) in enumerate(out)]


def tongues(light, places, seed):
    """`places`: (left, top, how wide, how long). Beards of moss under an edge."""
    random = np.random.default_rng(seed)
    for left, top, wide, long in places:
        for first, count, share in tufts(random, wide):
            tip = random.integers(0, count)
            for i in range(count):
                down = round(long * share * (1 - 0.3 * abs(i - tip)) * random.uniform(0.85, 1))
                hang(light, left + first + i, top, max(2, down), (-0.1, 0.04, -0.04)[(first + i) % 3])

    return light


def cushion(light, points, deep, seed):
    """Over the edge from one of `points` (x, y) to the next: thick where it holds water, gone where a stone is worn."""
    random = np.random.default_rng(seed)
    xs, rows = zip(*points)
    first, last = round(xs[0]), round(xs[-1])
    swell = noise((max(16, last - first + 1), 16), (9, 16), seed)[0]
    fray = random.integers(0, 3, last - first + 1)
    for i, x in enumerate(range(first, last + 1)):
        end = min(1, (i + 1) / 5, (last - x + 1) / 5)
        thick = round(deep * end * (0.75 + 0.55 * swell[i])) + (fray[i] == 2)
        edge = round(np.interp(x, xs, rows))
        for step in range(-1 if thick > 2 and swell[i] > 0 else 0, thick):
            dab(light, x, edge + step, np.clip(0.94 - 0.62 * (step + 1) / (deep + 1), 0.24, 1))

    return light


def sheet(light, x, y, wide, tall, seed):
    """Moss that slid down a face: broad under the edge it came from, then in runs as long as the water made them."""
    random = np.random.default_rng(seed)
    left, column = round(x - wide / 2), 0
    while column < wide:
        run = int(random.integers(2, 6))
        middle = 1 - abs((column + run / 2) / wide * 2 - 1)
        long = tall * np.clip(random.uniform(0.2, 1.15) * (0.45 + 0.75 * middle), 0.15, 1)
        for i in range(min(run, wide - column)):
            end = round(long - (1.6 if i in (0, run - 1) else 0) + random.uniform(-0.6, 0.6))
            for step in range(end):
                share = step / tall
                # each run is lit down its left and its foot is the shade of its own thickness
                tone = 0.72 - 0.34 * share + (0.1 if i == 0 else -0.12 if i == run - 1 else 0) - (0.2 if step >= end - 2 else 0)
                dab(light, left + column + i, y + step, np.clip(tone, 0.16, 0.86))

        column += run

    return light


def threads(light, places, seed):
    """Single strands, `places` as (x, top, how long)."""
    random = np.random.default_rng(seed)
    for x, top, long in places:
        bend = random.uniform(0, 6)
        for step in range(long):
            dab(light, x + round(0.8 * np.sin(step / 5 + bend)), top + step, 0.74 - 0.4 * step / long)

    return light
