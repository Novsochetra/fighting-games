"""The stone and the round shapes props are built of, as patches of light (bm_props_wood.py has the
timber). Lit from the upper left, a dark line round each, so two laid with their lines one over the
other share one joint."""
import numpy as np

from bm_kit_matter import noise

LINE = 0.0


def grain(width, height, lattice, seed, amount):
    size = (max(width, 12), max(height, 12))

    return noise(size, lattice, seed)[:height, :width] * amount


def lined(patch, corner=1):
    """A dark line round a patch, its corners rounded off by `corner` pixels."""
    height, width = patch.shape
    out = patch.copy()
    out[[0, -1]] = LINE
    out[:, [0, -1]] = LINE
    y, x = np.mgrid[0:height, 0:width]
    near = np.minimum(x, width - 1 - x) + np.minimum(y, height - 1 - y)
    out[near < corner] = np.nan
    out[near == corner] = LINE

    return out


def pits(patch, count, random):
    """Worn holes: a dark pixel or two, the lip under each catching the light."""
    height, width = patch.shape
    for _ in range(count):
        if width < 9 or height < 8:
            return patch

        x, y = int(random.integers(3, width - 4)), int(random.integers(3, height - 3))
        long = int(random.integers(1, 3))
        patch[y, x:x + long] -= 0.2
        patch[y + 1, x:x + long] += 0.12

    return patch


def stone(width, height, seed, base=0.52, corner=1, wear=2, rough=0.13):
    """A squared block, face on: a bright worn lip on top and left, its foot and right side in shade."""
    random = np.random.default_rng(seed)
    y, x = np.mgrid[0:height, 0:width]
    across, down = x / max(1, width - 1) - 0.5, y / max(1, height - 1) - 0.5
    out = base - across * 0.2 - down * 0.28 + grain(width, height, (6, 3), seed, rough)
    lip = grain(width, 12, (4, 12), seed + 1, 1)[0]
    out[1] += 0.3 + lip * 0.08
    out[2] += np.where(lip > -0.25, 0.16, 0.02)
    out[1:-1, 1] += 0.13
    out[1:-1, -2] -= 0.15
    out[-2] -= 0.17
    if height > 9:
        out[-3] -= np.where(lip > 0.1, 0.1, 0)

    return lined(np.clip(pits(out, wear, random), 0.12, 1), corner)


def crack(patch, start, steps, seed):
    """A crack that wanders down from `start`: dark, its right lip lit."""
    random = np.random.default_rng(seed)
    x, y = start
    height, width = patch.shape
    for _ in range(steps):
        if not (0 < x < width - 2 and 0 < y < height - 1) or np.isnan(patch[y, x:x + 2]).any():
            break

        patch[y, x] = 0.06
        patch[y, x + 1] = min(1, patch[y, x + 1] + 0.14)
        turn = random.random()
        x += -1 if turn < 0.3 else 1 if turn > 0.62 else 0
        y += 1 if turn > 0.12 else 0

    return patch


def turned(halves, seed, base=0.55, gloss=0.0, rough=0.08, tilt=0.2):
    """A thing off a wheel or a lathe: `halves` is half its width row by row. Lit left of its middle;
    `gloss` is how bright the glaze shines."""
    height, widest = len(halves), int(np.ceil(max(halves)))
    y, x = np.mgrid[0:height, 0:widest * 2]
    half = np.asarray(halves, float)[:, None]
    across = (x + 0.5 - widest) / half
    round_ = np.interp(across, (-1, -0.8, -0.45, 0, 0.5, 0.85, 1), (-0.1, 0.1, 0.24, 0.06, -0.14, -0.3, -0.34))
    out = base + round_ - (y / height - 0.4) * tilt + grain(widest * 2, height, (6, 4), seed, rough)
    shine = np.hypot((across + 0.45) * 2.2, (y / height - 0.32) * 5)
    out += np.where(shine < 0.75, gloss, np.where(shine < 1.15, gloss * 0.4, 0))
    out = np.where(np.abs(across) <= 1, np.clip(out, 0.13, 1), np.nan)

    return ringed(out)


def ringed(patch):
    """The dark line round a patch of any shape."""
    solid = np.pad(~np.isnan(patch), 1)
    held = solid[:-2, 1:-1] & solid[2:, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:]

    return np.where(solid[1:-1, 1:-1] & ~held, LINE, patch)


def disc(across, seed, base=0.55, rough=0.08):
    """A flat round thing face on: a wheel, a gong, a lid."""
    y, x = np.mgrid[0:across, 0:across]
    middle = (across - 1) / 2
    left, up = (x - middle) / (across / 2), (y - middle) / (across / 2)
    out = base - left * 0.14 - up * 0.18 + grain(across, across, (5, 5), seed, rough)

    return ringed(np.where(np.hypot(left, up) <= 1.02, np.clip(out, 0.13, 1), np.nan))
