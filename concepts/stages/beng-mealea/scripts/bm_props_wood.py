"""Boards, logs, bamboo, rope and cloth as patches of light, each with its own grain."""
import numpy as np

from bm_kit_matter import noise
from bm_props_shapes import grain, lined


def board(width, height, seed, base=0.56, streak=0.16):
    """A plank along its length: a lit upper edge, long grain, a check here and there, a dark foot."""
    random = np.random.default_rng(seed)
    out = base + grain(width, height, (14, 1.5), seed, streak)
    out -= np.linspace(-0.07, 0.1, height)[:, None]
    out[1] += 0.24
    out[-2] -= 0.14
    if height > 6:
        for _ in range(max(1, width // 22)):
            x, long = int(random.integers(3, max(4, width - 9))), int(random.integers(4, 9))
            out[int(random.integers(3, height - 2)), x:x + long] -= 0.2

    out[1:-1, 1] += 0.1

    return lined(np.clip(out, 0.13, 0.98), 0)


def upright(patch_of, width, height, *rest, **more):
    """A board or a log stood on its end, lit on its left."""
    return patch_of(height, width, *rest, **more).T


def log(length, thick, seed, base=0.55, streak=0.14):
    """A round pole along its length: brightest a little over its middle, dark below."""
    down = (np.arange(thick) + 0.5) / thick * 2 - 1
    round_ = np.interp(down, (-1, -0.55, -0.1, 0.45, 1), (0.02, 0.27, 0.06, -0.14, -0.36))
    out = base + round_[:, None] + grain(length, thick, (11, 1.6), seed, streak)

    return lined(np.clip(out, 0.13, 1), 1 if thick > 4 else 0)


def bamboo(length, thick, seed, base=0.6, every=(13, 19)):
    """A cane along its length: a lit back, and at each joint a dark ring with a bright lip."""
    random = np.random.default_rng(seed)
    out = log(length, thick, seed, base, 0.08)
    x = int(random.integers(4, every[0]))
    while x < length - 4:
        out[1:-1, x] = 0.16
        out[1:-1, x - 1] = np.minimum(1, out[1:-1, x - 1] + 0.18)
        out[1:-1, x + 1] = np.minimum(1, out[1:-1, x + 1] + 0.08)
        x += int(random.integers(*every))

    return out


def twist(length, thick=2, base=0.62):
    """Rope along its length, its strands crossing it slantwise."""
    y, x = np.mgrid[0:thick, 0:length]
    strand = (x + y) % 3

    return np.choose(strand, (base + 0.22, base, base - 0.3)) - y * 0.08


def cloth(tops, foots, seed, base=0.58, fold=0.16, every=5.5, lean=0.25):
    """Cloth over something: `tops` and `foots` are its first and last row column by column. Folds
    fall from its top, wider as they go, and its hem is turned up in a bright line."""
    random = np.random.default_rng(seed)
    height, width = int(max(foots)) + 1, len(tops)
    y, x = np.mgrid[0:height, 0:width]
    top, foot = np.asarray(tops, float)[None], np.asarray(foots, float)[None]
    down = np.clip((y - top) / np.maximum(1, foot - top), 0, 1)
    phase = (x - lean * y) / every + random.uniform(0, 3) + noise((max(width, 12), max(height, 12)), (9, 14), seed)[:height, :width] * 0.7
    folds = np.sin(phase * np.pi) * fold * (0.35 + 0.65 * down)
    out = base + folds - (x / width - 0.4) * 0.16 - (down - 0.3) * 0.16
    out = np.where(y - top < 2.5, out + 0.16, out)
    out = np.where(foot - y == 1, out + 0.14, out)
    out = np.where(foot - y == 2, out - 0.12, out)

    return np.where((y >= top) & (y <= foot), np.clip(out, 0.13, 1), np.nan)
