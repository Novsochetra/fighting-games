"""The wash pit's wheel, drawn by code so that it turns true: eight spokes and eight bamboo
buckets, full on the way up, tipping into the trough at the top, the water running out along it
and falling back to the pit. Six frames to an eighth of a turn, so it never jumps.
"""
import math

from bc_ec_lib import Brush

WIDE, TALL = 132, 92
HUB = (50, 45)
RADIUS = 38
FRAMES = 6


def at_angle(degrees, radius):
    turn = math.radians(degrees)

    return (round(HUB[0] + radius * math.cos(turn)), round(HUB[1] + radius * math.sin(turn)))


def stand_behind(brush):
    """Two braced legs from the axle to the pit's floor and the sill across them."""
    hub_x, hub_y = HUB
    for foot_x in (hub_x - 24, hub_x + 24):
        for step in range(TALL - 6 - hub_y):
            x = round(hub_x + (foot_x - hub_x) * step / (TALL - 6 - hub_y))
            brush.rect(x - 3, hub_y + step, x + 3, hub_y + step, 2)
            brush.dot(x - 3, hub_y + step, 4)
            brush.dot(x + 3, hub_y + step, 0)

    brush.timber(hub_x - 34, TALL - 7, hub_x + 34, TALL - 1, upright=False, base=2)


def paddles(brush, turn):
    """The float boards past the rim that the pit's water pushes."""
    for board in range(8):
        angle = turn + board * 45
        brush.line([at_angle(angle, RADIUS - 4), at_angle(angle, RADIUS + 4)], 0, 7)
        brush.line([at_angle(angle, RADIUS - 3), at_angle(angle, RADIUS + 3)], 3, 5)
        brush.line([at_angle(angle, RADIUS - 3), at_angle(angle, RADIUS + 3)], 5, 1)


def rim(brush, turn):
    """A thick rim of felloes and eight spokes, pinned where they meet; lit from the upper left."""
    for spoke in range(8):
        angle = turn + spoke * 45
        brush.line([HUB, at_angle(angle, RADIUS - 4)], 0, 6)
        brush.line([HUB, at_angle(angle, RADIUS - 4)], 3, 4)
        brush.line([at_angle(angle, 6), at_angle(angle, RADIUS - 8)], 4, 2)

    ring = ((RADIUS, 0), (RADIUS - 1, 4), (RADIUS - 2, 3), (RADIUS - 3, 3), (RADIUS - 4, 3),
            (RADIUS - 5, 2), (RADIUS - 6, 2), (RADIUS - 7, 0))
    for i in range(720):
        angle = i / 2
        lit = 150 < angle < 300
        for radius, tone in ring:
            x, y = at_angle(angle, radius)
            brush.dot(x, y, min(5, tone + 1) if lit and tone > 1 else tone)

    for spoke in range(8):
        x, y = at_angle(turn + spoke * 45 + 11, RADIUS - 4)
        brush.rect(x - 1, y - 1, x + 1, y + 1, 1)
        brush.dot(x - 1, y - 1, 5)


def hub_cap(brush, turn):
    x, y = HUB
    brush.oval([x - 8, y - 8, x + 8, y + 8], 0)
    brush.oval([x - 7, y - 7, x + 7, y + 7], 3)
    brush.oval([x - 6, y - 6, x + 3, y + 3], 4)
    brush.oval([x - 3, y - 3, x + 3, y + 3], 0)
    brush.oval([x - 2, y - 2, x + 2, y + 2], 2)
    for rivet in range(3):
        px, py = at_angle(turn + rivet * 120, 5)
        brush.dot(px, py, 5)


def bucket(bamboo, water, x, y, full, tipped):
    """A bamboo tube hung by its pin from the rim, upright unless it is pouring."""
    if tipped:
        bamboo.poly([(x - 2, y - 2), (x + 10, y + 1), (x + 8, y + 10), (x - 4, y + 6)], 0)
        bamboo.poly([(x - 1, y - 1), (x + 8, y + 2), (x + 7, y + 8), (x - 3, y + 5)], 4)
        bamboo.line([(x + 2, y), (x, y + 6)], 1)
        water.line([(x + 9, y + 5), (x + 12, y + 8), (x + 13, y + 16)], 4, 3)
        water.line([(x + 9, y + 5), (x + 12, y + 8), (x + 13, y + 16)], 5, 1)

        return

    bamboo.rect(x - 5, y + 1, x + 4, y + 13, 0)
    bamboo.rect(x - 4, y + 2, x + 3, y + 12, 4)
    bamboo.rect(x - 4, y + 2, x - 3, y + 12, 5)
    bamboo.rect(x + 2, y + 2, x + 3, y + 12, 2)
    for band in (4, 10):
        bamboo.rect(x - 4, y + band, x + 3, y + band, 1)

    bamboo.line([(x - 3, y + 1), (x, y - 1), (x + 2, y + 1)], 0)
    if full:
        water.rect(x - 4, y + 2, x + 3, y + 3, 3)
        water.rect(x - 3, y + 2, x - 1, y + 2, 5)


def buckets(bamboo, water, turn):
    for number in range(8):
        angle = (turn + number * 45 + 22.5) % 360
        x, y = at_angle(angle, RADIUS - 3)
        tipped = 260 <= angle < 305
        bucket(bamboo, water, x, y - 1, 95 < angle < 260, tipped)


def trough(brush):
    """The trough on its two posts, to take what the top bucket spills."""
    top = HUB[1] - 25
    for x in (96, 118):
        brush.timber(x, top + 6, x + 4, TALL - 1, base=2)

    brush.line([(100, top + 20), (118, top + 8)], 1, 2)
    brush.timber(66, top, 124, top + 7, upright=False, base=3)


def pouring(water, frame):
    """The water in the trough, the fall off its end and its foam on the pit."""
    top = HUB[1] - 25
    water.rect(68, top - 1, 123, top + 1, 2)
    water.rect(68, top - 1, 123, top - 1, 3)
    for x in range(70 + frame * 2, 118, 17):
        water.rect(x, top - 1, x + 4, top - 1, 5)

    water.rect(123, top + 1, 127, TALL - 4, 2)
    water.rect(124, top, 126, TALL - 4, 3)
    water.dot(123, top, 3)
    for y in range(top + 2, TALL - 4):
        for x, shift in ((124, 0), (125, 4), (126, 2)):
            beat = (y - frame * 3 + shift) % 11
            if beat < 3:
                water.dot(x, y, 5 if beat == 0 else 4)

    for i in range(9):
        x = 117 + (i * 5 + frame * 3) % 13
        y = TALL - 4 - (i + frame) % 4
        water.rect(x, y, x + 1, y + 1, 5 if i % 2 else 4)

    water.rect(117, TALL - 3, 131, TALL - 1, 3)
    water.rect(120 + frame, TALL - 3, 126 + frame % 3, TALL - 3, 5)


def wheel_frame(frame):
    wood = Brush(WIDE, TALL, 'timber', 3)
    bamboo = Brush(WIDE, TALL, 'rope')
    water = Brush(WIDE, TALL, 'water')
    turn = frame * 45 / FRAMES

    stand_behind(wood)
    trough(wood)
    paddles(wood, turn)
    rim(wood, turn)
    hub_cap(wood, turn)
    buckets(bamboo, water, turn)
    pouring(water, frame)

    picture = wood.image
    picture.alpha_composite(bamboo.image)
    picture.alpha_composite(water.image)

    return picture


def wheel_pieces():
    frames = [wheel_frame(frame) for frame in range(FRAMES)]

    return {'ya-wheel': {'frames': frames, 'period': 6}}
