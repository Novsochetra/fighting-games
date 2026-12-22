"""What holds the village's posts together, a tie of its own for each: a cord with its loose end, a fat
wrap, a cross of rope, an iron hoop, a knot. All a block wide, laid on a post at whatever
height; and the lamplight on the beam over a lamp under the decks."""
import numpy as np

from pd_zone_village_matter import blank, box

WIDE = 16
ROPE = [(58, 46, 34), (104, 84, 56), (146, 120, 78), (186, 160, 108)]
IRON = [(34, 34, 40), (62, 60, 62), (96, 90, 86), (140, 130, 118)]
RUST = (122, 70, 48)
WARM = [(255, 206, 128), (255, 176, 88)]


def strand(canvas, row, lean=0, light=3):
    """One turn of rope across a post, bright on its storm side, `lean` rows lower at its far end."""
    for x in range(WIDE):
        y = row + round(lean * x / (WIDE - 1))
        level = light - (x > 4) - (x > 10) - ((x + row) % 4 == 3)
        canvas[y, x] = (*ROPE[max(0, level)], 255)
        canvas[y + 1, x] = (*ROPE[0], 255)


def cord():
    canvas = blank(WIDE, 15)
    strand(canvas, 0, 1)
    strand(canvas, 3, 1, 2)
    for y in range(4, 14):
        x = 11 + round(1.3 * np.sin(y / 3))
        canvas[y, x] = (*ROPE[3 if y % 3 else 1], 255)
        canvas[y, x + 1] = (*ROPE[0], 255)

    return canvas


def wrap():
    canvas = blank(WIDE, 12)
    for turn in range(5):
        strand(canvas, turn * 2, 1 if turn in (1, 3) else 0, 3 - (turn > 2))
    box(canvas, 6, 2, 9, 7, ROPE[2])
    box(canvas, 8, 2, 9, 7, ROPE[0])

    return canvas


def cross():
    canvas = blank(WIDE, 13)
    for x in range(WIDE):
        for y, level in ((round(x * 11 / 15), 3), (11 - round(x * 11 / 15), 2)):
            canvas[y, x] = (*ROPE[level - (x > 9)], 255)
            canvas[y + 1, x] = (*ROPE[0], 255)
    box(canvas, 6, 4, 10, 8, ROPE[2])
    box(canvas, 6, 7, 10, 8, ROPE[0])

    return canvas


def hoop():
    canvas = blank(WIDE, 5)
    for x in range(WIDE):
        level = 3 if x in (2, 3) else 2 if x < 7 else 1
        for row, tone in enumerate((level, level - 1, level - 1)):
            canvas[row, x] = (*(RUST if (x * 5 + row * 3) % 13 < 2 else IRON[max(0, tone)]), 255)
        canvas[3, x] = (*IRON[0], 255)
    canvas[1, 11] = (*IRON[3], 255)
    canvas[4, 10:12] = (*RUST, 170)

    return canvas


def knot():
    """A rope laid twice round, both turns aslant and of their own slope, drawn through a flat knot by the
    post's edge, its frayed end hanging."""
    canvas = blank(WIDE, 17)
    strand(canvas, 0, 5)
    strand(canvas, 2, 5, 2)
    strand(canvas, 7, 2, 2)
    for row, (left, right) in enumerate(((3, 5), (2, 6), (3, 6), (4, 6)), 3):
        box(canvas, left, row, right, row + 1, ROPE[2])
        canvas[row, left] = (*ROPE[3], 255)
        canvas[row, right] = (*ROPE[0], 255)
    for row in range(8, 16):
        column = 4 + (row > 10) - (row > 13)
        canvas[row, column] = (*ROPE[3 if row % 3 else 2], 255)
        canvas[row, column + 1] = (*ROPE[0], 255)
    canvas[15, 3], canvas[15, 5] = (*ROPE[2], 255), (*ROPE[1], 255)

    return canvas


def lit_beam(width=46):
    """The beam's foot over a lamp: a warm rim along it and a wash over that, dying out to both ends
    in two whole steps."""
    canvas = blank(width, 6)
    for x in range(width):
        away = abs(x - width / 2) / (width / 2) + ((x * 7) % 5 - 2) * 0.05
        if away < 0.95:
            canvas[5, x] = (*WARM[0], 190 if away < 0.55 else 104)
            canvas[2 if away < 0.4 else 3 if away < 0.7 else 4:5, x] = (*WARM[1], 92 if away < 0.5 else 48)

    return canvas


TIES = {'tie-cord': cord, 'tie-wrap': wrap, 'tie-cross': cross, 'tie-hoop': hoop, 'tie-knot': knot,
        'lit-beam': lit_beam}
