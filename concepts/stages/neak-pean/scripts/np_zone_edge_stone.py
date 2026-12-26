"""The laterite of Baray's Edge, cut from the paintings in ../chatgpt/rework: the dyke wall's three
stretches, its single stones and the arches. One gentle grade for
all of them, so stone that meets agrees; the painter's colours stay."""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import MISSION, graded, painting, pieces

REWORK = MISSION / 'chatgpt/rework'
# the lake's haze takes a little of the red
MORNING = dict(multiply=(0.94, 0.96, 0.95), saturation=0.88)
# straw, not gold: the sun keeps the only gold
TURF = dict(multiply=(0.86, 0.86, 0.76), saturation=0.64)


@lru_cache(maxsize=None)
def cut(name, width, colours=36):
    """A painting of the order, `width` game pixels across, in the morning's light."""
    light = TURF if name == 'edge-turf' else MORNING

    return graded(painting(str(REWORK / f'{name}.png'), width=width, colours=colours), **light)


# each stretch's rows in the painting; all three join themselves and each other
STRETCHES = {'courses': (10, 102), 'broken': (122, 214), 'slumped': (240, 331)}


def stretch(name):
    top, foot = STRETCHES[name]

    return np.asarray(cut('e-wall', 512))[top:foot]


def joined(mask):
    """Connected pieces, four ways, numbered from 1."""
    labels = np.zeros(mask.shape, int)
    count = 0
    for start in zip(*np.nonzero(mask)):
        if labels[start]:
            continue

        count += 1
        labels[start] = count
        stack = [start]
        while stack:
            row, column = stack.pop()
            for near in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
                inside = 0 <= near[0] < mask.shape[0] and 0 <= near[1] < mask.shape[1]
                if inside and mask[near] and not labels[near]:
                    labels[near] = count
                    stack.append(near)

    return labels


def around(mask):
    edge = np.pad(mask, 1)

    return edge[:-2, 1:-1] | edge[2:, 1:-1] | edge[1:-1, :-2] | edge[1:-1, 2:] | mask


@lru_cache(maxsize=None)
def faces():
    """Each stone's lit face in the wall's painting: what lies between the dark joints."""
    pixels = np.asarray(painting(str(REWORK / 'e-wall.png'), width=512, colours=36)).astype(float)
    bright = (pixels[..., 3] > 0) & (pixels[..., :3] @ np.array([0.3, 0.59, 0.11]) > 44)
    core = bright & ~around(~bright)

    return joined(core)


@lru_cache(maxsize=None)
def stone(row, column):
    """The one stone whose face lies at a spot of the painting, whole, with its own dark outline."""
    labels = faces()
    reach = (slice(max(row - 2, 0), row + 3), slice(max(column - 2, 0), column + 3))
    mine = labels == labels[reach].max()
    for _ in range(2):
        mine = around(mine)

    # its pits are as dark as a joint
    beside = joined(~np.pad(mine, 1))
    mine |= (beside != beside[0, 0])[1:-1, 1:-1]
    ys, xs = np.nonzero(mine)
    only = np.asarray(cut('e-wall', 512)).copy()
    only[~mine] = 0

    return Image.fromarray(only[ys.min():ys.max() + 1, xs.min():xs.max() + 1])


def arches():
    """The culvert, the round vault and the narrow one, each as wide as the hollow it stands in."""
    wide, close = (sorted(pieces(cut('e-arches', width), smallest=400), key=lambda one: -one.width) for width in (236, 268))

    return wide[0], close[1], close[2]
