"""The dressed sandstone of the causeway's face: the steps from the tower's kerb down into the water,
seen from the front as the tower's own stair is, and the corner stones of the causeway's head. Lit
from the left."""
import random

import numpy as np
from PIL import Image

from pd_kit_atlas import lay
from pd_kit_court import MOSS, SAND
from pd_kit_matter import calmed, paint
from pd_zone_court_stone import blank, mossed, stone

# the steps: their picture, the rows of a tread, how wide the first one is and how far each runs out
# past the one over it on either side
STEPS, TREAD, FIRST, RUNS = (62, 42), 6, 24, 3
WATER = 29


def water_steps():
    """Seven treads, each wider than the one over it, hollowed in the middle by feet; from the
    water's line down they are wet and dark, the left of it grown over with weed."""
    rng = random.Random(23)
    width, height = STEPS
    tones, green = blank(width, height), blank(width, height)
    for i, top in enumerate(range(0, height, TREAD)):
        left = (width - FIRST) // 2 - i * RUNS
        tread(tones, (left, top, width - left, min(height, top + TREAD)), i, rng)
        # moss in the corner each tread leaves beside the next
        for x in (left, left + 1, width - left - 2, width - left - 1):
            if rng.random() < 0.55:
                green[top, x] = rng.uniform(2.2, 3.8)
    tones[WATER:] -= 1.5
    weed(green, tones, rng)
    green[np.isnan(tones)] = np.nan

    return Image.fromarray(lay(paint(calmed(tones), SAND), paint(green, MOSS)))


# the weed at the water's line, by column: how far over the line it has crept, and how far under it
CLUMP = (0, 2, 3, 5, 6, 6, 7, 6, 6, 5, 5, 4, 4, 3, 2, 2, 1, 1)
STRAND = 27


def weed(green, tones, rng):
    """One thick clump on the left of the lowest tread, a single strand gone over the riser beside it,
    and the stone bare and wet to its right."""
    first = np.flatnonzero(~np.isnan(tones[WATER - 1]))[0]
    for i, up in enumerate(CLUMP):
        for y in range(WATER - up, WATER + 3 - i // 8):
            if y > WATER - up + 1 or rng.random() < 0.8:
                green[y, first + i] = 3.7 - (y - WATER + up) * 0.42 + rng.uniform(-0.5, 0.5)
    for y in range(WATER - 4, WATER + 3):
        green[y, first + STRAND + (y - WATER) // 3] = 3.2 - (y - WATER + 4) * 0.3
    green[WATER - 5, first + STRAND - 3:first + STRAND] = 3.0


def tread(tones, box, i, rng):
    left, top, right, foot = box
    wide = right - left
    for x in range(wide):
        across = x / wide
        face = np.array([5.6, 4.8, 2.5, 2.2, 1.9, 0.8]) - across * 0.9 - i * 0.14
        face[0] -= 1.9 if 0.3 < across < 0.66 and i % 3 != 2 else 0
        tones[top:foot, left + x] = face[:foot - top] + rng.gauss(0, 0.2)
    for joint in (rng.randint(5, wide // 2 - 3), rng.randint(wide // 2 + 3, wide - 5)):
        tones[top + 2:foot, left + joint] = 1.0
        tones[top + 2:foot - 1, left + joint + 1] = 3.4
    tones[top:foot, left] = 5.0 - i * 0.1
    tones[top, right - 1], tones[top + 1:foot, right - 1] = 2.0, 0.8


def quoins(tall=56, seed=29):
    """Corner stones, long and short in turn, down into the water."""
    rng = random.Random(seed)
    tones = blank(12, tall)
    for i, top in enumerate(range(0, tall, 7)):
        wide = (11, 7, 10, 6)[i % 4]
        stone(tones, (0, top, wide, min(tall, top + 7)), 3.5 - i * 0.12 + rng.uniform(-0.3, 0.3), rng)
    tones[44:] -= 1.2

    return Image.fromarray(lay(paint(calmed(tones), SAND), paint(mossed(tones, 13, 0.6, 6), MOSS)))


def works():
    return {'court-water-steps': water_steps(), 'court-quoins': quoins(), 'court-quoins-high': quoins(18, 11)}
