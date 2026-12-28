"""The bed of the dry lake as far as it can be seen: pale clay that cracks into plates nearer by, pools the
dry season left, lines of straw. Flat to the front of the picture, as a side view shows a plain.
"""
import numpy as np

from bc_layers_kit import ramp, rgb, strokes, toned

HORIZON = 95


def cells(width, rows, middle):
    """Plates of dried clay lying on the plain: for each pixel how near it is to a crack and a number of its
    own for its plate, by the two nearest of one point a square."""
    down, across = np.mgrid[:rows, :width].astype(float)
    depth = down + 3.0
    east, away = (across - middle) / depth * 3.1, 1060 / depth
    chance = np.random.default_rng(27).random((3, 97, 97))
    nearest = np.full((2, rows, width), 9.0)
    owner = np.zeros((rows, width))

    for step_x in (-1, 0, 1):
        for step_z in (-1, 0, 1):
            x, plate_away = np.floor(east) + step_x, np.floor(away) + step_z
            pick = (x.astype(int) % 97, plate_away.astype(int) % 97)
            far = np.hypot(x + 0.1 + 0.8 * chance[0][pick] - east, plate_away + 0.1 + 0.8 * chance[1][pick] - away)
            closer = far < nearest[0]
            nearest[1] = np.where(closer, nearest[0], np.minimum(nearest[1], far))
            owner = np.where(closer, chance[2][pick], owner)
            nearest[0] = np.where(closer, far, nearest[0])

    return nearest[1] - nearest[0], owner


def pool(plate, at, size, colours, seed):
    """Water left in a dip: a dark wet rim, jade with the sky's light in it, level strokes."""
    (x, row), (half, deep) = at, size
    rim, water, light = (rgb(colour) for colour in colours)
    chance = np.random.default_rng(seed)
    for i in range(-deep, deep + 1):
        reach = half * np.sqrt(max(0, 1 - (i / (deep + 0.6)) ** 2)) + chance.integers(-3, 4)
        left, right = int(x - reach + chance.integers(-2, 3)), int(x + reach + chance.integers(-2, 3))
        plate[row + i, max(0, left - 2):right + 2] = rim if i > -deep else plate[row + i, max(0, left - 2):right + 2]
        plate[row + i, max(0, left):right] = water
        for _ in range(max(1, half // 9)):
            start = int(chance.integers(left, max(left + 1, right)))
            plate[row + i, max(0, start):min(right, start + int(chance.integers(3, 12)))] = light


def straw(plate, line, colours, seed):
    """A line of dry grass on a low bund: `line` is (from, to, row, how tall)."""
    left, right, row, tall = line
    dark, body, lit = (rgb(colour) for colour in colours)
    chance = np.random.default_rng(seed)
    for x in range(max(0, left), min(plate.shape[1], right)):
        ends = min(1, (x - left) / 14, (right - x) / 14)
        blade = int(round(tall * ends * chance.uniform(0.4, 1)))
        if blade > 0:
            plate[row - blade + 1:row + 1, x] = body
            plate[row - blade + 1, x] = lit
            plate[row, x] = dark


def patches(width, rows, middle):
    """Where the clay is bare and cracked, 0 to 1: broad flat islands, smooth silt between them."""
    down, across = np.mgrid[:rows, :width].astype(float)
    east = (across - middle) / (down + 26) * 26
    swell = np.sin(east * 0.052 + 1.3) + np.sin(east * 0.021 - down * 0.09) + 0.8 * np.sin(down * 0.21 + east * 0.012)

    return np.clip(swell * 0.5 + 0.35, 0, 1)


def bed(width, tones, middle):
    """Row by row from the haze at the horizon to the clay at our feet."""
    rows = 216 - HORIZON
    down = np.mgrid[:rows, :width][0] / rows
    crack, owner = cells(width, rows, middle)
    bare = patches(width, rows, middle)
    grow = lambda row: 0.7 + row / 13
    field = down ** 0.62 * 0.84 + (strokes((rows, width), 31, 4, 13, grow) - 0.5) * 0.09
    field += (owner - 0.5) * 0.16 * np.clip((down - 0.2) / 0.25, 0, 1) * (bare > 0.3) - 0.06 * bare
    plate = toned(np.clip(field, 0, 0.999), ramp(tones, 14))

    # a crack opens where the clay is barest, and is gone in the haze
    split = (crack < 0.07 * bare) & (down > 0.24 + 0.1 * (1 - bare))
    lip = np.roll(split, 1, axis=0) & ~split
    plate[lip] = plate[lip] * 0.72 + rgb('#fbe6c2') * 0.28
    plate[split] = plate[split] * 0.62 + rgb('#8a6459') * 0.38

    return plate
