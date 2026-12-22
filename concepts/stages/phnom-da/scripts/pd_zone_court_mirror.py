"""The risen flood as a mirror: everything over the water turned over and pressed flat, so the gold
band, the tower, the guardians and the shear legs all lie in the rows the screen has room for, broken
by the ripples into lying strokes that slide from frame to frame, with the low sun's path on them."""
import random

import numpy as np

from pd_hill_kit import picture_of

FRAMES = 4
SILT = np.array((112, 84, 52))
GLINT = np.array((255, 240, 190))
AMBER = np.array((236, 170, 84))
# rows of what stands over the line to a row of the water
SQUASH = 2.5
# the sun's path: its middle column, and how wide it is by the line and at the foot
PATH, NARROW, WIDE = 74, 20, 62
# the columns between the reeds and the boat at the screen's foot
CLEAR = (84, 312)
# from this row on fewer and fewer strokes hold, down to a few at the screen's foot, so the picture
# ends in the silt and never on a line
THINS, FEWEST = 30, 0.22


def ripple(row, frame):
    """How far a row of the reflection slides: a pixel near the line, three at the screen's foot."""
    reach = 0.6 + row * 0.05

    return round(reach * np.sin(2 * np.pi * frame / FRAMES + row * 0.62))


LIGHT = np.array([0.3, 0.59, 0.11])
PEWTER = np.array((1.04, 1.0, 0.9))


def pewter(tone):
    """The storm cloud lies on silty water as pale pewter, never as blue; all else keeps its colour."""
    if tone[2] <= tone[0]:
        return tone

    return (tone @ LIGHT * 0.9 + 48) * PEWTER


def warmth(tone):
    """1 for the sky's gold, 0 for slate and stone."""
    return float(np.clip((tone[0] - tone[2] - 40) / 70, 0, 1))


def stroke_colour(source, from_row, columns, row):
    """The gold stays gold; what stands dark against it goes deeper and browner in the silt."""
    tone = np.median(source[from_row, columns], axis=0)
    if tone[2] > tone[0]:
        return pewter(tone)

    gold = warmth(tone)
    share = 0.10 + 0.16 * (1 - gold)

    return tone * (0.98 - row * 0.003 - 0.14 * (1 - gold)) * (1 - share) + SILT * share


def still_water(source, rows, frame, seed):
    """`rows` of reflection under the line at the foot of `source`."""
    rng = random.Random(seed)
    height, width = source.shape[:2]
    out = np.zeros((rows, width, 4))
    for row in range(rows):
        from_row = max(0, round(height - 1 - row * SQUASH))
        slide = ripple(row, frame)
        calm = row % 7 != 6
        x = -rng.randint(0, 6)
        while x < width:
            run = rng.randint(3 + row // 10, 8 + row // 4)
            left, right = max(x, 0), min(x + run, width)
            holds = rng.random() < 1 - (1 - FEWEST) * max(0, row - THINS) / (rows - THINS)
            if right > left and holds:
                columns = np.clip(np.arange(left, right) - slide, 0, width - 1)
                lift = rng.choice((0.95, 1.0, 1.0, 1.06))
                out[row, left:right, :3] = np.clip(stroke_colour(source, from_row, columns, row) * lift, 0, 255)
                # thinner near the line, where the game's own reflections and rings lie
                out[row, left:right, 3] = min(244, 112 + row * 8) if calm else 150
                # a dark shape is torn by the light between its strokes, or it lies there like a bar
                if warmth(out[row, left]) < 0.4 and row < THINS and rng.random() < 0.3:
                    out[row, left:right, 3] = 84
            x += run

    sun_path(out, frame, rng)

    return picture_of(out)


def sun_path(out, frame, rng):
    """The low sun broken down the water in bright strokes, wider and farther apart toward the
    viewer, each of them lit in three frames of the four."""
    rows, width = out.shape[:2]
    for row in range(1, rows):
        share = row / rows
        reach = NARROW + (WIDE - NARROW) * share
        for _ in range(4):
            x = round(rng.gauss(PATH + 10 * share, reach * 0.5))
            run = rng.randint(3, 6 + row // 5)
            born = rng.randrange(FRAMES)
            strong = 1 - abs(x - PATH) / (reach * 1.6)
            if (frame + born) % FRAMES == 0 or rng.random() > strong or not 0 <= x < width - run:
                continue
            slide = ripple(row, frame)
            columns = slice(max(0, x + slide), min(width, x + slide + run))
            out[row, columns, :3] = GLINT if rng.random() < strong * 0.75 else AMBER
            out[row, columns, 3] = 255


def near_strokes(width, rows, frame, seed=41):
    """The same light on the water nearest the viewer: a few long amber strokes under the sun's break
    and an ember or two under the tower's lit side, clear everywhere else: it lies over the reeds and
    the boat too, so none of it where they stand."""
    rng = random.Random(seed)
    out = np.zeros((rows, width, 4), np.uint8)
    for middle, spread, count, tones in ((146, 34, 28, (GLINT, AMBER, AMBER)), (270, 16, 8, ((172, 106, 66), (148, 88, 58)))):
        for _ in range(count):
            row, run = rng.randrange(rows), rng.randint(4, 13)
            x = round(rng.gauss(middle, spread)) + ripple(row + 30, frame)
            born, tone = rng.randrange(FRAMES), rng.choice(tones)
            if (frame + born) % FRAMES == 0 or not CLEAR[0] <= x < CLEAR[1] - run:
                continue
            out[row, x:x + run, :3] = tone
            out[row, x:x + run, 3] = 255

    return picture_of(out.astype(float))


def far_glints(width=200, rows=14, count=26, seed=5):
    """The sun on the far water: single pixels and short dashes that drift right along their row and
    wink out, never twice in one place, in four frames."""
    rng = random.Random(seed)
    spots = [(rng.randrange(width), rng.randrange(rows), rng.randrange(FRAMES), rng.choice((1, 1, 2, 3)))
             for _ in range(count)]
    found = {}
    for frame in range(FRAMES):
        out = np.zeros((rows, width, 4), np.uint8)
        for x, row, born, run in spots:
            age = (frame - born) % FRAMES
            if age == 3:
                continue
            left = (x + age * (1 + row // 6)) % width
            tone = GLINT if age == 1 else (236, 204, 140)
            out[row, left:left + (run if age == 1 else 1)] = (*tone, 255)
        found[f'court-glints-{frame}'] = picture_of(out)

    return found
