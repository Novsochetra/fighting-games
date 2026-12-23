"""Roots drawn by hand for the Gallery Roofs: each a line that wanders as it falls, lit along its left and
in the shade along its right, thinner to its end."""
import numpy as np
from PIL import Image

from bm_kit_matter import ramp

DAY_ROOT = ramp('#233f55', '#4a5f68', '#7d7a6c', '#b3966a', '#e2bd78', '#fbe2a0')
COLD_ROOT = ramp('#17324c', '#2f5068', '#547082', '#83979a', '#b7bfae', '#e3e2c8')


def way(points):
    """The middle of a root on every row between its points, [x, row] from the top down."""
    points = np.array(points, float)
    rows = np.arange(int(points[0, 1]), int(points[-1, 1]) + 1)
    at = np.interp(rows, points[:, 1], np.arange(len(points)))
    index = np.clip(at.astype(int), 0, len(points) - 2)
    part = at - index
    part = part * part * (3 - 2 * part)

    return rows, points[index, 0] * (1 - part) + points[index + 1, 0] * part


def root(pixels, points, widths, tones, wobble=0.0, seed=0):
    """One root into `pixels`, from `widths[0]` across at its head to `widths[1]` at its tip."""
    random = np.random.default_rng(seed)
    rows, middles = way(points)
    drift = np.convolve(random.uniform(-1, 1, len(rows) + 8), np.ones(9) / 9, 'valid')[: len(rows)] * wobble * 3
    for i, (row, middle) in enumerate(zip(rows, middles + drift)):
        if not 0 <= row < pixels.shape[0]:
            continue

        across = widths[0] + (widths[1] - widths[0]) * (i / max(1, len(rows) - 1)) ** 0.8
        left = int(round(middle - across / 2))
        wide = max(1, int(round(across)))
        for x in range(max(left, 0), min(left + wide, pixels.shape[1])):
            place = (x - left + 0.5) / wide
            light = 0.95 - place * 0.95 if wide > 2 else 0.7 - 0.45 * (x - left)
            light += 0.14 * np.sin(row * 0.55 + x * 0.9 + seed) - (0.12 if (row + seed) % 11 == 0 else 0)
            step = int(np.clip(round(light * (len(tones) - 1)), 0, len(tones) - 1))
            pixels[row, x] = (*tones[step], 255)


def hanging(width, height, strands, tones, seed=1, blow=0.0):
    """A bunch that hangs from its top edge: each strand [x, length, width]. `blow`: how far the wind has
    its tips over."""
    pixels = np.zeros((height, width, 4), np.uint8)
    random = np.random.default_rng(seed)
    for number, (x, length, across) in enumerate(strands):
        lean = random.uniform(-3, 3)
        gone = blow * length / height * (1 if number % 2 else 0.6)
        points = [(x, 0), (x + lean + gone * 0.3, length * 0.45), (x + lean * 0.3 + random.uniform(-2, 2) + gone, length)]
        root(pixels, points, (across, 1), tones, 0.8, seed + number)

    return Image.fromarray(pixels)
