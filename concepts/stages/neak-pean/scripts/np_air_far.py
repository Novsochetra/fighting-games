"""Neak Pean's haze, the sun's dashes on the far water, and a flame's light: all of it flat tones with
hard, stepped ends, one picture pixel to one of the world, and not one dithered."""
import numpy as np

from np_air_tools import picture

CREAM = (240, 238, 214)
AMBER = (255, 176, 82)
WIDE = 256


def across(row, left, long, value):
    """One level stroke on a row that tiles sideways."""
    row[np.arange(left, left + long) % row.shape[0]] = value


def haze(seed, height=22):
    """Long level bands of three flat tones, each thinner the higher it lies, their ends going out in
    steps of a few pixels: morning haze as it lies on a lake."""
    rng = np.random.default_rng(seed)
    out = np.zeros((height, WIDE))
    bands = [(0.30, 6, 5, (150, 230)), (0.30, 13, 7, (120, 210)), (0.46, 10, 4, (90, 170)), (0.46, 16, 4, (70, 130)), (0.62, 14, 2, (50, 120))]
    for tone, middle, thick, (short, long) in bands:
        width = int(rng.integers(short, long))
        left = int(rng.integers(0, WIDE))
        for i in range(thick):
            off = abs(i - (thick - 1) / 2) / max(1, (thick - 1) / 2)
            shy = int(off ** 1.5 * width * 0.26) + int(rng.integers(0, 9))
            row = np.zeros(WIDE)
            across(row, left + shy, max(6, width - shy - int(rng.integers(0, 12)) - int(off * width * 0.2)), tone)
            y = middle - thick // 2 + i
            out[y] = np.maximum(out[y], row)

    return picture(CREAM, out * 255)


def twinkle(long, frame):
    """One dash of the sun's road coming up: its middle first, then the whole of it."""
    row = np.zeros((1, long))
    half = [max(1, long // 4), max(1, long // 2), long][frame]
    row[0, (long - half) // 2:(long - half) // 2 + half] = [0.55, 0.85, 1][frame]

    return picture((255, 253, 236), row * 255)


def halo(width, height, steps):
    """Light in three hard steps, each a rounded shape: `steps` are (reach, strength)."""
    y, x = np.mgrid[0:height, 0:width]
    out = np.zeros((height, width))
    for size, tone in steps:
        away = np.hypot((x - (width - 1) / 2) / (width / 2), (y - (height - 1) / 2) / (height / 2))
        out[away < size] = tone

    return picture(AMBER, out * 255)


def shine(frame, width=26, height=14):
    """A flame on the water under it: short level strokes in a leaning column, broken anew each beat."""
    rng = np.random.default_rng(90 + frame)
    out = np.zeros((height, width))
    for row in range(0, height, 2):
        near = row / height
        long = int((14 - near * 8) * rng.uniform(0.6, 1.1))
        left = int(width / 2 - long / 2 + rng.integers(-2, 3))
        out[row, max(0, left):left + long] = 0.8 - near * 0.4
        if long > 7:
            out[row, left + 2:left + long - 2] = 1 - near * 0.4

    return picture((255, 196, 104), out * 255)


def build():
    out = {f'air-haze-{i}': haze(seed) for i, seed in enumerate((5, 18))}
    for frame in range(3):
        out.update({f'air-twinkle-{size}-{frame}': twinkle(long, frame) for size, long in (('s', 3), ('m', 6), ('l', 11))})

    out.update({f'air-shine-{frame}': shine(frame) for frame in range(4)})
    # what the engine lays round every lit piece of the dressing, at some two fifths of its strength
    out['../glow-halo'] = halo(54, 42, ((0.98, 0.15), (0.68, 0.42), (0.36, 0.95)))

    return out
