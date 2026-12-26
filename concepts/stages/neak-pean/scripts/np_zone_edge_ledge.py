"""The ledge across the sluice's first pillar, where a fighter steps off the dyke's turf: a course like the one
under the second pillar's cap, out of the same painting, and the turf that has crept over its near end."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS

# the course in the sluice's picture (left, top, right, foot), its middle rows left out, and the row and column
# it lies at under the first pillar's cap
COURSE, LEFT_OUT, AT = (100, 24, 136, 34), (4, 6), (33, 1)
# where the sluice's picture lies in that of the dyke, which has turf under the pillar too, and which rows of
# each of its columns have crept over the stone
IN_DYKE, FROM = (220, -2), 26
CREPT = [41, 40, 39, 39, 38, 38, 37, 37, 36, 36, 35, 35, 34, 34, 33]


def ledged(gate):
    pixels = np.asarray(gate).copy()
    left, top, right, foot = COURSE
    course = np.delete(pixels[top:foot, left:right], range(*LEFT_OUT), axis=0)
    solid = course[..., 3] > 0
    place = (slice(AT[0], AT[0] + course.shape[0]), slice(AT[1], AT[1] + course.shape[1]))
    pixels[place][solid] = course[solid]

    column, row = IN_DYKE
    dyke = np.asarray(Image.open(BACKDROPS / 'dress/ed-dyke-b.png').convert('RGBA'))
    turf = dyke[FROM + row:FROM + row + 20, column:column + len(CREPT)]
    crept = (turf[..., 3] > 0) & (np.arange(FROM, FROM + 20)[:, None] < np.array(CREPT))
    pixels[FROM:FROM + 20, :len(CREPT)][crept] = turf[crept]

    return Image.fromarray(pixels)
