"""What the raiders carried out of the tower and never got away: a jar and two of their crates on its
plinth, heaped as they came, an old sail thrown over them and roped down in a hurry. Its highest folds
are where whoever climbs it stands. Two pixels to a pixel of the scene, as the tower is that it stands
before (`pd_door.py`). The jar and the crates are the painting's; the cloth is laid by hand. Lit from
the left."""
import random

import numpy as np
from PIL import Image

from pd_door_light import folded
from pd_dress_hill_lift import lift
from pd_zone_court_ink import HEMP, dot, hexed

SHEET, PIECE, COLOURS = 'hide-cave-r2', 1, 20
# [how wide the painting's whole stack is, the part of it that shows, where it stands: left, foot]
BIG = (108, (20, 84, 62, 126), 5)
SMALL = (84, (47, 66, 80, 98), 40)
JAR = (108, (0, 85, 20, 125), 46)
# the jar's middle column: the painting hides its right side behind a crate
JAR_MIDDLE = 12.5
WIDTH, TALL = 72, 48
FEW = 30
CANVAS = hexed('#23211f', '#39362f', '#504b3a', '#6b6446', '#857b54', '#a3935f', '#cdb273', '#f6d78c')
# the cloth's upper edge and its hem, [column, row]: up over the big crate's lid, down between the two,
# up again over the jar's mouth
UPPER = ((0, 7), (3, 2), (8, 0), (17, 0), (25, 1), (33, 3), (41, 3), (48, 1), (55, 0), (63, 1), (68, 4), (71, 9))
HEM = ((0, 25), (4, 28), (9, 21), (15, 15), (22, 14), (28, 19), (34, 27), (39, 29), (44, 22), (50, 14), (57, 13),
       (63, 19), (68, 27), (71, 30))
# its folds: [column at the top, column at the hem, how far it stands out, how wide]
FOLDS = ((5, 2, 1.3, 2.6), (13, 7, 0.8, 2.4), (20, 29, 1.1, 3.0), (30, 36, 1.5, 3.4), (40, 40, 1.0, 2.6),
         (47, 43, 1.2, 2.6), (54, 58, 0.7, 2.4), (62, 66, 1.4, 2.6))
DUSK = np.array((60, 50, 58))
# the painting's glint on the jar is a checker of two pales
GLINT = 150


def between(points, x):
    columns, rows = zip(*points)

    return float(np.interp(x, columns, rows))


def painted(whole_wide, box):
    whole = np.asarray(lift(SHEET, PIECE, whole_wide, COLOURS)).astype(float)
    left, top, right, foot = box
    cut = whole[top:foot, left:right].copy()
    glint = (cut[..., 2] > GLINT) & (cut[..., 3] > 0)
    cut[glint, :3] = (206, 150, 108)

    return cut


def whole_jar():
    """Its hidden side after the one that shows, in the shade; and warmer than it is painted."""
    cut = painted(*JAR[:2])
    tall, seen = cut.shape[:2]
    out = np.zeros((tall, seen + 8, 4))
    out[:, :seen] = cut
    for row in np.flatnonzero(cut[..., 3].any(axis=1)):
        solid = np.flatnonzero(cut[row, :, 3])
        right = min(out.shape[1], round(2 * JAR_MIDDLE - solid[0]) + 1)
        for x in range(solid[-1] + 1, right):
            out[row, x] = (*cut[row, solid[-1], :3] * (0.9 if x < right - 2 else 0.6), 255)
    out[..., :3] *= (1.06, 0.9, 0.74)

    return out.clip(0, 255)


def stood(pixels, cut, left):
    """In the tower's own dusk, deeper to the right."""
    rows, columns = np.nonzero(cut[..., 3])
    foot = rows.max()
    for y, x in zip(rows, columns):
        at = (TALL - 1 - foot + y, left + x)
        if 0 <= at[0] < TALL and at[1] < WIDTH:
            share = 0.12 + 0.3 * at[1] / WIDTH
            pixels[at] = (*np.round(cut[y, x, :3] + (DUSK - cut[y, x, :3]) * share), 255)


