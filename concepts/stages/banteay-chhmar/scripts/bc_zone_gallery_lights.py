"""The small lights of the Carved Gallery (`zg-`): the villagers' vigil under the many-armed panel, in
rows of candles with marigolds between them, the oil lamps in the plinth's niches, and the raiders'
lantern on its hook.
"""
from bc_ec_common import fire_piece, painted, stillness
from bc_ec_lib import Brush, blank, put


def marigolds(canvas, x, foot, count, seed):
    """A low heap of orange heads, no two in one line."""
    brush = Brush(canvas.width, canvas.height, 'leaf', seed)
    for i in range(count):
        left, up = x + i * 3 + brush.dice.randint(0, 1), brush.dice.choice((0, 0, 2))
        brush.rect(left, foot - 3 - up, left + 3, foot - 1 - up, 2)
        brush.rect(left, foot - 3 - up, left + 2, foot - 3 - up, 4)
        brush.dot(left + 1, foot - 2 - up, 5)

    put(canvas, brush.image, 0, 0)


def wax(brush, x, tall, foot):
    """One candle two or three wide, its melted lip lit from the left."""
    wide = 2 if tall < 9 else 3
    brush.rect(x, foot - tall, x + wide - 1, foot - 1, 4)
    brush.rect(x, foot - tall, x, foot - 1, 5)
    brush.rect(x + wide - 1, foot - tall + 1, x + wide - 1, foot - 1, 3)
    brush.rect(x - 1, foot - 1, x + wide, foot - 1, 2)

    return x + wide // 2, foot - tall - 1


def vigil(width, heights, flowers, seed):
    """A sill's lights, `heights` of candles set unevenly along it; its first and last wick give light."""
    canvas = blank(width, 22)
    for x, count in flowers:
        marigolds(canvas, x, 22, count, seed + x)

    brush = Brush(width, 22, 'cloth', seed)
    step = (width - 8) / max(1, len(heights) - 1)
    wicks = [wax(brush, 3 + round(i * step + brush.dice.choice((-1, 0, 1))), tall, 22)
             for i, tall in enumerate(heights)]
    put(canvas, brush.image, 0, 0)
    look = fire_piece(canvas, wicks, period=8)
    look['lit'] = middle_of(look)

    return look


def middle_of(look):
    height = look['frames'][0].height

    return [[look['frames'][0].width // 2, height - 12]]


def oil_lamp():
    """A clay saucer with its one flame."""
    brush = Brush(9, 5, 'bronze', 3)
    brush.rect(0, 0, 8, 1, 0)
    brush.rect(1, 1, 7, 1, 4)
    brush.rect(1, 2, 7, 3, 3)
    brush.rect(3, 4, 5, 4, 2)

    return fire_piece(brush.image, [(6, 0)], period=8)


def tin(frame):
    """The raiders' tin lantern: its glass is the light."""
    iron = Brush(13, 21, 'timber', 2)
    iron.rect(3, 1, 9, 2, 0)
    iron.rect(4, 0, 8, 0, 2)
    iron.rect(1, 3, 11, 4, 2)
    iron.rect(1, 3, 10, 3, 3)
    iron.rect(2, 5, 10, 16, 0)
    iron.rect(1, 17, 11, 19, 2)
    iron.rect(1, 17, 10, 17, 3)
    glass = Brush(13, 21, 'flame', 2)
    glass.rect(3, 5, 9, 16, 2)
    glass.rect(4, 6, 8, 15, 3)
    top = (7, 8, 7, 9)[frame]
    glass.rect(5, top, 7, 14, 4)
    glass.rect(6, top + 2, 6, 13, 5)
    iron.image.alpha_composite(glass.image)
    iron.rect(4, 5, 4, 16, 2)
    iron.rect(8, 5, 8, 16, 1)

    return iron.image


def hung_lantern(frame):
    canvas = Brush(13, 28, 'timber', 2)
    canvas.line([(6, 0), (6, 7)], 1)

    return put(canvas.image, tin(frame), 0, 7)


def lamp_post(frame):
    """A pole wedged between two stones, the lantern on its short arm."""
    wood = Brush(27, 58, 'timber', 8)
    wood.timber(18, 0, 22, 57)
    wood.timber(4, 5, 25, 9, upright=False)
    wood.line([(12, 16), (18, 10)], 2, 2)
    wood.lashing(17, 4, 23, 3)
    wood.line([(6, 9), (6, 13)], 1)
    stone = Brush(27, 58, 'gallery', 4)
    stone.stone(12, 51, 19, 57, 2)
    stone.stone(20, 53, 26, 57, 2)
    put(wood.image, stone.image, 0, 0)

    return put(wood.image, tin(frame), 0, 13)


def raiders_lights():
    return {
        'zg-lantern': {'frames': [hung_lantern(i) for i in range(4)], 'period': 9, 'lit': [[6, 18]]},
        'zg-lamp-post': {'frames': [lamp_post(i) for i in range(4)], 'period': 10, 'lit': [[6, 24]]},
    }


def light_pieces():
    return {
        'zg-vigil-wide': vigil(54, (5, 9, 6, 11, 6, 10, 4, 7), ((12, 4), (33, 4)), 5),
        'zg-vigil': vigil(34, (7, 4, 10, 5, 8), ((9, 3), (22, 3)), 9),
        'zg-vigil-few': vigil(22, (5, 9, 4), ((8, 2),), 14),
        'zg-oil-lamp': oil_lamp(),
        'zg-lotus-bowl': stillness(painted('tile-sanct-dress', 10, 0.8)),
        'zg-marigold-pot': stillness(painted('tile-sanct-dress', 12, 0.8)),
        **raiders_lights(),
    }
