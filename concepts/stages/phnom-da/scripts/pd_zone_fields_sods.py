"""Earth that hangs by what grows in it: the grass lip over a sheer corner."""
import numpy as np
from PIL import Image

from pd_kit_atlas import WALK, lay
from pd_kit_fields import CLAY, top
from pd_kit_matter import noise, paint
from pd_zone_fields_clay import body_tones, ringed_dark
from pd_zone_fields_under import strand


def lip(size=(32, 24)):
    """The grass that hangs out over a sheer corner's left, on earth held in its roots. Its row 8 is the
    walk line, its column 7 the corner."""
    width, height = size
    y, x = np.mgrid[0:height, 0:width]
    foot = 9 + np.interp(np.arange(width), [1, 4, 9, 16, 26, 31], [2, 7, 11, 6, 3, 0]) + noise((32, 16), (4, 3), 5)[0] * 1.4
    tones = body_tones(width, height, 71) - (y > foot[None] - 2) * 0.9 + (x < 4) * 0.8
    out = ringed_dark(paint(np.where((y >= 9) & (y < foot[None]) & (x >= 1), tones, np.nan), CLAY), 11)
    out = lay(out, top(width, 77, 'l')[WALK - 8:])
    for start, end in (((3, 14), (1, 23)), ((8, 16), (9, 23))):
        strand(out, start, ((start[0] + end[0]) / 2 + 1, 19), end, 1)

    return out


def sod_pieces():
    return {'fields-lip': Image.fromarray(lip())}
