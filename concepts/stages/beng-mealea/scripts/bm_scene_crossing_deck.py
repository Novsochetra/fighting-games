"""What lay over the old causeway's columns: its paving on a moulded band, the capitals that step out to
carry it, and what has grown down through the joints."""
import numpy as np
from PIL import Image

from bm_scene_crossing_pillars import INKS, rounded

BARK_INKS = INKS['bark']
# rows from the walk line to the under side of the band
DEEP = 12
# the band under the paving, row by row: how far in it lies, its tone
BAND = ((1, 1.8), (2, 2.8), (2, 3.2), (1, 5.0), (1, 3.4), (2, 1.4))


def paving(stones, span, top, random, ink=None):
    """Slabs of uneven length, each its own shade, its lip in the sun and its joint open; a long one here
    and there is of the warm stone, or all are of `ink`."""
    left, right = span
    x = left
    while x < right:
        long = int(random.integers(11, 22))
        long = right - x if right - x - long < 8 else long
        tone, lip = random.choice((3.6, 4.2, 4.6)), int(random.integers(0, 2))
        for down in range(6):
            face = np.full(long, (6.6, 5.4 - lip, tone, tone, tone - 0.8, 1.4)[down])
            face[0] += 0.8 if 0 < down < 5 else 0
            face[-1] = (3.4, 2.4, 1.6, 1.6, 1.6, 1.3)[down]
            stones.put(top + down, x, face, ink or ('odd' if tone == 4.2 and long > 16 else 'stone'))

        x += long


def band(stones, span, top):
    left, right = span
    for down, (inset, tone) in enumerate(BAND):
        face = np.full(right - left - inset * 2, tone)
        face[:2] += 0.9
        face[-3:] -= 0.9
        stones.put(top + 6 + down, left + inset, face)


def broken(stones, side, span, top, random):
    """That end is torn off: the paving goes further than its band on one side of a joint, and not on the
    other, the raw stone pale in the break."""
    left, right = span
    reach = [0, 0, 1, 1, 3, 4, 7, 7, 5, 6, 9, 9]
    for down, deep in enumerate(reach):
        deep += int(random.integers(0, 2))
        row = top + down
        if side == 'left':
            stones.tones[row, :left + deep] = np.nan
            stones.put(row, left + deep, (5.8 if down % 4 else 6.6, 4.8))
        else:
            stones.tones[row, right - deep:] = np.nan
            stones.put(row, right - deep - 2, (3.0, 2.2 if down % 4 else 3.6))


def capital(stones, middle, top, tiers, shade=0.0):
    """Courses that step in from the band to the shaft, (half width, how many rows): each lit along its
    upper edge where it stands out, its under side dark."""
    row = top
    for half, tall in tiers:
        for down in range(tall):
            bias = 0.4 if down == 0 else -1.8 if down == tall - 1 else -0.2
            stones.put(row, middle - half, rounded(half, bias + shade))
            row += 1

    return row


def hanging(image, spots, top, seed):
    """Roots that have come down through a joint and hang under it: (column, how long)."""
    pixels, random = np.asarray(image).copy(), np.random.default_rng(seed)
    for column, long in spots:
        x = float(column)
        for down in range(long):
            x += random.uniform(-0.45, 0.45)
            row, across = top + down, round(x)
            pixels[row, across] = (*BARK_INKS[4 if down < long * 0.6 else 3], 255)
            if down < long * 0.6:
                pixels[row, across + 1] = (*BARK_INKS[1], 255)

    return Image.fromarray(pixels)
