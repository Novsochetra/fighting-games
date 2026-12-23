"""The raiders' ropes in the Rubble Field as they are tied: laid along a line that sags or bends over a corner, turned round
a bough, knotted, with a loose end."""
import numpy as np

from bm_kit_matter import ramp
from bm_scene_field_tones import picture

ROPE = ramp('#463a22', '#8a6b36', '#c9a45a', '#f0d590')
EDGE = 0


def along(points):
    """Every pixel's place on the way through `points`, and whether it goes down there more than across."""
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        steps = max(1, round(max(abs(x1 - x0), abs(y1 - y0))))
        for i in range(steps + 1):
            yield x0 + (x1 - x0) * i / steps, y0 + (y1 - y0) * i / steps, abs(y1 - y0) >= abs(x1 - x0)


def dab(tones, x, y, tone, only_empty=False):
    if 0 <= y < tones.shape[0] and 0 <= x < tones.shape[1] and not (only_empty and not np.isnan(tones[y, x])):
        tones[y, x] = tone


def cord(tones, points, wide=2):
    """A twisted rope: its light goes round it every third pixel, a dark edge to both sides of it."""
    laid = [(round(x), round(y), down) for x, y, down in along(points)]
    for i, (x, y, down) in enumerate(laid):
        for side in range(-1, wide + 1):
            spot = (x + side, y) if down else (x, y + side)
            if side in (-1, wide):
                dab(tones, *spot, EDGE, only_empty=True)

    for i, (x, y, down) in enumerate(laid):
        for side in range(wide):
            dab(tones, *((x + side, y) if down else (x, y + side)), 3 if (i + side) % 3 == 0 else 2 if side == 0 else 1)

    return tones


def knot(tones, x, y):
    """A turn drawn tight on itself: five pixels wide, lit on its upper left."""
    for down, row in enumerate(('.000.', '03220', '02310', '01210', '.000.')):
        for across, mark in enumerate(row):
            if mark != '.':
                dab(tones, x + across, y + down, int(mark))

    return tones


def loose(tones, x, y, long, side=1):
    """An end left over: it swings out of the knot and hangs, frayed."""
    cord(tones, [(x, y), (x + 2 * side, y + long * 0.4), (x + side, y + long)], 1)
    dab(tones, x + side - 1, y + long + 1, 2)
    dab(tones, x + side + 1, y + long + 1, 1)

    return tones


def turns(tones, x, top, foot, count=3):
    """Round a bough: each turn lies a little slantwise, bowed as the bough is round, and the bark shows between them."""
    middle = (top + foot) / 2
    for i in range(count):
        left = x + i * 5 - (i == 1)
        cord(tones, [(left - 1, top + (0, -1, 1)[i % 3]), (left + 1, middle), (left, foot - (0, 1, 1)[i % 3])], 2)

    return tones


def roped(tones):
    return picture(ROPE[np.nan_to_num(tones).astype(int)], ~np.isnan(tones))
