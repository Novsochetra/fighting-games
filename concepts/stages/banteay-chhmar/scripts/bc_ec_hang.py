"""What hangs: fig root curtains, moss beards, the creeper, a rope with its hook and a bronze
lamp on a chain. Each hangs by its top row; the shorter ones (`name-40` and so on) are taken
where the roof is low.
"""
import math

from bc_art import boxed, painting
from bc_ec_lib import MISSION, Brush, blank, flame, small


def strand(brush, x, length, width, seed_phase):
    """One root hanging from the top row, thinning and wandering as it falls."""
    points = []
    for y in range(0, length, 3):
        sway = math.sin(y / 11 + seed_phase) * min(3.0, y / 14)
        points.append((round(x + sway), y))

    for number, (start, end) in enumerate(zip(points, points[1:])):
        thick = max(1, round(width * (1 - number / len(points))))
        brush.line([start, end], 0, thick + 2)
        brush.line([start, end], 3, thick)
        if thick > 1:
            brush.line([(start[0] - thick // 2 + 1, start[1]), (end[0] - thick // 2 + 1, end[1])], 4)

    return points


def curtain(length, seed=5):
    brush = Brush(40, length, 'root', seed)
    moss = Brush(40, length, 'moss', seed)
    for number, x in enumerate((6, 11, 17, 23, 28, 34, 14, 26)):
        reach = length if number == 3 else brush.dice.randint(length * 2 // 5, length - 3)
        points = strand(brush, x, reach, 5 if number % 3 == 0 else 3, number * 1.9)
        for px, py in points[2::4]:
            brush.line([(px, py), (px + brush.dice.choice((-3, 3)), py + 4)], 2)

    for x in range(2, 37, 4):
        deep = moss.dice.randint(2, 6)
        moss.oval([x - 1, -3, x + 5, deep], 1)
        moss.oval([x - 1, -3, x + 3, deep - 2], 3)
        moss.dot(x + 1, max(0, deep - 4), 4)

    brush.image.alpha_composite(moss.image)

    return brush.image


def beard(length, seed=8):
    brush = Brush(22, length, 'moss', seed)
    for x in range(1, 21):
        middle = 1 - abs(x - 10.5) / 11
        fall = max(2, round(length * middle * brush.dice.uniform(0.45, 1.0)))
        brush.rect(x, 0, x, fall - 1, 2 if x % 3 else 1)
        brush.rect(x, 0, x, fall // 3, 3)
        brush.dot(x, fall - 1, 4 if x % 2 else 0)

    for x in (4, 9, 14):
        brush.dot(x, 2, 5)

    return brush.image


def hook_rope(length):
    brush = Brush(11, length, 'rope', 3)
    brush.rope([(5, 0), (5, length - 13)], 2)
    brush.rect(3, length - 15, 7, length - 12, 0)
    brush.rect(4, length - 14, 6, length - 13, 4)

    iron = Brush(11, length, 'bronze', 3)
    foot = length - 1
    bend = [(5, foot - 11), (5, foot - 4), (7, foot - 1), (9, foot - 3), (9, foot - 6)]
    iron.line(bend, 0, 3)
    iron.line(bend, 3, 1)
    iron.dot(5, foot - 9, 5)
    brush.image.alpha_composite(iron.image)

    return brush.image


def chain_lamp(length, frame):
    """A bronze bowl on three short chains under one long one, its flame alight."""
    brush = Brush(21, length, 'bronze', 2)
    rim = length - 9
    for y in range(0, rim - 14, 4):
        brush.rect(9, y, 11, y + 2, 0)
        brush.rect(10, y + 1, 10, y + 1, 5)
        brush.dot(10, y + 3, 4)

    ring = rim - 15
    brush.oval([8, ring - 1, 12, ring + 3], 0)
    for x in (2, 18):
        brush.line([(10, ring + 2), (x, rim)], 3)

    brush.poly([(1, rim), (19, rim), (15, rim + 5), (12, rim + 7), (8, rim + 7), (5, rim + 5)], 0)
    brush.poly([(3, rim + 1), (17, rim + 1), (14, rim + 4), (11, rim + 6), (9, rim + 6), (6, rim + 4)], 3)
    brush.line([(3, rim + 1), (13, rim + 1)], 5)
    brush.line([(5, rim + 3), (10, rim + 5)], 4)
    brush.rect(9, rim + 8, 11, length - 1, 0)

    fire = flame(frame, False)
    picture = brush.image
    picture.alpha_composite(fire, (10 - fire.width // 2, rim - fire.height + 1))

    return picture


def creeper():
    cut = painting(str(MISSION / 'chatgpt' / 'front-plants.png')).crop((480, 0, 537, 118))

    return max(boxed(cut), key=lambda item: item[1].width * item[1].height)[1]


def shortened(picture, length):
    """The creeper's lower `length` rows under its own head of leaves."""
    head = 12
    canvas = blank(picture.width, length)
    canvas.alpha_composite(picture.crop((0, picture.height - (length - head), picture.width, picture.height)),
                           (0, head))
    canvas.alpha_composite(picture.crop((0, 0, picture.width, head)))

    return canvas


def variants(name, lengths, draw, **extra):
    """`name` at its longest, and `name-N` for each shorter length."""
    longest = max(lengths)

    return {name if length == longest else f'{name}-{length}': {**draw(length), **extra}
            for length in lengths}


def lamp_look(length):
    frames = [chain_lamp(length, frame) for frame in range(4)]

    return {'frames': frames, 'period': 7, 'lit': [[10, length - 14]]}


def hang_pieces():
    vine = small(creeper(), 0.999, 16)

    return {
        **variants('he-curtain', (88, 60, 36), lambda length: {'frames': [curtain(length)]}),
        **variants('he-curtain-thin', (72, 48), lambda length: {'frames': [curtain(length, 19)]}),
        **variants('ec-beard', (30, 18), lambda length: {'frames': [beard(length)]}),
        **variants('ec-creeper', (vine.height, 64, 40),
                   lambda length: {'frames': [vine if length == vine.height else shortened(vine, length)]}),
        **variants('ya-hook', (96, 64, 40), lambda length: {'frames': [hook_rope(length)]}),
        **variants('ec-chain-lamp', (72, 52, 36), lamp_look),
    }
