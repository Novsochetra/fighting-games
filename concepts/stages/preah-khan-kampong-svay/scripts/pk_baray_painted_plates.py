"""The thin plates of dried mud, each cut out whole along the dark cracks round it, with the shadow it throws on the clay:
`pk_baray_painted_bank.py` lays them over the bank. The large ones are those of the two near corners of the scene `baray-scene`,
without the courses of blocks that are painted under them there; the small ones and the lengths of clay are of the sheets
`baray-things` and `baray-parts`."""
from functools import cache

import numpy as np

from pk_baray_painted_parts import BOXES, PARTS, own
from pk_baray_painted_tones import graded, in_few
from pk_wall_painted_cut import LUMA, keyed, lay_on, painting
from pk_wall_painted_stones import parts

THINGS, SCENE = 'baray-things', 'baray-scene'
# the two near corners of the scene; mud has so much more red than green, and no water has
LEFT_CORNER, RIGHT_CORNER, MUD_RED = (0, 163, 130, 214), (272, 167, 384, 214), 35
# the length of bank on the sheet, and its two ends, that fall to the water in broken plates
STRIP, WEST_END, EAST_END = (8, 158, 376, 208), (216, 8, 316, 58), (216, 66, 316, 116)
# the second length of bank, and the tongue of mud that falls to the water at its right
BANK, TONGUE = BOXES['bank'], BOXES['tongue']
# mud has less blue for its green than this
PINK, RIM = 0.62, 4
# the plates are painted in a fine grain: what is lighter than this on them is brought to so few colours
PLATE, TOPS = 148, 6
# a plate is lighter than this; it throws a shadow of so many rows, and what is smaller is no plate
LIT, SHADOW, LEAST = 140, 3, 40
# no two plates hold together by more than this many rounds of growing back what lies between them
ROUNDS, SPECK = 12, 2
# so many rows lower than its western half the eastern half of the broad plate begins
LOWER = 5

MUD = (('#ffd07a', '#f2d191'), ('#fbb25a', '#e8be77'), ('#f4a156', '#d9aa68'), ('#e59b4d', '#cb9b5c'), ('#c87a3c', '#ad8150'),
       ('#a5522b', '#775c3f'), ('#873d23', '#5a4431'), ('#692e1e', '#36281d'))
# the same tones by the colours of the scene, whose plates have browner sides
SCENE_MUD = (('#ffb866', '#eccb8b'), ('#e59d50', '#d6a868'), ('#d88c43', '#c79b5e'), ('#c07838', '#a87c4e'), ('#7d482a', '#6f4d37'),
             ('#5f3a26', '#51392b'), ('#3e261c', '#36281d'))
PARTS_MUD = (('#f7b573', '#eccb8b'), ('#eda768', '#e2b26c'), ('#e2995d', '#d8a763'), ('#c27f4e', '#ad8150'), ('#a75f39', '#7d6041'),
             ('#8e5032', '#6b4c33'), ('#7b422c', '#533c2a'), ('#683526', '#42301f'), ('#542d21', '#36281d'))
# so much of the painting's own colour stays in the mud
OWN = 0.15
# a point on each plate the bank needs, and the part of the sheet it is in
POINTS = {'step': (STRIP, 115, 163), 'long': (STRIP, 150, 165), 'cap': (STRIP, 170, 170), 'wing': (STRIP, 200, 165),
          'hook': (STRIP, 245, 170), 'whale': (STRIP, 90, 175), 'fin': (STRIP, 195, 175), 'crown': (STRIP, 300, 178),
          'eaves': (STRIP, 330, 162), 'slab': (WEST_END, 270, 27), 'lip': (EAST_END, 255, 88), 'oval': (EAST_END, 276, 84),
          'shield': (LEFT_CORNER, 50, 182), 'table': (LEFT_CORNER, 60, 195), 'tip': (LEFT_CORNER, 110, 203),
          'west': (LEFT_CORNER, 10, 176), 'low': (LEFT_CORNER, 10, 188), 'leaf': (RIGHT_CORNER, 340, 178),
          'east': (RIGHT_CORNER, 370, 184), 'boat': (RIGHT_CORNER, 330, 193),
          'raft': (STRIP, 67, 163), 'stair': (WEST_END, 261, 16), 'heel': (WEST_END, 293, 37), 'bud': (EAST_END, 266, 77),
          'crumb': (EAST_END, 240, 98), 'notch': (STRIP, 366, 172), 'scale': (STRIP, 271, 163),
          'keel': (BANK, 88, 162), 'gull': (BANK, 137, 171), 'ray': (BANK, 170, 163), 'pad': (BANK, 206, 163), 'moth': (BANK, 116, 164),
          'frond': (BANK, 64, 171), 'sole': (BANK, 35, 164), 'husk': (BANK, 282, 160), 'fan': (BANK, 313, 161), 'mitt': (BANK, 345, 161),
          'purse': (BANK, 248, 163), 'trowel': (BANK, 265, 167), 'spade': (BANK, 356, 168),
          'tooth': (TONGUE, 43, 96), 'spoon': (TONGUE, 66, 92), 'spur': (TONGUE, 76, 100), 'last': (TONGUE, 95, 108)}


