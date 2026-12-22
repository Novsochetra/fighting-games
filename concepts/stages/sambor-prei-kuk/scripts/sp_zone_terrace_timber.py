"""The raiders' shore on the Lion Terrace (`topples/sp-terrace-shore.png`, and `-left` for the pier that falls left):
one trunk of dry wood with the grain and knots of the hoist's own posts, its edge to the sun pale, its head let into
the pier's flank, a rope lashing and a wedge driven under its foot; standing, tipping away, and down on the flags.
Frames 72 x 64, the foot at (28, 60) in each, as the shared shore's (sambor-prei-kuk-topples.js).
"""
import math

import numpy as np

from sp_zone_terrace_stone import STONE, Paint

FRAME, FOOT = (72, 64), (28, 60)
# the wood from its sunlit edge through its brown to the teal of its cracks, and its outline to the sun and away
WOOD = [(242, 222, 176), (204, 174, 132), (170, 138, 104), (136, 108, 84), (102, 88, 78), (70, 78, 80), (50, 58, 66)]
RIM, EDGE = (112, 78, 62), (40, 46, 54)
GRAIN_ENDS = [(250, 232, 188), (214, 184, 138)]
ROPE = [(220, 176, 104), (176, 128, 74), (96, 64, 52)]
SHADE = (24, 46, 58)
LENGTH, WIDE = 51, 6
# its angle from upright in each frame: leaning on the pier, going over, down
ANGLES = (-17, 38, 88)
# each column's own tone from the sunlit side, then the grain in it: runs along it, (from, to, how much darker)
FACE = (0, 1, 2, 2, 3, 4)
GRAIN = [
    [(5, 9, 1), (20, 23, 1), (33, 40, 1)],
    [(2, 7, 1), (12, 21, -1), (27, 31, 2), (43, 50, 1)],
    [(8, 19, 1), (24, 30, -1), (36, 42, 2)],
    [(1, 5, -1), (14, 26, 2), (31, 35, -1), (40, 47, 1)],
    [(6, 12, 2), (18, 24, -1), (29, 41, 1), (46, 49, -1)],
    [(3, 10, 1), (16, 20, -1), (26, 34, 1), (43, 47, -1)],
]
# knots: how far up, which column; and where the bark stands a pixel proud or is worn off, on the side it says
KNOTS = [(34, 2), (12, 3)]
PROUD, WORN = [(8, 14, 0), (30, 37, 1), (40, 43, 0)], [(22, 26, 0), (45, 48, 1)]


def tone_at(u, v):
    """the wood at `u` up it and `v` across it from its sunlit side"""
    for up, column in KNOTS:
        du, dv = u - up, v - column
        if abs(du) <= 1 and dv in (0, 1):
            return 6 if du < 1 else 4

        if du == 2 and dv in (0, 1) or abs(du) <= 1 and dv == -1:
            return 1

    return FACE[v] + sum(darker for start, end, darker in GRAIN[v] if start <= u < end)


def sides_at(u):
    """how many pixels its outline stands out (or in) on its sunlit side and on the other"""
    out = [0, 0]
    for spans, by in ((PROUD, 1), (WORN, -1)):
        for start, end, side in spans:
            out[side] += by if start <= u < end else 0

    return out


def timber(paint, foot, angle, length, turned=False):
    """the trunk turned about its foot, sampled pixel by pixel so it stays on the grid; `turned` puts the sun on its
    other side, for the strip the game draws in a mirror"""
    turn = math.radians(angle)
    along, across = (math.sin(turn), -math.cos(turn)), (math.cos(turn), math.sin(turn))
    reach = length + WIDE
    for y in range(foot[1] - reach, foot[1] + WIDE):
        for x in range(foot[0] - reach, foot[0] + reach):
            dx, dy = x + 0.5 - foot[0], y + 0.5 - foot[1]
            u = math.floor(dx * along[0] + dy * along[1])
            v = math.floor(dx * across[0] + dy * across[1] + WIDE / 2)
            v = WIDE - 1 - v if turned else v
            lit, dark = sides_at(u)
            if not (0 <= u <= length and -1 - lit <= v <= WIDE + dark):
                continue

            if v == -1 - lit or u == length:
                paint.put(x, y, RIM)
            elif v == WIDE + dark:
                paint.put(x, y, EDGE)
            elif u >= length - 2:
                paint.put(x, y, GRAIN_ENDS[0 if v < 4 else 1])
            else:
                paint.put(x, y, WOOD[min(6, max(0, tone_at(u, min(WIDE - 1, max(0, v)))))])

    return along, across


def lash(paint, foot, turned_to, at, sun=1):
    """turns of rope round it, aslant, their shade under them"""
    along, across = turned_to
    for i in range(4):
        for v in range(-1, WIDE + 1):
            slant = i + (v if sun > 0 else WIDE - 1 - v) * 0.3
            x = foot[0] + along[0] * (at + slant) + across[0] * (v - WIDE / 2 + 0.5)
            y = foot[1] + along[1] * (at + slant) + across[1] * (v - WIDE / 2 + 0.5)
            shaded = v >= WIDE - 1 if sun > 0 else v <= 0
            paint.put(math.floor(x), math.floor(y), ROPE[2] if i == 0 else ROPE[1] if shaded or i == 2 else ROPE[0])


def wedge(paint, x, y):
    """a wedge of stone driven under the foot, on the side away from the pier"""
    for row, (start, end) in enumerate(((0, 2), (-1, 3), (-1, 4))):
        for column in range(start, end):
            paint.put(x + column, y - 2 + row, STONE[1] if row == 0 or column == start else STONE[4])

    for column in range(-1, 5):
        paint.put(x + column, y + 1, SHADE, 120)


def frame(angle, left=False):
    paint = Paint(*FRAME)
    for column in range(FOOT[0] - 4, FOOT[0] + 8):
        paint.put(column, FOOT[1] + 1, SHADE, 120)

    down = angle > 80
    # one that leans the other way has its sun on the other side, till it goes over and lies with its top to it
    turned = left and angle < 0
    foot = (FOOT[0], FOOT[1] - 2 * down)
    spot = timber(paint, foot, angle, 42 if down else LENGTH, turned)
    lash(paint, foot, spot, 15, -1 if turned else 1)
    if angle < 0:
        wedge(paint, FOOT[0] + 1, FOOT[1])
        lash(paint, foot, spot, LENGTH - 9, -1 if turned else 1)

    return paint.values


def shore_strip(left=False):
    return np.concatenate([frame(angle, left) for angle in ANGLES], axis=1)
