"""The stones that hang from the Ravine's ledges and came out square at the foot, like pegs driven in from under
it: each worn to a point, on the fringe the kit already has (`fringe-sp-ravine.png`). Laid twice it changes nothing.
"""
import numpy as np
from PIL import Image

from sp_art import GAME

FRINGE = GAME / 'backdrops/sambor-prei-kuk/fringe-sp-ravine.png'
EDGE = (26, 38, 50)
# (its left and right column, the row it starts to narrow on, its last row, the column it comes to a point on)
PEGS = [(63, 72, 27, 36, 66), (275, 280, 29, 36, 277)]
# the dead rootlet that held on to the second: columns, rows
LOOSE = (slice(31, 40), slice(281, 287))


def worn(values, peg):
    left, right, top, foot, point = peg
    for y in range(top, values.shape[0]):
        share = min(1, (y - top) / (foot - top)) ** 1.5
        # a chip out of either side now and then, or it is a tooth of a saw
        first, last = round(left + (point - left) * share), round(right + (point - right) * share)
        last -= 1 if y % 4 == 1 and last - first > 4 else 0
        for x in range(left, right + 1):
            if y > foot or x < first or x > last:
                values[y, x] = 0
            elif (x in (first, last) or y == foot) and values[y, x, 3]:
                values[y, x] = (*EDGE, 255)


def teeth():
    values = np.asarray(Image.open(FRINGE).convert('RGBA')).copy()
    for peg in PEGS:
        worn(values, peg)

    values[LOOSE] = 0

    made = Image.fromarray(values, 'RGBA')
    made.save(FRINGE, optimize=True)

    return made