def height(x, down):
    """How far the cloth stands out at a column, `down` of the way from its upper edge to its hem."""
    return sum(out * np.exp(-(((x - (top + (foot - top) * down)) / wide) ** 2)) for top, foot, out, wide in FOLDS)


def cloth_tone(x, row, upper, hem, rng):
    if row < upper + 2:
        return 7 - 1.4 * x / WIDTH - (row - upper) * 0.9

    down = (row - upper) / max(1, hem - upper)
    slope = height(x + 1, down) - height(x - 1, down)

    return 3.7 + slope * 2.1 + height(x, down) * 0.35 - 1.3 * x / WIDTH - down * 0.9 + rng.uniform(-0.15, 0.15)


def cloth(pixels):
    rng = random.Random(6)
    for x in range(WIDTH):
        upper, hem = round(between(UPPER, x)), round(between(HEM, x))
        for row in range(upper, hem):
            tone = cloth_tone(x, row, upper, hem, rng) - (1.5 if row >= hem - 2 else 0)
            dot(pixels, x, row, CANVAS[int(np.clip(round(tone), 0, 7))])
        # the shade it throws on what it covers
        shade = pixels[hem:hem + 4, x]
        shade[..., :3] = (shade[..., :3] * np.array((0.42, 0.5, 0.62, 0.8))[:len(shade), None]).astype(np.uint8)


def roped(pixels, points):
    """A rope pulled over the heap from its top, never straight up and down."""
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0))
        for step in range(steps + 1):
            x, y = round(x0 + (x1 - x0) * step / steps), round(y0 + (y1 - y0) * step / steps)
            dot(pixels, x, y, HEMP[4 if (x + y) % 3 else 3])
            dot(pixels, x + 1, y, HEMP[2])
            dot(pixels, x + 2, y, HEMP[0])


def knot(pixels, x, y):
    for row in range(5):
        for i in range(6):
            if (row, i) not in ((0, 0), (0, 5), (4, 0), (4, 5)):
                dot(pixels, x + i, y + row, HEMP[4 if (i + row) % 3 == 0 else 2 if i < 4 else 1])


ROPES = (((22, 1), (24, 8), (29, 20), (33, 35), (34, 49)), ((45, 2), (38, 10), (31, 22), (22, 33), (6, 41)))


def loot():
    pixels = np.zeros((TALL, WIDTH, 4), np.uint8)
    for wide, box, left in (SMALL, BIG):
        stood(pixels, painted(wide, box), left)
    stood(pixels, whole_jar(), JAR[2])
    cloth(pixels)
    for points in ROPES:
        roped(pixels, points)
    knot(pixels, 28, 20)

    return folded(Image.fromarray(pixels), FEW)


# the corner of the sail that got loose, at the heap's far end: how wide and tall, and its frames
LOOSE, FRAMES = (18, 22), 4


def loose_corner(frame):
    """Blown out to the right and up, a wave running along it to its tip."""
    pixels = np.zeros((LOOSE[1], LOOSE[0], 4), np.uint8)
    turn = frame / FRAMES * 2 * np.pi
    for x in range(LOOSE[0]):
        out = x / LOOSE[0]
        wave = 2.6 * out * np.sin(x * 0.42 - turn)
        upper, foot = 3 + 4 * out + wave, 17 - 5 * out + wave * 1.3
        slope = np.cos(x * 0.42 - turn)
        for row in range(round(upper), round(foot)):
            edge = 1.6 if row == round(upper) else -1.2 if row == round(foot) - 1 else 0
            dot(pixels, x, row, CANVAS[int(np.clip(round(2.2 - slope * 1.5 * (0.3 + out) + edge), 0, 7))])

    return Image.fromarray(pixels)


def loose_corners():
    return {f'court-sail-{frame}': loose_corner(frame) for frame in range(FRAMES)}
