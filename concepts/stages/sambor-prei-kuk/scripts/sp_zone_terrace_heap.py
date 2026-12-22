"""Loose bricks let down one on another (sp_zone_terrace_rubble.py), each turned its own way and lit
by it, and the shade a heap has on its side away from the sun."""
import math

import numpy as np

# the lumps' own shade, brick still under the teal of it, from where each of its two steps begins
STEPS = ((0.86, (0.4, 0.55, 0.68)), (0.6, (0.7, 0.68, 0.7)))


def loose(spot, sun):
    """a loose brick's pixels about its own middle: {(column, row): 0 lit, 1 its own clay, 2 in shade}"""
    _, long, thick, degrees = spot
    turn = math.radians(degrees)
    cos, sin = math.cos(turn), math.sin(turn)
    reach = range(-long, long + 1)
    pixels = {}
    for row in reach:
        for column in reach:
            x, y = column + 0.25, row + 0.25
            u, v = (x * cos + y * sin) / (long / 2), (-x * sin + y * cos) / (thick / 2)
            if max(abs(u), abs(v)) <= 1:
                pixels[column, row] = face((u, v), (long, thick), (cos, sin), sun)

    return pixels


def face(spot, size, turn, sun):
    """which way the nearest side of a brick looks: up and toward the sun (1 on the left, -1 on the right of a
    picture the game turns round) is lit, down and away from it in shade"""
    (u, v), (long, thick), (cos, sin) = spot, size, turn
    ends, sides = abs(u) - (1 - 2 / long), abs(v) - (1 - 2 / thick)
    if max(ends, sides) < 0:
        return 1

    away = math.copysign(1, u if ends > sides else v)
    out = (away * cos, away * sin) if ends > sides else (-away * sin, away * cos)
    facing = out[0] * 0.5 * sun + out[1] * 0.85

    return 0 if facing < -0.2 else 2 if facing > 0.2 else 1


class Heap:
    """bricks let down one on another: `tops` is how high it stands at each column over the flags, `ground` how high
    they lie there themselves"""

    def __init__(self, out, flat, ground, sun=1):
        self.out, self.flat, self.sun = out, flat, sun
        self.ground, self.tops = ground, ground.copy()

    def drop(self, spot, tones):
        pixels = {(x + spot[0], y): tone for (x, y), tone in loose(spot, self.sun).items() if 0 <= x + spot[0] < len(self.tops)}
        under = {}
        for x, y in pixels:
            under[x] = max(under.get(x, y), y)

        # it comes down until some column of it rests on what lies there, and settles one into it
        row = self.flat - max(self.tops[x] + y for x, y in under.items()) + (1 if any(self.tops[x] > self.ground[x] for x in under) else 0)
        for (x, y), tone in pixels.items():
            if 0 <= row + y <= self.flat - self.ground[x]:
                self.out[row + y, x] = (*tones[tone], 255)
                self.tops[x] = max(self.tops[x], self.flat - row - y + 1)


def shaded(out, box):
    """the lumps' side away from the sun, in two whole steps of teal down to their lower corner, brick by brick"""
    left, right, top, bottom = box
    for y in range(top, bottom):
        for x in range(left, right):
            away = (x // 3 * 3 - left) / (right - left) * 0.62 + (y // 2 * 2 - top) / (bottom - top) * 0.5
            step = next((tone for over, tone in STEPS if away > over), None)
            if out[y, x, 3] and step:
                out[y, x, :3] = np.rint(out[y, x, :3] * step)
