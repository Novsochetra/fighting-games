"""Turning a wall of brick with every pixel kept: three slides of whole rows and columns make a turn, so no
brick is doubled, lost or blurred, which a sampled turn cannot promise."""
import math

import numpy as np


def slid(x, y, angle):
    """where the points (x, y) go, `angle` degrees clockwise about 0, 0"""
    half, whole = math.tan(math.radians(angle) / 2), math.sin(math.radians(angle))
    x = x - np.rint(half * y).astype(int)
    y = y + np.rint(whole * x).astype(int)

    return x - np.rint(half * y).astype(int), y


def turned(canvas, wall, angle, at):
    """a standing wall laid on `canvas` turned about the lower right corner of its foot, which lands on `at`"""
    height, width = wall.shape[:2]
    ys, xs = np.nonzero(wall[..., 3] > 0)
    x, y = xs - (width - 1), ys - (height - 1)
    if angle > 45:
        x, y, angle = -y, x, angle - 90

    x, y = slid(x, y, angle)
    column, row = x + round(at[0]), y + round(at[1])
    inside = (column >= 0) & (row >= 0) & (column < canvas.shape[1]) & (row < canvas.shape[0])
    canvas[row[inside], column[inside]] = wall[ys[inside], xs[inside]]

    return canvas
