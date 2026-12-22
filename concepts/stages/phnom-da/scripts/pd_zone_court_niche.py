"""The causeway's lamp niche and its drain's lip, in the court kit's sandstone, lit from the left."""
import random

import numpy as np
from PIL import Image

from pd_kit_atlas import lay
from pd_kit_court import MOSS, SAND
from pd_kit_matter import paint
from pd_zone_court_stone import SHADE, blank, stone_face

SOOT_BLACK = (30, 18, 20)


def niche(seed=21):
    """A lamp niche: a small stepped hollow in a sandstone frame, its clay lamp unlit."""
    rng = random.Random(seed)
    tones = blank(18, 22)
    tones[0:3, 2:16] = np.array([5.4, 4.0, 1.2])[:, None]
    tones[3:, 0:4] = np.array([5.2, 4.0, 3.2, 1.2])
    tones[3:, 14:18] = np.array([4.8, 3.6, 2.6, 1.0])
    tones[19:, :] = np.array([5.5, 3.8, 1.4])[:, None]
    face = paint(stone_face(tones, rng), SAND)
    inside = np.full((22, 18), np.nan)
    inside[3:19, 4:14] = 0.4
    inside[3:6, (4, 5, 12, 13)] = np.nan
    inside[14:19, 4:14] = 1.2
    picture = Image.fromarray(lay(paint(inside, SHADE), face))
    lamp = (((17, 5), 6, (122, 62, 40)), ((18, 6), 5, (92, 44, 32)), ((16, 5), 1, (176, 104, 66)), ((16, 11), 1, (96, 50, 38)))
    for (row, left), wide, colour in lamp:
        for x in range(left, left + wide):
            picture.putpixel((x + 1, row), (*colour, 255))

    return picture


# the corner knocked off its frame, how much of each row from its right end; the soot over its hollow,
# from the lintel up, and how strong
BROKEN, SOOT_ROWS = (6, 5, 3, 3, 2, 1), 6
SOOT = ((6, 11, 90), (7, 11, 80), (7, 12, 64), (8, 12, 50), (8, 11, 36), (9, 11, 22))


def worn_niche():
    """The other one, by the tower: a corner of its frame gone, a crack down its side, soot over it from
    the lamp that burns lower in it, moss on its sill."""
    whole = np.asarray(niche(34))
    width = whole.shape[1]
    out = np.zeros((whole.shape[0] + SOOT_ROWS, width, 4), np.uint8)
    out[SOOT_ROWS:] = whole
    for row, gone in enumerate(BROKEN, SOOT_ROWS):
        out[row, width - gone:] = 0
        out[row, width - gone - 1, :3] = SAND[2]
    for row, x in enumerate((15, 15, 16, 17), SOOT_ROWS + 9):
        out[row, x, :3] = SAND[1]
    # on the stones it only darkens what is there
    out[SOOT_ROWS:SOOT_ROWS + 3, 6:12, :3] = out[SOOT_ROWS:SOOT_ROWS + 3, 6:12, :3] * 0.62
    for up, (left, right, strong) in enumerate(SOOT, 1):
        out[SOOT_ROWS - up, left:right] = (*SOOT_BLACK, strong)
    # the lamp is a flat one
    out[SOOT_ROWS + 16, 5:13, :3] = SHADE[1]
    moss = np.full(out.shape[:2], np.nan)
    for x, (rise, hangs) in enumerate(((1, 3), (2, 2), (2, 1), (1, 1), (1, 0)), 0):
        moss[SOOT_ROWS + 19 - rise:SOOT_ROWS + 19 + hangs, x] = 1.6
        moss[SOOT_ROWS + 19 - rise, x] = 3.4
    out = lay(out, paint(moss, MOSS))

    return Image.fromarray(out)


def spout(seed=12):
    """A drain's lip out of the wall, a dark slot over it: a run-off starts on its last row."""
    rng = random.Random(seed)
    tones = blank(16, 10)
    tones[0:6, 0:16] = 3.0
    tones[0], tones[0:6, 0], tones[0:6, 15] = 4.4, 4.6, 1.0
    tones[2:5, 5:11] = np.nan
    tones[5:9, 3:13] = np.array([5.2, 3.8, 2.6, 0.9])[:, None]
    dark = blank(16, 10)
    dark[2:5, 5:11] = 0

    return Image.fromarray(lay(paint(dark, SHADE), paint(stone_face(tones, rng), SAND)))


def niches():
    return {'court-niche': niche(), 'court-niche-worn': worn_niche(), 'court-spout': spout()}
