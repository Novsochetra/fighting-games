"""The Gallop's screens of lake: the island far off, a few drowned trees on three planes at three
speeds, one hut, one ruined gate, and between any two of them empty water. Everything is cut from a
painting (np_gallop_wood.py) and set in the lake with its air and its image (np_gallop_setting.py).
A layer's column is on the screen at `column - (camera - 1218) * parallax`; the ride runs that
distance from 534 to about 1690.

One thing at a time: what is large in a beat goes by with the raft (data/gallop-fields.js), so no two
pieces of a layer stand nearer than the raft is long.
"""
from functools import partial

import np_gallop_plants as growing
import np_gallop_wood as wood
from np_fit import folded
from np_gallop_brush import tone
from np_gallop_own import aired as hazed
from np_gallop_setting import (
    AIR, BARE, FORK, FOAM, GREAT, LEANING, SLIGHT, STORK, TONES, Lake, grove, lilies, morning,
    shore_foam,
)
from np_layers_water_kit import aired, mirrored, rgb
from np_layers_water_mirror import Water
from np_layers_water_things import island, islet, parts


def far():
    lake = Lake(526, 4)
    banks = morning(wood.dry(islet(260)), 0.5)
    # a last bar of the painting's own water stood off its end
    banks = banks.crop((0, 0, banks.width - 2, banks.height))
    lake.stand(banks, 10, 103, 0.4, 0.5, foam=False, deep=14)
    lake.stand(mirrored(banks), 448, 101, 0.46, 0.55, foam=False, deep=12)

    return lake.painted()


# the island as it comes nearer: the screen's width it is cut from, its column, its waterline, how
# much air lies before it, how much of the lake its image takes and how far down it reaches. The
# first is near the Edge's in size; the last two have their tower on one column, so the island grows
# where it stands, and are as large as the Causeway's first (np_zone_causeway_sky.far_off)
STAGES = [(180, 253, 104, 0.4, 0.46, 24), (220, 326, 105, 0.36, 0.44, 30), (260, 319, 105, 0.3, 0.42, 34)]


def isle(stage):
    width, column, line, air, share, deep = STAGES[stage]
    lake, land = Water(490, tone, FOAM, seed=17), morning(island(width), 0.78)
    lake.add(aired(land, AIR, air, 20), column, line, share, foam=False, deep=deep)

    return shore_foam(lake.painted(), column + 4, column + land.width - 4, line, stage + 3)


isle0, isle1, isle2 = (partial(isle, stage) for stage in range(len(STAGES)))


def trees():
    """No islet among them: whatever its column, the ride would bring it before the temple's."""
    lake = Lake(790, 5)
    grove(lake, [(GREAT, 138, 132, False), (STORK, 158, 126, True), (GREAT, 548, 134, True), (LEANING, 574, 128, False)], 0.44)

    return folded(lake.painted(), TONES)


def mid():
    lake = Lake(1917, 6)
    # none so tall that it crosses the island's tower
    grove(lake, [
        (GREAT, 262, 148, False), (FORK, 300, 140, True), (LEANING, 760, 146, True),
        (GREAT, 1420, 149, True), (SLIGHT, 1446, 140, False), (BARE, 1780, 147, False),
    ], 0.36)

    hut = parts('gallop-mid', 270)[3]
    gate = wood.ruins()[1]
    toned = lambda piece, air: hazed(morning(piece, 0.55), air, rgb(AIR))
    # it comes in with the gallop: before, the island is all there is to look at, all the way to the raft
    lake.add(toned(hut, 0.3), 640, 140, 0.34, foam=False)
    lake.add(toned(gate, 0.36), 1090, 142, 0.34, foam=False)

    return lake.painted()


def near():
    """No reeds, and one lotus before the first fight: it runs by behind three, and they are read against it."""
    lake = Lake(2007, 7)
    great, _, egrets, leaning, *_ = wood.trees(1)
    for tree, x, row, flip in [(great, 700, 178, False), (leaning, 1190, 179, True), (egrets, 1660, 178, False)]:
        lake.tree(tree, x, row, 0.26, flip)

    plants = (growing.OPEN, 930, 180, False), (growing.BUD, 1428, 179, True), (growing.DRIFT, 1899, 178, True)
    lilies(lake, plants)

    return lake.painted()
