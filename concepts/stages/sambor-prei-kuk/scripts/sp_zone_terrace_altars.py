"""The low stones the Lion Terrace's offerings stand on (sp_zone_terrace_offerings.py), so that they stand back and
up from the flags and no paw or foot comes down on them: a slab over a drawn-in foot, its edge worn, lit along its top
and left. Its last row is its own shade, on the row over the walk line, so the flags' lip runs on lit under it. `te-altar` is the long one the candles burn on, in the gateway between the lions.
"""
import numpy as np

from sp_zone_terrace_stone import MOSS, STONE, WARM, Paint, lichen, moss

# rows of a stone from its top: how far each is drawn in, and its step of the ramp
PROFILE = {
    7: [(1, 0), (0, 1), (0, 3), (1, 6), (3, 4), (2, 3), (1, 8)],
    9: [(1, 0), (0, 1), (0, 2), (0, 4), (2, 7), (3, 4), (3, 5), (1, 2), (1, 8)],
}


def altar(paint, left, width, foot, *, tall=9, seed=1, warm=False):
    """one low stone whose last row is `foot`; gives back the row of its top"""
    rng = np.random.default_rng(seed)
    top, ramp = foot - tall + 1, STONE
    for row, (inset, step) in enumerate(PROFILE[tall]):
        first, last = left + inset, left + width - inset
        for x in range(first, last):
            share = (x - first) / (last - first)
            tone = step + (share > 0.62) + (share > 0.86) - (x == first and step > 1)
            colour = WARM[min(3, tone - 1)] if warm and 1 <= tone <= 4 and row > 3 else ramp[min(8, tone)]
            paint.put(x, top + row, colour)

    # the joint of its two stones, a chip out of its edge, what grows on it
    joint = left + round(width * 0.58)
    for row in range(1, tall):
        paint.put(joint, top + row, STONE[8 if row > 3 else 6])

    chip = left + round(width * 0.24)
    for x in range(chip, chip + 3):
        paint.put(x, top, STONE[4])
        paint.put(x, top + 1, STONE[5])

    lichen(paint, left + width - 6, top + 3, rng, spots=2)
    moss(paint, left + 1, foot - 1, 4, rng, hang=1)
    for x in (left + width - 2, left + width - 4):
        paint.put(x, foot, MOSS[1])

    return top


def long_altar():
    paint = Paint(44, 12)
    altar(paint, 1, 40, 8, tall=9, seed=4)
    # wax run down its front from the candles over it
    for x, drip in ((8, 3), (13, 5), (20, 2), (27, 4), (33, 3)):
        for row in range(drip):
            paint.put(x, row, (252, 240, 212) if row < drip - 1 else (222, 204, 172))

        paint.put(x + 1, 0, (252, 240, 212))

    return paint.values
