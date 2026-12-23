"""The Pole Vaulter as the pole takes him up: flung off his toes at arm's length, then folded up against it, his knees
at his chest and his heels under him. The bamboo bows ahead of him under his weight."""
import numpy as np

from bm_raider_layers import moved, stacked
from bm_raider_limbs import limb
from bm_raider_pole import Bowed
from bm_raider_vaulter import LONG
from bm_raider_vaulter_bodies import fist_at
from bm_raider_vaulter_limbs import bare_arm, creased, leg
from bm_raider_vaulter_parts import STAGE, head, tails
from bm_raider_vaulter_turned import unarmed

# each: how far his chest is turned back and where it goes, the pole's foot, his near hand and the pole's bow, how far up
# from that hand the far one is, his arms' shoulders and elbows, his legs' joints from the hip out, near and far, and the
# folds of his breeches and of his vest, where the painter had an arm
SPRINGS = dict(
    flung=dict(
        lean=0, chest=(-5, -8), low=33, spot=(32.3, -5), grip=(17.5, 34), bow=5, apart=9,
        arms=(((-3, 39), (6, 35.5)), ((3, 39), (8, 40))), head=(-1, 2), neck=((0, 38), (4, 45)),
        near_leg=((-5, 26), (-6.5, 15.5), (-14.5, 4.5), (-12.5, -3.5)), far_leg=((-1, 25), (10, 25.5), (8, 13), (15, 12)),
        folds=(((-7, 21), (-3, 17)), ((-6, 24), (-1, 20))), seams=(((0, 34), (-3, 28)),),
    ),
    folded=dict(
        lean=14, chest=(-2, -7), low=34, spot=(18.8, -28), grip=(15.5, 39), bow=6, apart=9,
        arms=(((-3, 38), (5, 34.5)), ((3, 38), (9, 40))), head=(-3, 1), neck=((0, 38), (3, 44)),
        near_leg=((-3, 26), (9, 30), (-3.5, 18), (0, 11.5)), far_leg=((0, 28), (13, 30), (4, 18), (6.5, 11)),
        folds=(((1, 28), (4, 25)), ((5, 30), (8, 26))), seams=(((3, 34), (0, 29)),),
    ),
)


def trunk_of(table):
    """His vest and the coil on it, from the belt up, turned back by its `lean`."""
    trunk = moved(STAGE.cut(unarmed('hang', table['lean']), STAGE.spots()[1] > table['low'] + 1), *table['chest'])
    for seam in table['seams']:
        trunk[STAGE.stroke(*seam) & (trunk == STAGE.inks.at['blue'])] = STAGE.inks.at['blue_dark']

    return trunk


def neck_of(table):
    return limb(STAGE, table['neck'], (2.4, 2.4), ('skin_mid', 'skin_shade', 'skin_shade'))


def sprung(name, kind):
    table = SPRINGS[name]
    pole = Bowed.through(table['spot'], table['grip'], LONG, table['bow'])
    up = float(np.hypot(*np.subtract(table['grip'], table['spot'])))
    hands = table['grip'], pole.at(up + table['apart'])
    near, far = ((*joints, hand) for joints, hand in zip(table['arms'], hands))

    return stacked(
        leg(*table['far_leg'], near=False), bare_arm(*far, near=False), creased(leg(*table['near_leg']), 'cloth_shade', *table['folds']),
        trunk_of(table), (neck_of(table), False), pole.drawn(STAGE), tails(kind, *table['head']), head(*table['head']), fist_at(hands[1]), bare_arm(*near), fist_at(hands[0]),
    )
