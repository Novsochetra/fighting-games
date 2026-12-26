"""The painted pieces every fall, spout and flood of the mission is put together from, one pixel of a
piece to one of the world's: threads, drips off a lip, crowns, feet, the front of a flood (d-falls,
d-flood, w-falls), foam and standing water (w-ball, i-lake). What they were painted on goes by its hue.
np_water_join.py puts lengths of them together; the great falls are np_water_falls.py's."""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_spray import REWORK, water


def without_stone(picture):
    pixels = np.asarray(picture).copy()
    green, blue = pixels[..., 1].astype(int), pixels[..., 2].astype(int)
    pixels[blue > green - 2] = 0

    return Image.fromarray(pixels)


@lru_cache
def painted(name, width, stone=True):
    picture = water(REWORK / f'{name}.png', width=width)

    return without_stone(picture) if stone else picture


def trimmed_to(picture, box):
    piece = picture.crop(box)

    return piece.crop(piece.getbbox())


def threads():
    """Four thin falls, full to broken, without their feet."""
    return [trimmed_to(painted('d-falls', 192), (left, 4, left + 13, 34)) for left in (13, 30, 47, 64)]


def drips():
    """What comes over a lip: a drop, a trickle, two threads, four, a torn veil."""
    boxes = [(14, 53, 26, 78), (49, 53, 62, 84), (84, 53, 100, 86), (119, 53, 136, 88), (154, 53, 176, 90)]

    return [trimmed_to(painted('d-falls', 192), box) for box in boxes]


def films():
    """Water running to the right over level stone, four looks, 35 wide: the last two go over its end."""
    boxes = [(4, 94, 43, 109), (52, 94, 90, 109), (99, 94, 138, 118), (147, 94, 186, 122)]

    return [trimmed_to(painted('d-falls', 192), box) for box in boxes]


def crowns():
    """A drop's crown as it rises and spreads, 10 to 20 wide."""
    return [trimmed_to(painted('d-falls', 192, stone=False), box) for box in
            ((94, 14, 108, 29), (113, 14, 133, 29), (136, 14, 158, 29), (160, 14, 184, 29))]


def fronts():
    """A flood's front as it runs on to the right, five looks."""
    return [trimmed_to(painted('d-flood', 224), (left, 51, left + 36, 64)) for left in (10, 52, 95, 137, 181)]


def feet():
    """Where a broad fall strikes water: four, about 56 wide."""
    boxes = [(left, 120, left + 62, 146) for left in (2, 66, 129, 193)]

    return [trimmed_to(painted('w-falls', 256, stone=False), box) for box in boxes]


def small_feet():
    boxes = [(left, 150, left + 32, 168) for left in (14, 79, 142, 205)]

    return [trimmed_to(painted('w-falls', 256, stone=False), box) for box in boxes]


def low_foam():
    """Foam that runs out over stone or lies on water, two looks, 90 wide (w-ball)."""
    return [trimmed_to(painted('w-ball', 288, stone=False), box) for box in ((9, 168, 102, 181), (112, 168, 206, 181))]


def still_water():
    """Standing water from the side, four looks, 380 by 44: its bright broken line and its deep jade (i-lake)."""
    lake = painted('i-lake', 384, stone=False)
    wet = np.asarray(lake)[:, 192, 3] > 0
    tops = [row for row in range(1, len(wet)) if wet[row] and not wet[row - 1]]

    return [lake.crop((2, top, 382, top + 44)) for top in tops]
