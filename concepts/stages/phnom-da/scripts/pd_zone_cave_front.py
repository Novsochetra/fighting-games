"""The Cave's nearest layer, 1.2: broken rock and spires in the water at the screen's foot, no two alike,
one tall stalagmite before the great chamber's door, and stalactites let down from the screen's top
where nobody fights: over the arch and by the last wall. None hang over the landing: on the fall this
layer comes up after the roof, and their cut tops would show."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_matter import noise, paint, ramp
from pd_zone_cave_rock import line, ragged, rock

SIZE = (1320, 216)
GLOOM = ramp('#15141c', '#1d1c26', '#282833', '#363743', '#474a57', '#5e636f')
# a rock's top as (column, row), then its spires as (column, tall, half its width)
LOW = [([(52, 218), (66, 211), (92, 208), (110, 212), (122, 218)], [(98, 12, 3.6)]),
       ([(300, 218), (322, 212), (350, 214), (372, 218)], []),
       ([(430, 218), (442, 207), (462, 203), (480, 208), (490, 218)], [(456, 15, 4), (470, 9, 3)]),
       # before the cell and the squeeze: all of it under row 190, clear of whoever fights there
       ([(538, 218), (552, 211), (571, 206), (589, 209), (604, 218)], [(564, 20, 4.6), (577, 13, 3.8), (590, 8, 3)]),
       ([(714, 218), (727, 210), (746, 207), (763, 211), (778, 218)], [(736, 12, 3.6), (749, 19, 4.8)]),
       ([(806, 218), (822, 206), (842, 200), (858, 203), (880, 211), (906, 218)], [(842, 38, 7.5), (858, 19, 5), (828, 12, 4)]),
       ([(1086, 218), (1104, 212), (1130, 214), (1142, 218)], [(1112, 8, 3)]),
       ([(1238, 218), (1256, 209), (1280, 205), (1320, 202)], [(1272, 16, 4), (1300, 26, 6)])]
# what hangs from the top: its underside as (column, row), then its stalactites
HIGH = [([(388, -2), (402, 6), (424, 9), (446, 5), (462, -2)], [(404, 19, 3.6), (418, 38, 6), (431, 24, 4), (444, 12, 3)]),
        ([(1268, -2), (1282, 6), (1300, 12), (1319, 16)], [(1284, 15, 3.4), (1298, 27, 4.6), (1312, 44, 6.5)])]


def cone(size, spot, random):
    """One spire as a shadow: a blunt tip, sides that swell and draw in unevenly, a little lean, a cold
    light down its left."""
    middle, tall, half = spot
    shape = np.full((tall, size), np.nan)
    lean, swell = random.uniform(-0.09, 0.09), noise((max(tall, 24), 8), (9, 8), random.integers(1, 999))[0]
    for up in range(tall):
        share = up / tall
        wide = half * (1 - share) ** 0.72 * (1 + swell[up] * 0.2) + 0.7
        x = middle + lean * up
        for column in range(int(np.floor(x - wide)), int(np.ceil(x + wide)) + 1):
            across = (column + 0.5 - x) / wide
            if abs(across) <= 1 and 0 <= column < size:
                shape[tall - 1 - up, column] = 1.5 - across * 1.5 + swell[up] * 0.5 + 1.3 * (across < -0.72)

    return shape


def spiked(tones, cones, foot, random, hung=False):
    for column, tall, half in cones:
        shape = cone(SIZE[0], (column, tall, half), random)
        shape = shape[::-1] if hung else shape
        first = 0 if hung else min(int(foot[column]) + 4, SIZE[1]) - tall
        there = ~np.isnan(shape)
        tones[first:first + tall][there] = shape[there]


def bodies(tones, groups, random, hung=False):
    """Each group's own rock behind its spires, darkest where it leaves the screen."""
    out = np.zeros((SIZE[1], SIZE[0], 4))
    columns = np.arange(SIZE[0])
    for points, cones in groups:
        inside = (columns >= points[0][0]) & (columns <= points[-1][0])
        level = ragged(line(SIZE[0], points), points[0][0] + 7, 1.6, 8)
        tops = np.where(inside & ~hung, level, SIZE[1] + 9) if not hung else np.zeros(SIZE[0], int)
        feet = np.where(inside, level, 0) if hung else np.full(SIZE[0], SIZE[1])
        body, solid = rock(SIZE, tops, feet, (GLOOM, GLOOM), 51 + abs(points[0][0]), (17, 9), -0.7)
        out[solid] = body.astype(float)[solid]
        spiked(tones, cones, level, random, hung)

    return out


def front():
    random = np.random.default_rng(8)
    pixels = np.zeros((SIZE[1], SIZE[0], 4))
    for groups, hung in ((LOW, False), (HIGH, True)):
        tones = np.full((SIZE[1], SIZE[0]), np.nan)
        body = bodies(tones, groups, random, hung)
        shapes = paint(np.clip(tones, 0, 4.4), GLOOM).astype(float)
        for layer in (shapes, body) if not hung else (body, shapes):
            there = layer[..., 3] > 0
            pixels[there] = layer[there]

    return picture_of(pixels)
