"""The pool between the Island's paving and its kerb, into `dress/is-pool-*`: the far lake's own painted rows
(np_zone_island_lake.py) running out in ever fewer waves over the nearer water, so no line shows where the
two meet. Nothing grows there: the False Naga stands in it. Prints where they lie.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_pool.py
"""
import numpy as np

from np_water_tools import wavy
from np_zone_island_kit import HORIZON, TALL, picture_of, values_of
from np_zone_island_lake import water
from np_zone_island_life import PAD, overlay
from np_zone_island_stone import WIDE, stone

# the pool's columns, and the rows over which the far lake runs out
POOL, OUT = (198, 264), (157, 166)


def running_out(beat):
    """The far lake's rows with ever wider water between their waves, which drift a pixel a beat."""
    lake = values_of(water(WIDE))
    away = np.roll(wavy((TALL, WIDE), 17, 1, 83), (0, 1, 2, 1)[beat], 1)
    out = np.zeros((TALL, WIDE, 4))
    for row in range(*OUT):
        share = (row - OUT[0]) / (OUT[1] - OUT[0])
        near = away[row, POOL[0]:POOL[1]]
        kept = near >= np.quantile(near, share)
        out[row, POOL[0]:POOL[1]][kept] = lake[row - HORIZON, POOL[0]:POOL[1]][kept]

    out[values_of(stone())[..., 3] > 0] = 0

    return picture_of(np.pad(out, ((0, 0), (PAD, 0), (0, 0))))


if __name__ == '__main__':
    overlay('is-pool', [running_out(beat) for beat in range(4)])
