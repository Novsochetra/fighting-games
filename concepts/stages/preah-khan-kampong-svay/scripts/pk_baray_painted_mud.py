"""The bed of the lake behind the bank, at the isle's own distance: plates of `baray-lake` with a bay wherever there is water, and
thin plates on it, each with the clay in the crack round it."""
import numpy as np

from pk_baray_painted_bed import SHORE, bed, shore
from pk_baray_painted_plates import STRIP, mud, plate
from pk_wall_painted_cut import flip, lay_on
from pk_wall_painted_stones import moved, parts

SCREEN = 216
# how many rows higher than painted it lies, and how many it goes on under the bank
HIGHER, DEEPER = 4, 14
FOOT_OF_MUD = 170 - HIGHER + DEEPER
# where the sheet has nothing but clay
CLAY = (8, 188)


def ground(columns, dry, slits=False):
    """`columns`: those of the painting, over and over again; `dry`: where there is no bay, row by row. `slits`: with the far
    water still showing in its cracks there."""
    bank, on = shore(), np.zeros((SCREEN, len(columns), 4))
    around, high = columns % bank.shape[1], len(bank) - HIGHER
    on[:high] = bank[HIGHER:, around]

    # its last rows once more, the other way
    rows = np.arange(FOOT_OF_MUD)[:, None]
    deep = rows[:, 0] + HIGHER
    under = bed()[np.minimum(deep, 2 * (len(bank) - 2) - deep)][:, around]
    below = np.maximum.accumulate(on[:FOOT_OF_MUD, :, 3], 0) > 0
    dry = dry & ((rows > SHORE[0]) | below & (on[:FOOT_OF_MUD, :, 3] == 0) & (not slits))
    on[:FOOT_OF_MUD][dry] = under[dry]

    return on


def beside(mask):
    """How many of its four neighbours each pixel has in a mask."""
    return np.sum([moved(mask, step) for step in ((0, 1), (0, -1), (1, 0), (-1, 0))], 0)


def laid(on, name, turned, column, row):
    """A thin plate on the bed, with the sheet's clay in the crack round it and wherever its own shadow has a hole."""
    piece = np.pad(flip(plate(name)) if turned else plate(name), ((2, 0), (1, 1), (0, 0)))
    found = parts(piece[..., 3] > 0)
    own = found == np.bincount(found[found > 0]).argmax()
    piece[~(own & (beside(own) > 1))] = 0
    own = piece[..., 3] > 0
    around = np.any([moved(own, step) for step in ((-1, 0), (-2, 0), (0, 1), (0, -1), (1, 0))], 0)
    around = (around | (beside(around) > 1)) & ~own
    high, wide = own.shape
    there = on[row - 2:row - 2 + high, column - 1:column - 1 + wide]
    crack = around[:len(there)] & (there[..., 3] > 0)
    left, top = CLAY[0] - STRIP[0], CLAY[1] - STRIP[1]
    there[crack] = mud(STRIP)[top:top + len(there), left:left + wide][crack]

    return lay_on(on, piece, column - 1, row - 2)
