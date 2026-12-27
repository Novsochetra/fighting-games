"""`krutRainMark` (assets/sprites/fx, a pixel to a world pixel), the shade of a feather of Krut's rain on its way down: it grows and closes up as
the feather comes, grains jumping round it at the last.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_krut_marks.py
"""
import numpy as np

from pk_fx_lib import inks, picture
from pk_strip import strip

SHADE = inks('33241f')[0]
# the gold of a warning, dull and lit
GOLD = inks('e08a2a', 'ffc850')
RAIN, RAIN_FRAMES = (31, 12), 8


def rain_mark(frame):
    """Five frames in which it grows, and then three that take turns, with grains in the air round it."""
    grows, jumps = min(frame, 4), max(0, frame - 4)
    rng = np.random.default_rng(4)
    cell = np.zeros((*RAIN[::-1], 4), np.uint8)
    half, middle, floor = 4 + 2 * grows, RAIN[0] // 2, RAIN[1] - 3
    for x in range(middle - half, middle + half + 1):
        out = abs(x - middle) / (half + 0.5)
        for y in range(1 + (out < 0.72)):
            cell[floor + y, x] = (*SHADE, 255)

    # the sand round it is lit in broken strokes, which run on along its edge while the feather comes
    lit = GOLD[int(grows > 1)]
    for out in range(-half - 2, half + 3):
        inner = abs(out) < half * 0.66
        rows = (floor - 1, floor + 2) if inner else (floor, floor + 1) if abs(out) > half else (floor - 1 + (abs(out) > half - 2), floor + 1)
        for turn, row in enumerate(rows):
            if (out * (1 - 2 * turn) + jumps * 2) % 6 < 4 and not cell[row, middle + out, 3]:
                cell[row, middle + out] = (*lit, 255)

    for _ in range(4 * jumps + 2 * (grows > 2)):
        x, up = middle + rng.integers(-half - 1, half + 2), rng.integers(2, 4 + jumps)
        cell[max(0, floor - up), x] = (*GOLD[int(rng.random() < 0.7)], 255)

    return picture(cell[..., :3], cell[..., 3])


if __name__ == '__main__':
    strip('krutRainMark', [rain_mark(frame) for frame in range(RAIN_FRAMES)])
