"""The great wall of the Garuda Court (`court/garuda-wall`): the scene `court-scene` up to its second Garuda, with its cornice, and
from there the wall of the sheet with the hole. The scene's hole has a block between its legs that is taken for a small man.

    ~/flux3-env/bin/python pk_court_painted_wall.py
"""
import numpy as np

from pk_court_painted_cornice import cornice
from pk_court_painted_covers import fallen, stump
from pk_court_painted_cut import SCREEN, carved, in_kind, of_the_scene, off_the_sheet, screen
from pk_court_painted_gilt import gilded
from pk_court_painted_hole import KINDS as SHEET_KINDS
from pk_court_painted_hole import SHADED, WAIST, WALL, between, hole
from pk_court_painted_save import kept
from pk_court_painted_soft import shaded, walled
from pk_court_painted_torn import MOVED as GILT
from pk_court_painted_torn import air, crown, torn
from pk_hall_painted_boxes import COPPER, GOLD, rimmed
from pk_wall_painted_cut import LUMA, flip, lay_on
from pk_wall_painted_stones import grown, moved

# the scene's wall with its two Garudas: its box, how far it is moved, and a column and a row of each of them in it
PART, MOVED = (0, 62, 156, 149), (-4, 60)
FIGURES = ((2, 78, (36, 33)), (79, 153, (35, 33)))
# from this column and row on it is the scene's fallen cornice that stands before the second one
STUMP = (112, 80)
# the kind of each of its stones by the number `stones_of` has for it: no two in wine-red side by side
KINDS = {0: 'umber', 1: 'rust', 4: 'brown', 7: 'rust', 9: 'rust', 11: 'brown', 13: 'rust', 18: 'rust', 19: 'rust', 20: 'honey',
         21: 'wine', 23: 'rust', 25: 'wine', 26: 'brown', 27: 'honey', 28: 'rust', 29: 'wine', 30: 'rust', 33: 'brown', 34: 'rust',
         35: 'brown'}
# whole stones of the sheet's wall, turned over, by its box's columns and rows, and the screen's column and row of each: behind
# the first Garuda, whose tail was there before he was turned over, and between the second one and the sheet's own wall
OTHERS = {**SHEET_KINDS, 17: 'umber', 9: 'brown', 19: 'brown', 21: 'umber'}
STONES = (((60, 0, 80, 12), (29, 60)), ((11, 52, 37, 64), (36, 107)), ((0, 26, 21, 41), (39, 118)),
          ((93, 75, 114, 86), (46, 134)), ((11, 75, 35, 86), (24, 134)), ((83, 37, 104, 52), (119, 98)),
          ((81, 52, 104, 63), (117, 113)), ((74, 63, 93, 75), (121, 124)), ((93, 75, 114, 86), (121, 136)))
# the two have a half tone more light than their wall is painted with
LIGHTER = 1
# the dark round a figure is that of the wall behind it, so far
SHADE, AROUND = 46, 5
# the painting's two are one: the first looks the other way
TURNED = (2, 78)
# up to this column the wall is the scene's, and below this row only the second Garuda himself is
MEET, BELOW = 138, (98, 118)
# the hole ends before this column, and what sky is right of it is beside the wall
PAST_THE_HOLE = 228


def figures(art):
    out = np.zeros(art.shape[:2], bool)
    for left, past, inside in FIGURES:
        out[:, left:past] |= carved(art[:, left:past], inside)
    column, row = STUMP
    out[row:, column:] = False

    return out


def shade(art, there):
    """The figures with the dark round them."""
    near = there
    for _ in range(AROUND):
        near = near | grown(near, 1) & (art[..., :3] @ LUMA < SHADE)

    return near


def stones():
    x0, y0, _, _ = WALL
    on, sheet = screen(), walled(off_the_sheet(WALL), OTHERS, SHADED)
    for (left, top, past, foot), place in STONES:
        lay_on(on, flip(sheet[top:foot, left:past]), *place)

    return on


def scene():
    """The scene's wall without its first Garuda's own place, and both of them alone with the dark round them."""
    art = of_the_scene(PART)
    there = figures(art)
    whole = np.where(there[..., None], in_kind(art, there, 'sand', -LIGHTER, 10), walled(art, KINDS, SHADED, but=there))
    alone = np.dstack([whole[..., :3], shade(art, there) * 255.0])
    left, past = TURNED
    alone[:, left:past] = flip(alone[:, left:past])

    return whole, alone


def at_the_legs():
    """The part of the hole that is the sheet's own: its edge is another there than the scene has."""
    rows, columns = np.mgrid[:SCREEN[0], :SCREEN[1]]

    return (rows >= WAIST) & (columns > MEET) & (columns < PAST_THE_HOLE)


def bay():
    """The wall round the hole; the hole is not cut yet. A pixel at its edge that Krut would not cover takes the stone's beside it."""
    x0, y0, x1, y1 = PART
    ahead = np.zeros((SCREEN[0], SCREEN[1]), bool)
    ahead[y0:y1, x0:x1] = figures(of_the_scene(PART))
    wall, on = torn(SHADED, ahead), screen()
    inside = crown()
    for step in ((0, 2), (0, -2), (0, 1), (0, -1)):
        near = moved(wall, step)
        near[~inside] = 0
        lay_on(on, near, 0, 0)

    return lay_on(lay_on(on, wall, 0, 0), between(), 0, 0)


def picture():
    wall, others = screen(), stones()
    whole, alone = scene()
    lay_on(wall, whole, *MOVED)
    row, column = BELOW
    wall[:, MEET:] = wall[row:, column:] = 0
    under = screen()
    for part in (wall, others, bay()):
        lay_on(under, part, 0, 0)
    lay_on(under, alone, *MOVED)
    under[hole()] = 0

    whole = shaded(lay_on(under, cornice(), 0, 0), (fallen(), stump()))
    for on_the_right, tones in ((False, COPPER), (True, GOLD)):
        whole = rimmed(whole, on_the_right, tones, unless=~at_the_legs())

    sky = air() & ~moved(at_the_legs(), (0, -GILT[0]))
    beside = moved(sky, (0, GILT[0]))
    beside[:PART[1]] = beside[:, :PAST_THE_HOLE] = False
    whole[beside] = 0

    return gilded(whole, sky, GILT)


if __name__ == '__main__':
    kept('garuda-wall', picture(), 60)
