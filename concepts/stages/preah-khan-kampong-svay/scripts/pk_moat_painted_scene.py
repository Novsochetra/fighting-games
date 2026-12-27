"""`moat-scene`, ChatGPT's painting of the Lily Moat, taken apart: which of its pixels are the serpent on its bridge, which the far
bank, which the sky. The outlines are read off the painting by its own columns and rows; nothing here makes a pixel."""
from functools import cache

import numpy as np

from pk_wall_painted_cut import LUMA, painting
from pk_wall_painted_stones import closed_in, parts

SCENE, SHEET = 'moat-scene', 'moat-parts'
WIDE, HIGH = 384, 216
# the camera of the painted screen, and where on it the painting's first column and its line of the water come to lie: 6 columns to
# the right and 2 rows down, so that the far bank meets the water on row 135
CAMERA, ACROSS, DOWN = 84, 6, 2
# the first row of the wall, and that of the water
CREST, SHORE = 101, 133

# the serpent, row by row: from which row on its first column is so far right, and its last one so far left. Over the wall the sky
# shows it by itself
NECK = ((98, 183), (100, 184), (101, 185), (103, 186), (104, 187), (105, 189), (107, 191), (108, 193), (109, 195), (110, 197),
        (111, 199), (112, 201), (113, 202), (114, 203), (115, 205), (116, 206), (118, 207), (119, 208), (121, 209), (124, 209))
CHEST = ((98, 253), (99, 252), (100, 251), (102, 250), (103, 249), (105, 248), (107, 247), (110, 246), (128, 245), (132, 244),
         (133, 243), (136, 242), (137, 241), (139, 240), (141, 239), (144, 241), (145, 240), (146, 243), (150, 250))
# its body is the railing: the first column of each row, the row its foot is on, and the blocks it lies on, first column and past
BODY = ((124, 94), (125, 93), (126, 91), (127, 90), (130, 89), (134, 90), (136, 91), (137, 92))
BODY_FOOT, SLAB = 139, 150
BLOCKS = ((92, 105), (114, 127), (138, 151), (163, 176), (188, 201))
PLINTH = ((139, 205), (144, 203), (146, 202), (148, 201))
# the bridge: the first column of each row, its last one, and under which row the painted water begins
BRIDGE = ((150, 60), (151, 59), (157, 38), (158, 37), (166, 38), (167, 37), (169, 30), (171, 29), (172, 29))
EAST, FOOT = ((150, 250), (151, 251), (157, 250), (169, 251)), 178
# the gate house over the wall: the first and the last column of each row; its open door
GATE = ((74, 338, 364), (75, 337, 364), (78, 338, 364), (79, 334, 367), (80, 334, 366), (82, 328, 373), (87, 330, 371),
        (88, 331, 371), (90, 332, 369), (93, 332, 370))
DOOR = (slice(95, 115), slice(347, 356))
ARCH = ((163, 90, 109), (166, 90, 110), (167, 88, 111), (169, 87, 112), (171, 86, 113))


# columns of the painted water that neither serpent nor sun lies on
OPEN_WATER = ((0, 28), (322, 384))


def along(steps, row):
    """What a list of steps, each from a row on, says at this one."""
    return [column for first, column in steps if first <= row][-1]


@cache
def scene():
    return painting(SCENE)


@cache
def air():
    """The tone of the open sky on every row: that of the columns that nothing stands in there."""
    art = scene()
    free = [column for first, past in ((60, 65), (126, 128), (143, 147), (262, 266), (322, 326)) for column in range(first, past)]
    rows = [np.median(art[row, free], 0) for row in range(CREST)]
    # lower down it is seen only in the gate's door
    rows += [np.median(art[row, 348:354], 0) for row in range(CREST, 115)]

    return np.array(rows)


def off_the_air(top, below, left, past):
    """How far every pixel of a part is from the sky of its row, in the colour that differs most."""
    return np.abs(scene()[top:below, left:past] - air()[top:below, None]).max(2)


@cache
def serpent():
    """The mask of the serpent, its blocks and its bridge down to the water."""
    mask = np.zeros((HIGH, WIDE), bool)
    mask[48:98, 177:262] = off_the_air(48, 98, 177, 262) > 17
    for row in range(98, SLAB):
        first = along(NECK, row) if row < BODY_FOOT else along(PLINTH, row)
        mask[row, first:along(CHEST, row) + 1] = True
    for row in range(BODY[0][0], BODY_FOOT):
        mask[row, along(BODY, row):along(NECK, row)] = True
    for first, past in BLOCKS:
        mask[BODY_FOOT:SLAB, first:past] = True
    for row in range(SLAB, FOOT):
        mask[row, along(BRIDGE, row):along(EAST, row) + 1] = True
    mask[:98] = closed_in(largest(mask))[:98]
    for row in range(ARCH[0][0], FOOT):
        left, right = [ends for first, *ends in ARCH if first <= row][-1]
        mask[row, left:right] = False

    return mask


def largest(mask):
    found = parts(mask)
    names, counts = np.unique(found[found > 0], return_counts=True)

    return found == names[counts.argmax()]


@cache
def bank():
    """The mask of the far bank: trees, pillars, wall and gate house, without what the serpent hides of it."""
    mask = np.zeros((HIGH, WIDE), bool)
    mask[86:115] = off_the_air(86, 115, 0, WIDE) > 24
    mask[70:CREST, 264:WIDE] = False
    for row in range(GATE[0][0], CREST):
        left, last = [ends for first, *ends in GATE if first <= row][-1]
        mask[row, left:last + 1] = True
    mask[CREST:115, 84:WIDE] = mask[115:SHORE + 1] = True
    mask[DOOR] = False

    return mask & ~serpent()


@cache
def still():
    """The tone of the painted water on every row from the bank down, without the light on it."""
    columns = np.concatenate([np.arange(*ends) for ends in OPEN_WATER])
    art = scene()[SHORE:, columns]
    quiet = np.argsort(art @ LUMA, 1)[:, 4:len(columns) // 3]
    rows = np.pad(np.median(np.take_along_axis(art, quiet[..., None], 1), 1), ((2, 2), (0, 0)), 'edge')

    return np.median(np.stack([rows[step:len(rows) - 4 + step] for step in range(5)]), 0)


def without_specks(mask, least):
    """A mask without what is smaller than so many pixels."""
    found = parts(mask)
    names, counts = np.unique(found, return_counts=True)

    return mask & np.isin(found, names[counts >= least])
