"""The ration that stands before the great face, whole and broken: the clay bowl heaped with rice of `rice-and-egret`, read at that
sheet's own grid (`rice-and-egret-own`). No more than eleven rows of the face may be hidden and the bowl is painted twice as high:
rows and columns that only go on with those beside them are left out, its outline, rim and foot stay. Its cells of the sheet are made by
`pk_breakables_low_wares.py`.
"""
import numpy as np

from pk_baray_painted_parts import own
from pk_baray_painted_plates import moved
from pk_baray_painted_tones import graded, in_few
from pk_wall_painted_cut import lay_on, solid

SHEET = 'rice-and-egret-own'
# a pixel with less green than its red and blue by so much is the key; the key has tinted one with so much blue for its green
KEY, TINTED = 100, 0.94
WHOLE, WHOLE_ROWS, WHOLE_COLUMNS = (8, 40, 41, 62), (1, 2, 4, 6, 8, 11, 14, 16, 17, 19, 20), (8, 10, 12, 15, 17, 20, 22, 24)
# the broken one, the farthest first: the box of each part, the rows and the columns of it that are left out, and its place
BROKEN = (((74, 52, 93, 59), (), (), 9), ((51, 50, 67, 61), (2, 9), (5, 6, 8), 0), ((95, 50, 107, 62), (6, 9), (4,), 24))
# as painted, and as it is here in the late sun, among pots of darker clay
LATE = (('#fdf0dc', '#fff3d2'), ('#fbd9b0', '#e8c891'), ('#f8b064', '#ffd68e'), ('#c5602b', '#96492b'), ('#8f3f20', '#632f1e'),
        ('#70291a', '#421f18'))
TONES = 9


def off_the_key(box):
    """A pixel that the key has tinted takes the colour of a clean one beside it."""
    x0, y0, x1, y1 = box
    art = own(SHEET)[y0:y1, x0:x1]
    red, green, blue = (art[..., channel] for channel in range(3))
    there = np.minimum(red, blue) - green < KEY
    todo, out = there & (blue > TINTED * green), art.copy()
    clean = there & ~todo
    for step in ((-1, 0), (1, 0), (0, 1), (0, -1), (-1, 1), (1, 1), (-1, -1), (1, -1)):
        found = todo & moved(clean, *step)
        out[found] = np.roll(art, step, (1, 0))[found]
        todo &= ~found

    return np.dstack([out, (there & ~todo) * 255.0]) * (there & ~todo)[..., None]


def lower(box, rows, columns):
    return np.delete(np.delete(off_the_key(box), rows, 0), columns, 1)


def late(piece):
    return in_few(graded(piece, LATE), TONES, rounds=0)


def whole_bowl():
    return late(lower(WHOLE, WHOLE_ROWS, WHOLE_COLUMNS))


def broken_bowl():
    pieces = [(lower(*part), place) for *part, place in BROKEN]
    high, wide = (max(sizes) for sizes in zip(*((len(piece), place + piece.shape[1]) for piece, place in pieces)))
    on = np.zeros((high, wide, 4))
    for piece, place in pieces:
        lay_on(on, piece, place, high - len(piece))

    return late(on[solid(on).any(1)])
