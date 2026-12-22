"""Two spots of the Lion Terrace's face (sp_zone_terrace_face.py) with more to them than its courses: the quoin
that ends the left rise where its band stops, and the candle's niche under the pavilion.
"""
import numpy as np

from sp_zone_terrace_growth import tapering, tuft
from sp_zone_terrace_stone import MOSS, STONE, block, lichen, moss

# the rise's last stones, one over the other, each a little proud of the band beside it: (left, top, width, height, step)
QUOINS = [(103, 181, 10, 6, 3), (105, 187, 8, 5, 4), (102, 192, 11, 6, 4)]
CORNER = 113
# well to the left of the shore's foot, so that the two are never one pole going down through the floor
ROOTS = [
    ([(92, 178), (94, 183), (92, 188), (95, 192), (94, 197), (98, 202), (97, 208), (100, 214)], 4),
    ([(94, 195), (89, 199), (88, 205)], 2),
    ([(97, 201), (103, 204), (104, 209)], 2),
]


def quoined(paint, seed=31):
    """the left rise's own corner: its end stones lit on the left, their return in shade, and the shade they throw
    over the lower band"""
    rng = np.random.default_rng(seed)
    for row in range(184, 201):
        reach = min(6, 2 + (row - 184) // 2) if row < 196 else max(0, 6 - (row - 196) * 2)
        for x in range(CORNER, CORNER + reach):
            paint.over(x, row, STONE[9], 0.62 if x < CORNER + reach - 1 else 0.36)

    for left, top, width, height, base in QUOINS:
        block(paint, left, top, width, height, STONE, rng, base=base)
        for row in range(top, top + height - 1):
            paint.put(left + width - 1, row, STONE[7])
            paint.put(left + width - 2, row, STONE[6])

    for x in range(103, 113):
        paint.put(x, 181, STONE[0 if x < 109 else 1])

    lichen(paint, 105, 184, rng)
    for points, wide in ROOTS:
        tapering(paint, points, wide, rng)

    moss(paint, 100, 198, 6, rng, hang=2)
    tuft(paint, 115, 184, rng, tall=4)


# the niche: its half width row by row from the crown of its arch, and the light on its back, ring by ring from the flame
ARCH = [2, 4, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6]
BACK = [(255, 226, 150), (244, 184, 104), (206, 138, 88), (156, 104, 78), (104, 84, 80), (56, 70, 80), STONE[9]]
RINGS = [1.6, 2.9, 4.2, 5.6, 7.0, 8.6]
FLAME = [(0, 0, (255, 250, 226)), (0, -1, (255, 250, 226)), (0, -2, (255, 226, 140)), (0, -3, (250, 172, 78)),
         (-1, 0, (255, 206, 112)), (1, 0, (255, 206, 112)), (1, -1, (250, 172, 78))]
WAX = [(252, 238, 206), (222, 200, 168), (176, 150, 128)]
MARIGOLD = [(255, 196, 74), (236, 134, 40), (178, 84, 40)]


def niche(paint, middle, top):
    """an arched niche with somebody's candle in it: the light rounds off on its back, its deepest corners in shade,
    its rim of small stones chipped, wax down its sill, two marigolds by it"""
    flame = (middle, top + 7)
    for row, half in enumerate(ARCH):
        for x in range(middle - half, middle + half + 1):
            far = np.hypot(x - flame[0], (top + row - flame[1]) * 0.9)
            ring = next((i for i, reach in enumerate(RINGS) if far < reach), len(RINGS))
            # the wall's own thickness hides the light from the side toward the sun, and from the crown
            hidden = (x == middle - half) * 2 + (row == 0) * 2 + (row == 1)
            paint.put(x, top + row, BACK[min(len(BACK) - 1, ring + hidden)])

    rimmed(paint, middle, top)
    for dx, height in ((-3, 2), (0, 3), (3, 1)):
        for row in range(height):
            paint.put(middle + dx, top + len(ARCH) - 1 - row, WAX[0 if row == height - 1 else 1])
            paint.put(middle + dx + 1, top + len(ARCH) - 1 - row, WAX[2])

    for dx, dy, tone in FLAME:
        paint.put(flame[0] + dx, flame[1] + dy, tone)


def rimmed(paint, middle, top):
    """small wedge stones round the arch, one gone, and its sill"""
    foot = top + len(ARCH)
    for row, half in enumerate(ARCH):
        for side in (-1, 1):
            x = middle + side * (half + 1)
            joint = row in (3, 7, 10)
            lit = STONE[2] if side < 0 else STONE[4]
            paint.put(x, top + row, STONE[7] if joint else lit)
            paint.put(x + side, top + row, STONE[7] if joint or side > 0 else STONE[3])

    for x in range(middle - 3, middle + 4):
        paint.put(x, top - 1, STONE[7] if x == middle else STONE[1 if x < middle + 2 else 3])
        paint.put(x, top - 2, STONE[7] if x == middle else STONE[3])

    for row in (4, 5, 6):
        paint.put(middle + 8, top + row, STONE[8])

    for x in range(middle - 9, middle + 10):
        paint.put(x, foot, STONE[0] if x < middle + 6 else STONE[2])
        paint.put(x, foot + 1, STONE[3])
        paint.put(x, foot + 2, STONE[8])

    for x, drip in ((middle - 3, 2), (middle, 3), (middle + 1, 1)):
        for row in range(drip):
            paint.put(x, foot + row, WAX[0 if row < drip - 1 else 1])

    for x in (middle - 6, middle + 5):
        paint.put(x, foot - 1, MARIGOLD[0])
        paint.put(x + 1, foot - 1, MARIGOLD[1])
        paint.put(x, foot - 2, MARIGOLD[1])
        paint.put(x + 1, foot - 2, MARIGOLD[0])

    for x in (middle + 6, middle + 8):
        paint.put(x, foot + 3, MOSS[1])
        paint.put(x, foot + 4, MOSS[2])
