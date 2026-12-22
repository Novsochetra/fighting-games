"""The hilltop's edge behind the raiders' stage: an old brick terrace going down into the court in four
steps, a buff coping on every step, small courses under it, damp where they run down to the water,
moss hanging off the coping and a root of the frangipani over its corner. Each brick has its own
tone and a lit upper edge, and is worn off here and there."""
import random

import numpy as np
from PIL import Image

from pd_hill_kit import HEIGHT
from pd_kit_atlas import lay
from pd_kit_court import MOSS, ROOT, SAND
from pd_kit_matter import calmed, noise, paint, ramp

BRICK = ramp('#2f1a1d', '#54291f', '#793a28', '#9c4d32', '#b9643f', '#d58658')
COURSE, BLOCK = 4, 9
COPING = (4.4, 3.2, 2.2)
# moss off the coping: [how far from the step's end, how wide, how long]
HANGS = ((8, 6, 5), (17, 9, 9), (31, 5, 4))
# the tree's root over the corner: (the court's offset, rows under the highest coping)
ROOTS = (((13, -3), (17, 0), (19, 3), (18, 8), (20, 13), (19, 19)), ((9, -2), (10, 2), (8, 7), (9, 12)))
LEFT = 160


def courses(width, tops, seed=5):
    """Small bricks on one bond through all the steps."""
    rows, columns = np.mgrid[0:HEIGHT, 0:width]
    down = rows - tops[None]
    course = (rows - tops.min()) // COURSE
    along = columns + (course % 2) * (BLOCK // 2) + (course * 5) % 3
    rng = np.random.default_rng(seed)
    own = rng.normal(0, 0.5, (HEIGHT, width // BLOCK + 4))[course.clip(0), along // BLOCK]
    tones = 2.9 + own + noise((width, HEIGHT), (24, 12), seed) * 0.5 - down * 0.02
    tones[(rows - tops.min()) % COURSE == 1] += 0.7
    joint = ((rows - tops.min()) % COURSE == 0) | (along % BLOCK == 0)
    tones[joint] = 1.2
    # each step's end stands away from the light
    for column in np.flatnonzero(np.append(tops[1:] > tops[:-1], False)):
        tones[:, column - 1:column + 1] -= 0.9
    tones[down < 0] = np.nan

    return calmed(tones), down


def coped(shape, down):
    coping = np.full(shape, np.nan)
    chips = noise((shape[1], 8), (6, 8), 3)[0] > 0.45
    for row, tone in enumerate(COPING):
        coping[(down == row) & ~(chips[None] & (row == 0))] = tone
    coping[:, ::13] = np.where(np.isnan(coping[:, ::13]), np.nan, 1.6)

    return coping


def moss(shape, benches, rng):
    green = np.full(shape, np.nan)
    for left, right, top in benches:
        for back, wide, long in HANGS:
            for i in range(wide):
                x = right - back + i
                deep = round(long * (1 - abs(i / wide - 0.4)) + rng.choice((-2, -1, 0, 1)))
                if left < x < right:
                    green[top - 1:top + max(1, deep), x] = np.linspace(3.8, 1.2, max(1, deep) + 1)

    return green


def roots(shape, top):
    bark = np.full(shape, np.nan)
    for points in ROOTS:
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            for row in range(y0, y1 + 1):
                x = LEFT + round(x0 + (x1 - x0) * (row - y0) / max(1, y1 - y0))
                bark[top + row, x:x + 3] = (2.4, 1.4, 0)

    return bark


def terrace(width, benches, tops):
    tones, down = courses(width, tops)
    shade = np.where(down == len(COPING), 0.6, np.nan)
    stones = lay(paint(tones, BRICK), paint(shade, BRICK))
    stones = lay(stones, paint(coped(tones.shape, down), SAND))
    grown = lay(stones, paint(moss(tones.shape, benches, random.Random(6)), MOSS))

    return Image.fromarray(lay(grown, paint(roots(tones.shape, int(tops.min())), ROOT)))
