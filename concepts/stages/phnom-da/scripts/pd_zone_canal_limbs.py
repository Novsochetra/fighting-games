"""Dead wood on the old canal, drawn on the game's own pixels: a limb along any bent line, round in the
light from the upper left, its bark in long grooves, a pale splintered end where it snapped."""
import numpy as np

from pd_back_water_fields import tones
from pd_fx_tools import wavy
from pd_zone_canal_things import curve

BARK = tones('17181b', '2b2a2a', '433f3a', '5e574b', '7d735e', 'a09476', 'c4b795')
HEART = tones('8a6f4c', 'c2a372', 'e6cf9e')
LIGHT = np.array((-0.5, -0.86))


def nearest_on(path, shape):
    """For every pixel: how far it is from the line, on which side of it, and how far along it."""
    rows, columns = np.mgrid[0:shape[0], 0:shape[1]]
    away = np.full(shape, 1e9)
    index = np.zeros(shape, int)
    for step, (x, y) in enumerate(path):
        far = np.hypot(columns - x, rows - y)
        closer = far < away
        away[closer], index[closer] = far[closer], step

    return away, index


def limb(pixels, points, ends, seed, grain=None):
    """A limb through `points`, `ends` wide at its first and last; `pixels` takes it where it lies."""
    path = curve(points).astype(float)
    shape = pixels.shape[:2]
    away, index = nearest_on(path, shape)
    share = index / max(len(path) - 1, 1)
    half = (ends[0] + (ends[1] - ends[0]) * share) / 2

    rows, columns = np.mgrid[0:shape[0], 0:shape[1]]
    from_line = np.stack([columns - path[index, 0], rows - path[index, 1]], -1) / np.maximum(half, 1)[..., None]
    turn = np.clip(from_line @ LIGHT, -1, 1)
    along = path[np.minimum(index + 6, len(path) - 1)] - path[np.maximum(index - 6, 0)]
    level = np.abs(along[..., 0]) >= np.abs(along[..., 1])
    streaks = wavy(shape, 13, 1.1, seed + 5)
    upright = wavy(shape, 1.1, 13, seed + 6)
    groove = np.where(level, streaks, upright) * (1.0 if grain is None else grain)
    tone = np.clip(np.round(3 + turn * 2.1 + groove * 1.1), 0, 6).astype(int)
    knots = wavy((1, 256), 9, 1, seed)[0][np.minimum(index, 255)] * 0.6
    on = away <= half + np.where(half > 2, knots, 0)
    pixels[on] = np.dstack([np.array(BARK)[tone], np.full(shape, 255)])[on].astype(np.uint8)

    return on


def snapped(pixels, tip, reach, seed):
    """Pale splinters standing out of a broken end: `reach` is how far and which way (columns, rows)."""
    chance = np.random.default_rng(seed)
    x, y = tip
    for blade in range(-2, 3):
        long = chance.uniform(0.35, 1)
        steps = max(abs(reach[0]), abs(reach[1]))
        for step in range(round(steps * long)):
            column = round(x + reach[0] * step / steps + (blade if abs(reach[1]) > abs(reach[0]) else 0))
            row = round(y + reach[1] * step / steps + (blade if abs(reach[0]) >= abs(reach[1]) else 0))
            if 0 <= row < pixels.shape[0] and 0 <= column < pixels.shape[1]:
                pixels[row, column] = (*HEART[2 if blade < 0 else 1 if blade == 0 else 0], 255)
