"""The gate house's four front pillars, each with its own thousand years: one cracked and chipped, one stained by what
runs off the roof, one mended with a stone of another colour, one that has started to lean under a root. Their heads
and feet are the painting's."""
import numpy as np

from bm_inks import OUTLINE
from bm_scene_causeway_block import Sheet, lay
from bm_scene_causeway_bond import rooted
from bm_scene_causeway_green import moss

# the first column of every pillar's face and how wide it is; its shaft's rows, from under its head to its foot
PILLARS, WIDE, SHAFT = (22, 66, 110, 154), 11, (62, 94)
ROUND = np.array([6, 5.8, 5.2, 4.6, 4.4, 4.2, 4, 3.4, 3, 2.6, 2])
# each pillar's drums from the top: how tall, its ink, how far it was pushed aside
DRUMS = (
    ((9, 'stone', 0), (14, 'stone', 0), (9, 'odd_stone', 0)),
    ((15, 'stone', 0), (6, 'odd_stone', 0), (11, 'stone', 0)),
    ((6, 'stone', 0), (12, 'odd_stone', 1), (8, 'stone', 0), (6, 'stone', 0)),
    ((12, 'odd_stone', 1), (11, 'stone', 1), (9, 'stone', 0)),
)
# a lotus cut in a band, once on every pillar; it is whole on one, half worn away on another
LOTUS = ('....l....', '...loo...', 'l..loo..o', 'lo.ooo.oo', '.oo.o.oo.', '..ooooo..')
CARVED = ((0, 73, 0), (3, 76, 3))


def drums(sheet, left, stack):
    row = SHAFT[0]
    for tall, ink, aside in stack:
        face = np.repeat(ROUND[None], tall, 0) + np.where(sheet.patch[row:row + tall, left:left + WIDE] > 0.6, 0.8, 0)
        face -= np.where(sheet.patch[row:row + tall, left:left + WIDE] < -0.6, 0.9, 0)
        face[0] += 0.8
        face[-1] = 0.8
        lay(sheet, face, (left + aside, row), ink)
        row += tall


def cracked(sheet, left):
    """A crack from its head down through two drums, and the corner that came away at its end."""
    x = left + 7
    for row in range(SHAFT[0], 84):
        x += (row % 5 == 2) - (row % 7 == 3) - (row % 11 == 6)
        sheet.put(row, x, 0.8)
        if row % 5 > 2:
            sheet.put(row, x + 1, 4.6)

    for step in range(5):
        lay(sheet, np.full((1, 5 - step), 1.2), (left + WIDE - 5 + step, 84 + step), 'stone')
        sheet.put(84 + step, left + WIDE - 6 + step, 5.4)


def stained(sheet, left):
    """Dark streaks where the roof drips, and rings of pale lichen beside them."""
    for x, foot in ((left + 3, 82), (left + 4, 88), (left + 5, 79), (left + 8, 74)):
        sheet.tone[SHAFT[0]:foot, x] -= 1.5

    for x, y in ((left + 1, 71), (left + 6, 86), (left + 7, 67)):
        lay(sheet, np.array([[np.nan, 6, 5.6], [6, 4.6, 6], [5.6, 6, np.nan]]), (x, y), 'odd_stone')


def carved(sheet, left, row, worn):
    for down, line in enumerate(LOTUS):
        for across, letter in enumerate(line):
            if letter != '.' and down >= worn:
                sheet.tone[row + down, left + 1 + across] += 1.2 if letter == 'l' else -1.5


def mended(sheet, left):
    """The odd stone in it is newer: sharper, a wedge of wood driven in under it."""
    lay(sheet, np.full((1, WIDE), 6.2), (left + 1, SHAFT[0] + 6), 'odd_stone')
    lay(sheet, np.array([[5, 4, 3], [3, 2, 1]]), (left + 6, SHAFT[0] + 17), 'old_timber')


def shafts(pixels):
    sheet = Sheet(pixels.shape[1], pixels.shape[0], 83)
    for left, stack in zip(PILLARS, DRUMS):
        drums(sheet, left, stack)

    first, second, third, fourth = PILLARS
    cracked(sheet, first)
    stained(sheet, second)
    mended(sheet, third)
    for which, row, worn in CARVED:
        carved(sheet, PILLARS[which], row, worn)

    rooted(sheet, [(fourth + 8, SHAFT[0]), (fourth + 5, 72), (fourth + 8, 82), (fourth + 4, SHAFT[1])], 2)
    moss(sheet, first + 1, first + 7, 89, 4)
    moss(sheet, third + 4, third + 11, 80, 4)
    top, foot = SHAFT
    # the roof's shade falls aslant over their heads
    for left in PILLARS:
        for x in range(left, left + WIDE + 1):
            sheet.tone[top:max(top, top + 8 - round((x - left) * 0.7)), x] -= 1

    drawn = np.asarray(sheet.painted())
    for left in PILLARS:
        part = slice(left - 1, left + WIDE + 2)
        own = drawn[top:foot, part]
        edge = np.zeros_like(own)
        solid = own[..., 3] > 0
        edge[(np.roll(solid, 1, 1) | np.roll(solid, -1, 1)) & ~solid] = (*OUTLINE['moat'], 255)
        pixels[top:foot, part] = np.where(solid[..., None], own, edge)
