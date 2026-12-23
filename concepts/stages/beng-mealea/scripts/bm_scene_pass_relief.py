"""How the shape of what a lamp lights breaks its round: an edge that is turned to the flame is brighter than its stone, one
that is turned away darker, a joint has the least, and each turned baluster of the barred window is lit down the one side
that looks at a lamp, so no two of them are warm up to the same row.
"""
import numpy as np

from bm_scene_pass_parts import LEFT
from bm_scene_pass_things import looked_at, toward

# in steps of the light: the most an edge gains, the most one loses, and what a joint of the wall has less
GAINS, LOSES, JOINT = 1.1, 0.7, 0.9
# how much a pixel has to differ from the one beside it for that to be an edge of a whole step
BITE = 9
# the window's rows, the first column of each of its balusters and how wide they are, and what the round of one adds on
# the side of the flame and takes on the other
BARS, FIRSTS, WIDE, ROUND = (37, 109), (163, 174, 185, 196, 207), 9, 2.6


def relief(share, light, beds, flame):
    """In steps, what every pixel has more or less than its place in the round gives it."""
    way = toward(flame)
    ahead, behind = looked_at(light, way, 1.4), looked_at(light, tuple(-one for one in way), 1.4)
    edge = np.clip((light - ahead) * BITE, 0, GAINS) - np.clip((light - behind) * BITE, 0, LOSES) * (ahead >= light)
    out = edge - JOINT * beds.joints

    return (out + balusters(light, flame)) * np.clip(share * 5, 0, 1)


def balusters(light, flame):
    """Every one of them as the round thing it is."""
    out = np.zeros(light.shape)
    for first in FIRSTS:
        across = np.linspace(-1, 1, WIDE) * np.sign(flame[0] - first - WIDE / 2)
        out[slice(*BARS), first - LEFT:first - LEFT + WIDE] = ROUND * (across - 0.35) / 1.35

    return out
