"""What the lions' plinths (sp_zone_terrace_plinth.py) are made of and what the years did to them: their stone's
ramp turning from the sun, corners broken off, cracks, moss and a line round them."""
import numpy as np

from sp_zone_terrace_growth import tuft
from sp_zone_terrace_stone import MOSS, lichen, moss

WIDTH, RISE, PAD = 64, 24, 6
# the warm sandstone the lions were set up on, so they stand out from the grey gateway behind, down to the
# terrace's own teal
SAND = [(252, 238, 204), (238, 216, 174), (220, 192, 150), (198, 168, 130), (168, 146, 122),
        (130, 132, 126), (96, 114, 120), (66, 90, 104), (44, 66, 80), (30, 48, 60)]
OUTLINE = (36, 52, 64)


def turned(x, row):
    """how many steps deeper a spot lies than the same moulding in full sun: more to the right and lower down"""

    return int(np.floor((x / WIDTH) ** 1.5 * 3.1 + row / RISE * 1.1))


def tone(step, x, row):
    return SAND[int(np.clip(step + turned(x, row), 0, 9))]


def chipped(paint, chips, rng):
    """corners and edges broken away: clear over the slab and the base, the raw stone lit under each bite"""
    for x, row, wide, deep in chips:
        for column in range(x, x + wide):
            shallow = column in (x, x + wide - 1) and 0 < x and x + wide < WIDTH
            bite = max(1, deep - int(shallow) - int(rng.integers(0, 2)))
            if not 0 <= column < WIDTH:
                continue

            paint.values[row:row + bite, PAD + column] = 0
            paint.put(PAD + column, row + bite, tone(2 if column % 3 else 4, column, row))


def cracked(paint, path):
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        for i in range(y1 - y0 + 1):
            x, y = round(x0 + (x1 - x0) * i / (y1 - y0)), y0 + i
            if paint.solid(PAD + x, y):
                paint.put(PAD + x, y, SAND[8])
                paint.put(PAD + x + 1, y, tone(0, x, y))


def grown(paint, spots, rng):
    for x, row, wide in spots:
        moss(paint, PAD + x, row, wide, rng, hang=2)

    for x in (10, 34, 55):
        lichen(paint, PAD + x, 1 + int(rng.integers(0, 2)), rng, spots=2)

    for x in (1, 24, 61):
        tuft(paint, PAD + x, RISE - 1, rng, tall=4)

    paint.put(PAD + 9, 21, MOSS[1])


def outline(paint):
    """a dark line round its sides and under its slab, so it stands clear of the stone behind"""
    solid = paint.values[..., 3] > 0
    height, width = solid.shape
    for y in range(3, height):
        for x in range(width):
            if solid[y, x]:
                continue

            beside = (x > 0 and solid[y, x - 1]) or (x < width - 1 and solid[y, x + 1])
            if beside or solid[y - 1, x]:
                paint.put(x, y, OUTLINE)

