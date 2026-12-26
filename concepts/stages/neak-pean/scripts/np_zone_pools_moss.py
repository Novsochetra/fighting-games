"""The cushion of moss at the foot of the Conduit's fallen courses (`dress/pl-moss`): one lobe of the moss the
painter laid on the great root of `d-roots`, by its own outline, at that painting's grain."""
import numpy as np
from PIL import Image, ImageDraw

from np_art import graded
from np_dress_water_tools import outlined
from np_fit import folded
from np_jade_ink import inked
from np_zone_conduit_cells import art

GRAIN, FROM = 235, (163, 153)
OUTLINE = [(0, 6), (2, 3), (5, 2), (6, 0), (8, 1), (12, 0), (14, 3), (16, 4), (16, 8), (15, 11), (12, 11), (10, 9), (7, 11), (5, 10),
           (3, 11), (1, 10), (1, 8)]
# the moss the bark goes over into, and the shade of the cushion's foot with how far each column stops short
# of the last row
LIT, SHADE, UNEVEN = (158, 162, 80), (66, 78, 44), (1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1)


def lobe():
    left, top = FROM
    part = art('d-roots', GRAIN, 48)[top:top + 12, left:left + 17].copy()
    mask = Image.new('L', (17, 12))
    ImageDraw.Draw(mask).polygon(OUTLINE, fill=255)
    part[np.asarray(mask) == 0] = 0

    return part


def rooted(moss):
    """The root's pale bark left in it goes over into the moss, and its underside, that lay over the round of
    the root, comes down in its own shade."""
    solid = moss[..., 3] > 0
    moss[solid & (moss[..., 0] > moss[..., 1] * 1.08), :3] = LIT
    lowest = len(solid) - 1 - np.argmax(solid[::-1], 0)
    for column in np.flatnonzero(solid.any(0)):
        foot = len(solid) - UNEVEN[column % len(UNEVEN)]
        moss[lowest[column] + 1:foot, column] = (*SHADE, 255)

    return Image.fromarray(moss)


def cushion():
    toned = graded(rooted(lobe()), multiply=(0.64, 0.7, 0.74), saturation=0.8)

    return {'pl-moss': outlined(folded(inked(toned), 9), ink=(26, 36, 24), bare=0)}
