"""What the raiders' dugouts throw on the moat: a few torn rows of their own shade under the water that the
hull already stands in, all in the water's inks, with two or three dashes of dark honey where the sun on
the hull comes back up out of it (bm_scene_crossing_dugouts.py)."""
import numpy as np
from PIL import Image

from bm_scene_crossing_parts import WATERS, clear

# how many rows its likeness goes on for: the foot of the screen is under them
DEEP = 7
HONEY = (124, 94, 44)
# (row under the cut, first column, how long, the water's step), broken wider apart the deeper they lie
DASHES = (
    (0, 9, 17, 1), (0, 30, 24, 1), (0, 58, 21, 1), (1, 15, 9, 2), (1, 27, 30, 1), (1, 61, 14, 1), (2, 11, 21, 1), (2, 36, 13, 2),
    (2, 53, 22, 1), (3, 18, 26, 1), (3, 49, 9, 2), (3, 63, 13, 1), (4, 24, 12, 2), (4, 41, 25, 1), (5, 14, 15, 1), (5, 34, 19, 2),
    (5, 58, 14, 1), (6, 28, 21, 1), (6, 54, 11, 2),
)
SUNNY = {'bm-dugout': ((1, 24, 7), (3, 45, 5), (6, 33, 4)), 'bm-dugout-old': ((2, 33, 5), (5, 30, 4))}


def dashed(pixels, row, first, long, colour):
    """A dash whole in its middle and dithered out at both ends, every other pixel on every other row."""
    for x in range(first, first + long):
        end = min(x - first, first + long - 1 - x)
        if end >= 2 or (x + row) % 2:
            pixels[row, x] = (*(int(part) for part in colour), 255)


def nearest(pixels, colour):
    """The boat's own colour that comes closest: its picture has all the colours it may have."""
    own = pixels[pixels[..., 3] > 0][:, :3].astype(int)

    return own[((own - colour) ** 2).sum(-1).argmin()]


def with_likeness(name, boat):
    out = clear(boat.width, boat.height + DEEP)
    out.paste(boat)
    pixels = np.asarray(out).copy()
    honey = nearest(pixels, HONEY)
    for down, first, long, step in DASHES:
        dashed(pixels, boat.height + down, first, long, WATERS[step])

    for down, first, long in SUNNY[name]:
        dashed(pixels, boat.height + down, first, long, honey)

    return Image.fromarray(pixels)
