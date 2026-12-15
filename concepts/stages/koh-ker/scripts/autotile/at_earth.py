"""The earth's odd pieces, so a deep yard of soil is not one wallpaper: a stone buried in it, a
root run through it, a darker seam of soil and a scatter of pebbles. Each stays inside its own cell
(nothing crosses a cell's side, so any neighbour meets it) and is drawn in the earth's own colours:
its outline, its lightest for a stone's lit top, its fill darkened for a seam.
"""
import random

import numpy as np

CELL = 16


def lightness(rgb):
    return rgb[..., :3].astype(np.float64) @ np.array([0.3, 0.55, 0.15])


def tones(fill):
    pixels = fill.reshape(-1, 4)[:, :3].astype(np.float64)
    order = np.argsort(lightness(pixels))

    return pixels[order[int(len(order) * 0.97)]], np.median(pixels, axis=0)


def stone(cell, chooser, outline, size):
    out = cell.copy()
    light, middle = tones(cell)
    grey = (light * 0.55 + np.array([150, 140, 125]) * 0.45)
    width, height = size
    left, top = chooser.randrange(2, CELL - width - 2), chooser.randrange(2, CELL - height - 2)
    for dy in range(height):
        for dx in range(width):
            reach = ((dx + 0.5 - width / 2) / (width / 2)) ** 2 + ((dy + 0.5 - height / 2) / (height / 2)) ** 2
            if reach > 1.0:
                continue

            edge = reach > 0.55
            colour = outline[:3] if edge and dy >= height / 2 else grey * (1.15 if dy < height / 3 else 0.9)
            out[top + dy, left + dx, :3] = np.clip(colour, 0, 255)

    return out


def root(cell, chooser, outline):
    out = cell.copy()
    light, _ = tones(cell)
    x, y = chooser.randrange(1, 4), chooser.randrange(4, 12)
    while x < CELL - 2:
        out[y, x, :3] = outline[:3]
        out[y - 1, x, :3] = np.clip(light * 0.85, 0, 255)
        x += 1
        y = int(np.clip(y + chooser.choice((-1, 0, 0, 1)), 3, CELL - 3))

    return out


def seam(cell, chooser):
    out = cell.copy().astype(np.float64)
    centre, half = chooser.randrange(5, 11), chooser.randrange(5, 7)
    for x in range(2, CELL - 2):
        thick = int(round(2.5 * (1 - ((x - CELL / 2) / (CELL / 2)) ** 2)))
        for y in range(centre - thick, centre + thick + 1):
            out[y, x, :3] *= 0.74 if abs(x - CELL / 2) < half else 0.86

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def pebbles(cell, chooser, outline):
    out = cell.copy()
    light, _ = tones(cell)
    for _ in range(4):
        x, y = chooser.randrange(2, CELL - 3), chooser.randrange(2, CELL - 3)
        out[y, x, :3] = np.clip(light * 1.05, 0, 255)
        out[y + 1, x, :3] = outline[:3]

    return out


def earth_odd(fills, outline, seed=29):
    chooser = random.Random(seed)

    def fill(i):
        return fills[i % len(fills)]

    return [
        stone(fill(0), chooser, outline, (7, 5)),
        stone(fill(1), chooser, outline, (5, 4)),
        root(fill(2), chooser, outline),
        pebbles(fill(3), chooser, outline),
        seam(fill(4), chooser),
        seam(fill(5), chooser),
        pebbles(fill(6), chooser, outline),
        root(stone(fill(7), chooser, outline, (6, 4)), chooser, outline),
    ]
