"""What lies below the hill as the roped stage climbs: the wood on its slope, coming out of low mist."""
import random

import numpy as np
from PIL import Image

from pd_art import graded
from pd_hill_kit import canvas, fewer_colours, flipped, hazed
from pd_hill_pieces import piece
from pd_kit_matter import ramp
from pd_rides_stage_banks import banks
from pd_rides_stage_cloud import coloured

MIST = ramp('#cfba8c', '#dac697', '#e3d1a3', '#eaddb0', '#f1e6bf', '#f6eecd')
AIR = (228, 208, 162)
TALL = 120
# each by how wide its painting is laid, so that the wood is of a size though its paintings are not
TREES = [('frangipani', 170), ('fig', 150), ('palm', 190), ('krama-tree-b', 160), ('bamboo', 190), ('frangipani-bare', 190)]


def wood(wide, seed, share, air):
    """Crowns close beside one another, their feet out of sight, in the low light and `air` of the way into it."""
    rng = random.Random(seed)
    out = canvas(wide, 90)
    x, last = -14, None
    while x < wide:
        name, size = rng.choice([tree for tree in TREES if tree[0] != last])
        tree = piece(name, round(size * share * rng.uniform(0.85, 1.15)))
        tree = flipped(tree) if rng.random() < 0.5 else tree
        top = rng.randint(2, 12) - (name == 'palm') * 2 + (tree.height < 40) * 6
        out.alpha_composite(tree, (max(x, 0), top), (max(-x, 0), 0))
        x += round(tree.width * rng.uniform(0.5, 0.86))
        last = name

    return hazed(graded(out, (1.22, 1.08, 0.72), 0.62, 10), AIR, air)


def wood_in_mist(wide=400, seed=17):
    """Two rows of trees one before the other, the far one smaller and paler, each in its own bank of mist."""
    out = canvas(wide, TALL)
    for row, share, reach, line, air in ((4, 0.66, 11, 36, 0.62), (28, 0.92, 15, 66, 0.48)):
        out.alpha_composite(wood(wide, seed + row, share, air), (0, row))
        bank = banks((wide, TALL), [(line, reach, 2.7), (line + 24, reach, 2.4)], seed + row)
        calm = coloured((bank - 2.6) * 0.72 + 2.6, [(0, MIST), (TALL, MIST)])
        out.alpha_composite(Image.fromarray(calm))

    return np.asarray(fewer_colours(out, 48))
