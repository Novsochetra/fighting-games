"""A lamp's light on a wall takes whole stones: which pixels are one, told by the dark lines between them, and how much of the
light each has. The passages and the hoist's shaft are both lit by it.
"""
import numpy as np
from scipy.ndimage import distance_transform_edt, label

from bm_scene_pass_amber import STEPS

# a line between two stones of the ground or of a ledge, and the least of them that is one
LINE, LEAST = 0.235, 7
# how much one stone may differ from the next in how far a lamp is from it, and how much of a stone's
# light is its middle's
SET_BACK, EVEN = 0.03, 0.86
# the least a stone has that is lit, and the most of one that is not
LIT, UNLIT = 1.2 / STEPS, 0.5 / STEPS


def by_lines(light, there, line=LINE):
    """The stones between dark lines, and every line to the stone beside it."""
    names, count = label(there & (light > line))
    size = np.bincount(names.ravel(), minlength=count + 1)
    names[size[names] < LEAST] = 0

    return nearest(names, there)


def nearest(names, there):
    if not names.any():
        return names

    beside = distance_transform_edt(names == 0, return_distances=False, return_indices=True)

    return np.where(there, names[tuple(beside)], 0)


def stone_by_stone(share, names, count):
    """A stone is about as light on one side as on the other, and one set back from its neighbours is darker. It is lit all
    over or not at all, by its middle, so a round ends on joints and on nothing else."""
    size = np.maximum(np.bincount(names.ravel(), minlength=count), 1)
    middle = np.bincount(names.ravel(), share.ravel(), minlength=count) / size
    middle += np.random.default_rng(7).uniform(-SET_BACK, SET_BACK, count) * (middle > SET_BACK)
    whole = (1 - EVEN) * share + EVEN * middle[names]
    whole = np.where(middle[names] > 0.8 / STEPS, np.maximum(whole, LIT), np.minimum(whole, UNLIT))

    return np.where(names > 0, np.maximum(whole, 0), share)
