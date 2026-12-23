"""The flooded gallery the court and the last gate stand on, seen from the side where its near wall fell away: its far
wall in worn courses, a broken doorway in that under the gate with the night in it, and all of it upside down in the
water. It is what one looks at between the stones that still carry the court (bm_scene_sanctuary_face.py)."""
from functools import lru_cache

import numpy as np
from PIL import Image

from bm_inks import WATER
from bm_kit_heap_light import patchy
from bm_kit_matter import paint, ramp
from bm_scene_sanctuary_arch import opened

# the part of the screen it is drawn on: its upper left corner, and its size
LEFT, TOP = 96, 150
SIZE = (296, 80)
# the gallery from the stone right under the court to the night far in
DEEP = ramp('#0d2c39', '#123b47', '#1b4f5a', '#2a6a71', '#438a88', '#6fada3', '#a8d6bb')
WET = WATER['blue']
# the row its water stands at, the same under all of the court
WATER_ROW = 203
# where the night is seen: (column, row, how far across it is seen, how far up)
NIGHTS = ((180, 204, 28, 15), (212, 205, 26, 14), (348, 198, 24, 26), (309, 204, 17, 15))
# its pilasters: (first column, how wide, how near: the nearer the darker)
PILLARS = ((134, 4, 0.4), (160, 4, 1.2), (173, 3, 1.8), (196, 4, 1.4), (213, 3, 1.6), (238, 4, 0.6), (300, 5, 0.6), (334, 4, 1.0), (360, 4, 0.9))
# the vault over its two parts: (first column, past its last, the row it springs from)
VAULTS = ((120, 262, 193), (284, 392, 169))
# the courses of its far wall: how tall, and how long their stones are
COURSE, STONES = 6, (9, 13, 11, 16)


def grid():
    rows, columns = np.mgrid[:SIZE[1], :SIZE[0]].astype(float)

    return columns + LEFT, rows + TOP


def night(x, y):
    """How much of it reaches a place, in flat steps whose edges go along the courses."""
    near = np.min([np.hypot((x - column) / across, (y - row) / up) for column, row, across, up in NIGHTS], 0)
    tones = np.interp(near + patchy(SIZE, (7, 3), 3) * 0.12, (0, 0.4, 0.8, 1.2, 1.8), (5.2, 4.3, 3.3, 2.3, 1.4))

    return np.floor(tones * 1.5) / 1.5


def coursed(tones, x, y):
    """The far wall was laid like every other: a dull line under each course and between two stones, and no two stones of a tone."""
    out = tones.copy()
    course = np.floor((y - TOP) / COURSE).astype(int)
    for row in np.unique(course):
        long = STONES[row % len(STONES)]
        along = x + row * 7 + np.floor(patchy(SIZE, (40, 30), row + 60) * 2)
        stone = np.floor(along / long).astype(int)
        mine = course == row
        own = np.sin(stone * 12.9 + row * 78.2) * 0.42
        out[mine] += own[mine]
        joint = mine & ((along % long < 1) | ((y - TOP) % COURSE >= COURSE - 1))
        out[joint] -= 0.75
        # the upper edge of a stone that sticks out has some of the night
        lip = mine & ((y - TOP) % COURSE < 1) & (own > 0.2) & ~joint
        out[lip] += 0.6

    return out


def pillared(tones, x, y):
    out = tones.copy()
    for first, wide, tone in PILLARS:
        spring = next(row for left, right, row in VAULTS if left <= first < right)
        for reach, rows in ((0, y >= spring), (1, (y >= spring + 4) & (y < spring + 6)), (2, (y >= spring) & (y < spring + 3))):
            mine = (x >= first - reach) & (x < first + wide + reach) & rows
            out[mine] = tone + 0.7 * (reach > 0) - (y[mine] % 9 == 4) * 0.5

        # the side that looks at the night has some of it
        middle = min(NIGHTS, key=lambda at: abs(at[0] - first))[0]
        edge = first + wide - 1 if middle > first else first
        out[(x == edge) & (y >= spring + 6)] = tone + 1.4

    return out


def vaulted(tones, x, y):
    """Its corbelled courses come in lower toward every pillar, each a step out from the one over it."""
    out = tones.copy()
    for left, right, spring in VAULTS:
        for step in range(3):
            course = (x >= left) & (x < right) & (y >= spring - 1 + step * 2) & (y < spring + 1 + step * 2)
            near = np.min([np.abs(x - first - wide / 2) for first, wide, _ in PILLARS], 0)
            shut = course & (near < (99, 8, 5)[step] if step else course)
            out[shut] = np.minimum(out[shut], 0.7 + 0.5 * step)

    return out


def in_water(tones, x, y):
    """The same again under its line, broken by a slow swell and a step darker."""
    rows = (2 * WATER_ROW - y - 1 + np.round(np.sin(y * 2.1))).astype(int) - TOP
    across = (x - LEFT + (y % 3 == 0) * 2 - (y % 4 == 1)).astype(int)
    back = tones[np.clip(rows, 0, SIZE[1] - 1), np.clip(across, 0, SIZE[0] - 1)]

    return np.clip(back * 0.95 - 0.3, 0, 6)


@lru_cache
def crypt():
    x, y = grid()
    tones = opened(vaulted(pillared(coursed(night(x, y), x, y), x, y), x, y), x, y)
    out = paint(tones, DEEP)
    wet = y >= WATER_ROW
    out[wet] = paint(in_water(tones, x, y), WET)[wet]
    line = (y == WATER_ROW) & (patchy(SIZE, (6, 2), 8) > -0.3)
    out[line, :3] = WET[5]

    return Image.fromarray(out)
