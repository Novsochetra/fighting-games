"""The top course of the court's kit: its slabs (`pk_court_slabs.py`) over a laterite kerb. What is seen of the court is painted
over it for its very columns (`pk_court_painted_way.py`, `pk_court_painted_floor.py`); this is the ground a tour or a tool lays anew.
Every joint of the slabs lies on a cell's edge, so a ledge or a step always ends in a whole slab.
"""
import numpy as np

from pk_court_laterite import painted
from pk_court_sand import AIR
from pk_court_slabs import TALL, slab
from pk_sheet import clear, solid
from pk_sheet_runs import CELL, LIP
from pk_sheet_stones import INK

# a slab's rows under the air over it, with the joint it lies on
SLAB = 8
# how far down the cell of stone the joint under the slabs lies, and the kerb's height under it
BED, KERB = SLAB - 1, 7


def slab_of(width, tone, wear='', seed=1):
    """A slab as wide as its cells less the joint, under the air that sand may lie in."""
    out = clear(AIR + SLAB, width - 1)
    out[AIR:AIR + TALL] = painted(slab(width - 1, wear, seed), tone)

    return out


def jointed(one):
    """A slab and the joint on its right, a notch in the walk line."""
    joint = clear(len(one), 1)
    joint[AIR + 1:] = [*INK, 255]
    joint[AIR] = [*(one[AIR, -1, :3] * 0.5), 255]

    return np.concatenate([one, joint], axis=1)


def outlined(run, ink=INK):
    """The painter's line along the top of the stone, where nothing lies over it."""
    out = run.copy()
    bare = ~solid(run)[AIR - 1] & solid(run)[AIR]
    out[AIR - 1, bare] = [*ink, 255]

    return out


def laid(slab_part, kerb):
    """Slabs over a kerb as a run of two cells: blades and sand in the upper one, stone in the lower one."""
    out = clear(2 * CELL, slab_part.shape[1])
    first = LIP - 1 - AIR
    out[first:first + len(slab_part)] = slab_part
    out[LIP + BED] = [*INK, 255]
    out[LIP + BED + 1:] = kerb

    return out


def paved(slabs, kerb):
    return laid(outlined(np.concatenate([jointed(one) for one in slabs], axis=1)), kerb)
