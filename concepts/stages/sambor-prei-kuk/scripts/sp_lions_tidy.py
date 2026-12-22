"""What a hand would clean up in a turned frame: specks beside the lion, pinholes in it, lone pixels
standing out of its edge, and the sky showing through a joint."""
import numpy as np
from scipy.ndimage import convolve, label

from sp_lions_paint import CLEAR

SPECK = 14
# the sky between two legs is bigger than this, and a slit in a joint at least so high
HOLE, SLIT = 12, 3
ROUND = np.array([[1, 1, 1], [1, 0, 1], [1, 1, 1]])
SIDES = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
UPRIGHT = np.array([[0, 1, 0], [0, 1, 0], [0, 1, 0]])
# the darkest colour of the palette, as deep in a joint
DARK = 0


def sizes_of(mask, joined=None):
    """Every pixel's share of the mask: how many pixels its own piece of it has, 0 outside it."""
    pieces, _ = label(mask, joined)
    sizes = np.bincount(pieces.ravel())
    sizes[0] = 0

    return sizes[pieces]


def without_specks(frame):
    return np.where(sizes_of(frame != CLEAR, np.ones((3, 3))) < SPECK, CLEAR, frame)


def without_pinholes(frame):
    solid = frame != CLEAR
    out = frame.copy()
    for y, x in zip(*np.nonzero(~solid & (convolve(solid.astype(int), SIDES, mode='constant') >= 4))):
        out[y, x] = np.bincount([frame[y - 1, x], frame[y + 1, x], frame[y, x - 1], frame[y, x + 1]]).argmax()

    return out


def without_open_joints(frame):
    """A hole of a few pixels, or a gap one pixel wide, is a joint that opened, not the space between
    two legs: it would blink as the lion moves."""
    solid = frame != CLEAR
    slits = sizes_of(~solid & np.roll(solid, 1, 1) & np.roll(solid, -1, 1), UPRIGHT) >= SLIT
    holes = sizes_of(~solid & ~slits)

    return np.where(slits | (holes > 0) & (holes <= HOLE), DARK, frame)


def without_spurs(frame):
    solid = (frame != CLEAR).astype(int)
    lone = (solid == 1) & (convolve(solid, SIDES, mode='constant') <= 1) & (convolve(solid, ROUND, mode='constant') <= 2)

    return np.where(lone, CLEAR, frame)


def tidied(frame):
    for cleaned in (without_pinholes, without_open_joints, without_spurs, without_specks):
        frame = cleaned(frame)

    return frame
