"""Where a thing of the Gallop meets the lake: the water never lies along it as one straight row. It
piles up before a chest, sinks along a flank and laps at a shore, in short level steps, with broken
foam on its edge; what goes on under it is seen through the water and fades with depth."""
import numpy as np
from PIL import Image

FOAM = (226, 244, 232)
UNDER = np.array([58, 132, 128])


def steps(wide, seed, runs):
    """A number for every column, the same through each short run, between 0 and 1."""
    luck = np.random.default_rng(seed)
    out = []
    while len(out) < wide:
        out += [luck.random()] * int(luck.integers(*runs))

    return np.array(out[:wide])


def lapped(cell, water, seed, clear=(0.62, 0.3), fade=(210, 34, 26), foam=(0.76, 230)):
    """`water` is the first row under the lake in every column. `clear`: how much of its own colour a
    thing keeps just under the water and deep down; `fade`: how solid it is there, at the bottom, and
    over how many rows it goes from one to the other; `foam`: how much of its line has foam on it, and
    how solid that is."""
    pixels = np.asarray(cell.convert('RGBA')).copy()
    first, last, deep = fade
    for x, row in enumerate(np.asarray(water, int)):
        for y in range(row, len(pixels)):
            if pixels[y, x, 3]:
                share = min(1, (y - row) // 4 * 4 / deep)
                own = clear[0] + (clear[1] - clear[0]) * share
                pixels[y, x, :3] = (pixels[y, x, :3] * own + UNDER * (1 - own)).round()
                pixels[y, x, 3] = round((first + (last - first) * share) / 17) * 17

    return Image.fromarray(foamed(pixels, water, seed, foam))


def foamed(pixels, water, seed, foam=(0.76, 230), thick=2):
    """Broken foam on the edge, only where something stands in the water at that column."""
    gaps = steps(len(water), seed, (3, 9))
    for x, row in enumerate(np.asarray(water, int)):
        if gaps[x] > 1 - foam[0] and pixels[row - 3 : row + 1, x, 3].max() > 200:
            pixels[row : row + thick, x] = (*FOAM, foam[1] if gaps[x] > 0.5 else foam[1] * 16 // 23)

    return pixels
