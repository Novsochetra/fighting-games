"""The terrace's foundation as the hoist comes up into it (sp_zone_terrace_shaft.py): stones of every length as in the
terrace's own face, darker the deeper they lie, a carved band half fallen among them, a candle in a niche, and
creepers down over it.
"""
import numpy as np

from sp_zone_terrace_band import ROWS as BAND_ROWS, broken, carve
from sp_zone_terrace_corner import niche
from sp_zone_terrace_growth import creeper, fern
from sp_zone_terrace_stone import STONE, Paint, block, crack, moss
from sp_zone_terrace_wall import hole, length_of, stone_of

WIDTH = 384
BAND = 40
# runs of the band from left to right: (how long, its motif, or none where it has fallen)
RUNS = [(58, 'petals'), (17, None), (70, 'lozenges'), (31, None), (84, 'petals'), (22, None), (48, 'roll'), (54, 'petals')]
FERNS = [(66, 50, False), (206, 49, True), (348, 86, False), (120, 98, True)]
CREEPERS = [(46, 2, 26), (52, 6, 18), (208, 0, 30), (330, 4, 22), (338, 8, 14)]


def foundation(height, seed=4):
    """courses of stones of every length, each lit on its top and left, a few gone, a few cracked; and each stone's box"""
    rng = np.random.default_rng(seed)
    paint, stones = Paint(WIDTH, height), []
    row = 0
    while row < height:
        tall = int(rng.integers(5, 14))
        x = -int(rng.integers(0, 14))
        while x < WIDTH:
            length = length_of(rng) + 8
            if rng.random() < 0.05 and length < 22:
                hole(paint, x, row, length, tall)
            else:
                ramp, base = stone_of(rng)
                block(paint, x, row, length, tall, ramp, rng, min(6, base + (row > 58) + (row > 92)))

            stones.append((x, row, length, tall))
            x += length

        row += tall

    for x, y, length in ((60, 30, 14), (190, 70, 18), (300, 20, 12), (250, 96, 10)):
        crack(paint, x, y, length, rng)

    banded(paint, rng)
    niche(paint, 268, 62)

    return paint, stones


def banded(paint, rng):
    """the band carved for a face nobody sees now, its ledge under it in the light"""
    x = 0
    for length, motif in RUNS:
        if motif:
            wear = [(int(rng.integers(2, length - 2)), int(rng.integers(1, 4))) for _ in range(length // 12)]
            carve(paint, x, BAND, length, motif, wear)
        else:
            broken(paint, x, BAND, length, rng)

        x += length

    for column in range(WIDTH):
        paint.put(column, BAND + BAND_ROWS, STONE[2 if column % 37 else 6])
        paint.put(column, BAND + BAND_ROWS + 1, STONE[7])

    for column, wide in ((40, 9), (150, 12), (312, 8)):
        moss(paint, column, BAND + BAND_ROWS, wide, rng)

    for column, row, flip in FERNS:
        fern(paint, column, row, rng, 5, flip)


def overgrown(values, seed=6):
    paint = Paint(WIDTH, values.shape[0])
    paint.values[..., :3] = values
    paint.values[..., 3] = 255
    rng = np.random.default_rng(seed)
    for x, y, length in CREEPERS:
        creeper(paint, x, y, length, rng)

    return paint.values[..., :3]
