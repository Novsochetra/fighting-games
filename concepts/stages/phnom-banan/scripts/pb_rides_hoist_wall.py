"""The chimney the hoist climbs, 672 x 1104: from the Deep's roof up through slate, a pocket of pale
limestone, umber rock held by roots and the old well's laterite, to the paving of the five towers.

The deck's middle keeps to column `DECK`. Rows count down from the paving's walk line; the last one lies
right over the Deep's first, and the first 64 are the ones its opening in the paving shows.
"""
import numpy as np

from pb_kit_cave_matter import noise
from pb_rides_matter import KIND, deep_wall, flowstone, lamplight, lit, slate, summit_wall, where
from pb_rides_shaft import band, behind, jutting, laid_edge, opening, overlaid, shifted, side_of, sides

SIZE = WIDE, TALL = 672, 1104
DECK = 332
# the world's column on the picture's first one, as the ride leaves the Deep and as it ends
DEEP_COLUMN, SUMMIT_COLUMN = 6876, 7560 + 64 - DECK
# rows where one rock gives way to the next, and the floor of the raiders' landing
WELL, EARTH, LIME, LANDING = 236, 456, 790, 720
WELL_SIDES = 262, 402
LEFT = ((0, 262), (225, 262), (252, 250), (330, 226), (420, 240), (500, 222), (556, 206), (640, 188), (716, 186), (740, 196),
        (790, 238), (860, 226), (930, 206), (1000, 230), (1050, 256), (1103, 272))
RIGHT = ((0, 402), (225, 402), (252, 416), (330, 440), (420, 428), (500, 444), (556, 462), (640, 478), (716, 480), (740, 470),
         (790, 428), (860, 446), (930, 462), (1000, 446), (1050, 432), (1103, 436))
# shelves standing out of the rock: row, how far, how deep their undersides are
LEFT_JUTS = ((306, 22, 26), (398, 26, 34), (828, 30, 40), (948, 38, 46), (1034, 18, 40))
RIGHT_JUTS = ((284, 18, 22), (356, 30, 40), (842, 24, 34), (906, 32, 44), (996, 30, 44))
# flames: x, row, how far their light goes, how strong
LAMPS = ((222, 986, 140, 1.2), (458, 872, 126, 1.1), (206, 676, 130, 1.0), (500, 592, 96, 1.1), (462, 676, 120, 0.9))


def edges():
    ran = (np.arange(TALL) > EARTH + 14) & (np.arange(TALL) < LIME)
    left = jutting(side_of(TALL, LEFT, 61, 1, ran), LEFT_JUTS, 1)
    right = jutting(side_of(TALL, RIGHT, 67, -1, ran), RIGHT_JUTS, -1)
    # the well was laid by hand: its sides stand straight, a stone out here and there
    straight = np.arange(TALL) < WELL - 14

    return np.where(straight, WELL_SIDES[0] + laid_edge(TALL, 8), left), np.where(straight, WELL_SIDES[1] + laid_edge(TALL, 9), right)


def borders():
    """Which pixels are of the well, over the umber rock's foot, and over the limestone's."""
    lime = band(SIZE, -999, LIME, 37, 34, 0.09)
    # stone that ran: its foot hangs in tongues
    lime |= shifted(lime, 0, 9) & (noise(SIZE, (7, 200), 38) > 0.1) | shifted(lime, 0, 17) & (noise(SIZE, (6, 200), 39) > 0.45)

    return band(SIZE, -999, WELL, 47, 9), band(SIZE, -999, EARTH, 43, 24, -0.06), lime


def rock(well, earth, lime):
    """The hill's own matter on every pixel, before the shaft is cut in it."""
    beds = slate(SIZE, 211)
    umber = beds[0] - 0.2, np.where(beds[1] == KIND['slate'], KIND['umber'], beds[1])

    out = where(band(SIZE, 1060, 9999, 31, 14), deep_wall(SIZE, (DEEP_COLUMN, -TALL)), beds)
    out = where(lime, flowstone(SIZE, 24, 19, 170), out)
    out = where(earth, umber, out)
    tones, kinds = where(well, summit_wall(SIZE, (SUMMIT_COLUMN, 216 - 64)), out)

    return overlaid(overlaid(overlaid(tones, lime), earth), well), kinds


def gloom(rows):
    """How far down the ramps the rock lies by its height alone: dark over the Deep's roof and under
    the well, where the lantern is all the light there is."""
    return np.interp(rows, (0, 40, 120, 230, 330, 450, 540, 760, 830, 1050, 1104), (0, 0.2, 0.7, 1.0, 0.9, 0.9, 0.2, 0.2, 0.5, 0.5, 0))


def wall():
    marks = borders()
    tones, kinds = rock(*marks)
    open_ = opening(SIZE, *edges())
    rows = np.arange(TALL)[:, None]
    deep = np.interp(rows, (0, 60, 236, 320, 460, 540, 780, 840, 1104), (0.9, 1.3, 1.5, 1.0, 1.0, 1.7, 1.7, 1.6, 0.7))
    tones = np.where(open_, behind(tones, open_, deep), sides(tones, open_)) - gloom(rows)
    tones += noise(SIZE, (90, 120), 71) * 0.3
    light = lamplight(SIZE, LAMPS)

    return lit((tones, kinds), light), dict(open=open_, light=light, well=marks[0], lime=marks[2])
