"""The Ravine's own landmark over the way out (`ravine-prasat.png`): a tall square tower of brick that has lost its
crown and one whole upper corner, a thorn tree in what is left of its top, the brick of that corner in a drift
at its foot, on a terrace of worn brick and the ground's own rock (`sp_zone_ravine_terrace.py`). Nobody has
carved anything on it but leaves.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from sp_layers_west_kit import image
from sp_zone_ravine_prasat_growth import LEDGES, drift, straw, thorn_tree
from sp_zone_ravine_prasat_walls import walls
from sp_zone_ravine_terrace import courses, rock, turf

# the gate of `sp-terrace-mid` made narrower and lower by whole columns and rows, the dark and the steps of
# `sp-tower-octagon-b`'s door in it, mended in the Pixelize editor
DOORWAY = Path(__file__).resolve().parents[1] / 'by-hand/ravine-prasat-door.png'
DOORWAY_AT = (145, 84)
WIDE, TALL = 400, 216
# the terrace's top row, and the columns its rock goes from and to
TERRACE, LEFT, RIGHT = 158, 28, 306
MIDDLE = 163
TIERS = ((82, 5), (91, 4), (88, 5), (98, 4))
# the corner's own brick, down over the terrace on the side it fell to; a little of the crown on the other
DRIFTS = [
    ([(74, 168), (84, 161), (97, 155), (108, 148), (118, 138), (126, 141), (133, 149), (141, 159), (146, 164)], 166, 3, (4.2, 2.6)),
    ([(196, 164), (205, 157), (212, 159), (226, 165)], 164, 8, (2.4, 1.3)),
]
AT_FOOT = [(80, 116, 168, 5), (128, 146, 165, 4), (194, 236, 166, 5), (58, 80, 170, 4)]


def terrace():
    values = np.zeros((TALL, WIDE, 4))
    top = TERRACE + sum(tall for _, tall in TIERS)
    values[top - 2:TALL, LEFT:RIGHT] = rock(RIGHT - LEFT, TALL - top + 2)
    turf(values, top - 3, (LEFT + 27, RIGHT - 30), 5)
    courses(values, MIDDLE, TERRACE, TIERS)

    return values


def grown():
    values, chance = np.zeros((TALL, WIDE, 4)), np.random.default_rng(5)
    for line, foot, seed, lit in DRIFTS:
        drift(values, line, foot, seed, lit)

    for ledge in LEDGES + AT_FOOT:
        straw(values, ledge, chance)

    thorn_tree(values)

    return values


def thorns():
    """its tree alone, whose few olive tones the brick would crowd out"""
    values = np.zeros((TALL, WIDE, 4))
    thorn_tree(values)

    return image(values)


def prasat():
    near, far = walls()
    out = image(terrace())
    for part in (far.pixels(), near.pixels()):
        out.alpha_composite(image(part))

    out.alpha_composite(Image.open(DOORWAY).convert('RGBA'), DOORWAY_AT)
    out.alpha_composite(image(grown()))

    return out