def off_the_water(box):
    x0, y0, x1, y1 = box
    art = painting(SCENE)[y0:y1, x0:x1]

    return np.dstack([art, (art[..., 0] - art[..., 1] > MUD_RED) * 255.0])


@cache
def mud(box):
    """A part of a painting in this lake's sand. The key has tinted the sheet's first rows: such a pixel takes the clean mud under
    it."""
    of_the_scene, of_the_parts = box in (LEFT_CORNER, RIGHT_CORNER), box in (BANK, TONGUE)
    art = off_the_water(box) if of_the_scene else keyed(own(PARTS) if of_the_parts else painting(THINGS), box)
    for row in range(RIM - 1, -1, -1):
        pink = (art[row, :, 3] > 0) & (art[row, :, 2] > PINK * art[row, :, 1]) & (art[row + 1, :, 3] > 0)
        art[row, pink, :3] = art[row + 1, pink, :3]
    art[-1] = art[-2]
    tops = art.copy()
    tops[art[..., :3] @ LUMA < PLATE] = 0
    done = in_few(tops, TOPS, rounds=2)

    return graded(np.where(done[..., 3:] > 0, done, art), SCENE_MUD if of_the_scene else PARTS_MUD if of_the_parts else MUD, OWN)


def moved(mask, right, down):
    high, wide = mask.shape
    out = np.zeros_like(mask)
    out[max(down, 0):high + min(down, 0), max(right, 0):wide + min(right, 0)] = \
        mask[max(-down, 0):high + min(-down, 0), max(-right, 0):wide + min(-right, 0)]

    return out


def told_apart(light):
    """A number for each plate. Two that touch at a corner of a crack are two: they are counted without their rims."""
    core = light.copy()
    for right in (-1, 0, 1):
        for down in (-1, 0, 1):
            core &= moved(light, right, down)

    number = parts(core)
    for _ in range(ROUNDS):
        for step in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            beside = moved(number, *step)
            free = (number == 0) & light & (beside > 0)
            number[free] = beside[free]

    return number


@cache
def numbered(box):
    art = mud(box)

    return told_apart((art[..., 3] > 0) & (art[..., :3] @ LUMA >= LIT))


def without_specks(own):
    """A pixel that stands alone on a plate's outline is no part of it."""
    for _ in range(SPECK):
        own = own & (moved(own, 1, 0) | moved(own, -1, 0)) & (moved(own, 0, -1) | moved(own, 0, 1))

    return own


def plate(name):
    """One plate, whole, on nothing."""
    box, column, row = POINTS[name]
    number = numbered(box)
    mine = number == number[row - box[1], column - box[0]]
    others = np.isin(number, np.flatnonzero(np.bincount(number.ravel()) > LEAST)[1:])
    under = np.any([moved(mine, 0, down) for down in range(SHADOW + 1)], 0)
    piece = mud(box) * (without_specks(mine) | under & ~others & ~mine)[..., None]
    rows, columns = np.flatnonzero(mine.any(1)), np.flatnonzero(mine.any(0))

    return piece[rows[0]:rows[-1] + 1 + SHADOW, columns[0]:columns[-1] + 1]


@cache
def broad():
    """One plate, whole again: the two halves of it that the scene's right and left borders cut."""
    east, west = plate('east'), plate('west')
    on = np.zeros((max(LOWER + len(east), len(west)), east.shape[1] + west.shape[1], 4))
    lay_on(on, east, 0, LOWER)

    return lay_on(on, west, east.shape[1], 0)
