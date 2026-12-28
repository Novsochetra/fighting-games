"""The small things (`ec-` and the two geckos): what lies on the floor and what lives on it.
The geckos are the eclipse's tells: still on a cover, then off it in one spring.
"""
from bc_ec_common import painted
from bc_ec_lib import Brush, flipped

# The gecko from above its own flank: k outline, b back, l lit back, s spot, e eye.
GECKO = (
    (
        '.............kkk.',
        '......kkkkkkklllk',
        '..kkkklsllslllekk',
        '.kbbbbbbbbbbbbbk.',
        'kbkkkkbkkkbkkbk..',
        'kbk..kbk..kbk....',
        '.kbk..k....k.....',
    ),
    (
        '.............kkk.',
        '......kkkkkkklllk',
        '..kkkklsllslllekk',
        '.kbbbbbbbbbbbbbk.',
        '.kbkkbkkkkkbkkk..',
        'kbk.kbk...kbk....',
        'kk...k.....k.....',
    ),
)
LEAP = (
    (
        'kk...........kkk.',
        '.kbk..kkkkkkklllk',
        '..kbkklsllslllekk',
        '...kbbbbbbbbbbkk.',
        '..kbkkkkkkkkbk...',
        '.kbk.......kbk...',
        '.kk.........kk...',
    ),
    (
        '..kk.........kk..',
        '..kbk.......kbkk.',
        '.kk.kbkkkkkkklllk',
        'kbbkkklsllslllekk',
        '.kkbbbbbbbbbbbkk.',
        '....kbk....kbk...',
        '...kk.....kk.....',
    ),
)
SNAIL = (
    (
        '.....kkkk....',
        '....kllllk...',
        '...klkkklbk..',
        '...klklkbbk.k',
        '...kbkkkbbk.k',
        '....kbbbbkkok',
        '.kkkkkkkkooek',
        'kooooooooook.',
    ),
    (
        '.....kkkk....',
        '....kllllk...',
        '...klkkklbk..',
        '...klklkbbkk.',
        '...kbkkkbbk.k',
        '....kbbbbkkok',
        '..kkkkkkkooek',
        '.kooooooooook',
    ),
)
LIZARD = {'k': 0, 'b': 2, 'l': 4, 's': 1, 'e': 5}
SHELL = {'k': 0, 'b': 2, 'l': 4, 'o': 3, 'e': 5}


def drawn(rows, ramp, tones):
    brush = Brush(len(rows[0]), len(rows), ramp)
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key in tones:
                brush.dot(x, y, tones[key])

    return brush.image


def living():
    gecko = [drawn(rows, 'moss', LIZARD) for rows in GECKO]
    leap = [drawn(rows, 'moss', LIZARD) for rows in LEAP]
    snail = [drawn(rows, 'cloth', SHELL) for rows in SNAIL]

    return {
        'gecko': {'frames': gecko, 'period': 40},
        'gecko-leap': {'frames': leap, 'period': 10},
        'ec-snail': {'frames': snail, 'period': 55},
        'ec-snail-b': {'frames': [flipped(frame) for frame in snail], 'period': 70},
    }


def litter(width, height, ramp, seed, count, size):
    """Small broken things lying flat: chips of stone or fallen leaves, lit from the upper left."""
    brush = Brush(width, height, ramp, seed)
    for _ in range(count):
        wide = brush.dice.randint(2, size)
        x = brush.dice.randrange(0, width - wide - 1)
        heap = 1 - abs(2 * (x + wide / 2) / width - 1)
        y = height - 2 - brush.dice.randint(0, max(1, round((height - 3) * heap)))
        brush.rect(x, y - 1, x + wide, y + 1, 0)
        brush.rect(x + 1, y - 1, x + wide - 1, y, 3)
        brush.dot(x + 1, y - 1, 5)
        brush.dot(x + wide - 1, y, 2)

    return brush.image


def dust(frame):
    """Stone dust lifting off a cut block and settling again."""
    brush = Brush(26, 16, 'sand', 4)
    for i in range(16):
        x = brush.dice.randrange(2, 23)
        start = brush.dice.randrange(0, 4)
        step = (start + frame) % 4
        y = 14 - step * (2 + i % 3)
        brush.dot(x + step * (i % 3 - 1), y, 5 - step)
        if step < 2:
            brush.dot(x + 1 + step * (i % 3 - 1), y, 4 - step)

    for x in (5, 11, 12, 18):
        brush.dot(x + frame % 2, 15, 3)

    return brush.image


def tuft(seed, tall):
    brush = Brush(18, tall, 'moss', seed)
    for i in range(11):
        foot = 6 + brush.dice.randrange(0, 7)
        tip = (foot + (i - 5) + brush.dice.randint(-1, 1), brush.dice.randrange(0, tall // 2))
        brush.line([(foot, tall - 1), ((foot + tip[0]) // 2, (tall + tip[1]) // 2 - 1), tip],
                   (2, 3, 4)[i % 3])

    return brush.image


def loose():
    return {
        'ec-chips': {'frames': [litter(26, 7, 'yard', 2, 15, 6)]},
        'ec-chips-b': {'frames': [litter(16, 6, 'gallery', 7, 8, 5)]},
        'ec-rubble': {'frames': [litter(34, 11, 'heart', 13, 26, 8)]},
        'ec-leaves': {'frames': [litter(30, 5, 'leaf', 3, 18, 4)]},
        'ec-leaves-b': {'frames': [litter(18, 4, 'leaf', 8, 9, 4)]},
        'ec-petals': {'frames': [litter(22, 4, 'flame', 5, 12, 3)]},
        'ec-dust': {'frames': [dust(frame) for frame in range(4)], 'period': 9},
        'ec-tuft': {'frames': [tuft(6, 12)], 'wind': True},
        'ec-tuft-b': {'frames': [tuft(15, 9)], 'wind': True},
        'ec-mushrooms': {'frames': [painted('tile-heap-dress-r2', 5, 0.45)]},
        'ec-leaf-pile': {'frames': [painted('tile-heap-dress', 4, 0.8)]},
    }


def small_pieces():
    return {**living(), **loose()}
