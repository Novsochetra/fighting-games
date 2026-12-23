"""The causeway from the bank to the end of the ferry stage as one picture (`dress/moat-road`): no tiles, so no
seam and no stone cut through. Its floors and breaches are those of the spec
(24-beng-mealea-causeway-stones.js); its columns stand where the plan below puts them."""
from functools import cache

import numpy as np

from bm_scene_causeway_bank import bank, slump
from bm_scene_causeway_block import Sheet, outlined
from bm_scene_causeway_body import WATER, beams, bracket, lip
from bm_scene_causeway_camp import camp, landing
from bm_scene_causeway_dapple import under_tree
from bm_scene_causeway_first import first_length
from bm_scene_causeway_flanks import down, stair, west_roots, west_wall
from bm_scene_causeway_growth import ROW, COLUMN, growth, shades
from bm_scene_causeway_lamplight import lamplight, on_the_front
from bm_scene_causeway_lee import in_the_lee
from bm_scene_causeway_stage import ferry_stage
from bm_scene_causeway_vault import chamber, niche, sunken_course, vaults

WIDE, TALL, TOP = 1464, 216, 126
WORN = 1340

# the floor of the lamp's niche, and how far its light goes across and up
LAMP, REACH = (497, 180), (34, 27)
# each opening under the terrace, from and to
BAYS = ((484, 525), (543, 569), (587, 613), (631, 660))


def terrace(sheet):
    """Its first pier, the vaults under the gate house, its second pier and the steps down."""
    chamber(sheet, COLUMN(482), COLUMN(528), ROW(32))
    flame = (COLUMN(LAMP[0]), LAMP[1] - 5)
    lamplight(sheet, flame, REACH, (COLUMN(482), COLUMN(528)))
    niche(sheet, COLUMN(LAMP[0]), LAMP[1])
    west_wall(sheet)
    vaults(sheet, [(COLUMN(left), COLUMN(right)) for left, right in BAYS], ROW(32), WATER + 6)
    # as far as the root on the one side and the first whole pier on the other
    on_the_front(sheet, flame, REACH, (COLUMN(471), COLUMN(526)))
    beams(sheet, COLUMN(436), COLUMN(661), ROW(40) + 6, ROW(31), (15, 29))
    lip(sheet, COLUMN(417), COLUMN(437), ROW(32), (18, 20))
    bracket(sheet, COLUMN(424), ROW(24), -1, ((5, 9),))
    lip(sheet, COLUMN(434), COLUMN(661), ROW(40))
    # the floor of the vaults, just over the water, gone in the middle
    for left, right in ((484, 533), (597, 661)):
        lip(sheet, COLUMN(left), COLUMN(right), ROW(-8), (14, 27))

    down(sheet)
    west_roots(sheet)


def wear(sheet):
    """The stones' wear goes on round its own ends, so the bank could be made longer and no stone changed."""
    worn = Sheet(WORN, TALL, 5)
    sheet.patch = np.concatenate([worn.patch[:, WORN - WIDE:], worn.patch], 1)
    sheet.grit = np.concatenate([worn.grit[:, WORN - WIDE:], worn.grit], 1)


@cache
def road():
    sheet = Sheet(WIDE, TALL, 5)
    wear(sheet)
    # each part has its own dice: one can be built anew and the others stay as they were
    for seed, part in enumerate((camp, terrace, first_length, stair, ferry_stage)):
        sheet.random = np.random.default_rng(40 + seed)
        part(sheet)

    growth(sheet)
    shades(sheet)
    sheet.random = np.random.default_rng(71)
    sunken_course(sheet, COLUMN(533), ROW(-16) - 2)
    landing(sheet)
    bank(sheet, 0, COLUMN(4))
    slump(sheet)
    under_tree(sheet)

    return outlined(sheet.painted())


@cache
def with_lee():
    return in_the_lee(road())


def road_piece():
    return with_lee().crop((0, TOP, WIDE, TALL))
