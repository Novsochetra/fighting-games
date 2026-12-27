"""The split tower of the Fallen Galleries out of ChatGPT's paintings: its two halves (`split-west`, `split-east`), what one sees
in the split with the beam in it (`split-cell`), and the empty pedestal before its foot (`split-seat`).

    ~/flux3-env/bin/python pk_hall_painted_tower.py

Columns and rows are those of the screen with the camera at offset 283 of the zone.
"""
import numpy as np

from pk_hall_painted_courses import GOLD, course
from pk_hall_painted_keep import SCREEN, kept
from pk_hall_painted_mouldings import gilded, gold_of, moulding
from pk_hall_painted_roof_stones import JOINT, picked
from pk_hall_painted_roof_lay import shaded
from pk_hall_painted_split import cell, seat
from pk_hall_painted_stones import in_tones, stones_of
from pk_hall_painted_walls import EAST_FOOT, FALL_FOOT, WATER, WEST_FOOT, in_the_dark, laid, outer_end
from pk_wall_painted_cut import keyed, lay_on, solid
from pk_wall_painted_stones import grown, moved

SHEET = 'gal-tower-2'
# the sheet's halves; the row 0 of both is its row 4
WEST, EAST, TOP = (64, 4, 131, 128), (137, 4, 193, 128), 4
# what each stone of a half is, from the first
WEST_KINDS = ('rust', 'wine', 'sand', 'rust', 'sand', 'umber', 'wine', 'rust', 'wine', 'brown', 'wine', 'umber', 'sand',
              'umber', 'wine', 'brown', 'umber', 'umber', *['umber'] * 9)
EAST_KINDS = ('rust', 'wine', 'wine', 'sand', 'brown', 'sand', 'umber', 'wine', 'brown', 'umber', 'umber', 'brown',
              *['umber'] * 10)
# the courses of the sheet by its rows, the first row of the screen each has and the one past its last, and by how many columns
# both halves lean in there, as an old vault closes; the right half has no more of the uppermost. The second moulding stands
# between two courses that lie on one another in the sheet, so that it is not on a level with a road
COURSES = (((10, 30), 51, 71, 3), ((38, 47), 77, 86, 3), ((45, 53), 93, 103, 2), ((62, 82), 103, 125, 1))
# the mouldings: their first column and row, and how many columns narrower than painted, to lie close to the wall
WEST_MOULDINGS = (('west-high', 192, 71, 4), ('west-low', 187, 86, 7), ('west-low', 178, 125, 0))
EAST_MOULDINGS = (('east-high', 252, 64, 2), ('east-low', 253, 86, 3), ('east-low', 255, 125, 0))
# a gap in a storey takes one more stone: (stone, kind, column, row)
GAPS = {'west': (('hung-d', 'wine', 201, 93),), 'east': (('heap-knob', 'umber', 284, 122),)}
# each storey is looked at for itself; on the right half its two courses are painted a joint apart, on the left one they mesh
STOREYS, EAST_SEAM = ((4, 30), (38, 53), (62, 82), (91, 128)), 45
# the columns of the sheet's halves on the screen, not leaning, and the first of the split and of the right half
WEST_AT, EAST_AT = 170, 255
OPEN, SHUT = 230, 261
SLIT = 3
# the lowest storey is laid anew: its rows, and the gold of the sheet's lowest storey beside it, then that turned over
FOOT, RIM_ROWS = 132, (91, 127)


def stones_in(stone, seam):
    """Every pixel's stone, and every stone's middle row."""
    own, count = np.zeros(stone.shape[:2], int), 0
    for first, past in STOREYS:
        part = stone[first - TOP:past - TOP].copy()
        if first < seam < past:
            part[seam - first, :, :3] = 0
        found = stones_of(part)
        own[first - TOP:past - TOP] = np.where(found > 0, found + count, 0)
        count += found.max()

    return own, np.array([0, *[np.nonzero(own == number)[0].mean() for number in range(1, count + 1)]])


def half(box, open_right, seam, kinds, courses, mouldings, at):
    """One half, course by course, down to its lowest storey."""
    piece = keyed(SHEET, box)
    gold = gold_of(piece, open_right)
    stone = piece.copy()
    stone[gold] = 0
    own, middles = stones_in(stone, seam)
    art = gilded(in_tones(stone, own, kinds[:own.max()]), piece, gold)
    own[gold] = GOLD

    on = np.zeros(SCREEN)
    for name, column, row, narrower in mouldings:
        lay_on(on, moulding(name, narrower), column, row)
    for rows, row, past, lean in courses:
        part = course(art, own, middles, [line - TOP for line in rows], past - row, row == COURSES[0][1])
        lay_on(on, part, at + (lean if open_right else -lean), row - 1)
    for name, kind, column, row in GAPS['west' if open_right else 'east']:
        set_in(on, shaded(picked(name, kind)), column, row)

    return without_a_line_of_sky(lay_on(foot(piece, gold, open_right), on, 0, 0))


def set_in(on, piece, column, row):
    """One more stone among those that lie there, with a joint of its own to each of them."""
    alone = lay_on(np.zeros(SCREEN), piece, column, row)
    on[grown(solid(alone), 1) & solid(on)] = (*JOINT[0], 255)
    lay_on(on, alone, 0, 0)


def without_a_line_of_sky(on):
    """A few rows between a moulding's end and the stones under it, or between two courses, are a joint."""
    there = solid(on)
    over, below = [np.any([moved(there, (way * step, 0)) for step in range(1, SLIT + 1)], 0) for way in (1, -1)]
    on[over & below & ~there] = (*JOINT[0], 255)

    return on


def foot(piece, gold, open_right):
    """The lowest storey, with the gold of the sheet's on its open side."""
    side = 'west' if open_right else 'east'
    on = laid(WEST_FOOT if open_right else EAST_FOOT, 4, FALL_FOOT[side])
    (rows, columns), outer = np.mgrid[:SCREEN[0], :SCREEN[1]], outer_end(on, open_right)
    inside = (columns >= outer - 2) & (columns < OPEN) if open_right else (columns <= outer + 2) & (columns >= SHUT)
    on = in_the_dark(on, inside & (rows >= FOOT) & (rows < WATER))

    rim = gilded(np.zeros_like(piece), piece, gold)[slice(*(row - TOP for row in RIM_ROWS))]
    there = np.flatnonzero(solid(rim).any(0))
    rim = np.concatenate([rim, rim[::-1]])[:WATER - FOOT, there[0]:there[-1] + 1]

    return lay_on(on, rim, OPEN - rim.shape[1] if open_right else SHUT, FOOT)


def west():
    return half(WEST, True, 0, WEST_KINDS, COURSES, WEST_MOULDINGS, WEST_AT)


def east():
    return half(EAST, False, EAST_SEAM, EAST_KINDS, COURSES[1:], EAST_MOULDINGS, EAST_AT)


if __name__ == '__main__':
    for name, piece in (('split-cell', cell()), ('split-west', west()), ('split-east', east()), ('split-seat', seat())):
        kept(name, piece, 48)
