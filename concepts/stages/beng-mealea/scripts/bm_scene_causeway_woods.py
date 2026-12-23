"""Woods for the far planes, crown over crown, each a leafy disc lit from the upper left; and a cut that
ends a painted forest in trees that get smaller instead of on a straight line."""
import numpy as np
from PIL import Image

from bm_kit_matter import LIGHT, noise


def crown(size, x, y, radius, ragged):
    """How each pixel of a crown is turned to the light, mostly its top, NaN outside it."""
    rows, columns = np.mgrid[0:size[1], 0:size[0]]
    dx, dy = (columns - x) / radius, (rows - y) / (radius * 0.86)
    turned = dx * LIGHT[0] * 0.45 + dy * LIGHT[1] * 1.15

    return np.where(np.hypot(dx, dy) + ragged * 0.28 < 1, turned + ragged * 0.42, np.nan)


def woods(size, seed, line, radii, colours, foot):
    """Crowns on `line` (the row of their tops, a number for each column), three deep, filled to `foot`."""
    width, height = size
    random = np.random.default_rng(seed)
    ragged = noise(size, (4, 3), seed) * 0.6 + noise(size, (9, 7), seed + 1) * 0.4
    tones = np.full((height, width), np.nan)
    for depth in range(3):
        spots, x = [], random.uniform(-10, 0)
        while x < width + 10:
            radius = random.uniform(*radii)
            spots.append((x, radius))
            x += radius * random.uniform(0.95, 1.5)

        # no crown lies over its neighbour on the same side every time, or they lean like tiles
        for x, radius in random.permutation(spots):
            top = line[int(np.clip(x, 0, width - 1))] + depth * radii[1] * 0.75 + random.uniform(-2, 3)
            turned = crown(size, x, top + radius, radius, ragged)
            tones = np.where(np.isnan(turned), tones, turned - depth * 0.12)

    rows = np.arange(height)[:, None]
    under = np.isnan(tones) & (np.cumsum(~np.isnan(tones), 0) > 0)
    tones[under] = -0.7
    steps = np.clip(((np.nan_to_num(tones) + 0.85) / 1.7 * len(colours)).astype(int), 0, len(colours) - 1)
    out = np.dstack([colours[steps], np.where(~np.isnan(tones) & (rows <= foot), 255, 0)]).astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def lumps(width, reach, tall, seed):
    """The outline of trees that go down to bushes over `reach` columns: round crowns, each lower."""
    random = np.random.default_rng(seed)
    x = np.arange(width)
    out = np.zeros(width)
    at = 4.0
    while at < reach + 14:
        radius = random.uniform(5, 6 + 5 * min(1, at / reach))
        peak = 7 + (min(at, reach) / reach) ** 1.3 * tall + random.uniform(-3, 4)
        inside = np.clip(radius ** 2 - (x - at) ** 2, 0, None) ** 0.5
        out = np.maximum(out, np.where(inside > 0, peak - radius + inside, 0))
        at += radius * random.uniform(0.9, 1.3)

    return np.where(x >= reach, np.inf, np.maximum(out, 4))


def thinned(picture, reach, side, seed, tall=34):
    """The forest's own `side` going down to low bushes over its last `reach` columns."""
    pixels = np.asarray(picture).copy()
    height, width = pixels.shape[:2]
    foot = np.flatnonzero(pixels[..., 3].any(1))[-1] + 1
    line = lumps(width, reach, tall, seed)
    allowed = line if side == 'left' else line[::-1]
    pixels[np.arange(height)[:, None] < foot - allowed[None]] = 0

    return Image.fromarray(pixels)
