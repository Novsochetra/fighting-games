"""Small hand tools for the court's drawn pieces: poles, ropes, lashings and boards laid pixel by
pixel on an RGBA array, lit from the left."""
import random

import numpy as np


def hexed(*colours):
    return [tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) for colour in colours]


# weathered timber, darkest first, its last two the low sun on it
TIMBER = hexed('#241a1e', '#33262a', '#46332f', '#5e4536', '#7c5a40', '#c08a4c', '#f2c878')
HEMP = hexed('#3a2822', '#5c4030', '#86603e', '#b08650', '#dcb46e')
CLOTH = hexed('#4a1c22', '#7a2a2c', '#a63e34', '#d0684a', '#f0a070')


def dot(pixels, x, y, colour, alpha=255):
    if 0 <= y < pixels.shape[0] and 0 <= x < pixels.shape[1]:
        pixels[y, x] = (*colour, alpha)


# a pole's tones behind its lit edge: with the light on it, and with the low sun behind it
LIT, BACKLIT = (4, 3, 1), (2, 2, 0)


def upright_pole(pixels, foot, top, wide=4, seed=1, body=LIT):
    """A pole from `foot` (x, y) up to `top` (x, y), steeper than it is long: its left edge in the
    sun, a few darker cracks of grain along it."""
    rng = random.Random(seed)
    (x0, y0), (x1, y1) = foot, top
    cracks = {rng.randrange(1, wide): (rng.randrange(y1, y0), rng.randint(5, 14)) for _ in range(3)}
    for y in range(y1, y0 + 1):
        x = round(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
        for i in range(wide):
            tone = (6 if (y + i) % 9 else 5) if i == 0 else body[0] if i == 1 else body[1] if i < wide - 1 else body[2]
            start, run = cracks.get(i, (-99, 0))
            if start <= y < start + run:
                tone = max(1, tone - 2)
            dot(pixels, x + i - wide // 2, y, TIMBER[tone])


def level_pole(pixels, left, right, y, thick=3, tones=(5, 3, 1)):
    """A pole lying across, its top lit."""
    for x in range(left, right):
        for row in range(thick):
            dot(pixels, x, y + row, TIMBER[tones[min(row, len(tones) - 1)]])

    for x in (left, right - 1):
        for row in range(thick):
            dot(pixels, x, y + row, TIMBER[2 if x == left else 0])


def lashing(pixels, x, y, wide=6, tall=5, dim=0):
    """Turns of rope round a joint, slanting, the upper turns lit; `dim` tones darker but for its left."""
    for row in range(tall):
        for i in range(wide):
            turn = (i + row) % 3
            tone = 4 if turn == 0 and row < tall - 1 else 2 if turn == 1 else 1
            dot(pixels, x - wide // 2 + i, y - tall // 2 + row, HEMP[max(0, tone - (dim if i else 0))])


def rope(pixels, start, end, sag=0, dim=0):
    """A rope from `start` to `end`, sagging by `sag` in its middle, one pixel thick with a lit side."""
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0)) * 2 + 1
    last = None
    for step in range(steps + 1):
        share = step / steps
        x = round(x0 + (x1 - x0) * share)
        y = round(y0 + (y1 - y0) * share + sag * 4 * share * (1 - share))
        if (x, y) == last:
            continue
        dot(pixels, x, y, HEMP[3 if (x + y) % 4 else 2])
        dot(pixels, x + 1, y, HEMP[1 - min(dim, 1)])
        last = (x, y)


def boards(pixels, left, right, y, seed=3):
    """Planks lashed on a pole, the sun behind them: uneven ends, a lit top, joints, a dark underside."""
    rng = random.Random(seed)
    x = left
    while x < right:
        wide = min(rng.randint(7, 12), right - x)
        drop = 1 if rng.random() < 0.2 else 0
        for i in range(wide):
            for row in range(4):
                tone = (6 if i < wide - 1 else 4) if row == 0 else 3 if row == 1 else 2 if row == 2 else 0
                dot(pixels, x + i, y + row + drop, TIMBER[tone])
        for row in range(1, 4):
            dot(pixels, x + wide - 1, y + row + drop, TIMBER[0])
        x += wide


def flutter(pixels, knot, frame, tones=CLOTH):
    """A strip of faded cloth tied at `knot`, blown out to the right, its tail lifting and falling."""
    x0, y0 = knot
    lift = (0, -1, -2, -1)[frame % 4]
    length = (15, 16, 14, 15)[frame % 4]
    for i in range(length):
        share = i / length
        y = round(y0 + share * 4 + lift * share ** 2 + np.sin(i * 0.8 + frame * 1.6) * share * 1.4)
        tall = 3 if share < 0.7 else 2
        for row in range(tall):
            tone = 4 if row == 0 and share < 0.4 else 3 if row == 0 else 2 if row == 1 else 1
            if i == length - 1 and row:
                continue
            dot(pixels, x0 + i, y + row, tones[tone])
