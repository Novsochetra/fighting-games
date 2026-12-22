"""The Lion Terrace's face under its flags (`dress/te-face.png`), laid over the kit's own: a stepped
temple platform, a carved band under the flags' lit edge, a wall of stones of every length in its own
shade, and a base course standing out under it with its own sunlit top. Roots, ferns and moss in its
joints, a candle in a niche, a spout. One picture of the whole screen, from 8 w left of the zone to 8
past it, its rows from the higher floor's walk line (176) to the screen's foot.
"""
import numpy as np

from sp_zone_terrace_band import ROWS, band
from sp_zone_terrace_corner import quoined
from sp_zone_terrace_ledge import broken_ledge
from sp_zone_terrace_stone import STONE, Paint
from sp_zone_terrace_wall import base_course, courses, flags, half_steps
from sp_zone_terrace_wall_life import dress_face

LEFT, RIGHT, TOP, FOOT = -8, 392, 176, 216
# the floor's runs (22-sambor-prei-kuk-terrace.js): raised at both ends, its steps at these
STEPS = (112, 256)
HIGH, LOW = 176, 184
BASE_TOP = 206


def walk(x):
    return LOW if STEPS[0] <= x < STEPS[1] else HIGH


# the band's runs: (from, to, motif), None where it has fallen
BAND = [
    (-8, 30, 'roll'), (30, 74, 'petals'), (74, 82, None), (82, 112, 'petals'), (112, 150, 'lozenges'),
    (150, 161, None), (161, 214, 'lozenges'), (214, 256, 'petals'), (256, 263, None), (263, 290, 'petals'),
    (290, 336, 'roll'), (336, 348, None), (348, 392, 'lozenges'),
]
# where the base course stands higher or lower than its line
BASE_RUNS = [(-8, 60, 0), (60, 138, -3), (138, 204, 0), (204, 244, 2), (244, 318, -2), (318, 392, 0)]


def base_top(x):
    return BASE_TOP + next((shift for start, end, shift in BASE_RUNS if start <= x < end), 0)


def face(seed=11):
    rng = np.random.default_rng(seed)
    paint = Paint(RIGHT - LEFT, FOOT - TOP, LEFT, TOP)
    flags(paint, LEFT, RIGHT, walk, rng)
    band(paint, BAND, lambda x: walk(x) + 5, rng)
    for x in range(LEFT, RIGHT):
        paint.put(x, walk(x) + 5 + ROWS, STONE[7])

    courses(paint, LEFT, RIGHT, lambda x: walk(x) + 6 + ROWS, base_top, rng)
    base_course(paint, LEFT, RIGHT, base_top, FOOT, rng)
    half_steps(paint, STEPS, rng)
    dress_face(paint, walk, base_top, rng)
    broken_ledge(paint, np.random.default_rng(seed + 1))
    quoined(paint)

    return paint.values


if __name__ == '__main__':
    import sys
    from PIL import Image

    image = Image.fromarray(face(), 'RGBA')
    image.resize((image.width * 4, image.height * 4), Image.NEAREST).save(sys.argv[1])
