"""Balaha: his gallop of eight, the small one far over the lake, and his poses (np_gallop_poses.py).

Two pixels to a world pixel, as the fighters are. Every cell holds him by the same two lines: his
withers, where the garland rope is tied, and the row of the water his hooves strike.
"""
import numpy as np
from PIL import Image

import np_gallop_poses
from np_art import GAME, graded
from np_fit import folded, toward
from np_gallop_cut import Inks, cut, resized
from np_gallop_inks import HORSE

LAKE = GAME / 'sprites/lake'
CELL = (148, 116)
WITHERS, WATER = 82, 104
# strip, place in it, and how high his back rides over the water: the legs decide it, smoothed so he
# rises into the leap and sinks onto his forelegs
GALLOP = [
    ('a', 0, 58),
    ('a', 1, 57),
    ('b', 3, 58),
    ('a', 2, 57),
    ('a', 3, 56),
    ('b', 0, 60),
    ('b', 1, 63),
    ('b', 2, 62),
]
FAR = 0.36


def marks_of(picture):
    """The top of the collar's back end and the top of the back behind it."""
    pixels = np.asarray(picture).astype(int)
    red, green, blue, alpha = pixels.transpose(2, 0, 1)
    orange = (alpha > 0) & (red > 160) & (green < 185) & (blue < 40)
    orange[int(picture.height * 0.6) :] = False
    ys, xs = np.nonzero(orange)
    left = xs.min()
    back = np.nonzero(alpha[:, left - 22])[0].min()

    return left, back


def placed(picture, left, top, size=CELL):
    cell = Image.new('RGBA', size)
    cell.alpha_composite(picture, (left, top))

    return cell


def gallop():
    inks = Inks(HORSE)
    strips = {name: [figure for figure, _ in cut(f'horse-gallop-{name}', inks)] for name in 'ab'}
    cells = []
    for name, place, high in GALLOP:
        figure = strips[name][place]
        withers, back = marks_of(figure)
        cells.append(placed(figure, WITHERS - withers, WATER - high - back))

    return cells


def row(cells):
    wide, high = cells[0].size
    sheet = Image.new('RGBA', (wide * len(cells), high))
    for i, cell in enumerate(cells):
        sheet.paste(cell, (i * wide, 0))

    return sheet


def far(cells):
    """He is a third of his size out on the lake, and in its haze."""
    inks = Inks(HORSE)
    small = []
    for cell in cells:
        box = cell.getbbox()
        figure = resized(cell.crop(box), inks, FAR)
        small.append(placed(figure, round((box[0] - WITHERS) * FAR) + 32, round((box[1] - WATER) * FAR) + 40, (54, 44)))

    return folded(graded(toward(row(small), (214, 224, 214), 0.34), saturation=0.9), 12)


def main():
    running = gallop()
    row(running).save(LAKE / 'np-horse.png', optimize=True)
    row(np_gallop_poses.cells()).save(LAKE / 'np-horse-poses.png', optimize=True)
    far(running).save(LAKE / 'np-horse-far.png', optimize=True)


if __name__ == '__main__':
    main()
