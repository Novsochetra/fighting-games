"""Roots, props and planks for the rides' shafts, in tones."""
import numpy as np

from pd_kit_matter import noise
from pd_kit_wood import log, post


def spline(points, step=0.5):
    """A smooth way through the points, its last coordinate the limb's half width."""
    points = np.array(points, float)
    padded = np.vstack([2 * points[0] - points[1], points, 2 * points[-1] - points[-2]])
    out = []
    for i in range(1, len(padded) - 2):
        before, start, end, after = padded[i - 1 : i + 3]
        count = max(2, int(np.hypot(*(end - start)[:2]) / step))
        for part in np.arange(count) / count:
            out.append(0.5 * (2 * start + (end - before) * part + (2 * before - 5 * start + 4 * end - after) * part**2
                              + (3 * start - before - 3 * end + after) * part**3))

    return np.array(out + [points[-1]])


def limb(out, points, base=3.6, seed=1):
    """A root along `points` ([x, y, half width]): round, lit on its upper left, its bark in long
    strands, a dark line where it turns away from the light."""
    height, width = out.shape
    way = spline(points)
    bark = noise((max(16, len(way)), 32), (22, 2.4), seed)
    for i, (x, y, half) in enumerate(way):
        ahead = way[min(i + 1, len(way) - 1)] - way[max(i - 1, 0)]
        long = max(np.hypot(*ahead[:2]), 1e-6)
        aside = np.array([-ahead[1], ahead[0]]) / long
        # a root running with the light has no lit side: its two sides change places there unseen
        facing = aside @ (-0.58, -0.81)
        aside, facing = (aside, facing) if facing >= 0 else (-aside, -facing)
        for off in np.arange(-half, half + 0.26, 0.5):
            column, row = int(np.floor(x + aside[0] * off)), int(np.floor(y + aside[1] * off))
            if not (0 <= column < width and 0 <= row < height):
                continue

            share = off / max(half, 0.6)
            strand = bark[int((share + 1) * 7 + 3) % 32, i % bark.shape[1]] if half > 1.4 else 0
            tone = base + share * 1.7 * min(1, facing * 1.6) + strand * 1.0 - (abs(share) > 0.72 and half > 1 and column >= x) * 1.2
            out[row, column] = tone

    return out


def upright(out, x, top, foot, wide=6, seed=3, base=3.2):
    out[top:foot, x : x + wide] = post(foot - top, wide, seed, base)
    out[top:foot, x - 1] = 0.4

    return out


def beam(out, y, left, right, tall=6, seed=5, base=3.4):
    out[y : y + tall, left:right] = log(right - left, tall, seed, base)
    out[y + tall, left:right] = 0.4

    return out


def boards(out, y, left, right, seed=8, tall=5):
    """A plank floor seen on its edge: board ends of their own length and shade, lit along the top."""
    random = np.random.default_rng(seed)
    x = left
    while x < right:
        wide = min(int(random.integers(9, 17)), right - x)
        shade = random.normal(0, 0.35)
        out[y, x : x + wide] = 5.2 + shade
        for row in range(1, tall):
            out[y + row, x : x + wide] = 3.9 - row * 0.45 + shade + random.normal(0, 0.25, wide)
        out[y + tall - 1, x : x + wide] = 0.9
        out[y : y + tall, x + wide - 1] = 0.6
        x += wide

    return out
