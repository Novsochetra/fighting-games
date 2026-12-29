"""The evening's long ribbon of bats, far off: a straight strip of tiny bats that meets itself end to
end, in clouds and gaps, which the game lays down column by column along a winding line. Four sizes,
the nearest first, each the same bats drawn smaller, with the four beats of the wing under one
another. `bat-ribbon` is the great one over the plain, `bat-wisp` the thin first one from the stair.

    ~/flux3-env/bin/python pb_stream_ribbon.py [trial folder]
"""
import sys

import numpy as np
from PIL import Image

from pb_art import save
from pb_stream_band import indexed

LONG = 768
HIGH = 30
BEATS = 4
NEAR = (28, 42, 52)
HAZE = (74, 98, 110)

# each size: how much of the strip's height it keeps, its haze, and a bat's four beats as pixels
SIZES = [
    (1.0, 0.0, [
        [(0, 0), (1, 1), (2, 2), (3, 1), (4, 0)],
        [(0, 1), (1, 1), (2, 2), (3, 1), (4, 1)],
        [(0, 3), (1, 2), (2, 2), (3, 2), (4, 3)],
        [(0, 2), (1, 1), (2, 2), (3, 1), (4, 2)],
    ]),
    (0.74, 0.22, [
        [(0, 0), (1, 1), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 1), (2, 2)],
        [(0, 1), (1, 1), (2, 1)],
    ]),
    (0.52, 0.44, [[(0, 0), (1, 1)], [(0, 1), (1, 1)], [(0, 1), (1, 0)], [(0, 1), (1, 1)]]),
    (0.34, 0.62, [[(0, 0)], [(0, 0)], [(0, 1)], [(0, 0)]]),
]


def bats_of(rng, clouds, bats, spread):
    """Clouds of bats along the strip: thick in the middle of each, drawn out behind it."""
    found = []
    for i in range(clouds):
        middle = (i + rng.uniform(0.1, 0.9)) * LONG / clouds
        high = rng.normal(0, spread * 0.32)
        long = rng.uniform(46, 118)
        for _ in range(round(bats * rng.uniform(0.6, 1.5))):
            along = rng.beta(1.6, 2.6)
            half = spread * (0.35 + 0.65 * np.sin(np.pi * min(1, along * 1.3 + 0.1)))
            x = middle + (along - 0.4) * long
            found.append((x % LONG, high + rng.normal(0, half * 0.42), int(rng.integers(BEATS)), rng.uniform()))

    return found


def strip(bats, size, at_beat):
    keep, haze, shapes = size
    out = np.zeros((HIGH, LONG, 4), np.uint8)
    for x, y, phase, depth in bats:
        share = haze + depth * 0.2
        colour = [round(near + (far - near) * share) for near, far in zip(NEAR, HAZE)]
        for dx, dy in shapes[(phase + at_beat) % BEATS]:
            row = round(HIGH / 2 + y * keep) + dy - 1
            if 0 <= row < HIGH:
                out[row, (round(x) + dx) % LONG] = (*(value // 6 * 6 for value in colour), 255)

    return Image.fromarray(out)


def sheet_of(bats):
    out = Image.new('RGBA', (LONG, HIGH * BEATS * len(SIZES)))
    for i, size in enumerate(SIZES):
        for at_beat in range(BEATS):
            out.alpha_composite(strip(bats, size, at_beat), (0, (i * BEATS + at_beat) * HIGH))

    return out


if __name__ == '__main__':
    folder = sys.argv[1] if len(sys.argv) > 1 else 'fx'
    ribbon = bats_of(np.random.default_rng(3), clouds=15, bats=92, spread=11.5)
    wisp = bats_of(np.random.default_rng(8), clouds=10, bats=16, spread=7)
    print(save(indexed(sheet_of(ribbon)), f'{folder}/bat-ribbon.png'), len(ribbon), 'bats')
    print(save(indexed(sheet_of(wisp)), f'{folder}/bat-wisp.png'), len(wisp), 'bats')
