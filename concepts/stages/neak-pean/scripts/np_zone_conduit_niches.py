"""Two candle niches set into the Conduit's drain wall: the painted one of rework/d-throat-b, six of its pixels to
one, in the wall's own jade, so that it is built of the same stone; and the candle's light, which lies only inside
it, on its sill and on its left cheek:

    in conduit-drain                    26 x 38, twice
    fx/conduit-warm-niche-0..2          added to the picture
"""
import numpy as np
from PIL import Image

from np_rides_chamber import sharp
from np_zone_conduit_cells import few

GREY = np.array((0.3, 0.59, 0.11))
# the niche in the painting at 256 across; its outline, row by row from its first: (row, columns)
BOX = (211, 90, 239, 129)
OUTLINE = ((0, (11, 16)), (3, (9, 18)), (6, (6, 21)), (9, (3, 24)), (13, (1, 26)), (15, (0, 28)), (19, (1, 27)),
           (34, (1, 28)), (39, (1, 28)))
# a lily bud lies before its left foot in the painting; the sill's other end stands there too
BUD, SILL = (33, 39, 0, 6), 28
# where its middle and its top stand in the wall's picture
NICHES = ((155, 57), (630, 58))
# its stone in the drain's air, the open dark in it, and the wax
STONE, WAX = np.array((0.5, 0.72, 0.62)), np.array((0.92, 0.84, 0.62))
CANDLE = (11, 26, 18, 34)
# the candle's wick in the box, how far its light goes, and what it adds in each step
WICK, REACH = (14, 24), 15
STEPS = np.array([(0, 0, 0), (24, 13, 3), (52, 29, 7), (92, 53, 14)])


def shape():
    rows, columns = np.mgrid[0:BOX[3] - BOX[1], 0:BOX[2] - BOX[0]]
    left = np.interp(rows, [row for row, _ in OUTLINE], [ends[0] for _, ends in OUTLINE])
    right = np.interp(rows, [row for row, _ in OUTLINE], [ends[1] for _, ends in OUTLINE])

    return (columns >= np.round(left)) & (columns < np.round(right))


def painted():
    left, top, right, foot = BOX
    piece = sharp('d-throat-b', 256, 48)[top:foot, left:right].copy()
    rows, until, first, last = BUD
    piece[rows:until, first:last] = piece[rows:until, SILL - last:SILL - first][:, ::-1]

    return piece


def niche():
    piece = painted()
    grey = (piece @ GREY)[..., None]
    out = grey * STONE + 6
    first, top, last, foot = CANDLE
    wax = np.zeros(out.shape[:2], bool)
    wax[top:foot, first:last] = grey[top:foot, first:last, 0] > 105
    out[wax] = (grey * WAX * 0.86)[wax]
    values = np.dstack([out.clip(0, 255), np.where(shape(), 255, 0)])

    return Image.fromarray(few(values.round().astype(np.uint8), 18))


def with_niches(picture):
    out = picture.copy()
    piece = niche()
    for middle, top in NICHES:
        out.alpha_composite(piece, (middle - piece.width // 2, top))

    return out


def glow(frame):
    """What the candle lights: the hollow behind it, its sill, and the cheek on its left; never the wall outside."""
    grey = painted() @ GREY
    rows, columns = np.indices(grey.shape)
    dx, dy = columns - WICK[0], rows - WICK[1]
    near = np.clip(1.1 - np.hypot(dx, dy * 0.9) / (REACH + (0, 1, -1)[frame]), 0, 1)
    hollow = grey < 82
    cheek = (columns < 7) & (columns > 2) & (rows > 12) & (rows < 34)
    sill = rows > 33
    level = near * np.select([hollow, cheek, sill], [2.6, 4.4, 4.2], 1.4) * shape()
    colour = STEPS[np.clip(np.floor(level + 0.35), 0, 3).astype(int)]

    return Image.fromarray(np.dstack([colour, np.where(colour.any(-1), 255, 0)]).astype(np.uint8))
