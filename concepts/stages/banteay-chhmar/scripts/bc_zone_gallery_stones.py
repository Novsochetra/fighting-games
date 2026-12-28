"""The Carved Gallery's own stones (`zg-`): what the fallen vault left, from the lead's block heaps
turned to the wall's grey, a heap big enough to hide behind, and the spout that still feeds the
sunken bay.
"""
from bc_art import boxed, graded
from bc_ec_common import moving, stillness
from bc_ec_lib import RAMPS, Brush, blank, given, put, small
from bc_layers_temple_growth import OLIVE, fern

# the heaps' own stone, for what is drawn on it
RAMPS['heap'] = [(26, 32, 34), (62, 72, 64), (84, 94, 80), (108, 118, 98), (134, 140, 114), (160, 162, 130)]

HEAPS = 380
# steps of the falling streaks in a loop; a streak's pattern repeats after as many rows
FALL = 6


def heaps(width=HEAPS):
    whole = given('block-heaps', width)

    return [graded(piece, (0.98, 1.02, 1.0), 0.72) for _, piece in sorted(boxed(whole), key=lambda one: one[0][0])]


def plain(piece, box):
    """The painter's scribbles on a block look like letters: a row of petals takes their place."""
    x0, y0, x1, y1 = box
    brush = Brush(piece.width, piece.height, 'heap', 3)
    brush.rect(x0, y0, x1, y1, 3)
    brush.rect(x0, y1 - 1, x1, y1 - 1, 1)
    brush.rect(x0, y0 + 1, x1, y0 + 1, 2)
    for x in range(x0 + 1, x1 - 5, 7):
        for row, half in enumerate((2, 1, 0)):
            brush.rect(x + 3 - half, y0 + 2 + row, x + 3 + half, y0 + 2 + row, 2)

        brush.dot(x + 1, y0 + 2, 4)

    return put(piece.copy(), brush.image, 0, 0)


def spout(frame):
    """The wall's rain drain on its pier, and the thread of water out of it, broken where it lands."""
    canvas = blank(26, 58)
    stone = Brush(26, 58, 'gallery', 6)
    for i, top in enumerate((10, 19, 27, 36, 44, 52)):
        inset = 3 + i % 2
        stone.stone(inset, top, 25 - inset, min(57, top + 8 - i % 2), 2)

    stone.rect(9, 12, 16, 57, 1)
    stone.stone(2, 0, 23, 9, 3)
    stone.rect(0, 0, 25, 2, 3)
    stone.rect(0, 0, 25, 0, 5)
    stone.rect(0, 2, 25, 2, 1)
    stone.rect(6, 4, 19, 12, 0)
    stone.rect(7, 4, 18, 10, 2)
    stone.rect(7, 4, 18, 4, 4)
    stone.rect(10, 7, 15, 12, 0)
    put(canvas, stone.image, 0, 0)
    water = Brush(26, 58, 'water', 9)
    for y in range(9, 55):
        wide = 1 if y < 14 else 2
        for x in range(12 - wide, 14 + wide):
            streak = (y * 2 - frame * 4 + x * 7) % (FALL * 4)
            water.dot(x, y, 5 if streak < 5 else 4 if streak < 11 else 2 if streak < 15 else 3)

        if (y + frame) % 9 == 0:
            water.dot(11 - wide, y, 3)

    for i, (x, half) in enumerate(((13, 6), (8, 3), (18, 3))):
        swell = (frame + i * 2) % FALL
        water.rect(x - half + swell % 2, 55 - (swell in (1, 2)), x + half - swell % 3, 55, 5)
        water.rect(x - half - 2, 57, x + half + 1 - swell % 2, 57, 3)

    for i in range(4):
        rise = (frame * 2 + i * 5) % 11
        water.dot(7 + i * 4 + (i % 2) * (rise // 3), 53 - rise // 2, 5)

    put(canvas, water.image, 0, 0)

    return canvas


def stone_pieces():
    little, tall, drum, _, right = heaps()

    return {
        'zg-heap-little': stillness(plain(little, (14, 13, 33, 19))),
        'zg-heap-tall': stillness(tall, behind=True),
        'zg-heap-drum': stillness(plain(drum, (14, 24, 34, 30))),
        'zg-heap-right': stillness(right, behind=True),
        'zg-fern': stillness(fern(12, OLIVE, 21)),
        'zg-fern-low': stillness(fern(9, OLIVE, 8)),
        'hide-heap': stillness(small(tall, 0.86, 16)),
        'zg-spout': moving([spout(frame) for frame in range(FALL)], 5, behind=True),
    }
