"""The great wall of the Garuda Court left of the fight's screen (`court/wall-west`), from its broken end on: the courses of the broken end
of `court-more-2`, each as it is painted, whole stones of the plain wall `wall-face-2`, the third Garuda of the row out of `court-parts`,
and the last columns of the scene `court-scene` that the fight's screen leaves out.

    ~/flux3-env/bin/python pk_court_painted_way.py
"""
from functools import cache

import numpy as np
from PIL import Image

from pk_court_painted_cut import carved, in_kind, off_the_sheet, screen
from pk_court_painted_floor import stone
from pk_court_painted_save import kept
from pk_court_painted_soft import SHADES, boxed, shaded
from pk_court_painted_wall import LIGHTER, MOVED, SHADED, scene
from pk_court_painted_way_cornice import cornice
from pk_hall_painted_boxes import COPPER, rimmed
from pk_hall_painted_roof_stones import JOINT
from pk_wall_painted_cut import PAINTINGS, flip, keyed, lay_on
from pk_wall_painted_fitted import fitted

# the screen's first column is so many left of the court's own
FIRST = 160
# the wall from under its cornice to its foot
TOP, FOOT = 62, 148
END = 'court-more-2-own'
# each course of the broken end in the painting (its first and its past-the-last row), how many rows it is made higher, the offset its
# painted first column (114) lies on, and its stones: the columns each goes from and to, and its kind
COURSES = (
    ((37, 59), -4, -130, ((159, 178, 'umber'), (178, 193, 'rust'))),
    ((59, 77), -2, -126, ((148, 183, 'rust'), (183, 193, 'brown'))),
    ((77, 96), -2, -131, ((135, 165, 'brown'), (165, 193, 'umber'))),
    ((96, 114), -1, -126, ((124, 153, 'umber'), (153, 180, 'honey'), (180, 193, 'brown'))),
)
# the lowest course stone by stone: a crate stands on the terrace right before its end, and a stone a little wider than the crate would
# frame it, so the first one begins behind it. Each: its columns in the painting, its kind, its offset and how many columns wider
LOWEST = (114, 135), -3, ((114, 142, 'brown', -124, -3), (142, 172, 'umber', -99, -3), (172, 193, 'brown', -72, 0))
# of its lit end no more than these rows are over the crate, where they would be three loose bright pixels
OVER_THE_CRATE = slice(129, 133)
PAINTED = 114
# whole stones of the plain wall between him and the first one of the fight's screen: number, kind, offset, row, wider, higher
STONES = (
    ('25', 'umber', -62, 62), ('16', 'rust', -41, 62), ('46', 'brown', -20, 63), ('32', 'umber', -8, 63),
    ('12', 'umber', -45, 73, -1, -2), ('68', 'brown', -42, 89), ('67', 'umber', -47, 101), ('65', 'umber', -16, 76),
    ('72', 'rust', -20, 92, 0, -1), ('-37', 'umber', -28, 106, 0, -1), ('5', 'rust', -43, 118, 0, -9), ('47', 'umber', -52, 122),
    ('45', 'brown', -46, 134),
)
# and one that lies over the scene's own last columns, so that the joint is another there than in the courses over it
OVER = ('71', 'brown', -26, 134, 0, -4)
# the stone of the scene that its edge cuts goes on to its other end: the rows it lies in, and how many columns of it are painted
CUT, OWN = (118, 134), 9
# he, and where he stands; a column and a row of him
FIGURE, AT, BODY = (8, 8, 82, 95), (-79, 61), (36, 40)
# the feathers of his wing that are lost with the wall beside it, by rows of his box and the first column that is left of each
LOST = ((0, 6, 20), (6, 9, 19), (9, 11, 17), (11, 14, 15), (14, 16, 12))


@cache
def own(name):
    return np.array(Image.open(PAINTINGS / f'{name}.png').convert('RGB')).astype(float)


def broken_end(on):
    row = TOP
    for (top, foot), higher, first, stones in COURSES:
        left, past = stones[0][0], stones[-1][1]
        art = keyed(own(END), (left, top, past, foot))
        boxes = [(x0, top, x1, foot, kind) for x0, x1, kind in stones]
        course = fitted(boxed(art, boxes, (left, top), SHADED), 0, higher)
        lay_on(on, course, FIRST + first + left - PAINTED, row)
        row += foot - top + higher

    (top, foot), higher, stones = LOWEST
    for x0, x1, kind, offset, wider in stones:
        box = (x0, top, x1, foot)
        lay_on(on, fitted(boxed(keyed(own(END), box), ((*box, kind),), box[:2], SHADED), wider, higher), FIRST + offset, row)

    return on


def garuda():
    """He alone, with the dark that is painted between his arms and his crown."""
    art = off_the_sheet(FIGURE)
    there = carved(art, BODY)
    for row, past, left in LOST:
        there[row:past, :left] = False

    return np.where(there[..., None], in_kind(art, there, 'sand', -LIGHTER, 10), 0)


def wall():
    on = screen()
    on[TOP:FOOT, FIRST - 66:FIRST] = (*JOINT[0], 255)
    broken_end(on)
    for number, kind, offset, row, *longer in STONES:
        lay_on(on, stone(number, kind, *longer, lighter=SHADED), FIRST + offset, row)
    whole, alone = scene()
    top, foot = CUT
    lay_on(on, flip(whole[top - MOVED[1]:foot - MOVED[1], :OWN]), FIRST + MOVED[0] - OWN, top)
    for part in (whole, alone):
        lay_on(on, part[:, :-MOVED[0]], FIRST + MOVED[0], MOVED[1])
    number, kind, offset, row, *longer = OVER
    lay_on(on, stone(number, kind, *longer, lighter=SHADED), FIRST + offset, row)

    return on


def picture():
    figure = lay_on(screen(), garuda(), FIRST + AT[0], AT[1])
    on = shaded(lay_on(wall(), cornice(FIRST), 0, 0), (figure,), SHADES)
    unlit = np.zeros(on.shape[:2], bool)
    unlit[OVER_THE_CRATE] = True
    on = rimmed(lay_on(on, figure, 0, 0), False, COPPER, unlit)
    on[:, FIRST:] = 0

    return on


if __name__ == '__main__':
    kept('wall-west', picture(), 60, anchor='left', first=FIRST)
