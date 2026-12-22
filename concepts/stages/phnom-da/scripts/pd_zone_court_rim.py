"""The far edge of the court: the old enclosure wall the hill's water stands behind, broken down to a
kerb, one gate of it still up, with the drop and the clouds beyond (`pd_zone_court_deep.py`); and
before it the court's own water, gold right up to the causeway. Drawn from the paintings' own walls,
in the gold air between."""
import random

import numpy as np

from pd_hill_court import GOLD_AIR, lit_left
from pd_hill_kit import canvas, fewer_colours, hazed, picture_of, rgba, stand
from pd_hill_pieces import piece

# the row the water meets the wall on, and the last row of it under the causeway's own
LINE, LAST = 127, 206
# the wall's upper edge by the court's offset, in rows over the water: 0 is a gap the water runs out of
TOP = ((-160, 7), (38, 7), (52, 6), (60, 8), (84, 9), (90, 6), (97, 5), (99, 0), (110, 0), (112, 4), (124, 6),
       (143, 6), (149, 4), (153, 3), (155, 0), (166, 0), (168, 3), (174, 6), (214, 7), (222, 5), (228, 3), (238, 4),
       (246, 7), (282, 8), (400, 8))
GATE = 62
# what fell out of it: [painting, how wide its painting is put, offset, rows it is sunk, turned round]
FALLEN = (('front-bricks', 62, 88, 3, False), ('front-bricks', 54, 163, 4, True), ('front-bricks', 58, 224, 3, False))
SPILLS = ((99, 111), (155, 167))
AIR, WARM = 0.6, (0.84, 0.92, 0.94)
BY_THE_WALL, CALM, CLOUDED = (240, 214, 158), (224, 194, 132), (186, 156, 108)
SHADED = (222, 196, 142)
STROKES = ((250, 228, 172), (204, 170, 112), (182, 160, 124))
CONTACT, LIP = (138, 108, 80), (255, 240, 194)


def wall_top(x):
    columns, rows = zip(*TOP)

    return float(np.interp(x, columns, rows))


def wall(width, left):
    """Lengths of the painted brick wall end to end, its cornice left only where it stands whole."""
    painted = rgba(piece('planter', 118))[-9:, 3:]
    scene = np.zeros((LINE, width, 4))
    rng = random.Random(8)
    x = 0
    while x < width:
        run, start = min(rng.randint(17, 31), width - x), rng.randint(0, 8)
        here = painted[:, start:start + run]
        scene[LINE - 9:LINE, x:x + here.shape[1]] = here
        x += here.shape[1]
    # broken along its bricks, not along a line
    x = 0
    while x < width:
        run, off = rng.randint(3, 11), rng.choice((0, 0, 0, 1, -1, -2))
        for column in range(x, min(width, x + run)):
            scene[:LINE - max(0, round(wall_top(column - left) + off)), column] = 0
        x += run

    return picture_of(scene)


def ruins(width, left):
    scene = wall(width, left)
    stand(scene, piece('broken-wall', 128, rest=8), left + GATE - 16, LINE)
    for name, across, x, sunk, flip in FALLEN:
        fallen = piece(name, across, rest=8)
        stand(scene, fallen.crop((0, 0, fallen.width, fallen.height - sunk)), left + x, LINE, flip)

    aired = hazed(picture_of(rgba(scene) * (*WARM, 1)), GOLD_AIR, AIR)

    return rgba(lit_left(aired, amount=0.5, deep=1))


def open_water(pixels, left):
    """Palest under the wall and duller to the right, where the storm still stands over it."""
    rows = np.arange(LINE, LAST)
    pale = np.clip((LINE + 22 - rows) / 22, 0, 1)[:, None, None] ** 1.4
    dull = np.clip((np.arange(pixels.shape[1]) - left - 120) / 220, 0, 1)[None, :, None]
    far = np.array(BY_THE_WALL) + (np.array(SHADED) - np.array(BY_THE_WALL)) * dull
    pixels[LINE:LAST, :, :3] = np.array(CALM) + (far - np.array(CALM)) * pale
    pixels[LINE:LAST, :, 3] = 255


def cloud_shade(pixels, seed=3):
    """The storm on the water: lying strokes a breath darker, gathered in a few drifts."""
    rng = random.Random(seed)
    width = pixels.shape[1]
    for _ in range(14):
        middle, row, wide, tall = rng.randint(20, width), rng.randint(140, 196), rng.randint(26, 70), rng.randint(3, 7)
        for down in range(-tall, tall + 1):
            reach = wide * (1 - (down / (tall + 1)) ** 2) ** 0.5
            first, last = (round(middle + side * reach + rng.randint(-9, 9)) for side in (-1, 1))
            if LINE < row + down < LAST and last > first:
                spot = pixels[row + down, max(0, first):last, :3]
                spot += (np.array(CLOUDED) - spot) * 0.42


def strokes(pixels, seed=9):
    """The sky's light and the water's own shade in level strokes, longer and farther apart the nearer."""
    rng = random.Random(seed)
    width = pixels.shape[1]
    for row in range(LINE + 1, LAST):
        near = max(0, (row - LINE - 8) / 70)
        strong = min(0.8, 0.4 + (row - LINE) / 40)
        x = rng.randint(0, 20)
        while x < width:
            run = rng.randint(3, 6 + round(near * 12))
            tone = STROKES[0 if rng.random() < 0.5 else 1 if rng.random() < 0.6 else 2]
            here = pixels[row, x:x + run, :3]
            here += (np.array(tone) - here) * strong
            x += run + rng.randint(8, 24 + round(near * 34))


def turned_over(pixels, seed=5, rows=9):
    """The wall in the water under it: whole by its foot, then strokes, then nothing."""
    rng = random.Random(seed)
    source = pixels[:LINE].copy()
    for down in range(rows):
        x = -rng.randint(0, 6)
        while x < pixels.shape[1]:
            here = slice(max(0, x), x + rng.randint(3, 10))
            seen = source[LINE - 1 - round(down * 1.4), here]
            stone = seen[:, 3] > 0
            if rng.random() < 1.05 - down * 0.11:
                spot = pixels[LINE + down, here]
                spot[stone, :3] += (seen[stone, :3] * 0.94 - spot[stone, :3]) * 0.72
            x = here.stop
    foot = source[LINE - 1, :, 3] > 0
    pixels[LINE - 1, foot, :3] += (np.array(CONTACT) - pixels[LINE - 1, foot, :3]) * 0.7


def spills(pixels, left):
    """Where the wall is gone the water goes over the edge: one bright line, and nothing after it."""
    for first, last in SPILLS:
        pixels[LINE - 1, left + first:left + last] = (*LIP, 255)
        pixels[LINE, left + first - 1:left + last + 1, :3] = LIP


def rim(width=560, left=160):
    pixels = rgba(canvas(width))
    stones = ruins(width, left)
    pixels[:LINE] = stones[:LINE]
    open_water(pixels, left)
    cloud_shade(pixels)
    strokes(pixels)
    turned_over(pixels)
    spills(pixels, left)

    return fewer_colours(picture_of(pixels), 72)
