"""Bends a cut-out part of a lion on bones and puts it back on whole pixels.

Every painted pixel is split in FINE x FINE points, each point is carried by the bones near it (its
weights blend from one bone to the next, so a joint bends and never tears), and a pixel of the new
picture takes the colour that fills most of it, or none if less than half is covered. So a bent part
stays hard pixel art in the painting's own colours.
"""
import math

import numpy as np

from sp_lions_paint import CLEAR

FINE = 12
CELLS = 8
COLORS = CLEAR + 1
CELL = (256, 160)


def shift(dx, dy):
    return np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1.0]])


def turn(degrees, pivot, stretch=1.0):
    """Clockwise as seen, about a point; `stretch` grows it from there."""
    angle = math.radians(degrees)
    c, s = math.cos(angle) * stretch, math.sin(angle) * stretch
    x, y = pivot

    return np.array([[c, -s, x - c * x + s * y], [s, c, y - s * x - c * y], [0, 0, 1.0]])


def moved(matrix, point):
    x, y, _ = matrix @ np.array([*point, 1.0])

    return np.array([x, y])


def between(rest, now):
    """The turn and stretch that lay a bone from its two resting ends onto its two new ones."""
    old, new = (np.subtract(end, start) for start, end in (rest, now))
    unit = old / np.hypot(*old)
    length = np.hypot(*new) / np.hypot(*old)

    # it stretches along itself only: a leg never gets fatter
    along = np.eye(2) + (length - 1) * np.outer(unit, unit)
    angle = math.atan2(new[1], new[0]) - math.atan2(old[1], old[0])
    c, s = math.cos(angle), math.sin(angle)
    linear = np.array([[c, -s], [s, c]]) @ along

    matrix = np.eye(3)
    matrix[:2, :2] = linear
    matrix[:2, 2] = np.asarray(now[0]) - linear @ np.asarray(rest[0])

    return matrix


def smooth(value, start, end):
    t = np.clip((value - start) / (end - start), 0, 1)

    return t * t * (3 - 2 * t)


def points_of(part):
    rows, columns = np.nonzero(part != CLEAR)
    inside = (np.arange(FINE) + 0.5) / FINE
    x = (columns[:, None, None] + inside[None, None, :]).repeat(FINE, 1).ravel()
    y = (rows[:, None, None] + inside[None, :, None]).repeat(FINE, 2).ravel()

    return x, y, part[rows, columns].repeat(FINE * FINE)


def carried(x, y, bones):
    """`bones`: (matrix, weight of each point) pairs whose weights add up to one."""
    out_x, out_y = np.zeros_like(x), np.zeros_like(y)
    for matrix, weight in bones:
        out_x += weight * (matrix[0, 0] * x + matrix[0, 1] * y + matrix[0, 2])
        out_y += weight * (matrix[1, 0] * x + matrix[1, 1] * y + matrix[1, 2])

    return out_x, out_y


def onto_pixels(x, y, colors, size):
    width, height = size
    column, row = np.floor(x * CELLS).astype(int), np.floor(y * CELLS).astype(int)
    inside = (column >= 0) & (row >= 0) & (column < width * CELLS) & (row < height * CELLS)
    fine = np.full((height * CELLS, width * CELLS), CLEAR, np.uint8)
    fine[row[inside], column[inside]] = colors[inside]
    blocks = fine.reshape(height, CELLS, width, CELLS).transpose(0, 2, 1, 3).reshape(height * width, -1)

    counts = np.zeros((height * width, CLEAR), np.int32)
    touched = np.flatnonzero((blocks != CLEAR).any(1))
    cells = blocks[touched]
    keys = np.arange(len(touched))[:, None] * COLORS + cells
    tally = np.bincount(keys.ravel(), minlength=len(touched) * COLORS).reshape(-1, COLORS)
    counts[touched] = tally[:, :CLEAR]
    covered = counts.sum(1) * 2 >= CELLS * CELLS
    picture = np.where(covered, counts.argmax(1), CLEAR).astype(np.uint8)

    return picture.reshape(height, width)


def bent(part, bones_at, size=CELL):
    """The part drawn anew: `bones_at(x, y)` gives the bones and weights of the points."""
    x, y, colors = points_of(part)

    return onto_pixels(*carried(x, y, bones_at(x, y)), colors, size)


def laid_over(*pictures):
    out = np.full_like(pictures[0], CLEAR)
    for picture in pictures:
        out = np.where(picture == CLEAR, out, picture)

    return out
