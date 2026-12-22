"""Small things the raiders left on the Lion Terrace, and what the roots did to it: a coil of rope and a
crowbar lying on the flags, a flag heaved up by a root, a strip of cloth tied to the hoist's head, and
the shade a still thing casts on the flags. Each `dress/te-*.png`. What lies between the lions rests on the flags' lip and
shades it in short breaks only, so the walk line stays the brightest line of the floor.
"""
import math

import numpy as np

from sp_zone_terrace_growth import along, root, tuft
from sp_zone_terrace_stone import STONE, Paint, block
from sp_zone_terrace_timber import ROPE, SHADE

IRON = [(214, 222, 218), (116, 130, 140), (62, 78, 92)]
BRICK = [(226, 160, 114), (184, 112, 80), (112, 78, 76)]
CLOTH = [(214, 112, 72), (176, 78, 58), (238, 206, 160), (120, 56, 52)]


def shade_row(paint, start, end, row, alpha=120):
    for column in range(start, end):
        if not paint.solid(column, row):
            paint.put(column, row, SHADE, alpha)


def broken_shade(paint, runs, row):
    for start, end in runs:
        shade_row(paint, start, end, row)


# the turns of the coil from the flags up: (its left end, its right end, its top row)
TURNS = [(3, 23, 9), (4, 24, 6), (3, 21, 3)]
# the last loop, half slid off the top, and the end trailing away over the paving
LOOP = [(5, 3), (6, 1), (9, 0), (14, 0), (18, 1), (21, 3), (23, 6)]
TAIL = [(23, 10), (25, 11), (27, 10), (29, 11)]


def rope_coil():
    """a coil dropped on the flags, seen from the side: turn over turn, each round and lit along its top, its
    strands aslant, the last loop slumping off it"""
    paint = Paint(32, 13)
    for left, right, y in TURNS:
        for x in range(left, right):
            end = x in (left, right - 1)
            shaded = (x - left) / (right - left) > 0.74
            for row in range(3):
                strand = (x + row) % 4 == 0
                step = row + (shaded and row < 2) + (strand and row == 0)
                if not (end and row != 1):
                    paint.put(x, y + row, ROPE[min(2, step)])

    for x, y in along(LOOP):
        paint.put(x, y, ROPE[0 if (x + y) % 4 and x < 19 else 1])
        paint.put(x, y + 1, ROPE[1 if x < 19 else 2])
        if 6 < x < 20 and y < 2:
            paint.put(x, y + 2, ROPE[2])

    for x, y in along(TAIL):
        paint.put(x, y, ROPE[0 if x % 3 else 1])
        paint.put(x, y + 1, ROPE[2])

    broken_shade(paint, [(8, 13), (17, 22), (25, 27)], 12)

    return paint.values


# the bar's two arms round its bend, and the split claw past it
BAR = [((1, 11), (19, 3)), ((19, 3), (23, 3)), ((23, 3), (25, 5))]


def crowbar():
    """an iron bar left propped on a loose brick, one clean line aslant, its upper edge bright"""
    paint = Paint(30, 14)
    for row in range(4):
        for x in range(12, 20):
            tone = BRICK[0] if row == 0 else BRICK[2] if x > 17 or row == 3 else BRICK[1]
            paint.put(x, 9 + row, tone)

    for start, end in BAR:
        for x, y in along([start, end]):
            paint.put(x, y, IRON[0])
            paint.put(x, y + 1, IRON[1])
            paint.put(x, y + 2, IRON[2])

    for x, y, tone in ((0, 11, IRON[1]), (0, 12, IRON[2]), (25, 6, IRON[0]), (26, 7, IRON[1]), (24, 7, IRON[2])):
        paint.put(x, y, tone)

    broken_shade(paint, [(3, 5), (13, 18), (20, 22)], 13)

    return paint.values


def heaved_flag(seed=5, flip=False):
    """a flag lifted at one end by the root that came up under it, its socket dark"""
    rng = np.random.default_rng(seed)
    paint = Paint(24, 12)
    for column in range(18):
        lift = round(column * 4 / 17)
        for row in range(3):
            tone = STONE[0] if row == 0 else STONE[2] if row == 1 else STONE[5]
            paint.put(column + 2, 8 - lift + row, tone)

        for row in range(8 - lift + 3, 10):
            paint.put(column + 2, row, STONE[9] if row < 9 else STONE[7])

    root(paint, [(17, 10), (19, 7), (22, 9)], rng, thick=2)
    tuft(paint, 3, 9, rng, tall=3)

    return paint.values[:, ::-1] if flip else paint.values


def cloth(frame):
    """a krama tied to the hoist's head, its loose end lifting and dropping in the hot wind"""
    paint = Paint(14, 14)
    for row in range(13):
        wave = math.sin(row / 3.2 - frame * math.pi / 2) * (row / 6)
        x = 3 + round(wave + row * 0.25 * (frame % 2))
        for column in range(3):
            check = (row // 2 + column) % 2
            tone = CLOTH[2] if check and column == 0 else CLOTH[0] if column < 2 else CLOTH[1]
            paint.put(x + column, row, tone)

        paint.put(x + 3, row, CLOTH[3])

    for column in range(2, 7):
        paint.put(column, 0, ROPE[2])

    return paint.values


def shade(width):
    """the cool shade a thing standing in the noon sun lays on the flags at its foot"""
    paint = Paint(width + 4, 3)
    shade_row(paint, 0, width + 2, 1, 110)
    shade_row(paint, 3, width + 4, 2, 80)
    paint.values[0] = 0

    return paint.values


def stubs(seed=9):
    """what is left of a balustrade at the terrace's back: a low kerb and broken balusters"""
    rng = np.random.default_rng(seed)
    paint = Paint(44, 16)
    block(paint, 0, 11, 44, 5, STONE, rng, base=3)
    for x, tall in ((3, 10), (11, 6), (19, 11), (35, 4)):
        for row in range(tall):
            neck = row in (2, tall - 3) and tall > 6
            for column in range(1 if neck else 0, 5 if neck else 6):
                tone = STONE[1] if column <= 1 else STONE[6] if column >= 4 else STONE[3]
                paint.put(x + column, 11 - tall + row, tone)

        paint.put(x + 1, 11 - tall, STONE[0])

    return paint.values
