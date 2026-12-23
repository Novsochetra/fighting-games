"""New timber, piece by piece: baulks laid level, posts, braces, square ends and rope. Every piece is lit along its
upper or left edge and dark along the other, grain runs along it, and it throws a hard shade on what lies behind;
no piece has a line round it."""
from dataclasses import dataclass

import numpy as np

from bm_kit_matter import noise

HONEY, GREY = 0, 1


@dataclass
class Frame:
    """The tones of the timber, which wood each pixel is, and the rope over it, all as large as the picture."""
    tones: np.ndarray
    wood: np.ndarray
    rope: np.ndarray
    grain: np.ndarray
    upright: np.ndarray
    random: np.random.Generator


def frame_of(size, seed):
    width, height = size
    blank = lambda: np.full((height, width), np.nan)

    return Frame(
        blank(), np.zeros((height, width), int), blank(), noise((width, height), (17, 1.6), seed),
        noise((height, width), (17, 1.6), seed + 1).T, np.random.default_rng(seed),
    )


def put(frame, rows, columns, tones, wood=HONEY):
    height, width = frame.tones.shape
    inside = (rows >= 0) & (rows < height)
    spot = rows[inside], columns[inside] % width
    frame.tones[spot], frame.wood[spot] = tones[inside], wood


def shade(frame, box, deep=2, much=1.1):
    """The hard shade a piece throws to its lower right."""
    left, top, wide, tall = box
    height, width = frame.tones.shape
    rows = np.arange(max(0, top + 1), min(height, top + tall + deep))
    columns = np.arange(left + 1, left + wide + deep - 1) % width
    frame.tones[np.ix_(rows, columns)] = np.maximum(frame.tones[np.ix_(rows, columns)] - much, 0)


def baulk(frame, box, tone=3, wood=HONEY, ends=''):
    """A squared log lying level, `ends` the sides where one sees it cut."""
    left, top, wide, tall = box
    shade(frame, box)
    y, x = np.mgrid[0:tall, 0:wide]
    grain = frame.grain[(y + top) % len(frame.grain), (x + left) % frame.grain.shape[1]]
    out = tone + np.where(grain > 0.55, 0.7, 0) - np.where(grain < -0.5, 0.9, 0)
    out = np.where(y == 0, tone + 1.5, np.where((y == 1) & (tall > 5), tone + 0.7, out))
    out = np.where(y >= tall - 2, tone - 1.1, out)
    out = np.where(y == tall - 1, max(0.4, tone - 2.3), out)
    if 'l' in ends:
        out[1:-1, 0] = tone + 1
        out[0, 0] = tone

    if 'r' in ends:
        out[1:, -1] = tone - 1.8
        out[1:-1, -2] = tone - 0.7

    put(frame, y + top, x + left, out, wood)


def split(frame, spot, long):
    """A shake in the wood: a dark thread along the grain with a light lip under it."""
    x, y = spot
    for i in range(long):
        row = y + (i * 2 // long)
        put(frame, np.array([row, row + 1]), np.array([x + i, x + i]), np.array([0.9, 4.0]))


def post(frame, box, tone=3.5, wood=HONEY):
    """An upright log, squared, its left arris in the light and its right side turned away."""
    left, top, wide, tall = box
    shade(frame, box, 3)
    y, x = np.mgrid[0:tall, 0:wide]
    grain = frame.upright[(y + top) % len(frame.upright), (x + left) % frame.upright.shape[1]]
    out = tone + np.where(grain > 0.5, 0.6, 0) - np.where(grain < -0.5, 0.8, 0)
    out = np.where(x < 2, tone + 1.4 - (x == 1) * 0.5, out)
    turned = x >= wide - max(2, round(wide * 0.28))
    out = np.where(turned, tone - 1.4 - (x == wide - 1) * 0.7, out)
    out = np.where(y == 0, np.where(turned, out, tone + 1.8), out)
    put(frame, y + top, x + left, out, wood)


def brace(frame, start, stop, thick=6, tone=3.3):
    """A slanting timber from one joint to another, drawn along its own length in whole pixels."""
    (x, y), (to_x, to_y) = start, stop
    steps = max(abs(to_x - x), abs(to_y - y))
    high = round(thick * np.hypot(to_x - x, to_y - y) / max(1, abs(to_x - x)))
    for i in range(steps + 1):
        share = i / steps
        column, row = round(x + (to_x - x) * share), round(y + (to_y - y) * share)
        rows = row - high // 2 + np.arange(high)
        across = np.linspace(0, 1, high)
        tones = np.select([across < 0.13, across > 0.86, across > 0.62], [tone + 1.5, tone - 2, tone - 0.9], tone)
        tones = tones - (0.7 if (i // 7) % 3 == 1 else 0) * ((across > 0.3) & (across < 0.5))
        under = np.arange(rows[-1] + 1, rows[-1] + 4)
        under = under[(under >= 0) & (under < len(frame.tones))]
        frame.tones[under, column % frame.tones.shape[1]] -= 1
        put(frame, rows, np.full(high, column), tones)


def lashing(frame, box):
    """Rope round a joint: four or five turns side by side, not quite level, and the loose end."""
    left, top, wide, tall = box
    height, width = frame.tones.shape
    for i in range(tall):
        for j in range(-1, wide + 1):
            row, column = top + i + round((j - wide / 2) * 0.12), (left + j) % width
            if row < height:
                rounded = 1.1 * (j < 2) - 1.2 * (j > wide - 3)
                frame.rope[row, column] = (3.4 if i % 2 == 0 else 1.5) + rounded * 0.8

    for i in range(6):
        if top + tall + i < height:
            frame.rope[top + tall + i, (left + wide - 3 + i // 3) % width] = 3.4 - i * 0.3
