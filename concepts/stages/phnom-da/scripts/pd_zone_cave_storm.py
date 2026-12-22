"""The storm as it comes in by the great chamber's hole: rain slanting down past the clouds and on into the
chamber, bright where it crosses the shaft of day, a curl of mist at the spout, and drops that burst on the
root bridge."""
from functools import lru_cache

import numpy as np

from pd_fx_tools import looped, picture
from pd_hill_kit import rgba
from pd_zone_cave_cleft import STORM
from pd_zone_cave_top import chimney

RAIN, MIST = (232, 240, 240), (206, 218, 221)
FALLS, CURLS = 6, 8
# the picture's columns are the hole's own; it goes down to the lake, or to the ledge that begins at LEDGE
TALL, LEDGE, FLOOR = 186, 44, 134
CYCLE, SLANT = 84, 3


@lru_cache
def opening():
    """Where the clouds are seen, and where the roof's rock is, in the rows of the rain's picture."""
    hole = rgba(chimney())
    seen = np.zeros((TALL, hole.shape[1]), bool)
    rock = seen.copy()
    clouds = (np.abs(hole[..., None, :3].astype(int) - STORM[None, None]).sum(-1) == 0).any(-1)
    seen[: len(hole)] = clouds & (hole[..., 3] > 0)
    rock[: len(hole)] = (hole[..., 3] > 0) & ~clouds
    # over the lowest of the roots there is the roof itself, whether this picture draws it or the tiles do
    roof = np.flip(np.maximum.accumulate(np.flip(seen | rock, 0), 0), 0) | (np.arange(TALL) < 24)[:, None]

    return seen, roof & ~seen


def beam(x, y):
    """How far into the shaft of day a spot is (`cave-beam` in `phnom-da-air-cave-lights.js`), 0 to 1."""
    across = (x - 8 - (y - 52) * 0.24) / (62 + (y - 52) * 0.25)

    return np.clip(np.minimum(across, 1 - across) * 5, 0, 1)


def rain(frame):
    seen, rock = opening()
    pixels = np.zeros((TALL, seen.shape[1], 4))
    random = np.random.default_rng(653)
    for _ in range(34):
        first, begins, long = random.uniform(-60, 88), random.integers(0, CYCLE), random.integers(4, 9)
        for down in range(begins + frame * CYCLE // FALLS - CYCLE, TALL, CYCLE):
            for step in range(long):
                y = down + step
                x = int(first + y / SLANT)
                if not (0 <= y < TALL and 0 <= x < seen.shape[1]) or rock[y, x] or (x >= LEDGE and y >= FLOOR):
                    continue

                lit = 190 if seen[y, x] else 46 + 120 * beam(x, y)
                pixels[y, x] = (*RAIN, lit * (0.55 + 0.45 * step / long))

    return picture(pixels)


def curl(frame):
    """Mist that turns over where the water leaves the lip, and lies along the far rim."""
    seen, _ = opening()
    height, width = 62, seen.shape[1]
    y, x = np.mgrid[0:height, 0:width]
    spout = np.clip(1 - np.hypot((x - 26) / 24, (y - 30) / 15), 0, 1)
    rim = np.clip(1 - np.abs(y - 34 - x * 0.24) / 9, 0, 1) * 0.8
    share = np.clip(np.maximum(spout, rim) * (0.75 + looped((height, width), 17, 6, 655, frame, CURLS) * 0.9), 0, 1)
    pixels = np.dstack([np.broadcast_to(MIST, (height, width, 3)), np.floor(share * 5) / 5 * 150])
    pixels[~seen[:height] & (y < 52)] = 0
    pixels[y >= 52] = 0

    return picture(pixels)


# a drop on wet stone, beat by beat: '1' faint, '2' bright
BURSTS = [('.......', '.......', '...2...', '...2...'), ('.......', '.2...2.', '..2.2..', '..222..'),
          ('.1...1.', '1.....1', '.......', '.11211.'), ('.......', '1.....1', '.......', '..1.1..')]


def burst(frame):
    pixels = np.zeros((4, 7, 4))
    for row, marks in enumerate(BURSTS[frame]):
        for column, mark in enumerate(marks):
            if mark != '.':
                pixels[row, column] = (*RAIN, 130 if mark == '1' else 235)

    return picture(pixels)
