"""What is done to a raider's layers: moved by whole pixels, laid one over another, recoloured by name.

A layer is a frame of his inks (bm_raider_rig.Stage), CLEAR where nothing is.
"""
import numpy as np

from bm_pieces import labelled
from bm_raider_inks import CLEAR

LINE = 0
BESIDE = ((0, 1), (0, -1), (1, 0), (-1, 0))


def moved(layer, along=0, up=0):
    """A whole layer shifted; what leaves the frame is lost."""
    out = np.full_like(layer, CLEAR)
    high, wide = layer.shape
    rows = slice(max(-up, 0), high - max(up, 0))
    columns = slice(max(along, 0), wide + min(along, 0))
    out[rows, columns] = layer[max(up, 0) : high + min(up, 0), max(-along, 0) : wide - max(along, 0)]

    return out


def rim_of(solid):
    """The pixels beside a shape, corners left open as the other raiders' are."""
    near = np.zeros_like(solid)
    for down, along in BESIDE:
        near |= moved(np.where(solid, 1, CLEAR), along, down) == 1

    return near & ~solid


def onto(under, layer, line=True):
    """A layer over what is there already, with a dark line round it where it lies on something: where
    it stands out against the air the raider's one outline goes round it at the end."""
    out = under.copy()
    solid = layer != CLEAR
    if line:
        out[rim_of(solid) & (under != CLEAR)] = LINE

    out[solid] = layer[solid]

    return out


def stacked(*layers):
    """Layers from the back to the front. One given as `(layer, False)` takes no line of its own."""
    first, *rest = (layer if isinstance(layer, tuple) else (layer, True) for layer in layers)
    out = first[0]
    for layer, line in rest:
        out = onto(out, layer, line)

    return out


def without_crumbs(layer, least=6):
    """No loose bits: a frayed end cut from its picture is a blot beside the figure."""
    labels, count = labelled(layer != CLEAR)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)

    return np.where(sizes[labels] < least, CLEAR, layer)


def swapped(layer, inks, swap, where=None):
    """Inks changed for others by their names, all over or only `where`."""
    out = layer.copy()
    for old, new in swap.items():
        mine = layer == inks.at[old]
        out[mine if where is None else mine & where] = CLEAR if new is None else inks.at[new]

    return out


def rounded(layer, inks, turns, where=None):
    """The edge a part turns from the light, its right and its underside, a step darker: `turns` says
    what each ink darkens to."""
    away = (moved(layer, -1, 0) == CLEAR) | (moved(layer, 0, 1) == CLEAR)

    return swapped(layer, inks, turns, away if where is None else away & where)
