"""The second cart's ox: the painted cream one in a red-brown coat, pixel for pixel, his horns, his yoke and the pole as they
were. His muzzle, his belly and the insides of his legs stay pale, as they are on the oxen of the plain.
"""
import numpy as np

from pk_boats_lib import lightness, mask_of
from pk_boats_light import far_side, hues, ramped
from pk_boats_ox import BODY, FORE, HIND, TAIL

COAT = [(0, (14, 14, 24)), (40, (30, 28, 36)), (70, (46, 36, 42)), (100, (66, 44, 44)), (130, (88, 54, 46)), (165, (116, 68, 50)),
        (195, (142, 84, 56)), (225, (172, 108, 68)), (255, (210, 150, 100))]
# wood, rope and horn are more vivid than hide
VIVID = 0.5
# the muzzle's own ring, round the nostril
MUZZLE = [(233, 88), (243, 90), (243, 100), (233, 100)]


def far_brown(image):
    """A far leg of his: two steps down, a little of the shade's teal in it."""
    out = far_side(image)
    solid = image[..., 3] > 0
    own = image[solid, :3] * np.array([0.44, 0.46, 0.52])
    out[solid, :3] = (own * 0.72 + out[solid, :3] * 0.28).astype(np.uint8)

    return out


def browned(cells):
    out = []
    for cell in cells:
        shape = cell.shape
        ox = mask_of(shape, BODY, HIND, FORE, TAIL)
        # the legs of the four painted steps lie outside those of the one they are cut from
        ox[112:, 130:] = True
        horns = mask_of(shape, [(212, 60), (234, 60), (234, 78), (212, 76)])
        _, vivid, high = hues(cell)
        hide = ox & (cell[..., 3] > 0) & (vivid < VIVID) & (high > 52) & ~horns
        hide[:, :136] = False
        coat = cell.copy()
        colour = ramped(lightness(cell), COAT)
        pale = mask_of(shape, MUZZLE)
        share = np.where(pale, 0.35, 0.94)[..., None]
        coat[hide, :3] = (cell[..., :3] * (1 - share) + colour * share)[hide].astype(np.uint8)
        out.append(coat)

    return out
