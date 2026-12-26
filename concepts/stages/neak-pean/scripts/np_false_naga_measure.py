"""How a new painting of the False Naga is measured: give it a rough line in PAINTED (np_false_naga_strips.py:
its coil's width / 59, the middle of its first coil, the row under it, how far on the others stand), then
`~/flux3-env/bin/python np_false_naga_measure.py x-between`. It prints the true line to put in its place.

The coil of every painting is laid over that of x-idle, so it comes out as wide and holds still; then the
cells of each figure begin where its eye and the signs on its plates stay most what they were painted. A leap
has no coil: give it its cell and its places, and only the starts are looked for.
"""
import sys
from functools import cache
from itertools import product

import numpy as np
from PIL import Image

from np_art import grown, labelled
from np_false_naga import FINE, palette
from np_false_naga_colours import in_colours
from np_false_naga_cut import LIGHT, LINE, METAL, figures, kinds_of, opened, read, start_of
from np_false_naga_strips import PAINTED

LOOKS = 4
# the coil's part that is looked at, in cells: so far to each side of its middle, and so far over its foot
ASIDE, OVER = 31, 14
STARTS = 5
# how wide its painted eye is, and of how many pixels a sign on a plate
EYE = (13, 30)
SIGN = (12, 700)


@cache
def light_and_dark(name):
    rgb, solid = opened(name)
    tones = np.where(solid, rgb @ np.array([0.3, 0.59, 0.11]), 255)

    return Image.fromarray(tones.astype(np.float32))


def has_coil(name):
    return not name.startswith(('x-jump', 'x-fall'))


def coil(name, cell, middle, foot):
    box = (middle - ASIDE * cell, foot - OVER * cell, middle + ASIDE * cell, foot + 2 * cell)
    size = (2 * ASIDE * LOOKS, (OVER + 2) * LOOKS)

    return np.asarray(light_and_dark(name).transform(size, Image.EXTENT, box, Image.BILINEAR))


def laid_over(name, cell, middle, foot):
    """The cell, middle and foot with which one coil lies best over that of x-idle."""
    idle = PAINTED['x-idle']
    wanted = coil('x-idle', idle.cell, *idle.places[0])
    for step in (2, 1, 0.5, 0.25):
        around = product((-0.02, 0, 0.02), range(-3, 4), range(-3, 4))
        tried = [
            (cell * (1 + size * step), middle + right * step * cell, foot + down * step * cell)
            for size, right, down in around
        ]
        cell, middle, foot = min(tried, key=lambda spot: np.abs(coil(name, *spot) - wanted).mean())

    return cell, middle, foot


def eyes_of(kind):
    """The middle of each ring of light with a dark heart."""
    rings, count = labelled(kind == LIGHT)
    found = []
    for ring in range(1, count + 1):
        rows, columns = np.nonzero(rings == ring)
        tall, wide = np.ptp(rows) + 1, np.ptp(columns) + 1
        y, x = (rows.max() + rows.min()) // 2, (columns.max() + columns.min()) // 2
        if min(EYE) <= min(tall, wide) and max(tall, wide) <= max(EYE) and kind[y, x] != LIGHT:
            found.append((x, y))

    return found


def signs_of(kind):
    """What is dark and small: the signs on its plates, with the bone next to them."""
    dark, _ = labelled((kind == LINE) | (kind == METAL))
    sizes = np.bincount(dark.ravel())
    small = (sizes > min(SIGN)) & (sizes < max(SIGN))
    small[0] = False

    return grown(small[dark], 2) & (kind >= 0)


def worth_of(kind):
    """How much it weighs that a pixel of the painting keeps its kind: its eye most, then its signs."""
    worth = np.where(signs_of(kind), 1.5, 0.2)
    down, across = np.mgrid[: kind.shape[0], : kind.shape[1]]
    for x, y in eyes_of(kind):
        worth[(across - x) ** 2 + (down - y) ** 2 < max(EYE) ** 2 / 4] = 12

    return np.where(kind >= 0, worth, 0)


def best_start(name, cell, figure, place):
    """Where the cells of one figure begin so that most of what matters on it stays what it was painted."""
    colours = palette()
    kinds = kinds_of(colours)
    rgb, solid = opened(name)
    (left, top, right, bottom), mine = figures(solid, PAINTED[name].rows)[figure]
    index = np.where(mine, in_colours(rgb, solid, colours), 0)[top:bottom, left:right]
    kind = np.where(index > 0, kinds[index - 1], -1)
    worth = worth_of(kind)

    def lost(start):
        corner = start_of(place[0] + start[0] - left, place[1] + start[1] - top, cell)
        small = read(index, colours, cell, corner)
        seen = np.where(small > 0, kinds[small - 1], -1)
        rows, columns = (
            np.clip(((np.arange(size) + 0.5 - corner[axis]) / cell).astype(int), 0, seen.shape[1 - axis] - 1)
            for size, axis in ((kind.shape[0], 1), (kind.shape[1], 0))
        )

        return ((seen[rows][:, columns] != kind) * worth).sum()

    steps = [round(step * cell / STARTS, 2) for step in range(STARTS)]

    return min(product(steps, steps), key=lost)


def on_its_coil(name):
    """The line of a painting with its coil laid over that of x-idle; figures of one row share a foot."""
    rough = PAINTED[name]
    fits = [laid_over(name, rough.cell, *place) for place in rough.places]
    places = []
    for (_, row), (_, middle, _) in zip(rough.places, fits):
        feet = [fit[2] for (_, other), fit in zip(rough.places, fits) if other == row]
        places.append((round(float(middle), 1), round(float(np.mean(feet)), 1)))

    cell = round(float(np.mean([fit[0] for fit in fits])), 2)

    return rough._replace(cell=cell, places=tuple(places))


def main():
    for name in sys.argv[1:]:
        line = on_its_coil(name) if has_coil(name) else PAINTED[name]
        starts = (best_start(name, line.cell / FINE, *spot) for spot in enumerate(line.places))
        print(f"    '{name}': {line._replace(starts=tuple(starts))},")


if __name__ == '__main__':
    main()
