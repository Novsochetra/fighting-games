"""The two rings of plain brick and the jambs of the Fig Ruin's blind arch (`sp_zone_fig_blind_arch.py`)."""
import math

import numpy as np

from sp_zone_fig_draw import brick, dot

SIZE = (72, 66)
# the arch's middle on its springing line, how much flatter than round it is, and its rings from the inside out
MIDDLE, FLAT = (36, 34), 0.86
INNER, RINGS = 20, ((20, 27, 5.6), (28, 32, 10.5))
FOOT = 44
BRICK = [(186, 128, 86), (152, 98, 70), (126, 82, 64), (96, 68, 60), (60, 56, 60)]
JOINT = (34, 44, 52)
# the voussoirs that have slipped out of the outer ring, by their number from the left
LOST = (6, 7)


def polar(x, y):
    dx, dy = x + 0.5 - MIDDLE[0], (y + 0.5 - MIDDLE[1]) / FLAT

    return math.hypot(dx, dy), math.atan2(-dy, dx)


def inside(x, y):
    far, _ = polar(x, y)

    return far < INNER if y < MIDDLE[1] else abs(x + 0.5 - MIDDLE[0]) < INNER


def ringed(values, rng):
    """each brick of a ring stands on its edge toward the middle, lit on the side that looks to the upper left"""
    for which, (near, far, wide) in enumerate(RINGS):
        count = int(math.pi * near / wide)
        worn = rng.integers(0, 2, count)
        for y in range(0, MIDDLE[1] + 1):
            for x in range(SIZE[0]):
                away, turn = polar(x, y)
                if not near <= away < far + (which == 1) or turn < 0:
                    continue

                at = (math.pi - turn) / math.pi * count
                number, share = min(count - 1, int(at)), at % 1
                if which == 1 and number in LOST:
                    continue

                edge = share * wide * (away / near)
                joint = edge < 1 or away < near + 0.6 and which == 1
                sun = math.cos(turn - 2.2)
                tone = 1 if sun > 0.3 else 2 if sun > -0.45 else 3
                tone += int(worn[number]) - (edge < 2.2 and sun > -0.2) + (away < near + 1.4 and which == 0)
                dot(values, x, y, JOINT if joint else BRICK[int(np.clip(tone, 0, 4))])


def jambs(values, rng):
    for y in range(MIDDLE[1] + 1, FOOT, 5):
        odd = (y // 5) % 2
        brick(values, (MIDDLE[0] - INNER - 12 + odd * 4, y, 11 - odd * 4, 4), rng, BRICK, chipped=0.4)
        brick(values, (MIDDLE[0] + INNER, y, 11 - (1 - odd) * 4, 4), rng, BRICK[1:] + [JOINT], chipped=0.4)
