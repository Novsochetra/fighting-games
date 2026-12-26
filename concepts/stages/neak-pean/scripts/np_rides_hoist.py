"""The hoist's shaft (`ride/np-hoist-shaft`), one tall wall from under the Four Pools' floor to the
Conduit's broken vault, from ChatGPT's paintings joined along their stones: the lake's bed and the pools' brick
with the pit through them (np_rides_lakebed.py), old steps, silt and what the lake left in it (`rework/o-shaft-a`), the laterite
wall with the raiders' galleries (np_rides_gallery.py), red earth with a boat and a bell
(`rework/o-shaft-b`) and the first courses of the Conduit's vault (np_zone_conduit_stone.py). What of its
foot hangs into the Conduit over the cradle is that zone's own dressing, `ride/np-hoist-mouth`.

The wall is as wide as the ride pans: the deck's middle is its column 332."""
import numpy as np
from PIL import Image

import np_rides_gallery
import np_rides_lakebed
import np_rides_ragged
from np_rides_edges import ends_beside
from np_rides_matter import saved
from np_rides_paint import GREY, calmed, joined, lit_down, whole
from np_zone_conduit_stone import crown

WIDE, DEEP, UNDER = 660, 640, 8
# the two tall paintings at their own 3 px to a game px, from which of their columns
PAINTED, FROM, COLOURS = 724, 32, 28
# the galleries' floor in the shaft
GALLERY_FLOOR = 352
# rows two neighbours share, and the row their join runs on in every stretch of columns
SILT_SHARED, SILT_STEPS = 34, (30, 10, 24, 4, 30, 14, 28, 6, 22)
EARTH_SHARED, EARTH_STEPS = 32, (30, 8, 30, 18, 2, 20, 31, 10, 30, 2, 20)
# the Conduit's own rows the wall's foot hangs down over, and what hangs there: (its first column in the wall, the
# painting's, how many)
HANGS_TO, HANGS = 32, ((272, 263, 104), (588, 100, 72))
# the first one's last stone, its corner gone: the wall's column it ends before, row by row, and its edge's dark
CHIPPED, EDGE_DARK = (376, 376, 375, 373, 373, 372, 370, 369, 367, 367, 366, 365), 0.45
# the vault's courses over the Conduit's top (`crown`), and their first column in the wall
CROWN, CROWN_FROM = 40, 224
# where each length of it breaks off at the right: from these columns of the vault's, course by course
CROWN_ENDS, CROWN_BREAKS = (42, 366), (6, 14, 9, 20, 12, 24)
# how far it comes in over the vault's end, course by course
OVER_END, OVER_BREAKS = 586, (25, 8, 17, 30, 22)
# the Conduit's first column in the wall
MOUTH = 272
# gold from the pools at the top, the raiders' own dark at the galleries, the drain's aqua at the foot
LIGHT = ((0, 1.0, 1.0, 0.94), (120, 0.92, 0.95, 0.9), (230, 0.76, 0.84, 0.84), (440, 0.62, 0.78, 0.8),
         (540, 0.6, 0.88, 0.9), (640, 0.56, 0.98, 1.02), (740, 0.54, 1.0, 1.06))
DULL = 0.72


def painted(name):
    return whole(name, PAINTED, COLOURS)[:, FROM:FROM + WIDE].astype(float)


def stack():
    """The three walls joined, the galleries' floor on its row."""
    steps = np_rides_lakebed.bricks(painted('o-shaft-a'))
    gallery = np_rides_gallery.wall()
    top = GALLERY_FLOOR - np_rides_gallery.FLOOR
    sheet = joined(steps[:top + SILT_SHARED], gallery, SILT_SHARED, SILT_STEPS, 60, same=False)

    return joined(sheet, painted('o-shaft-b'), EARTH_SHARED, EARTH_STEPS, 60, same=False)


def quiet(sheet):
    """The red of it held back, so that bronze raiders read before it."""
    grey = (sheet @ GREY)[..., None]

    return lit_down(grey + (sheet - grey) * DULL, LIGHT)


def crowned(sheet):
    """The uppermost courses of the Conduit's own vault, which the wall stands on."""
    courses = np.asarray(crown(CROWN)).astype(float)[:, :WIDE - CROWN_FROM].copy()
    for start in CROWN_ENDS:
        ending = courses[:, start:start + 30]
        ending[~ends_beside(ending[..., :3], CROWN_BREAKS, 0.8, 0.1)] = 0

    solid = courses[..., 3] > 0
    sheet[DEEP - CROWN:DEEP, CROWN_FROM:][solid] = courses[solid][:, :3]


def foot(sheet):
    """The wall's last stones broken off over the Conduit, clear under them and over the vault's own."""
    part = np.zeros((HANGS_TO, WIDE, 3))
    part[:len(sheet) - DEEP] = sheet[DEEP:DEEP + HANGS_TO]
    kept = np.zeros(part.shape[:2], bool)
    for at, first, wide in HANGS:
        columns = slice(at, at + wide)
        stones = np_rides_ragged.broken(first, wide, part[:8, columns])
        part[:, columns], kept[:, columns] = np_rides_ragged.hung(part[:, columns], stones)

    for row, end in enumerate(CHIPPED):
        kept[row, end:MOUTH + HANGS[0][2]] = False
        part[row, end - 1] *= EDGE_DARK

    # the wall lies over the vault's end stone by stone
    over = slice(OVER_END, OVER_END + 40)
    kept[:, over] &= ~ends_beside(part[:, over], OVER_BREAKS, 0.8, 0.12)

    return Image.fromarray(np.dstack([part * kept[..., None], kept * 255]).astype(np.uint8))


def build():
    sheet = calmed(quiet(stack()))
    np_rides_lakebed.on_the_bed(sheet)
    crowned(sheet)
    np_rides_lakebed.build()
    saved(Image.fromarray(sheet[:DEEP + UNDER].astype(np.uint8)), 'np-hoist-shaft', 128)
    saved(foot(sheet).crop((MOUTH, 0, WIDE, HANGS_TO)), 'np-hoist-mouth', 64)


if __name__ == '__main__':
    build()
