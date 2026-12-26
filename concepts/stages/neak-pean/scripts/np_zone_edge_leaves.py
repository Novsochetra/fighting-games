"""The great tree's leaves as they fall: the same painted turn as in every zone (np_air_leaves), but drawn small,
as this tree's own leaves are, so that none is as wide as a fighter's hood."""
from functools import partial

import numpy as np

import np_air_leaves as leaves
import np_cells

CELL = 37


def leaf(moment, kind='fig'):
    light, brown = leaves.LOOKS[kind]
    tones = leaves.TONES.copy()
    tones[leaves.BROWN] = brown
    drawn = np_cells.things(np_cells.toned(leaves.SHEET, leaves.TONES), leaves.LARGE, rows=2)[moment]

    return leaves.centred(np_cells.painted(np_cells.reduced(drawn, CELL, leaves.WEIGHTS), tones * np.array(light)))


FRAMES = {f'dress/ed-leaf-{i}': partial(leaf, i) for i in range(leaves.MOMENTS)}
