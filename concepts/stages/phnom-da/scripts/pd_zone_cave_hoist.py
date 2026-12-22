"""The roof's rim over the hoist's left, lit cold by the day that comes down the shaft beside it."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_cave import CREAM, ROCK
from pd_kit_matter import noise
from pd_zone_cave_day import COLD
from pd_zone_cave_rock import hang, line, rock


def lip():
    """The roof's rim over the deck's left: rock that ends round, drips under it, and its right side
    lit cold by the light down the shaft."""
    width, height = 40, 52
    under = np.round(line(width, [(0, 20), (12, 26), (24, 30), (33, 27), (39, 19)])
                     + noise((width, 8), (5, 8), 74)[0] * 1.6).astype(int)
    pixels, solid = rock((width, height), np.zeros(width, int), under, (ROCK, CREAM), 75, (15, 8))
    rows = np.arange(height)
    reach = np.round(33 + noise((height, 8), (5, 8), 81)[0] * 3 + np.clip(rows - 6, 0, None) * 0.35).astype(int)
    for row in rows:
        pixels[row, reach[row]:] = 0
        there = np.flatnonzero(pixels[row, :, 3])
        if len(there):
            pixels[row, there[-1], :3] = (pixels[row, there[-1], :3] * 0.45 + np.array(COLD) * 0.55).astype(np.uint8)
    under = np.array([min(under[x], np.flatnonzero(pixels[:, x, 3]).max(initial=-1) + 1) for x in range(width)])

    return picture_of(hang(pixels.astype(float), under, (ROCK, CREAM), 76, share=0.7))
