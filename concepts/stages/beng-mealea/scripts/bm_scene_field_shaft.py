"""The great silk-cotton tree's shaft over its buttresses (bm_scene_field_bark.py): the painting is soft there, so it is drawn
again. Every fold of its foot runs on up into it as a flute, rounder and shallower the higher it goes, in whole steps of the
bark's own ramp, with the grooves between them, an old knot and a collar where each bough leaves it."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_field_rebark import edges

STEP = 1 / 6
# the rows between which the painting takes over, no two flutes on the same one
SEAM = (104, 122)
ROWS = (20, 62, 114)
# each flute: how far across the shaft its middle is on those rows, half its width there, how light its ridge is there
FLUTES = [
    ((0.08, 0.07, 0.05), (0.1, 0.09, 0.08), (5.0, 5.2, 5.6)),
    ((0.29, 0.27, 0.25), (0.11, 0.09, 0.075), (5.4, 5.4, 5.6)),
    ((0.47, 0.44, 0.42), (0.07, 0.06, 0.05), (4.4, 4.0, 3.0)),
    ((0.62, 0.61, 0.62), (0.08, 0.08, 0.07), (4.0, 3.8, 3.4)),
    ((0.78, 0.79, 0.81), (0.07, 0.07, 0.055), (3.2, 3.6, 5.0)),
    ((0.92, 0.93, 0.94), (0.06, 0.06, 0.05), (2.0, 2.0, 1.6)),
]
# a flute across, from the side that looks at the day: its lip, its ridge, how it falls away, in steps
FALL = ((-1, -0.72, -0.1, 0.4, 0.8, 1), (-1, 0, 0, -0.9, -1.8, -2.4))
# one eye where a bough came off (how far across, the row, its half width) and one old split, no two alike
KNOT, SPLIT = (0.3, 57, 2.6), (0.6, 36, 48)
# where a bough leaves it: how far across, the row, how far the bark is drawn round it
COLLARS = ((0.0, 66, 11), (1.0, 48, 9), (1.0, 84, 11))


def places(light):
    left, right = edges(light)

    return (np.arange(light.shape[1])[None] - left[:, None]) / np.maximum(right - left, 1)[:, None]


def fluted(across, seed):
    """The steps of its light: on every pixel that of the flute it lies nearest the ridge of; the groove between two is dark
    on the side the light leaves and catches it on the other."""
    row = np.arange(len(across), dtype=float)[:, None]
    best, out = np.full(across.shape, np.inf), np.zeros(across.shape)
    for i, (middles, halves, peaks) in enumerate(FLUTES):
        wander = 0.012 * np.sin(row / 13 + i * 2.1 + seed) + 0.007 * np.sin(row / 5.3 + i)
        middle, half, peak = (np.interp(row, ROWS, each) for each in (middles, halves, peaks))
        side = (across - middle - wander) / half
        nearer = np.abs(side) < best
        out = np.where(nearer, peak + np.interp(side, *FALL), out)
        best = np.minimum(best, np.abs(side))

    # a groove closes as it goes up
    return np.where(best > 1.02, np.interp(row, ROWS, (3.0, 2.6, 1.6)) - across * 1.2, out)


def barked(steps, across, seed):
    """Long cracks a pixel wide with a lit lip, and now and then a paler run beside one."""
    size = (max(16, across.shape[1]), len(across))
    crack = noise(size, (1.3, 15), seed)[:, :across.shape[1]]
    run = noise(size, (2.2, 22), seed + 1)[:, :across.shape[1]]
    steps = steps + np.where(run > 0.34, 0.6, np.where(run < -0.5, -0.6, 0))

    return np.where(crack > 0.72, steps - 1.4, steps)


def scarred(steps, across, wide):
    row = np.arange(len(across))[:, None]
    at, middle, size = KNOT
    over, down = (across - at) * wide[:, None] / size, (row - middle) / (size * 1.6)
    far = np.hypot(over, down)
    # the bark swelled round it: light over its brow, shade under it
    steps = np.where((far >= 1) & (far < 1.7), np.where(over + down < 0, 5.2, 3.6), steps)
    steps = np.where(far < 1, np.where(over + down < 0.3, 0.6, 3), steps)

    at, top, foot = SPLIT
    away = (across - at) * wide[:, None] - 1.2 * np.sin(row / 6)
    inside = (row >= top) & (row < foot)
    steps = np.where(inside & (np.abs(away) < 0.8), 1, np.where(inside & (np.abs(away - 1.4) < 0.7), 5, steps))

    for at, middle, size in COLLARS:
        far = np.hypot((across - at) * wide[:, None], (row - middle) * 0.8)
        ring = (far > size) & (far < size + 3)
        steps = np.where(ring & (far < size + 1.4), steps - 1.2, np.where(ring, steps + 0.8, steps))

    return steps


def cleaned(light, seed=4):
    """The painted trunk with a shaft of its own over the seam."""
    across = places(light)
    left, right = edges(light)
    steps = barked(fluted(across, seed), across, seed + 20)
    steps = scarred(steps, across, (right - left + 1).astype(float))
    # its own edge on the side the day leaves
    steps = np.where(across > 0.965, 0.6, steps)
    column = np.arange(light.shape[1])
    seam = np.mean(SEAM) + (SEAM[1] - SEAM[0]) / 2 * np.sin(column * 1.7 + 2 * np.sin(column * 0.6))
    drawn = np.clip(np.round(steps), 0, 6) * STEP

    return np.where(np.isnan(light), np.nan, np.where(np.arange(len(light))[:, None] < seam[None], drawn, light))
