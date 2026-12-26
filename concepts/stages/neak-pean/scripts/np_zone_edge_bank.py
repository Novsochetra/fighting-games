"""The second bank of Baray's Edge: tree, roots and the washed-out bank they hold, all one painting
(`rework/edge-tree-bank`). The bank goes into the dyke's face; the tree over it is a picture of its own, so
that its crown can stir, and lies on the very same pixels."""
from functools import lru_cache, partial

import numpy as np
from PIL import Image

import np_zone_edge_age as age
import np_zone_edge_stone as stones
import np_zone_edge_turf as turf
from np_zone_edge_wall import TALL, WIDE, at_world

# where the painting's first column and row lie on the road
OFFSET, TOP = 480, 34
# the ground's edges round it: the bank's level top from 500 to its own ragged end at 692
LEFT = 500 - OFFSET
GROUND, LEDGE = 120 - TOP, 136 - TOP
# the caves' ceiling in the game: over it the tiles behind the picture are solid
CEILING = 136 - TOP


@lru_cache(maxsize=None)
def painted():
    return np.asarray(stones.cut('edge-tree-bank', 222, 40))


@lru_cache(maxsize=None)
def wood():
    """The tree with all its roots and leaves, told from the red bank by their colour."""
    pixels = painted().astype(float)
    red, green = pixels[..., 0], pixels[..., 1]
    brown = (pixels[..., 3] > 0) & (green > red * 0.56) & (red + green > 90)
    brown[:GROUND - 6] = pixels[:GROUND - 6, :, 3] > 0
    # the grass on the turf beyond the trunk is not the tree's
    brown[GROUND - 6:, 120:] &= (green < red * 0.86)[GROUND - 6:, 120:]
    labels = stones.joined(brown)
    root = labels == np.bincount(labels[labels > 0]).argmax()
    # its hanging creepers are strings of loose leaves
    root[:GROUND - 6] = brown[:GROUND - 6]
    edge = stones.around(stones.around(root)) & (pixels[..., 3] > 0) & (pixels[..., :3].sum(-1) < 150)

    return root | edge


def held():
    """The bank whole, to the stones its roots end in; only a step down is taken off before it."""
    keep = painted()[..., 3] > 0
    keep[:LEDGE, :LEFT] = False
    # what lies higher is the tree's own picture
    keep[:GROUND - 12] = False
    # the sill's own painted underline
    keep[-5:] = False

    return keep


def bank(canvas):
    pixels, keep = painted(), held()
    x = at_world(OFFSET)
    part = canvas[TOP:TOP + pixels.shape[0], x:x + pixels.shape[1]]
    air = opened(pixels[..., 3] > 0)
    part[air] = 0
    part[keep] = pixels[keep]
    for row in range(1, CEILING):
        part[row][air[row]] = part[row - 1][air[row]]

    turf.lock(canvas, 'l', 4, 500, 120)
    root = keep & wood()
    part[root] = pixels[root]


def roots():
    """Where the tree's roots lie in the whole dyke's picture."""
    out = np.zeros((TALL, WIDE), bool)
    root = held() & wood()
    out[TOP:TOP + root.shape[0], at_world(OFFSET):at_world(OFFSET) + root.shape[1]] = root

    return out


def opened(solid):
    """Its two caves: air the painting closes in below the turf."""
    air = stones.joined(~solid)
    outside = {*air[0], *air[-1], *air[:, 0], *air[:, -1]}
    inside = ~solid & ~np.isin(air, list(outside))
    inside[:GROUND] = False

    return inside


def tree():
    """What stands over the turf, down to where the roots go into the bank."""
    pixels = painted()[:GROUND + 14].copy()
    pixels[~wood()[:GROUND + 14]] = 0
    pixels[GROUND - 14:, :LEFT] = 0
    # brick between the roots is the dyke's to show: here it has not aged
    brick = age.red_stone(pixels) & (pixels[..., :3] @ age.LIGHT > 72)
    brick[:GROUND - 4] = False
    pixels[brick] = 0
    labels = stones.joined(pixels[..., 3] > 0)
    loose = labels != np.bincount(labels[labels > 0]).argmax()
    loose[:GROUND] = False
    pixels[loose] = 0

    return pixels


# the low clumps of the crown, (left, right, top, foot)
CLUMPS = [(62, 104, 36, 60), (176, 222, 24, 52), (164, 192, 44, 62)]


def stirred(frame):
    """The low clumps move a pixel in the air off the water; wood and high leaves hold."""
    pixels = tree()
    red, green = pixels[..., 0].astype(int), pixels[..., 1].astype(int)
    leaf = (green > red + 2) & (pixels[..., 3] > 0)
    out = pixels.copy()
    for clump, (left, right, top, foot) in enumerate(CLUMPS):
        aside = [0, 1, 1, 0][(frame + clump) % 4]
        if not aside:
            continue

        mine = np.zeros_like(leaf)
        mine[top:foot, left:right] = leaf[top:foot, left:right]
        moved = np.roll(mine, aside, axis=1)
        out[moved] = np.roll(pixels, aside, axis=1)[moved]

    return Image.fromarray(out)


FRAMES = {
    **{f'dress/ed-great-tree-{i}': partial(stirred, i) for i in range(4)},
}
