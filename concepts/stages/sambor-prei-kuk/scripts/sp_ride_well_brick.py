"""The brick of the Dig's light wells, laid one at a time (sp_zone_dig_masonry.py) from the zone's own rows up to as
far over them as its rides go: a whole brick takes the day or does not, so a wide wall of it stays still as it passes.
"""
from functools import lru_cache

import numpy as np

from sp_zone_dig_masonry import Bond, Masonry, outlined
from sp_zone_dig_vines import vine

# rows of a well in the zone, and over it: as far up as the hoist's way is cut back
ROWS, OVER = 84, 259
# the day lies on the brick as strong as it does this many rows down, and no stronger on up
LEVEL = 24
STONE = ['#141b20', '#1e2427', '#2c2b2b', '#3b3531', '#4a423a', '#5c5347', '#716a5c', '#8a8677', '#a5a797']
# it stands behind the piers and the great root: air lies on it, and more of it where the day comes down
AIR = np.array([108, 126, 134], float)
ROOT = [(122, 120, 98), (82, 84, 74), (40, 50, 52)]


def day_at(y, x, wide):
    """How much of the day it has, about 1 at the most: held level from `LEVEL` rows down, so it goes on up behind the beam."""
    down = max(y - OVER, LEVEL) + 26

    return max(0.0, 1 - float(np.hypot((x - wide * 0.45) / (wide * 0.75), down / 92))) ** 1.3 * 2.7


def weathered(wall, random):
    """Bricks gone, rain's way down it, and a few set in later that never took the same tone."""
    wall.worn(0.03)
    streaks = [
        (int(random.integers(6, wall.width - 12)), int(random.integers(0, wall.height - 90)), int(random.integers(4, 9)),
         int(random.integers(50, 130)))
        for _ in range(wall.width // 22)
    ]
    wall.stained(streaks)


def overgrown(values, seed, random):
    """Thin roots of the figs over it, down both its sides; the day's own middle is left clear."""
    height, width = values.shape[:2]
    for i, share in enumerate((0.07, 0.17, 0.8, 0.93)):
        for top in range(int(random.integers(0, 40)), height - 60, 150):
            x, long = share * width, int(random.integers(80, 140))
            bends = [(x + random.uniform(-5, 5), top + long * step // 4) for step in range(5)]
            vine(values, [(int(at), min(row, height - 24)) for at, row in bends], ROOT[i % 2:], 2, seed + i)


@lru_cache(maxsize=None)
def brick(wide, seed):
    random = np.random.default_rng(seed)
    bond = Bond(5, (7, 14), STONE, [(0, 0.3), (0.45, 0.4), (1, 0.28)], 0.6, 0.02, seed + 30)
    wall = Masonry(bond, (OVER + ROWS, wide))
    weathered(wall, random)
    day = np.zeros(wall.step.shape)
    for _, top, left, right in wall.bricks:
        day[max(0, top):top + bond.course, left:right] = day_at(top + 2, (left + right) / 2, wide)

    wall.step += day * 2.3 * (wall.step > 0.6)
    values = wall.picture()
    air = 0.03 + 0.24 * day[..., None]
    values[..., :3] = values[..., :3] * (1 - air) + AIR * air
    overgrown(values, seed, random)

    return outlined(values)
